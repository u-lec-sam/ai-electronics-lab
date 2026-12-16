# F280039C control-board connector contracts — preliminary

Status: **contract only; connector part numbers and interface circuitry not released**.

No external voltage level, isolation, transceiver, encoder standard, termination, protection component or pinout is assumed. MCU-side logic and analog limits are not permission to apply an external signal directly.

## PWM / gate-driver command interface

| MCU function | GPIO / PZ pin | Direction at MCU | Contract status |
|---|---|---|---|
| ePWM1A/B | GPIO0/1, 79/78 | Output | Gate-driver input threshold, polarity, enable, deadtime, safe state, cable, isolation and fault-return TBD |
| ePWM2A/B | GPIO2/3, 77/76 | Output | Same contract; no external power-stage direct connection |
| ePWM3A/B | GPIO4/5, 75/89 | Output | Same contract; no direct connection to high-side gate signals |
| Trip/fault inputs | GPIO assignment TBD | Input | Active level, source impedance, response latency, open-drain/wired-OR and fail-safe behavior TBD |

## ADC / sensing interface

| Signal | Candidate pin | MCU input constraint | External contract status |
|---|---|---|---|
| Phase A current | ADCINA0, PZ23 | Analog input bounded by analog supply/reference | Sensor range, offset, bandwidth, source impedance, common mode, anti-alias filter and protection TBD |
| Phase B current | ADCINB0, PZ41 | Same | TBD |
| Phase C current | ADCINC0, PZ20 | Same | TBD |
| DC bus feedback | ADCINA1, PZ22 | Same | Divider ratio, isolation/measurement topology, surge and fault withstand TBD |
| Temperature | ADCINA2, PZ17 | Same | Sensor type, range, bias and open/short diagnostic TBD |

No analog input is assumed differential. No 5-V tolerance is assumed. External analog front-end, clamp, filter and sensor isolation are not selected until source impedance and full-scale requirements are provided.

## Encoder / eQEP interface

| Function | GPIO / PZ pin | MCU mux | Contract status |
|---|---|---|---|
| eQEP1 A | GPIO6 / 97 | mux 5 | Single-ended/differential, voltage, polarity, common-mode, frequency, cable, termination and supply TBD |
| eQEP1 B | GPIO7 / 84 | mux 5 | Same |
| eQEP1 INDEX | GPIO9 / 90 | mux 5 | Same |

Do not connect an RS-422 encoder directly to MCU pins; differential receiver/isolator choice is TBD. 5-V push-pull, open-collector and 3.3-V CMOS encoders are distinct contracts.

## MCAN / CAN-FD interface

| Function | GPIO / PZ pin | MCU mux | Contract status |
|---|---|---|---|
| MCAN_TX | GPIO60 / 44 | mux 3 | MCU logic TX to future transceiver; transceiver supply/VIO, CAN-FD data rate, standby/wakeup, protection and isolation TBD |
| MCAN_RX | GPIO61 / 91 | mux 3 | Future transceiver logic RX; thresholds and timing verified against selected part |
| CANH/CANL | Not MCU pins | — | Connector bus side only after transceiver selection; termination and common-mode design TBD |

GPIO50/51 (PZ9/10) are an alternate MCAN mux but overlap eQEP1 A/B. The chosen GPIO60/61 mapping avoids that conflict. CAN bus must never connect directly to MCU pins.

## Debug / boot

- JTAG: TCK PZ60, TMS PZ62, TDI PZ63, TDO PZ61. Header footprint and target reference/PD wiring TBD.
- cJTAG: TMS/TCK two-wire mode; GPIO35/TDI and GPIO37/TDO can be reclaimed as GPIO when cJTAG is selected.
- Boot: zero-pin Flash boot is preliminary default; no external strap bank until USER OTP BMSP/boot table and recovery policy are set.
- XRSn external reset input accepts open-drain only. Reset distribution to other board ICs must use independent supervisor/reset net, not raw XRSn.

## Release gates before connector schematic capture

1. External equipment and signal voltage/range, direction, source/sink current, frequency/bandwidth and fault conditions specified.
2. Isolation working voltage, creepage/clearance and safety boundary specified where required.
3. Connector family, pin count, mating cable and pinout approved.
4. Selected transceiver/receiver/driver datasheet and errata reviewed.
5. Protection, filtering, termination and common-mode design calculated and independently reviewed.
6. Pin mux allocation generated and checked using C2000Ware/SysConfig and GPIO_setPinConfig() device pin-map constants.

**NO STACK / NO POWER.** This file defines requirements only; it is not a wiring or validation record.


## MCU-side electrical boundary confirmed from TI SPRSP61C Rev. C

The following are MCU-side constraints only. They do **not** define the voltage, protocol, cable, isolation or protection requirements of external equipment.

### Digital GPIO boundary

- VIH minimum: **2.0 V**; VIL maximum: **0.8 V**.
- At the specified output-current conditions, VOH is at least **0.8 × VDDIO** at IOH = −4 mA; VOL is at most **0.4 V** at IOL = 4 mA.
- The 4-mA conditions are logic-level characterization points, not permission to drive a gate, relay, long cable or unknown capacitive load directly. Select a buffer/driver from its own load, threshold, timing and fault requirements.
- Recommended digital input range is bounded by VSS − 0.3 V and VDDIO + 0.3 V. At a nominal 3.3-V VDDIO this upper boundary is 3.6 V. This is not 5-V tolerance; the absolute-maximum table also lists 4.6 V for the 3.3-V input case, which must not be treated as a recommended operating level.
- Do not drive signal pins before the device is released from reset and its supply sequencing conditions are satisfied. TI warns against driving signals outside the rail-relative limits before power-up / XRSn release.

