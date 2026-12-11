# F280039C application-owned startup design (pre-adapter)

**Status:** architecture and call-order design only; no target adapter and no compile claim.  
**Target:** TMS320F280039C PZ / run #7 SysConfig baseline.  
**Safety:** NO STACK / NO POWER.

## 1. Design decision

Do not call generated `Board_init()` from application startup. The immutable run #7 implementation calls `PinMux_init()`, `SYNC_init()`, `EPWM_init()`, `EQEP_init()`, `GPIO_init()`, then `MCAN_SYSCFG_init()`. The generated MCAN path enables FD/BRS, applies generated timing/message-RAM configuration, waits without deadlines, enables external loopback, and enters NORMAL. Correcting settings after `Board_init()` is too late. Generated `board.c/.h/pinmux.csv` remain byte-identical; application startup deliberately omits `MCAN_SYSCFG_init()`.

## 2. Startup phases and gates

| Phase | Application-owned action | Required evidence / fail behavior |
|---|---|---|
| S0 RESET_SAFE | External gate-disable holds outputs OFF without firmware, including MCU unpowered/reset | Exact schematic, gate-driver MPN truth table, pull state, isolation/reset behavior. Not proven; no adapter |
| S1 INHIBIT_CONFIRM | Assert independent gate-disable and read back disabled/fault state | Failure latches startup fault; no peripheral init |
| S2 GENERATED_NON_MCAN_INIT | Call required generated init routines individually; do not call `Board_init()` or `MCAN_SYSCFG_init()` | Confirm clock/pinmux dependencies; inhibit remains asserted |
| S3 EPWM_PARK | Request OST on ePWM1/2/3 and read back trip flags | Do not program TZA/TZB, GPIO/XBAR TZ routes, polarity or qualification until exact driver truth table and hardware path approved. Trip flag is not proof of safe pin voltage |
| S4 MCAN_SAFE_PARK | Initialize with FD=false and BRS=false; no loopback; bounded memory-init/mode waits | Keep SW_INIT; no bit timing or NORMAL until clock/transceiver/termination/topology/nominal-rate/sample-point contract approved |
| S5 DIAGNOSTICS | Verify reset cause, clock assumptions, fault inputs, ADC/AFE validity, feedback freshness and independent gate-disable state | Any failure retains gate disable and requests ePWM trip |
| S6 READY_DISABLED | Publish ready-disabled only; no automatic arm | Separate explicit clear and arm |

## 3. MCAN safe-park contract

1. Wait for message-RAM initialization using a monotonic deadline and rollover-safe elapsed-time comparison.
2. Set `MCAN_InitParams.fdMode=false` and `brsEnable=false` before `MCAN_init()`.
3. Check every status-returning API result; never test a `void` API as though it returned success.
4. Do not call `MCAN_lpbkModeEnable()`; internal and external loopback remain disabled.
5. Request/retain Software Initialization mode and bounded-poll `MCAN_getOpMode()` until SW_INIT is observed.
6. Do not apply generated nominal/data bit timing, start bus traffic, or enter NORMAL while bus contract is TBD.
7. On timeout/error, record a specific fault and retain independent gate disable plus ePWM OST.

Timeouts must derive from exact package/device clock and peripheral requirements. No arbitrary fixed timeout becomes a production value.

## 4. DriverLib version gate

Run #7 metadata identifies C2000Ware 26.02.00.00. TI's public download page lists 26.02.00.00.LTS (released 2026-09-30), but marks its Linux installer as requiring export approval. The public TI GitHub header snapshot reviewed earlier is 26.00.00.00.STS, not the exact LTS package.

- Public API documentation/header prototypes are provisional corroboration only.
- Obtain and hash exact `driverlib/f28003x/driverlib/epwm.h` and `mcan.h` from 26.02.00.00.LTS.
- Compile-only validation must use those exact headers, matching device support files and compiler version.
- Until that gate is satisfied, no target adapter source or version-verified claim is authorized.

Source: https://www.ti.com/tool/download/C2000WARE

## 5. Explicitly unresolved hardware decisions

Gate-driver MPN/truth table; hardware default-OFF path including MCU unpowered/reset and isolated-side supply; independent disable/readback; ePWM TZA/TZB action and TZ source/GPIO-XBAR route; MCAN clock/transceiver/topology/termination/nominal rate/sample point; exact 26.02 headers and compiler environment.

Do not infer LOW=OFF. A generic reference design is not proof of this board's electrical behavior.

## 6. Validation boundary

Host C policy tests and schematic/PCB connectivity tests cannot prove MCU register behavior, gate-driver input levels, shutdown latency, or physical OFF state. Required progression: exact-header compile-only → source/API review → static checks → isolated hardware validation only after separate safety approval. No flashing, assembly, energization, motor drive or HIL.

**NO STACK / NO POWER.**
