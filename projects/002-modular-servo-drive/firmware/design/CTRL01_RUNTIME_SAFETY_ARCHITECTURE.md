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


## 8. Run #7 source inspection — exact generated defaults and validation boundary

The immutable files are now committed at:

- `firmware/sysconfig/generated/board.c`
- `firmware/sysconfig/generated/board.h`
- `firmware/sysconfig/generated/pinmux.csv`

Their byte counts and SHA-256 values are recorded in experiment #0008 and are enforced by the repository regression test. The Git blob IDs match the local Git object IDs computed from the original artifact files, so this is a byte-identity check, not a regenerated approximation.

Inspection of the committed `board.c` confirms:

- ePWM1/2/3 call `EPWM_setTimeBasePeriod(..., 0)` and select `EPWM_COUNTER_MODE_STOP_FREEZE`. This is not a running PWM configuration.
- No `EPWM_setTripZoneAction`, `EPWM_enableTripZoneSignals`, `EPWM_forceTripZoneEvent`, or `EPWM_clearTripZoneFlag` call is generated.
- MCAN has `fdMode=true`, `brsEnable=true`, and `MCAN_lpbkModeEnable(..., MCAN_LPBK_MODE_EXTERNAL, true)`.
- The generated MCAN timing constants are nominal prescaler/segments/SJW = 7/4/3/3 and data prescaler/segments/SJW = 3/4/3/3. Without a selected MCAN kernel clock, transceiver, nominal/data bit rates, sample point and network topology, these numbers do not establish a valid bus rate.
- MCAN initialization has three unbounded waits: memory-init completion, transition into SW_INIT, and transition into NORMAL.

The production application layer must therefore override the generated MCAN feature/loopback defaults to FD=OFF, BRS=OFF and external-loopback=OFF; compute timing only from the approved clock/network contract; and replace all three waits with bounded deadlines and fail-closed error returns. The generated sources themselves remain unchanged.

### Trip Zone and gate-driver truth-table review result

The absence of Trip Zone configuration in generated code is verified. The runtime architecture requires one-shot trip setup for all six ePWM outputs and an independent hardware fault latch/gate-disable path. However, the final TZA/TZB action **cannot yet be selected or validated against a gate-driver truth table**: the gate-driver part number, input logic table, input biasing, propagation limits and schematic connection are not yet frozen. A generic TI example that drives TZA/TZB LOW is not sufficient evidence that LOW means power switch OFF in this design.

Until that contract exists:
- keep gate enable externally default-OFF;
- keep ePWM outputs tripped;
- do not release the trip latch or arm;
- keep the actual trip action and pin route marked TBD;
- do not claim protection validation complete.

### Repository-side verification

The committed files pass the same 100-pin and 15-allocation comparison as the run #7 CI validator. A regression test now checks the exact three file sizes/SHA-256 values, invokes `scripts/validate_ael002_sysconfig_pinmux.py` against the committed package and generated CSV paths, and guards the known generated MCAN/ePWM hazards against silent reclassification as production-safe code. Exact-head CI is the execution gate for this regression.


## 9. Portable host-testable policy core — implementation checkpoint

A portable application-owned policy core has been added, separate from the generated SysConfig directory:

- `firmware/include/ael_ctrl01_runtime_safety.h`
- `firmware/src/ael_ctrl01_runtime_safety.c`

The core has no TI header dependency. All MCU/peripheral operations are injected through `AEL_SafetyOps`; the target adapter must bind these callbacks to the selected F280039C DriverLib APIs only after the exact DriverLib version and board wiring are reviewed. The generated `board.c/.h` remain immutable.

Implemented policy:
- `AEL_Safety_Init` calls external gate-disable first, then forces all three ePWM modules into one-shot trip, then applies the MCAN safe-profile callback and runs diagnostics.
- `AEL_Safety_ReportFault` requests gate-disable and one-shot trip before setting the software fault bits; bits are OR-latched and cannot be cleared by another report.
- Critical-section enter/exit callbacks are mandatory so the arm transition and set-dominant fault-state update can be serialized against ISR execution. Target implementation must provide interrupt-safe, bounded critical-section hooks.
- `AEL_Safety_RequestClear` requires explicit acknowledgement, inactive external faults, confirmed independent latch reset and passing diagnostics. It clears ePWM OST while gate-disable remains asserted; it never arms.
- `AEL_Safety_RequestArm` is a separate explicit transition from READY_DISABLED and requires no latched faults, inactive fault inputs, passing diagnostics, valid current bus/feedback evidence and zero PWM command.
- `AEL_Safety_Disarm` asserts gate-disable before forcing OST.
- Default MCAN runtime profile explicitly returns FD=false, BRS=false and external-loopback=false.
- `AEL_Safety_WaitBounded` uses a monotonic 32-bit tick source and elapsed-time comparison; zero or half-range-and-larger deadlines are rejected.

