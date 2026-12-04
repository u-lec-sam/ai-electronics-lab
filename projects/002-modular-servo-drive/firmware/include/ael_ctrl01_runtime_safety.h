#ifndef AEL_CTRL01_RUNTIME_SAFETY_H
#define AEL_CTRL01_RUNTIME_SAFETY_H

#include <stdbool.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef enum {
    AEL_SAFETY_BOOT_SAFE = 0,
    AEL_SAFETY_INIT_CHECK,
    AEL_SAFETY_FAULT_LATCHED,
    AEL_SAFETY_READY_DISABLED,
    AEL_SAFETY_ARMED
} AEL_SafetyState;

typedef enum {
    AEL_FAULT_NONE          = 0u,
    AEL_FAULT_INIT          = 1u << 0,
    AEL_FAULT_EXTERNAL      = 1u << 1,
    AEL_FAULT_MCAN_TIMEOUT  = 1u << 2,
    AEL_FAULT_INVALID_STATE = 1u << 3,
    AEL_FAULT_RUNTIME       = 1u << 4
} AEL_SafetyFault;

typedef struct {
    void *context;
    /* enter/exit must preserve interrupt-mask state and be nest-safe. */
    void (*enter_critical)(void *context);
    void (*exit_critical)(void *context);
    /* These two callbacks may be called from a fault ISR: bounded and ISR-safe. */
    bool (*assert_gate_disable)(void *context);
    bool (*force_all_epwm_ost)(void *context);
    bool (*clear_all_epwm_ost)(void *context);
    bool (*configure_mcan_safe_defaults)(void *context);
    bool (*diagnostics_pass)(void *context);
    bool (*external_faults_inactive)(void *context);
    bool (*external_latch_reset_confirmed)(void *context);
    bool (*arm_evidence_valid)(void *context);
    bool (*pwm_command_zero)(void *context);
    bool (*release_gate_enable)(void *context);
} AEL_SafetyOps;

typedef struct {
    AEL_SafetyState state;
    uint32_t fault_bits;
    bool trip_active;
    bool initialized;
    AEL_SafetyOps ops;
} AEL_Safety;

typedef bool (*AEL_SafetyReadyFn)(void *context);
typedef uint32_t (*AEL_SafetyNowFn)(void *context);

typedef struct {
    bool can_fd_enabled;
    bool bit_rate_switching_enabled;
    bool external_loopback_enabled;
} AEL_McanRuntimeProfile;

/* All hardware callbacks are application-owned adapters. No generated board
 * source is included or modified by this portable policy module. */
bool AEL_Safety_Init(AEL_Safety *safety, const AEL_SafetyOps *ops);
void AEL_Safety_ReportFault(AEL_Safety *safety, uint32_t fault_bits);
bool AEL_Safety_RequestClear(AEL_Safety *safety, bool explicit_ack);
bool AEL_Safety_RequestArm(AEL_Safety *safety, bool explicit_arm);
bool AEL_Safety_Disarm(AEL_Safety *safety);
AEL_SafetyState AEL_Safety_GetState(const AEL_Safety *safety);
uint32_t AEL_Safety_GetFaultBits(const AEL_Safety *safety);
AEL_McanRuntimeProfile AEL_Safety_DefaultMcanProfile(void);

/* Bounded polling helper. now_ticks must be a monotonic uint32_t counter;
 * timeout_ticks must be nonzero and shorter than half its wrap interval. */
bool AEL_Safety_WaitBounded(AEL_SafetyReadyFn ready,
                            AEL_SafetyNowFn now_ticks,
                            void *context,
                            uint32_t timeout_ticks);

#ifdef __cplusplus
}
#endif

#endif
