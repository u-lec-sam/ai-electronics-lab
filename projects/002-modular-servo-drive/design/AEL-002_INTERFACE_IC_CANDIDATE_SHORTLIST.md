# AEL-002 external interface IC candidate shortlist

**Status:** research shortlist only — no selected BOM parts. **NO STACK / NO POWER.**

This document compares source-backed candidate devices against the known F280039C MCU-side interface limits. It does not approve direct external connection or establish the missing external signal contract.

## 1. Candidate summary

| Function | Candidate | Verified device facts | Fit / limitations | Status |
|---|---|---|---|---|
| Non-isolated CAN-FD | **TCAN1044AV-Q1** (not plain TCAN1044A-Q1) | VCC 4.5–5.5 V; VIO 1.7–5.5 V; CAN FD 2/5 Mbps optimized and up to 8 Mbps in simpler networks; ±58 V bus fault; ±12 V receiver common-mode; standby/wake, TSD, TXD-dominant timeout, undervoltage/fail-safe behavior | VIO can match 3.3-V MCU logic. Requires 5-V rail. Non-isolated. 8 Mbps is conditional on simpler networks; design baseline should not assume it. Plain TCAN1044A-Q1 has pin 5 NC, not VIO. | Conditional candidate |
| Isolated CAN-FD | **ISO1042** | VCC1 1.71–5.5 V; VCC2 4.5–5.5 V; CAN FD up to 5 Mbps; ±70 V bus fault; ±30 V common-mode; 5000 VRMS withstand; 1060 VRMS working voltage; basic/reinforced variants | Provides galvanic isolation but needs isolated bus-side 5-V power. Isolation rating must be checked against the complete 380-VAC / 220-VAC product safety boundary, pollution degree, overvoltage category, creepage/clearance and applicable standards. | Conditional candidate; isolation not yet approved |
| Differential encoder receiver | **AM26LV32E** | Quad RS-422/V.11 receivers; 3.3-V supply; up to 32 MHz; ±7-V common-mode; ±200-mV sensitivity; open-circuit fail-safe; 3-state outputs; Ioff; ±15-kV IEC ESD feature | Three channels can receive A/B/Z differential pairs. Not isolated; ±7-V common-mode is not a substitute for cable surge protection or galvanic isolation. Product operating temperature is −40 to +85 °C, which may not meet the eventual servo-drive ambient requirement. | Conditional only if RS-422 encoder selected |
| PWM / logic buffer | **SN74LVC244A** | 8-channel 3-state buffer; VCC 1.65–3.6 V; inputs accept up to 5.5 V; max propagation delay 5.9 ns at 3.3 V; Ioff/partial-power-down support | Candidate for non-isolated local logic buffering. Does not provide galvanic isolation, fault protection, current limiting for arbitrary loads, or safety-rated disable. OE polarity/default state and load/timing must be verified. | Conditional logic buffer |
| Shunt current-sense AFE | **INA240 family** | 2.7–5.5-V supply; −4 to +80-V common-mode; 400-kHz bandwidth; gains 20/50/100/200; enhanced PWM rejection; ±25-µV max offset | Candidate only for a shunt topology whose common-mode remains within −4 to +80 V. Not suitable as a generic high-side amplifier on a high-voltage rectified bus above 80 V; not isolated. Gain, shunt, output range and ADC settling depend on current range and sample timing. | Conditional low-side / low-voltage shunt candidate |

## 2. Important variant and safety distinctions

### 2.1 TCAN1044A-Q1 versus TCAN1044AV-Q1

The TI datasheet family comparison is explicit:
- `TCAN1044A-Q1`: pin 5 is NC; it has no VIO logic-supply pin.
- `TCAN1044AV-Q1`: pin 5 is VIO and supports 1.7–5.5 V logic-side supply.

For a 3.3-V F280039C MCAN interface, only the AV variant is a candidate if the VIO feature is required. Do not substitute the A variant based only on the shared family name. Exact orderable package suffix still needs selection.

### 2.2 Non-isolated versus isolated CAN

- TCAN1044AV-Q1 is a non-isolated CAN transceiver. VIO is a logic-level supply, **not an isolation barrier**.
- ISO1042 provides a galvanic barrier and separate VCC1/VCC2 domains. It requires a bus-side isolated supply. Its 1060-VRMS working voltage and 5000-VRMS withstand rating must be assessed against the actual system isolation requirement; the withstand number alone is not a system safety approval.
- Bus fault tolerance, ESD ratings, EFT/surge performance, termination and external TVS selection are separate checks. Integrated bus fault protection does not eliminate board-level protection review.

