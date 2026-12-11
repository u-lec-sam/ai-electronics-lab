#include "ael_ctrl01_runtime_safety.h"

#include <stddef.h>
#include <string.h>

static bool ops_complete(const AEL_SafetyOps *ops)
{
    return ops != NULL &&
           ops->enter_critical != NULL &&
           ops->exit_critical != NULL &&
           ops->assert_gate_disable != NULL &&
           ops->force_all_epwm_ost != NULL &&
           ops->clear_all_epwm_ost != NULL &&
           ops->configure_mcan_safe_defaults != NULL &&
           ops->diagnostics_pass != NULL &&
           ops->external_faults_inactive != NULL &&
           ops->external_latch_reset_confirmed != NULL &&
           ops->arm_evidence_valid != NULL &&
           ops->pwm_command_zero != NULL &&
           ops->release_gate_enable != NULL;
}

static void critical_enter(AEL_Safety *safety)
{
    if (safety->ops.enter_critical != NULL) {
        safety->ops.enter_critical(safety->ops.context);
    }
}

static void critical_exit(AEL_Safety *safety)
{
    if (safety->ops.exit_critical != NULL) {
        safety->ops.exit_critical(safety->ops.context);
    }
}

static bool hold_safe_outputs(AEL_Safety *safety)
{
    bool gate_ok = safety->ops.assert_gate_disable(safety->ops.context);
    bool trip_ok = safety->ops.force_all_epwm_ost(safety->ops.context);
    safety->trip_active = true;
    return gate_ok && trip_ok;
}

static void latch_fault(AEL_Safety *safety, uint32_t fault_bits)
{
    /* Physical inhibition is requested before publishing the software fault. */
    (void)safety->ops.assert_gate_disable(safety->ops.context);
    (void)safety->ops.force_all_epwm_ost(safety->ops.context);
    safety->trip_active = true;

    critical_enter(safety);
    safety->fault_bits |= (fault_bits == AEL_FAULT_NONE)
                              ? AEL_FAULT_RUNTIME : fault_bits;
    safety->state = AEL_SAFETY_FAULT_LATCHED;
    critical_exit(safety);
}

bool AEL_Safety_Init(AEL_Safety *safety, const AEL_SafetyOps *ops)
{
    if (safety == NULL || !ops_complete(ops)) {
        return false;
    }

    memset(safety, 0, sizeof(*safety));
    safety->ops = *ops;
    safety->state = AEL_SAFETY_BOOT_SAFE;

    /* Ordering is intentional: disable the external gate before touching
     * clocks, pinmux, ePWM or MCAN. */
    if (!hold_safe_outputs(safety)) {
        latch_fault(safety, AEL_FAULT_INIT);
        return false;
    }

    safety->state = AEL_SAFETY_INIT_CHECK;
    if (!safety->ops.configure_mcan_safe_defaults(safety->ops.context) ||
        !safety->ops.diagnostics_pass(safety->ops.context) ||
        !safety->ops.external_faults_inactive(safety->ops.context)) {
        latch_fault(safety, AEL_FAULT_INIT);
        return false;
    }

    safety->initialized = true;
    safety->state = AEL_SAFETY_READY_DISABLED;
    return true;
}

void AEL_Safety_ReportFault(AEL_Safety *safety, uint32_t fault_bits)
{
    if (safety == NULL || !ops_complete(&safety->ops)) {
        return;
    }
    latch_fault(safety, fault_bits);
}

bool AEL_Safety_RequestClear(AEL_Safety *safety, bool explicit_ack)
{
    if (safety == NULL || !safety->initialized || !explicit_ack ||
        (safety->state != AEL_SAFETY_FAULT_LATCHED &&
         safety->state != AEL_SAFETY_READY_DISABLED)) {
        return false;
    }

    critical_enter(safety);
    if (!safety->ops.assert_gate_disable(safety->ops.context) ||
        !safety->ops.external_faults_inactive(safety->ops.context) ||
        !safety->ops.external_latch_reset_confirmed(safety->ops.context) ||
        !safety->ops.diagnostics_pass(safety->ops.context) ||
        !safety->ops.clear_all_epwm_ost(safety->ops.context)) {
        critical_exit(safety);
        latch_fault(safety, AEL_FAULT_RUNTIME);
        return false;
    }

    safety->trip_active = false;
    safety->fault_bits = AEL_FAULT_NONE;
    safety->state = AEL_SAFETY_READY_DISABLED;
    critical_exit(safety);
    return true;
}

bool AEL_Safety_RequestArm(AEL_Safety *safety, bool explicit_arm)
{
    if (safety == NULL || !safety->initialized || !explicit_arm ||
        safety->state != AEL_SAFETY_READY_DISABLED || safety->trip_active ||
        safety->fault_bits != AEL_FAULT_NONE) {
        return false;
    }

    critical_enter(safety);
    if (safety->state != AEL_SAFETY_READY_DISABLED ||
        safety->trip_active || safety->fault_bits != AEL_FAULT_NONE ||
        !safety->ops.external_faults_inactive(safety->ops.context) ||
        !safety->ops.diagnostics_pass(safety->ops.context) ||
        !safety->ops.arm_evidence_valid(safety->ops.context) ||
        !safety->ops.pwm_command_zero(safety->ops.context)) {
        critical_exit(safety);
        latch_fault(safety, AEL_FAULT_RUNTIME);
        return false;
    }

    if (!safety->ops.release_gate_enable(safety->ops.context)) {
        critical_exit(safety);
        latch_fault(safety, AEL_FAULT_RUNTIME);
        return false;
    }

    safety->state = AEL_SAFETY_ARMED;
    critical_exit(safety);
    return true;
}

bool AEL_Safety_Disarm(AEL_Safety *safety)
{
    if (safety == NULL || !ops_complete(&safety->ops) ||
        !safety->initialized) {
        return false;
    }

    /* Disable first; OST is a second independent inhibition layer. */
    if (!safety->ops.assert_gate_disable(safety->ops.context) ||
        !safety->ops.force_all_epwm_ost(safety->ops.context)) {
        latch_fault(safety, AEL_FAULT_RUNTIME);
        return false;
    }

    safety->trip_active = true;
    critical_enter(safety);
    if (safety->fault_bits == AEL_FAULT_NONE) {
        safety->state = AEL_SAFETY_READY_DISABLED;
    } else {
        safety->state = AEL_SAFETY_FAULT_LATCHED;
    }
    critical_exit(safety);
    return true;
}

AEL_SafetyState AEL_Safety_GetState(const AEL_Safety *safety)
{
    return safety == NULL ? AEL_SAFETY_FAULT_LATCHED : safety->state;
}

uint32_t AEL_Safety_GetFaultBits(const AEL_Safety *safety)
{
    return safety == NULL ? AEL_FAULT_RUNTIME : safety->fault_bits;
}

AEL_McanRuntimeProfile AEL_Safety_DefaultMcanProfile(void)
{
    const AEL_McanRuntimeProfile profile = { false, false, false };
    return profile;
}

bool AEL_Safety_WaitBounded(AEL_SafetyReadyFn ready,
                            AEL_SafetyNowFn now_ticks,
                            void *context,
                            uint32_t timeout_ticks)
{
    uint32_t start;

    if (ready == NULL || now_ticks == NULL || timeout_ticks == 0u ||
        timeout_ticks >= 0x80000000u) {
        return false;
    }

    start = now_ticks(context);
    for (;;) {
        if (ready(context)) {
            return true;
        }
        if ((uint32_t)(now_ticks(context) - start) >= timeout_ticks) {
            return false;
        }
    }
}
