# AEL-002 CTRL-01 Runtime Safety Firmware Architecture

**Status:** design specification / not yet compiled against the pinned C2000Ware toolchain  
**Target:** TMS320F280039C, 100-pin PZ candidate  
**Source baseline:** TI SysConfig run #7 artifact 15687131981  
**Safety boundary:** NO STACK / NO POWER. No flashing, energization, motor drive, or HIL.

## 1. Why this is a separate layer

The run #7 generated `board.c` is provenance-controlled output and must remain byte-identical to the artifact. It is not a complete motor-control safety implementation:

- ePWM time-base period is generated as zero and counter mode is STOP_FREEZE.
- No Trip Zone configuration calls are present.
- MCAN is generated with FD and BRS enabled, external loopback enabled, and timing fields that are not approved system bit rates because the clock and transceiver contract are not frozen.
- MCAN initialization contains unbounded wait loops.

Therefore do not patch the generated files by hand. Keep them immutable and add a reviewed application-owned layer, for example `ael_ctrl01_runtime_safety.c/.h`, called after the board's clocks/pinmux are initialized but before any path can request gate enable.

## 2. Fail-closed boot sequence

The external gate-driver enable must be hardware-default-OFF independent of MCU firmware. The actual polarity and circuit implementation are still TBD; the generated GPIO10 low write is not evidence that the power stage is disabled.

1. Assert the independent hardware gate-disable path (external pull/default state and latch); do not rely on GPIO10 until its electrical polarity is signed off.
2. Keep all ePWM outputs in a latched one-shot trip state during initialization.
3. Initialize clocks, GPIO, ePWM and MCAN with outputs still inhibited.
4. Verify reset cause, clock validity, required ADC/AFE self-tests, gate-driver fault returns, and independent fault-latch state.
5. Enter `READY_DISABLED` only when all checks pass. This state still holds gate enable OFF and ePWM tripped.
6. A separate, explicit arm request may be accepted only after the external fault is inactive, the independent latch is healthy, measured bus state is within a separately approved safe window, feedback is valid, and PWM command is zero.
7. Any fault asynchronously returns the system to `FAULT_LATCHED`, asserts external gate disable, and forces ePWM OST. No automatic restart.

The bus-safe thresholds, feedback plausibility limits, debounce windows, PWM frequency/deadtime, and gate-driver truth table are deliberately TBD. They must come from selected hardware and verified component data, not generator defaults.

## 3. Independent shutdown path and ePWM Trip Zone

Required architecture:

`sensor / comparator / DESAT / gate-driver fault` → `hardware OR + set-dominant fault latch` → both `gate-driver disable` and MCU-visible fault return; route a validated fault signal to the ePWM Trip Zone input where the selected pin/mux permits it.

- The hardware latch and gate-driver disable must stop switching even if the MCU clock, ISR, or firmware has failed.
- GPIO11/GPIO12 are candidate fault-return inputs only. They are not yet proven to be a hardware trip source, and their polarity, pull state, isolation, and reset behavior remain unresolved.
- GPIO13 is a candidate latch-clear request only. Firmware must never pulse it automatically on boot or in a fault ISR.
- The exact TZ input route, pin mux, asynchronous qualification, and latch topology must be confirmed against the F280039C data sheet, board schematic, gate-driver truth table, and selected protection comparator before code is enabled.

For each of ePWM1/2/3, the application layer must configure both A and B trip actions to the verified non-switching state, enable the approved one-shot hardware source, and force OST before any counter is released. TI DriverLib documents `EPWM_setTripZoneAction`, `EPWM_enableTripZoneSignals`, `EPWM_forceTripZoneEvent`, and `EPWM_clearTripZoneFlag`. TI's ePWM Developer's Guide gives a one-shot example using low-state TZA/TZB actions and OSHT1; low is only a candidate here until the selected gate driver's input truth table proves it means OFF.