The host harness is `evals/ctrl01_runtime_safety_host_test.c`; `evals/test_ctrl01_runtime_safety_host.py` compiles it with strict C99 warnings and executes it in CI. This proves the portable policy logic against fake callbacks only. It does **not** prove target register configuration, actual interrupt timing, gate-driver polarity, physical trip routing, or the hardware default-OFF circuit.

Important integration gates remain:
1. The hardware adapter must assert a physically verified default-OFF path before `Board_init()` or any generated initialization that can touch pins.
2. The adapter's `force_all_epwm_ost` must force OSHT on ePWM1/2/3 and configure A/B actions only after the gate-driver truth table establishes a verified non-switching state. Until then, the actual TZA/TZB action remains TBD and no arm is permitted.
3. The MCAN safe callback must explicitly disable FD, BRS and external loopback in the application-owned runtime configuration; generated defaults remain untouched.
4. Each generated MCAN wait site must be replaced or bypassed by an application-owned bounded initialization path. The generic bounded helper is available, but target-specific polling and error-code integration are not yet implemented.
5. The target adapter must ensure the independent hardware latch remains dominant even if firmware is stalled inside a critical section.

**Status:** portable policy source and host harness added; exact-head CI is the execution gate. No F280039C target compile, flash, physical assembly, energization, motor drive or HIL is claimed. **NO STACK / NO POWER.**


## 10. CTRL-01 schematic-to-generated-pinmux reconciliation

A source review compared the actual root KiCad MCU nets with the run #7 generated pinmux and the strict exported-netlist contract. It found a real stale schematic mapping: the schematic had GPIO11/PZ52 as latch-clear and GPIO13/PZ50 as Fault B, while run #7 and scripts/validate_ael002_netlist.py require GPIO11=Fault B and GPIO13=latch-clear. The root schematic global labels were swapped at the corresponding MCU pin endpoints; GPIO12/PZ51 Fault A and GPIO10/PZ93 gate-enable are unchanged.

The regression test test_ctrl01_gpio11_gpio13_nets_match_run7_pinmux now guards the corrected S-expression label endpoints, and the strict KiCad-exported netlist validator now expects U1.50=TRIP_LATCH_CLEAR_MCU, U1.51=GATE_FAULT_A_MCU and U1.52=GATE_FAULT_B_MCU. Exact-head KiCad netlist/ERC/DRC CI must still confirm the exported result. The GPIO roles remain electrical assumptions, not safety approval.


## 12. Runtime callback ↔ CTRL-01/02/03 circuit traceability

| Runtime callback | Circuit boundary | Required implementation / unresolved contract |
|---|---|---|
| assert_gate_disable | CTRL-01 GATE_EN_MCU → CTRL-02 U203 → GATE_EN_ISO; R201 candidate output-side pull-down | Gate-disable request must be asserted before init. GPIO polarity and driver EN truth table TBD; R201=10 kΩ remains an unvalidated candidate. External default-OFF must work with MCU unpowered/reset. |
| force_all_epwm_ost | CTRL-01 ePWM1/2/3 A/B → selected ePWM TZ path | Force one-shot trip on all six outputs. TZ pin/mux, asynchronous path and TZA/TZB state TBD until exact gate driver is selected. |
| external_faults_inactive | CTRL-02 U201/U202 isolated fault returns → GATE_FAULT_A/B_MCU on GPIO12/GPIO11 | Both fault returns must be inactive and electrically plausible. Active level, pull, wired-OR policy, isolation and response time TBD. |
| external_latch_reset_confirmed | CTRL-02 independent set-dominant latch and TRIP_LATCH_CLEAR_MCU via U203 | Readback/acknowledgement must prove the independent latch is reset; a GPIO pulse alone is not proof. Latch topology and clear handshake TBD. |
| diagnostics_pass | CTRL-01 reset/clock/JTAG + CTRL-03 AFE/reference/supply checks | Include clock/ADC reference checks, sensor open/short/plausibility, AFE rails and fault state. Exact limits are sensor/AFE dependent and remain TBD. |
| arm_evidence_valid | CTRL-03 IA/IB/IC/VBUS/TEMP ADC paths plus CTRL-01 eQEP feedback | Require fresh, in-range bus/current/temperature evidence and plausible encoder feedback. All scale, range, bandwidth and freshness limits remain TBD until selected AFE/sensor and motor contracts exist. |
| pwm_command_zero | CTRL-01 control command state | Confirm all phase commands are zero before gate enable; this is a software interlock, not a replacement for hardware trip. |
| release_gate_enable | CTRL-01 GATE_EN_MCU → CTRL-02 U203 → GATE_EN_ISO | Release only after clear and explicit arm; output polarity and isolated-side threshold remain TBD. |