## 3. Conditional encoder path

If the external encoder is confirmed as differential RS-422:
- AM26LV32E is a 3.3-V, four-channel receiver candidate; A/B/Z can use three channels.
- Check the encoder driver's differential amplitude, common-mode, output impedance, cable length, edge rate and termination before accepting the receiver.
- Check output VOH/VOL under actual load against F280039C VIH/VIL and ensure enable pins have safe defaults.
- The ±7-V receiver common-mode range is not a high-voltage isolation rating. Add cable-side ESD/surge protection and isolation only from the actual environment and safety boundary.

If the encoder is single-ended CMOS, push-pull or open-collector, AM26LV32E is not automatically the right interface. A different buffer/translator/pull-up design is required.

## 4. Conditional current-sense path

INA240 is a shunt amplifier, not a universal phase-current front end:
- It is a plausible candidate for low-side or otherwise bounded-common-mode shunts within −4 to +80 V.
- It must not be used as a generic high-side shunt amplifier on a rectified 220/380-VAC bus if the shunt common-mode exceeds +80 V.
- A high-side isolated measurement architecture requires a separate isolation amplifier/modulator and isolated supply review.
- Exact shunt resistance, peak current, gain, output offset, ADC reference, sample rate, bandwidth, common-mode transient and protection remain TBD.

## 5. PWM / fault logic boundary

SN74LVC244A may be evaluated as a local non-isolated logic buffer only. It is not a gate driver and does not create a safety interlock. A safe PWM chain still needs:
- hardware default-off state across MCU reset/unpowered/brownout;
- a separate enable/interlock path;
- propagation delay and channel skew budget;
- gate-driver input threshold and current contract;
- fast fault-to-trip route and latched restart policy;
- isolation if the system boundary requires it.

Do not assume the MCU's 4-mA output test point or the buffer's advertised drive capability means it can drive arbitrary cable or gate-driver input capacitance.

## 6. Missing external requirements before selection

| Requirement | Needed for | Current state |
|---|---|---|
| Gate-driver exact part, input levels/polarity/current, PWM frequency, deadtime, fault output | PWM/fault buffer and isolation | TBD |
| External 3.3/5-V rail availability and power sequencing | All interface ICs | TBD |
| Encoder output standard, supply, cable, max edge frequency, common-mode | AM26LV32E vs single-ended alternative | TBD |
| Current sensor technology, shunt location/common-mode, peak current and bandwidth | INA240 vs isolated AFE | TBD |
| CAN nominal/data-phase bitrate, bus topology/length, node count, standby/wake | TCAN1044AV vs ISO1042 | TBD |
| Required isolation working voltage, basic/reinforced class, creepage/clearance, pollution degree | ISO1042 / isolators | TBD |
| Ambient temperature, connector family, cable shield/chassis termination | All external connectors | TBD |

## 7. Decision

No exact component is selected and no schematic footprint is approved by this shortlist. Candidate comparison may proceed, but final selection is blocked by the missing external contracts and power/isolation architecture. Keep all values and connector pinouts TBD where unsupported. **NO STACK / NO POWER.**

## 8. Official sources

- TI, TCAN1044A-Q1 / TCAN1044AV-Q1 datasheet, SLLSFJ3D Rev. D (Oct. 2024): https://www.ti.com/lit/ds/symlink/tcan1044a-q1.pdf
- TI, TCAN1044Ax-Q1 functional safety and pin FMA, SFFS175A: https://www.ti.com/lit/fs/sffs175a/sffs175a.pdf
- TI, ISO1042 datasheet, SLLSF09F Rev. F (Aug. 2026): https://www.ti.com/lit/ds/symlink/iso1042.pdf
- TI, AM26LV32E datasheet, SLLS849E Rev. E (Aug. 2023): https://www.ti.com/lit/ds/symlink/am26lv32e.pdf
- TI, SN74LVC244A datasheet, SCAS414AG (Jun. 2026): https://www.ti.com/lit/ds/symlink/sn74lvc244a.pdf
- TI, INA240 datasheet, SBOS662C: https://www.ti.com/lit/ds/symlink/ina240.pdf
- TI, F28003x datasheet, SPRSP61C Rev. C: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