**Never clear OST merely to make PWM run.** Clear is a controlled state transition after the source is inactive, the independent latch is explicitly reset under an approved restart procedure, all diagnostics pass, and the gate remains disabled. A new arm command is required after clear. The clear operation itself must not enable the gate.

## 4. MCAN production configuration policy

The generated values are not production settings. Until the external CAN contract is approved, the runtime profile must be fail-closed:

- Disable CAN FD and BRS by default; enable them only after the transceiver, common-mode range, termination, bus topology, oscillator source/tolerance, nominal rate, data rate, sample point, and error budget are selected.
- Disable external loopback in the production profile. Loopback is allowed only in an explicit host/bench diagnostic profile and must not be mistaken for a physical bus test.
- Do not reuse generated nominal/data timing numbers as bit-rate settings. Recalculate timing from the actual MCAN kernel clock and approved network rates, then verify with the exact F280039C DriverLib/SysConfig version.
- Review message RAM layout, filters, FIFO sizes, standard/extended ID policy, error counters, bus-off recovery, and transceiver standby behavior as one interface contract.
- Replace every unbounded wait for RAM initialization or mode transition with a monotonic deadline. On timeout: record a distinct error code, keep gate disable asserted, leave PWM in OST, and return an initialization failure. No watchdog servicing loop may turn a failed initialization into apparent success.
- Bus-off, repeated protocol errors, clock fault, and transceiver fault must be reported to the safety state machine. They must not autonomously re-arm the power stage.

## 5. Application interface and state machine

The application-owned safety module should expose a narrow interface, not direct access to arbitrary peripheral registers:

- `AEL_Safety_Init()`: assert safe outputs first, configure/force trips, run bounded diagnostics, and return a status.
- `AEL_Safety_ReportFault(source)`: ISR-safe, set-dominant latch; assert hardware disable request and force OST; never clear state.
- `AEL_Safety_RequestClear(explicit_ack)`: accept only when every fault source is inactive and diagnostics/safe-bus evidence are current; clear only the MCU-side trip latch after the independent hardware latch reset has been confirmed.
- `AEL_Safety_RequestArm(explicit_arm)`: accept only from `READY_DISABLED`, with zero PWM command and valid feedback; release gate enable only after the approved startup sequence.
- `AEL_Safety_Disarm()`: assert gate disable before changing PWM state.

States: `BOOT_SAFE`, `INIT_CHECK`, `FAULT_LATCHED`, `READY_DISABLED`, `ARMED`. All unexpected states, stale measurements, timeout, watchdog reset, and invalid requests transition to `FAULT_LATCHED` or remain in `BOOT_SAFE`. Reset is not a fault-clear operation.

## 6. Verification gates before any hardware use

Host-only tests must prove:

1. Every boot path asserts gate-disable before peripheral initialization.
2. Any fault report is monotonic/set-dominant and cannot be cleared by a later non-fault event.
3. A timeout in each MCAN wait path leaves gate-disable asserted and ePWM OST active.
4. FD/BRS and external loopback are off in the default production profile.
5. No arm request is accepted from BOOT_SAFE, INIT_CHECK, or FAULT_LATCHED.
6. Clear does not arm; a separate arm request is mandatory.
7. Missing, stale, or out-of-range bus/feedback evidence prevents arm.
8. No generated `board.c` or `board.h` bytes are modified by the application layer.

Then perform static review against the exact F280039C DriverLib headers, compile-only validation with the pinned toolchain, and hardware-independent fault-injection tests. Hardware energization and motor tests remain prohibited under the current NO STACK / NO POWER rule.

## 7. Provenance and references

- Generated source provenance and hashes: `F280039C_SYSCONFIG_PINMUX_GENERATION.md` and experiment #0008.
- TI F28003x DriverLib ePWM API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/epwm.html
- TI C2000 ePWM Developer's Guide, SPRAD12A, Trip Zone one-shot example: https://www.ti.com/lit/an/sprad12a/sprad12a.pdf (see page 21).
- These references establish API availability and a configuration example, not the correct AEL-002 gate polarity or final TZ pin route.