### Analog / ADC boundary

- Analog input operating levels must be designed relative to VSSA/VDDA; the absolute-maximum range is VSSA − 0.3 V to VDDA + 0.3 V. Absolute maximum is not a valid continuous signal target.
- TI warns that ADC input overvoltage above VDDA + 0.3 V can disturb other channels through shared CMPSS input mux paths. VREFHI must also remain below VDDA + 0.3 V.
- ADC input model (SPRSP61C §6.13.3.2.3, Table 6-13): sampling-switch resistance is 500 Ω for external reference / 2.5-V internal reference and 860 Ω for 3.3-V internal reference; sampling capacitance is 12.5 pF or 7.5 pF respectively; nominal model source impedance is 50 Ω. The actual external source impedance must be used to calculate acquisition-window settling. The 50-Ω model parameter is not a universal maximum source impedance.
- Per-channel parasitic capacitance is channel-dependent (Table 6-14 for 100-pin PZ). The B3/VDAC input is notably higher-capacitance than ordinary ADC pins; do not treat all ADC channels as identical.
- ADC front-end design must therefore close sensor full-scale/range, source impedance, amplifier output impedance, RC settling, acquisition window, sampling rate, anti-alias bandwidth, protection leakage/clamp behavior and recovery time together. Values remain TBD until the sensor and control bandwidth are specified.

### Interface block implications — no external standard assumed

| Interface | MCU-side fact | Candidate boundary block | Still required before component selection |
|---|---|---|---|
| ePWM / gate-driver commands | GPIO output thresholds and 4-mA logic drive conditions | Local buffer/driver input stage, hardware enable interlock, defined default-off state | Gate-driver input VIH/VIL, polarity, current, PWM frequency, deadtime, isolation, fault response and power sequencing |
| Trip / fault return | Digital input thresholds; pin absolute limits are rail-relative | Receiver / level translator / open-drain pull-up as required by selected fault source | Source output type, active level, pulse width, latency, fail-safe state, cable and isolation |
| Current / voltage / temperature ADC | Analog input range and ADC acquisition model are bounded by VDDA/VSSA | Sensor-specific amplifier or divider, RC anti-alias network and low-leakage protection | Sensor output range, offset, common mode, bandwidth, source impedance, fault range, isolation and sampling schedule |
| Encoder / eQEP | GPIO input thresholds do not define an RS-422 receiver | Differential receiver for RS-422, or a separate single-ended buffer/translator for a specified CMOS/open-collector source | Encoder electrical standard, output stage, supply, common mode, cable, termination, frequency and isolation |
| MCAN / CAN-FD | MCU TX/RX are logic-side signals only | Dedicated CAN/CAN-FD transceiver; optional isolation and bus-side protection | Transceiver VIO/supply, CAN-FD data rate, bus topology, termination, common mode, ESD/surge, standby/wakeup and isolation |
| JTAG / cJTAG | TCK/TMS/TDI/TDO mux directions are known | Debug header with target-reference and defined pull states | Debug adapter, target reference, connector, cable, isolation and security/recovery policy |

**No external 5-V, RS-422, 24-V, CAN bus, encoder, sensor or gate-driver signal is approved for direct connection to MCU pins by this table.** These are different interface contracts and require a selected external part plus a source-backed design review.

### Sources

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §6.4 absolute maximum / recommended operating conditions, §6.6 Digital and Analog I/O electrical characteristics, §6.13.3.2.3 ADC Input Model, Tables 6-13 and 6-14: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI product documentation lists SPRSP61C Rev. C as the device datasheet: https://www.ti.com/product/TMS320F280039C


See [AEL-002 external interface block architecture](../design/AEL-002_EXTERNAL_INTERFACE_BLOCK_ARCHITECTURE.md) for candidate block boundaries, signal paths and a cross-interface requirement-gap register. This does not approve external voltage standards or component values.


## Generated SysConfig scaffold review — run #7 artifact (2026-12-03)

The exact AEL-generated `board.c` (23,998 B), `board.h` (8,269 B) and `pinmux.csv` (9,256 B) were re-downloaded from artifact `15687131981`. The ZIP SHA-256 and all three file SHA-256 values match the recorded provenance exactly. This confirms the local artifact bytes; it does **not** mean the files have been integrated into the Git tree.

The generated source was inspected for runtime-sensitive defaults:

- ePWM time-base period is generated as 0 and the counter mode as `EPWM_COUNTER_MODE_STOP_FREEZE`; action-qualifier actions are `NO_CHANGE`. This is a code-generation scaffold, not a configured PWM waveform.
- The generated file contains no `EPWM_setTripZone*` or `EPWM_enableTripZone*` calls. Do not infer a working hardware over-current shutdown from the pinmux pass.
- GPIO10 / GPIO13 are written low in generated initialization and configured as outputs; GPIO11 / GPIO12 are inputs. Their external polarity, pulls, isolation and reset-time behavior remain unverified, so this does not prove the system gate-disable safe state.
- MCAN output defaults enable CAN-FD and BRS, set nominal/data timing fields to generated numeric values, enable external loopback, and use unbounded `while` waits for MCAN memory/operation state. These are generator defaults, not approved bus requirements. Before any firmware integration, replace or explicitly gate these settings using a selected transceiver, clock, nominal/data rates, topology, timeout and fault policy.

**Disposition:** artifact is accepted as immutable pinmux/code-generation evidence only. It is not compiled, flashed, or approved for runtime. Preserve the generated bytes unchanged if/when committed; apply safety corrections in a separate hand-maintained integration layer or regenerated configuration with explicit provenance. NO STACK / NO POWER.