The callback layer now has an explicit traceability map to the existing CTRL-02 isolator/latch blocks and CTRL-03 sensing blocks. This map is a design contract, not a claim that the schematic contains a completed independent fault latch or validated sensor chain. Do not add arbitrary voltage thresholds or ADC scale values to make the callback return true. The selected parts, schematics and data-sheet limits must establish them first.


## Netlist contract correction — 2026-12-03

A second stale mapping was found in scripts/validate_ael002_netlist.py: it expected U1.50 (GPIO13) as Fault B and U1.52 (GPIO11) as latch-clear. This contradicted the actual run #7 allocation and corrected schematic. The validator is now corrected to U1.50=TRIP_LATCH_CLEAR_MCU, U1.51=GATE_FAULT_A_MCU and U1.52=GATE_FAULT_B_MCU. A regression test asserts all three exact package-pin mappings and rejects the stale pair. Exact-head CI must still export the KiCad netlist and execute the validator; no netlist pass is claimed yet.


## 13. F280039C DriverLib signature and startup-order review — 2026-12-03

See `F280039C_DRIVERLIB_API_SIGNATURE_REVIEW.md` for the exact API prototypes, header provenance and release-version boundary. The review confirms the ePWM trip API signatures and the MCAN initialization/mode/loopback APIs. It also finds that generated `Board_init()` calls `MCAN_SYSCFG_init()`; that routine enables FD/BRS, enables external loopback and enters NORMAL mode after unbounded waits. An application-owned safe startup must therefore bypass generated `MCAN_SYSCFG_init()` rather than call `Board_init()` and attempt to repair MCAN afterward.

The exact 26.02.00.00.LTS header files are not yet checked into the repository; the public TI header cross-check source is the 26.00.00.00.STS main snapshot, with the current F28003x API Guide corroborating prototypes. Target compilation against the exact 26.02 package is still required. No target adapter was written because independent physical gate-disable, selected gate-driver truth table, TZA/TZB action and final TZ routing are unresolved. Keep the system unarmable; NO STACK / NO POWER.


## 14. Protection signal contract against native CTRL-01/02/03 mapping — 2026-12-04

| MCU signal | F280039C PZ100 | Native net | Intended role | Evidence boundary |
|---|---:|---|---|---|
| GPIO10 | PZ93 | GATE_EN_MCU | Gate-enable request through CTRL-02 U203 | AEL_ASSUMPTION; polarity/default-OFF circuit not approved |
| GPIO11 | PZ52 | GATE_FAULT_B_MCU | Isolated fault return B | AEL_ASSUMPTION; active level/pull/response TBD |
| GPIO12 | PZ51 | GATE_FAULT_A_MCU | Isolated fault return A | AEL_ASSUMPTION; active level/pull/response TBD |
| GPIO13 | PZ50 | TRIP_LATCH_CLEAR_MCU | Explicit latch-clear request | AEL_ASSUMPTION; must never auto-pulse |

CTRL-02 contains three physical ISO7741F DW16 devices, but physical pin mapping and enable-low labels do not prove the external gate driver's safe state. CTRL-03 contains three AMC1300B phase-current channels, one AMC1311B bus-voltage channel and four OPA320 stages. Exact divider/gain, ADC range, acquisition timing, fault thresholds and calibration remain unresolved.

Firmware remains fail-closed: hardware gate disable first, ePWM1/2/3 outputs held in one-shot trip, fault inputs inactive, independent latch state confirmed, sensor/reference diagnostics current, zero PWM request, then a separate explicit arm. Fault report is set-dominant; clear never arms. GPIO13 is not a hardware trip input. Exact TZ route and TZA/TZB safe action remain TBD until gate-driver truth table and physical default-OFF path are frozen.


## 2026-12-04 — fail-closed trace and protection coordination requirements

- The trace-analysis layer is offline/documentary. It must never arm PWM, clear OST, pulse GPIO13, or change GPIO10–12. Current-sign classification is a simulation/loss-analysis aid, not a protection path.
- Runtime states remain SAFE_BOOT → GATE_DISABLED → PERIPHERAL_INIT → PWM_OST_CONFIRMED → DIAGNOSTICS → READY_DISABLED. A separate explicit arm authorization is required; any stale/invalid ADC, fault return, reset, timeout or watchdog event returns to FAULT_LATCHED with the independent hardware gate-disable asserted.
- Fast hardware OCP/driver fault and ePWM OST are independent of CPU trace processing. Firmware records the event after shutdown; it does not decide whether a physical short-circuit is safe based on an averaged current histogram.
- GPIO10 gate-enable, GPIO11/12 fault returns and GPIO13 latch-clear remain candidate signals only. Polarity, reset pulls, gate-driver MPN truth table, comparator threshold, blanking, fault propagation and validated Trip Zone routing remain TBD.
- No TZA/TZB action, XBAR/TZ routing, gate-enable assertion or target build is authorized by the new current-analysis code. Run #7 generated files remain immutable.
