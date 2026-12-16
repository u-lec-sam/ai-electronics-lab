#include "ael_ctrl01_runtime_safety.h"

#include <assert.h>
#include <stdio.h>
#include <string.h>

typedef struct {
    unsigned gate_disable_calls;
    unsigned trip_calls;
    unsigned clear_trip_calls;
    unsigned release_calls;
    unsigned mcan_calls;
    unsigned diagnostic_calls;
    unsigned faults_inactive;
    unsigned latch_reset;
    unsigned evidence;
    unsigned pwm_zero;
    unsigned fail_diagnostics;
    unsigned tick;
    unsigned ready_after;
    unsigned ready_calls;
} Fake;

static void enter_critical(void *p) { (void)p; }
static void exit_critical(void *p) { (void)p; }
static bool gate_disable(void *p) { ((Fake *)p)->gate_disable_calls++; return true; }
static bool force_trip(void *p) { ((Fake *)p)->trip_calls++; return true; }
static bool clear_trip(void *p) { ((Fake *)p)->clear_trip_calls++; return true; }
static bool mcan_safe(void *p) { ((Fake *)p)->mcan_calls++; return true; }
static bool diagnostics(void *p) { Fake *f=p; f->diagnostic_calls++; return !f->fail_diagnostics; }
static bool faults_inactive(void *p) { return ((Fake *)p)->faults_inactive != 0u; }
static bool latch_reset(void *p) { return ((Fake *)p)->latch_reset != 0u; }
static bool evidence(void *p) { return ((Fake *)p)->evidence != 0u; }
static bool pwm_zero(void *p) { return ((Fake *)p)->pwm_zero != 0u; }
static bool release_gate(void *p) { ((Fake *)p)->release_calls++; return true; }
static bool ready(void *p) { Fake *f=p; f->ready_calls++; return f->ready_calls >= f->ready_after; }
static uint32_t now_ticks(void *p) { Fake *f=p; return f->tick++; }

static AEL_SafetyOps make_ops(Fake *f)
{
    AEL_SafetyOps o;
    memset(&o, 0, sizeof(o));
    o.context=f; o.enter_critical=enter_critical; o.exit_critical=exit_critical; o.assert_gate_disable=gate_disable; o.force_all_epwm_ost=force_trip;
    o.clear_all_epwm_ost=clear_trip; o.configure_mcan_safe_defaults=mcan_safe;
    o.diagnostics_pass=diagnostics; o.external_faults_inactive=faults_inactive;
    o.external_latch_reset_confirmed=latch_reset; o.arm_evidence_valid=evidence;
    o.pwm_command_zero=pwm_zero; o.release_gate_enable=release_gate;
    return o;
}

int main(void)
{
    Fake f;
    AEL_Safety s;
    AEL_SafetyOps ops;
    AEL_McanRuntimeProfile profile;

    memset(&f, 0, sizeof(f));
    f.faults_inactive=f.latch_reset=f.evidence=f.pwm_zero=1u;
    ops=make_ops(&f);
    assert(AEL_Safety_Init(&s, &ops));
    assert(f.gate_disable_calls == 1u);
    assert(f.trip_calls == 1u);
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_READY_DISABLED);
    assert(!AEL_Safety_RequestArm(&s, true)); /* OST must be explicitly cleared. */
    assert(AEL_Safety_RequestClear(&s, true));
    assert(f.release_calls == 0u); /* Clear never arms. */
    assert(AEL_Safety_RequestArm(&s, true));
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_ARMED);
    assert(f.release_calls == 1u);

    AEL_Safety_ReportFault(&s, AEL_FAULT_EXTERNAL);
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_FAULT_LATCHED);
    assert((AEL_Safety_GetFaultBits(&s) & AEL_FAULT_EXTERNAL) != 0u);
    assert(!AEL_Safety_RequestArm(&s, true));
    assert(AEL_Safety_RequestClear(&s, true));
    assert(AEL_Safety_GetFaultBits(&s) == AEL_FAULT_NONE);
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_READY_DISABLED);
    assert(f.release_calls == 1u);

    assert(AEL_Safety_Disarm(&s));
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_READY_DISABLED);
    assert(!AEL_Safety_RequestArm(&s, true));

    profile=AEL_Safety_DefaultMcanProfile();
    assert(!profile.can_fd_enabled);
    assert(!profile.bit_rate_switching_enabled);
    assert(!profile.external_loopback_enabled);

    f.ready_after=3u; f.ready_calls=0u; f.tick=0u;
    assert(AEL_Safety_WaitBounded(ready, now_ticks, &f, 5u));
    f.ready_after=100u; f.ready_calls=0u; f.tick=0u;
    assert(!AEL_Safety_WaitBounded(ready, now_ticks, &f, 4u));
    assert(!AEL_Safety_WaitBounded(ready, now_ticks, &f, 0u));

    memset(&f, 0, sizeof(f));
    f.faults_inactive=1u; f.latch_reset=1u; f.fail_diagnostics=1u;
    ops=make_ops(&f);
    assert(!AEL_Safety_Init(&s, &ops));
    assert(f.gate_disable_calls >= 2u);
    assert(f.trip_calls >= 2u);
    assert(AEL_Safety_GetState(&s) == AEL_SAFETY_FAULT_LATCHED);

    puts("CTRL-01 runtime safety host tests: PASS");
    return 0;
}
