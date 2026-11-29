# AEL-002 — BOOSTXL-3PHGANINV 컨트롤러 인터페이스·안전 검증 계획

## 한국어 요약

- TI MotorControl SDK 5.02와 SPRUJ26A Rev. A(2024-04)는 LAUNCHXL-F280039C + BOOSTXL-3PHGANINV 조합을 명시적으로 문서화한다. 다만 2026-03-31 최신 SDK 6.00.00.00의 Universal Motor Control SysConfig Lab 기능 목록에는 F280039C가 명시되지 않는다. SDK 6.00에서 해당 조합이 계속 지원되는지는 확인되지 않았다.
- EVM의 전류 센싱·PWM·enable·OT·OCP·전원 인터페이스는 TI 공식 사용자 가이드와 SENS007 Rev. A 회로도로 추적했다. nEn_uC는 EVM J2/J4-11에서 LaunchPad Site-1 GPIO23으로 연결되며, nEnable은 내부 U12 출력이다.
- EVM 3.5 A SDK 표와 제품 페이지 7 A RMS 표기는 조건이 다른 문서 값이다. 12 A OCP threshold는 연속 운전 정격이 아니다.
- 물리 보드 revision·pin-1·점퍼 상태·접지·SDK 프로젝트별 GPIO23 소유권·OCP/OT 실제 동작은 미확인이다. **NO STACK / NO POWER 유지.** 실제 조립·측정·전원 인가·모터 시험은 수행하지 않았다.

**근거 확인일:** 2026-11-29  
**Power board:** BOOSTXL-3PHGANINV, schematic SENS007 Rev A (2018-01-24), EVM guide SLUUBP1A Rev A (2018-04)  
**SDK evidence:** Motor Control SDK Universal Project and Lab, SPRUJ26A Rev A (2024-04)  
**상태:** 공식 문서 기반 인터페이스 검토만 수행했다. 실제 보드 검사·연속성 측정·펌웨어 빌드·전원 인가 시험은 하지 않았으며 전원 인가를 승인하지 않는다.

## 1. 호환성 판정

**LAUNCHXL-F280039C + BOOSTXL-3PHGANINV is an explicitly documented TI MotorControl SDK evaluation pairing.** The April 2024 revision of TI's Universal Project and Lab guide §3.2.12 names LAUNCHXL-F280025C, LAUNCHXL-F280039C, and LAUNCHXL-F2800137 for this inverter, directs connection to LaunchPad sites J1/J3 and J4/J2, and shows the assembly in Figure 3-14. Its Table 3-1 lists the same three controller kits for BOOSTXL-3PHGANINV.

This is stronger and more current evidence than relying only on the generic BoosterPack connector. It corrects the earlier statement that F280039C was necessarily a custom integration.

**Source-list discrepancy retained:** TI's BOOSTXL-3PHGANINV product page separately lists LAUNCHXL-F280049C, LAUNCHXL-F28379D, and LAUNCHXL-F280025C. The 2024 Universal Lab guide's specific inverter row instead lists F280025C, F280039C, and F2800137. Do not merge these lists into one unqualified compatibility claim. For the AEL-002 MotorControl SDK workflow, the 2024 guide is the specific board setup evidence; product-page recommendations remain a separate vendor-published list whose exact SDK project/revision mapping needs confirmation.

## 2. TI 공식 문서로 확인한 EVM 보드 사실

- EVM user guide SLUUBP1A Rev A: DC input 12–60 V, nominal 48 V; three LMG5200 integrated 80-V/10-A GaN half-bridges; each phase has a 5-mΩ inline shunt and INA240 current-sense amplifier, gain 20 V/V, output midpoint 1.65 V.
- Interface signals: six complementary phase PWM inputs (AH/AL, BH/BL, CH/CL); three phase-current analog feedback signals; three scaled phase-voltage feedback signals; scaled DC-link voltage; active-low PWM enable; active-low PCB over-temperature alert; 3.3-V interface supply.
- PWM is buffered on the EVM. The host's active-low PWM enable controls the common buffer output enable.
- Hardware OCP: TLV3201 comparator-based circuit; user guide states 12-A trip threshold and 1-A hysteresis. This is a board protection threshold, not a motor operating current target or a substitute for firmware/bench limits.
- Thermal monitor: TMP302 near the GaN stage; active-low alert to the host.
- Current-feedback polarity caveat: the EVM guide says I_A/I_B/I_C equivalent output voltages at J1-14/J1-16/J1-18 are inverted versus the DRV8301 BoosterPack. Preserve the EVM-specific polarity in ADC scaling and control configuration.
- Power: EVM generates 5 V from the bus using LM5017, has a 3.3-V LDO and 3.3-V reference. Jumper J6, when fitted, supplies 3.3 V to LaunchPad interface J1-1 with a maximum continuous current of 300 mA. Do not simultaneously power the LaunchPad from USB with J6 fitted; remove J6 for USB-powered debug or use the vendor-specified power jumper arrangement.
- The EVM guide's current limit description and product-page rating differ from the MotorControl SDK table: the product page says 7 A RMS per phase; SPRUJ26A Table 3-1 describes the inverter as 3.5 A. Neither value should be assumed as a safe continuous application rating without confirming test conditions, cooling, PCB revision, and thermal derating. The 12-A hardware OCP threshold is not a continuous rating.

## 3. 컨트롤러별 공식 지원 근거와 분류

| Controller | Vendor evidence for BOOSTXL-3PHGANINV | Controller capability / integration notes | Classification |
|---|---|---|---|
| LAUNCHXL-F280039C | SPRUJ26A §3.2.12 and Table 3-1 explicitly name it; Figure 3-14 shows the pairing | F28003x C28x/CLA real-time control; LaunchPad provides PWM/ADC/GPIO/encoder peripherals; use the exact F28003x LaunchPad guide, schematic and SDK board configuration for pin mux and sampling setup | **Documented TI SDK pairing** |
| LAUNCHXL-F280025C | SPRUJ26A §3.2.12 and Table 3-1 explicitly name it; also on TI product page | Same published connection sites in §3.2.12; compare exact resource/timing needs against F280039C | **Documented TI SDK pairing; also product-page listed** |
| LAUNCHXL-F2800137 | SPRUJ26A §3.2.12 and Table 3-1 explicitly name it; Figure 3-14 | Vendor guide notes board-specific switch/feature constraints in nearby setup material; check the F2800137 section and switch configuration, especially SFRA/serial function sharing | **Documented TI SDK pairing** |
| LAUNCHXL-F280049C | Listed on BOOSTXL-3PHGANINV product page; not named in SPRUJ26A Table 3-1's specific inverter row | Do not infer that the 2024 Universal Lab configuration is identical; obtain exact SDK example, pin map and revision evidence before choosing it for this workflow | **Vendor product-page listed; exact current SDK row not confirmed here** |
| LAUNCHXL-F28379D | Listed on BOOSTXL-3PHGANINV product page; not named in SPRUJ26A Table 3-1's specific inverter row | Older C2000 platform; verify exact software example and board header mapping independently | **Vendor product-page listed; exact current SDK row not confirmed here** |

**Decision:** retain F280039C as the AEL-002 primary controller candidate. For the named TI MotorControl SDK Universal Lab route, it is not a custom controller pairing. A custom adapter or custom software port is only needed if AEL-002 changes the documented board revisions, connector topology, or software configuration, or if a pin-level audit identifies a mismatch.

## 4. 컨트롤러–인버터 인터페이스 행렬

The matrix below is the functional contract supported by the EVM guide and schematic. Do not invent MCU GPIO numbers: the EVM guide describes signals and header sites, while exact F280039C GPIO/ADC/ePWM mux assignments must be cross-checked against the matching LaunchPad schematic/pinout and the selected SDK board configuration before connection.

| Interface | EVM-side signal | Direction | Required controller resource | Electrical / behavior contract | Verification status |
|---|---|---|---|---|---|
| PWM phase A | PWM_AH, PWM_AL | MCU → EVM | Two synchronized ePWM outputs | Complementary timing, configured dead-band and safe inactive state; EVM buffers inputs | Signal function verified; F280039C pin mux still to cross-check |
| PWM phase B | PWM_BH, PWM_BL | MCU → EVM | Two synchronized ePWM outputs | Same as phase A; phase alignment/synchronization required | Signal function verified; pin mux still to cross-check |
| PWM phase C | PWM_CH, PWM_CL | MCU → EVM | Two synchronized ePWM outputs | Same as phase A; phase alignment/synchronization required | Signal function verified; pin mux still to cross-check |
| Phase current | I_A, I_B, I_C | EVM → MCU | Three ADC channels with PWM-synchronous sampling | INA240 gain 20 V/V, 1.65-V midpoint, 5-mΩ shunt; current feedback polarity inversion is called out at J1-14/16/18 | Analog chain verified; exact ADC pin map and scaling calibration pending |
| Phase voltage | V_A, V_B, V_C | EVM → MCU | Three ADC channels | Scaled and low-pass-filtered phase voltage; verify scale, offset, filter and ADC input range from schematic | Functional signals verified; calibration and exact pin map pending |
| DC bus voltage | V_DC | EVM → MCU | ADC channel | Scaled DC-link feedback; compare against independently measured bus voltage before control use | Functional signal verified; exact transfer function and pin map pending |
| PWM inhibit | /PWM enable | MCU → EVM | GPIO output, default inactive | Active-low common enable; firmware reset/boot must hold output disabled; external safe-state must not depend on software alone | Polarity/function verified; controller GPIO assignment pending |
| PCB overtemperature | /PCB OT alert | EVM → MCU | GPIO input/interrupt | Active-low alert from TMP302 thermal monitor; latch fault and disable PWM | Polarity/function verified; exact threshold and pin map pending |
| Hardware OCP | Internal EVM comparator/protection path | EVM internal; affects PWM path | EVM protection plus controller fault-state handling | TLV3201 threshold 12 A, 1-A hysteresis per guide; verify actual shutdown path on schematic and fault behavior before power | Threshold stated; dynamic trip path and recovery test pending |
| Logic supply | 3.3 V | EVM ↔ LaunchPad supply domain | LaunchPad 3.3-V rail | J6 connects EVM 3.3 V to J1-1; max 300 mA. Avoid USB back-power conflict | Voltage and current limit verified; jumper/power plan pending |
| Ground/reference | GND, PGND | Common reference domains as designed | Signal and power reference | Do not assume galvanic isolation. Verify EVM schematic ground strategy, LaunchPad ground and measurement instrument earth before connecting probes/USB | Ground relationship requires explicit bench wiring review |
| Encoder | Encoder connector/interface per SDK setup | Motor/encoder → controller | eQEP plus required receiver/input conditioning | SDK documents encoder connection and Table 3-2 signal wiring for its tested motors; encoder voltage, differential receiver and supply depend on selected encoder | Generic support documented; exact motor/encoder not selected |
| Hall sensors | Hall connector/interface per SDK setup | Motor → controller | GPIO/capture resources as configured | SDK documents Hall path and tested wiring; do not assume Hall support means every sensor voltage/pinout is compatible | Generic support documented; exact sensor TBD |
| Communications | USB/XDS110, UART/CAN on LaunchPad | Host ↔ controller | Debug/communications peripherals | Not part of the inverter power connector contract; validate USB ground path and selected CAN transceiver separately | Board-specific review pending |

### 커넥터·전원 연결 주의사항

- SPRUJ26A §3.2.12 directs BOOSTXL-3PHGANINV to LaunchPad sites J1/J3 and J4/J2 for F280025C/F280039C/F2800137.
- The older EVM guide §2.3 describes BoosterPack-standard header mating and the alternate extended headers. Match the actual LaunchPad revision and board orientation; do not rely on header names alone.
- EVM guide §2.2: J6 fitted powers LaunchPad J1-1 at 3.3 V, max 300 mA. For USB debug, remove EVM J5 to avoid dual-source/backfeed conflict.
- Motor power connector: J4, DC+ / DC−. Motor phase output connector: J3, V_A/V_B/V_C, as shown in the EVM guide.
- The schematic lists signal groups but does not by itself authorize a connector-to-MCU pin map for every LaunchPad revision. Resolve exact net-to-header-to-GPIO/ADC/ePWM mapping from the board-revision-matched LaunchPad schematic/pinout and SDK configuration. No hand-wired adapter is approved until that table is complete.

## 5. 단계별 전류 제한 검증 계획 — HOLD POINT

**No board is to be energized under this record.** This is a future procedure outline, not authorization to apply power. The user has not supplied a motor, encoder, bench supply, supply sink capability, load/inertia, cooling, or a test operator/guarding setup. A qualified engineer must review the exact hardware revisions and test setup before any power is connected.

| Gate | Activity (power state) | Required evidence / pass condition | Stop condition |
|---|---|---|---|
| V0 — document/revision audit (unpowered) | Identify EVM and LaunchPad PCB revisions; obtain current datasheets, errata, schematics, SDK version and board configuration | Revision-matched pin map for all PWM/ADC/GPIO/supply/ground signals; connector orientation confirmed; no conflicts | Any unknown net, pin collision, voltage mismatch, undocumented jumper, or inconsistent revision |
| V1 — unpowered inspection (unpowered) | Inspect board condition, solder bridges, connectors, standoffs, shorts; continuity-check DC rails and grounds using a documented procedure | Inspection and resistance readings reviewed; no unintended short; EVM not physically damaged | Any unexpected continuity, damage, contamination, or unclear ground/earth path |
| V2 — controller-only logic validation (power only after V0/V1 sign-off) | Power LaunchPad alone through its documented source; verify reset/boot, XDS110, firmware state and GPIO safe defaults; inverter disconnected | PWM outputs remain inactive during reset, boot, watchdog and fault; /PWM enable remains inactive | Any PWM glitch, unexpected GPIO state, brownout, USB/back-power ambiguity |
| V3 — EVM auxiliary rails (power only after V0–V2 sign-off) | EVM DC input disconnected from motor; use a bench supply with a pre-approved current limit derived from EVM idle behavior and test equipment; start at the lowest vendor-allowed input voltage | Verify 5-V, 3.3-V and reference rails, polarity, ripple and thermal behavior; compare bus voltage with meter; no motor attached | Current limit reached unexpectedly, rail out of tolerance, heating, smell, abnormal noise, or voltage rise |
| V4 — control I/O without gate activity (power only after V0–V3 sign-off) | Keep PWM buffer disabled; observe all six PWM signals, active-low enable, OT alert and ADC values using appropriately rated isolated/differential instruments | PWM frequency, phase order, complementary behavior and ADC offset/scale agree with configuration; no gate drive enabled | Any unexpected gate activity, unsafe common-mode measurement, wrong polarity or ADC saturation |
| V5 — protection verification (power only after written review) | Verify hardware OCP and thermal-alert behavior using vendor-approved non-destructive method; do not deliberately force destructive overcurrent or overtemperature | Fault causes hardware PWM disable, firmware fault latch and safe restart interlock; capture thresholds/timing | Protection path cannot be proven, fault does not latch, or shutdown depends only on firmware |
| V6 — no-load / low-energy power-stage check (only after all prior gates) | Motor disconnected; current-limited supply set by approved test plan; gate enable only under remote/independent disconnect and guarded setup | Phase switching and bus behavior remain within device and instrument limits; current waveform expected | Overcurrent, bus overshoot, unexpected phase output, ringing beyond limits, thermal rise |
| V7 — motor identification and first rotation (only after motor data and regeneration plan) | Mechanically restrained motor, low-energy/current-limited test, conservative speed/torque limits calculated from motor and EVM data | Correct phase order, encoder/Hall direction, current scaling, commutation alignment and independent stop verified | Unexpected rotation, wrong feedback direction, current limit trip, vibration, overspeed, bus rise |
| V8 — controlled servo/load test (only after V7 and independent review) | Increase torque/speed/duty in documented increments with load guarding and thermal monitoring | Measured current, bus, temperature, speed and tracking remain inside approved envelope; regenerative energy handled | Any thermal trend, supply sink limit, bus overvoltage, fault, guarding or emergency-stop failure |

### 전원 인가 단계 전 필수 선행 조건

1. Board revision and all connector-to-controller pins confirmed from official schematics/pinout.
2. Supply min/max, current limit, isolation/earth, transient response and regenerative sink capability known. If supply cannot sink energy, a separately engineered braking-energy path and bus-overvoltage protection are required before deceleration.
3. Motor model and datasheet available: phase current RMS/peak, resistance/inductance, back-EMF, pole pairs, speed/torque limits, winding temperature and inertia.
4. Encoder/Hall electrical interface and exact pinout/supply confirmed; no direct connection based only on connector fit.
5. Current limit set below the lowest applicable board/motor/wiring limit and derived from an approved test plan; do not substitute the EVM OCP threshold as the operating current limit.
6. Independent emergency disconnect, physical guarding, safe probe/measurement plan, discharge verification and qualified operator present.
7. J6/USB power-source selection explicitly reviewed; no dual-source condition.
8. Regenerative energy and bus overshoot are bounded before any powered deceleration test.

## 6. 미해결 검증 항목

- Extract exact F280039C LaunchPad connector pin assignments from the matching SPRR444A schematic/pinout and reconcile each EVM net to a GPIO/ePWM/ADC channel in the selected MotorControl SDK configuration.
- Verify the exact SDK release and project target files for F280039C and BOOSTXL-3PHGANINV; the guide's April 2024 revision is the current evidence used here, not proof that all future SDK versions preserve the same project.
- Resolve the 3.5-A SDK table versus 7-A RMS product-page current statement with detailed EVM thermal/test conditions. Do not claim a continuous 7-A operating point.
- Verify OCP comparator signal propagation, PWM buffer disable polarity, TMP302 trip behavior and fault recovery from schematic plus non-destructive test method.
- Complete motor, encoder, supply, regenerative sink, load/inertia, motion profile, duty and cooling intake before numeric bench current limits or power-stage sizing.
- Confirm grounding, USB/XDS110 earth path, oscilloscope probe method and any isolation requirements.

## 7. 공식 출처

- TI BOOSTXL-3PHGANINV EVM product page and its product-page supported LaunchPad list: https://www.ti.com/tool/BOOSTXL-3PHGANINV
- TI BOOSTXL-3PhGaNInv Evaluation Module User Guide, SLUUBP1A Rev A (April 2018): https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf
- TI BOOSTXL-3PhGaNInv Schematic, SENS007 Rev A: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
- TI Motor Control SDK Universal Project and Lab, SPRUJ26A Rev A (April 2024), especially Table 3-1 and §3.2.12: https://www.ti.com/lit/ug/spruj26a/spruj26a.pdf
- TI LAUNCHXL-F280039C product page and schematic/user-guide links: https://www.ti.com/tool/LAUNCHXL-F280039C

## 8. 판정 결과

F280039C is confirmed as a TI-documented MotorControl SDK evaluation pairing for BOOSTXL-3PHGANINV by SPRUJ26A Rev A, resolving the earlier false-negative inference from the product-page list alone. Exact GPIO/ADC/ePWM pin map, board revision match, power/ground configuration, current/thermal operating point and bench protection behavior remain open. **No power application, motor rotation, or hardware test is authorized or claimed.**

## 9. 수정된 물리 헤더 교차표 — SENS007 Rev A ↔ LAUNCHXL-F280039C Rev A

**Correction:** the earlier claim that EVM J2/J4-40 collided with LaunchPad J4-40 GND was wrong. It mixed connector site naming/side orientation. The TI LaunchPad Rev A schematic explicitly identifies BoosterPack Site 1 as J1/J3 (pins 1–30) plus J4/J2 (pins 11–40); its pin 40 is GPIO0, not GND. The EVM SENS007 Rev A schematic labels the corresponding mating header pairs J1/J3 and J2/J4. TI's MotorControl SDK SPRUJ26A §3.2.12 explicitly instructs connecting BOOSTXL-3PHGANINV to LaunchPad J1/J3 and J4/J2 and names LAUNCHXL-F280039C as a supported target. The earlier false conflict is therefore closed at the **documented header-site and numbering level**.

**Orientation / pin-1 interpretation:**
- TI SENS007 Rev A assembly drawing SLURAY2 shows both top-side and bottom-side assembly views. The BoosterPack headers are on the EVM underside; the bottom-side view shows the J1/J3 header pair above the J2/J4 pair in that drawing view. SENS007 top-overlay SLURAY3 identifies the component-side view.
- TI LAUNCHXL-F280039C Rev A schematic SPRR444A sheet 2 labels Site 1 as the top BoosterPack site and identifies J1/J3 and J4/J2 header pairs with their numbered pins.
- TI SDK SPRUJ26A Figure 3-14 and §3.2.12 show the supported stacked configuration and explicitly name the two mating header sites.
- Therefore the correct physical relationship is **EVM J1/J3 ↔ LaunchPad Site-1 J1/J3** and **EVM J2/J4 ↔ LaunchPad Site-1 J4/J2**, not a comparison of EVM connector labels to a LaunchPad header of a different site.
- The published drawings establish connector pair and pin numbering. They do not prove the as-received sample's pin-1 marker, solder quality, or board revision. Before physical mating, visually verify pin-1/square-pad marks on both boards and confirm the exact board silkscreen/revision. Do not infer pin-1 solely from a top-vs-bottom image without flipping the view correctly.

### 9.1 아날로그·전원·접지 핀 교차표 — J1/J3

| EVM SENS007 J1/J3 pin | EVM net | LaunchPad Site-1 J1/J3 pin | F280039C LaunchPad Rev A net / function | Status |
|---:|---|---:|---|---|
| 1 | 3V3_LaunchPad_IN | 1 | +3V3_MCU | **Pin/site mapping confirmed**; EVM optional 3.3-V feed jumper J5 and LaunchPad power-source selection must be inspected before use |
| 21 | NC (5V_LaunchPad) | 21 | +5V0_MCU | **No connection on EVM side**; do not treat as a 5-V supply path |
| 22 | GND | 22 | GND | **Confirmed signal-ground return** |
| 23 | VDC | 23 | ADCINA6 | **Confirmed analog mapping** |
| 24 | VA | 24 | ADCINA2 / ADCINB6 / ADCINC9 mux-capable input | **Confirmed analog mapping**; select ADC module/channel per SDK |
| 25 | VB | 25 | ADCINA3 / ADCINB9 / ADCINC7 mux-capable input | **Confirmed analog mapping**; select ADC module/channel per SDK |
| 26 | VC | 26 | ADCINA14 / ADCINB14 / ADCINC4 mux-capable input | **Confirmed analog mapping**; select ADC module/channel per SDK |
| 27 | IA | 27 | ADCINA11 / ADCINB10 / ADCINC0 mux-capable input | **Confirmed analog mapping**; account for EVM-specific current-sense polarity |
| 28 | IB | 28 | ADCINB12 / ADCINC2 mux-capable input | **Confirmed analog mapping** |
| 29 | IC | 29 | ADCINA7 / ADCINC3 mux-capable input | **Confirmed analog mapping** |
| 30 | VREF | 30 | ADCINA1 / ADCINB7 mux-capable input | **Connector mapping confirmed**; determine whether SDK uses this feedback/reference pin before enabling ADC channel |

All EVM analog outputs are conditioned signals intended for the 3.3-V LaunchPad ADC domain. The SENS007 schematic shows 20-Ω series resistors and input protection/filtering on these signals. Exact ADC SOC timing, acquisition window, ADC module selection, scaling, offsets and current polarity still require SDK/HAL configuration review and later unpowered/low-energy calibration.

### 9.2 6개 PWM 핀 교차표 — J2/J4

The SENS007 interface sheet routes the first six EVM J2/J4 pins (40 down to 35) to U4 A1–A6 in order. U4 B1–B6 are explicitly labeled PWM_AH, PWM_AL, PWM_BH, PWM_BL, PWM_CH and PWM_CL. LaunchPad SPRR444A Site-1 J4/J2 maps those same numbered pins to GPIO0, GPIO1, GPIO2, GPIO3, GPIO10 and GPIO11.

| EVM SENS007 J2/J4 pin | U4 input channel | EVM output net | LaunchPad Site-1 J4/J2 pin | F280039C GPIO | MCU peripheral candidate |
|---:|---|---|---:|---|---|
| 40 | A1 → B1 | PWM_AH | 40 | GPIO0 | ePWM1A |
| 39 | A2 → B2 | PWM_AL | 39 | GPIO1 | ePWM1B |
| 38 | A3 → B3 | PWM_BH | 38 | GPIO2 | ePWM2A |
| 37 | A4 → B4 | PWM_BL | 37 | GPIO3 | ePWM2B |
| 36 | A5 → B5 | PWM_CH | 36 | GPIO10 | ePWM6A |
| 35 | A6 → B6 | PWM_CL | 35 | GPIO11 | ePWM6B |

The physical pin-to-pin and EVM channel order is confirmed by the SENS007 schematic and SPRR444A LaunchPad connector schematic. The ePWM peripheral labels above are the device GPIO-mux functions to be checked against the exact F28003x datasheet/SDK target configuration before firmware output is enabled. Complementary dead-band, synchronization, polarity and trip-zone behavior are not validated by this wiring table.

### 9.3 보호·enable·보조 GPIO — 회로도 직접 추적

The rendered original SENS007 Rev A sheet 5 resolves the earlier OCR ambiguity. See the full trace and power-link evidence in [SENS007 enable and power-jumper audit](SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md).

| EVM SENS007 signal | Exact SENS007 connection | LaunchPad Site-1 counterpart | Status |
|---|---|---|---|
| Active-low MCU enable request | J2/J4 pin 11 → `nEn_uC` → U12 SN74LVC1G32 input 1 | J4/J2 pin 11 = GPIO23; adjacent pin 12 = GPIO22 | **문서상 물리 매핑 확정.** 실제 보드 revision/배선과 SDK runtime 소유권은 별도 확인 필요. |
| OCP input | Internal `IComp` → U12 input 2; R79 is the 0-Ω OCP link | Internal to EVM | **Schematic path confirmed.** Do not remove R79 or bypass OCP. |
| Buffer enable | U12 output `nEnable` → U4 SN74AVC8T245 OE, package pin 22 | No separate header pin | **Internal net confirmed.** Active-low; nOE=0 enables U4. Do not treat U4 pin22 as connector pin22. |
| Buffer direction | J2/J4 pin 19 → U4 DIR, package pin 2; R28 10-kΩ pull-up | J4/J2 pin19, GPIO5_BP | **EVM pin confirmed.** Default DIR='1', A→B. |
| PCB overtemperature | J2/J4 pin33 OT from TMP302 OUT | J4/J2 pin33, GPIO48 | **Header mapping confirmed.** Firmware threshold/polarity/fault response still require SDK/TMP302 review. |
| Signal ground | J2/J4 pin20 GND | J4/J2 pin20 GND | **Header mapping confirmed.** Grounding/earth setup remains a separate hold. |

The old candidate pin numbers 11/12/13/18 were caused by confusing connector pin numbers with U4 IC package pins and OCR reading order. In the original drawing U4 package pins 11/12/13 are GND and pin18 is B4; they are not alternative J2/J4 assignments for `nEn_uC` or `nEnable`. The external `nEn_uC` request is pin11; `nEnable` is the internal U12 output; U4 OE is package pin22; DIR is connector pin19. SPRR444A Rev A sheet 2와 sheet 6의 connector map에서 Site-1 J4/J2-11은 GPIO23이고, GPIO22는 인접 pin 12다. 물리 매핑은 문서상 확정되었으나 실제 보드 revision과 SDK runtime pin ownership은 아직 확인되지 않았다.

### 9.4 접지·3.3-V·보드 방향 한계

- EVM J1/J3-22 and J2/J4-20 are GND connections and mate with the corresponding LaunchPad Site-1 GND pins. The power connector J4 negative terminal is PGND; the schematic also exposes TP1=GND and TP2=PGND. Do not assume an arbitrary external earth/probe/USB connection is safe merely because the signal headers share GND.
- EVM J1/J3-1 is 3V3_LaunchPad_IN. EVM J5 is a two-pin optional link that can connect the EVM's 3.3-V rail to the LaunchPad. LaunchPad J1/J3-1 is +3V3_MCU. The EVM J1/J3-21 (+5V) is explicitly NC. Verify the EVM J5 link and LaunchPad power-domain jumpers before choosing one source; never parallel independent 3.3-V supplies or assume the EVM jumper is fitted.
- LaunchPad SPRR444A shows separate USB/XDS110/MCU power and ground domains with jumper-controlled isolation. The exact JP1/power jumper state and any USB cable earth path must be included in the bench plan.
- SENS007 has a separate DC input connector J4 (VBUS/PGND) and motor output J3 (VA/VB/VC). These are not the BoosterPack signal header J1/J3 or J2/J4 despite overlapping connector designators in different board contexts. Always qualify connector names with the board name.
- EVM assembly drawing SLURAY2 includes top- and bottom-side views. Its bottom-side view is the relevant view for underside BoosterPack header placement; reverse left/right when relating it to the component-side view. Use TI SDK Figure 3-14 for the stacked orientation reference, and inspect the actual pin-1/square-pad marks before mating.

## 10. 수정된 결과와 잔여 차단 항목

**Resolved from official documents:** F280039C is a documented TI MotorControl SDK pairing; the false pin-40/GND conflict is closed; EVM-to-LaunchPad Site-1 J1/J3 analog pins 1, 21–30 and J2/J4 PWM pins 40–35 map by matching header pin numbers; six PWM GPIO routes and OT pin 33 are identified.

**여전히 미해결:** 실제 샘플의 pin-1 표시·보드 revision; EVM J5와 LaunchPad 전원 점퍼 상태; GND/PGND/USB/earth 계측 접지 계획; 정확한 SDK 프로젝트의 ADC/PWM mux·SOC timing·fault handling; EVM 전류·열 derating과 회생 에너지 처리. `nEn_uC`는 EVM J2/J4-11, LaunchPad Site-1 J4/J2-11=GPIO23으로 문서상 매핑되며, `nEnable`은 U12→U4 OE의 내부 신호로 외부 header pin이 아니다.

**No-power hold remains in force.** The documentary crosswalk does not authorize stacking or energizing the hardware. First resolve the enable net and inspect actual board revisions/pin-1 marks while unpowered. No board was physically inspected, continuity-tested, stacked, powered, or driven during this work.

## 11. 공식 출처

- TI BOOSTXL-3PhGaNInv User Guide SLUUBP1A Rev A (April 2018): https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf
- TI BOOSTXL-3PhGaNInv Schematic SENS007 Rev A (2018-01-24), especially sheets 2, 4 and 5: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
- TI BOOSTXL-3PhGaNInv Assembly Drawing SLURAY2 (top- and bottom-side views): https://www.ti.com/lit/df/sluray2/sluray2.pdf
- TI BOOSTXL-3PhGaNInv PCB top overlay SLURAY3: https://www.ti.com/lit/df/sluray3/sluray3.pdf
- TI LAUNCHXL-F280039C Schematic SPRR444A Rev A, especially sheet 2 (Site-1 header pinouts): https://www.ti.com/lit/df/sprr444a/sprr444a.pdf
- TI LAUNCHXL-F280039C User Guide SPRUJ31: https://www.ti.com/lit/ug/spruj31/spruj31.pdf
- TI F280039C Pinout Map SPRUJ30: https://www.ti.com/lit/ml/spruj30/spruj30.pdf
- TI Motor Control SDK Universal Project and Lab SPRUJ26A Rev A (April 2024), §3.2.12 and Figure 3-14: https://www.ti.com/lit/ug/spruj26a/spruj26a.pdf
- TI LAUNCHXL-F280039C product page: https://www.ti.com/tool/LAUNCHXL-F280039C
- TI TMP302-Q1 Automotive Grade Temperature Switch datasheet SLOS889C Rev. C: https://www.ti.com/lit/ds/symlink/tmp302-q1.pdf
- TI SN74LVC1G332 Single 3-Input Positive-OR Gate datasheet SCES489F Rev. F: https://www.ti.com/lit/ds/symlink/sn74lvc1g332.pdf
- TI SN74LVC1G32 Single 2-Input Positive-OR Gate datasheet SCES219W Rev. W: https://www.ti.com/lit/ds/symlink/sn74lvc1g32.pdf
- TI SN74AVC8T245 8-Bit Dual-Supply Bus Transceiver datasheet SCES517K Rev. K: https://www.ti.com/lit/ds/symlink/sn74avc8t245.pdf

## 12. 최종 결론

The prior J4-40/GND conflict was an interpretation error, not a documented incompatibility. Official drawings support a direct Site-1 header-number crosswalk for the analog and six PWM signal groups, and the SDK guide explicitly documents this board pairing. The OT signal also maps to the same-numbered GPIO header position. The physical enable request is now resolved at the schematic/header level: EVM J2/J4-11 (`nEn_uC`) mates to LaunchPad Site-1 J4/J2-11 = GPIO23; `nEnable` is an internal U12 output to U4 OE, not a separate connector pin. Exact SDK GPIO23 runtime ownership remains unverified. **Do not stack or apply power until sample pin-1 orientation, board revision, EVM J5 and LaunchPad power/ground jumper states are physically verified by an authorized qualified person.**


## Enable·전원 링크 감사 갱신

See [SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md](SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md) for the rendered-sheet-5 net trace, correction of the J5 designator, LaunchPad JP1/JP2A/JP2B vs JP4–JP7 distinctions, and the remaining sample-specific no-power hold. The SENS007 nEn_uC and DIR header pins are resolved at the schematic level; actual board revisions, pin-1 marks and jumper population remain unverified.


## 13. 후속 검토: F280039C GPIO23, SDK 핀 소유권, OCP·열 보호 (2026-11-29)

- Corrected the earlier "GPIO22/GPIO23 selection at pin 11" wording. SPRR444A Rev A sheet 2 and its sheet-6 signal-to-connector map show Site-1 J4/J2-11 = GPIO23 and J4/J2-12 = GPIO22. Since SENS007 `nEn_uC` is EVM J2/J4-11, its physical LaunchPad counterpart is GPIO23. GPIO22 is adjacent pin 12, not an alternate for this net.
- SPRUJ26A §3.2.2 documents the F280039C board files path and says install JP1, JP2 and J101 for the SDK setup; §3.2.12 documents the EVM pairing. The guide's optional command-switch example uses GPIO23 as an input (pin config GPIO_23_GPIO23, input direction, pull-up, 3-sample qualification). This is not an inverter-enable pinmux definition. Reusing it unchanged for SENS007 would conflict with the required GPIO23 output ownership for `nEn_uC`. Exact installed SDK project/HAL/SysConfig ownership remains unverified; do not assign firmware pinmux until that source is reviewed.
- OCP chain confirmed from SENS007 sheet 4: IA/IB/IC comparator paths U13/U14/U15 → U16 OR → `IComp`; U12 on sheet 5 ORs `IComp` with `nEn_uC`; U12 output `nEnable` drives active-low U4 OE. R79 is the OCP series link; TI note says remove R79 to disable OCP, so it must remain fitted. Schematic comparator threshold annotation 2.75/2.85 V (100-mV window) is distinct from user guide's 12-A trip/1-A hysteresis description. Neither is a continuous-current rating. No dynamic trip test performed.
- TMP302BQDRLRQ1 OUT is open-drain active-low, pulled up by R48=10k to 3V3 and routed to OT; LaunchPad Site-1 J4/J2-33 = GPIO48. TMP302 provides pin-selectable trip and 5°C/10°C hysteresis; actual trip setting depends on resistor population and BOM. Schematic says R54=GND default, R53=PGND DNP; as-built population unknown. Firmware fault latch/restart behavior is not proven by TI schematic or SDK guide.
- Power: SDK guide calls for JP1, JP2 and J101 in its F280039C setup; schematic differentiates JP2A/JP2B XDS110-to-MCU rails. Actual JP1/JP2A/JP2B/J101 and EVM J5 states are unknown. No physical sample inspected.
- Official references: SPRR444A, SPRUJ26A, SLURAY0A, SLUUBP1A, TMP302-Q1 SLOS889C Rev. C, TLV3201 SBOS561C; full links and trace in `SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md`.
- No firmware, test or CI definitions changed. No board mating, measurement, energization or motor test. **NO POWER / NO STACK remains.**


## 14. SDK 소스 경계와 고장 복구 요구사항 (2026-11-29)

- TI 5.02 release notes list F28003x Universal Lab + LAUNCHXL-F280039C + BOOSTXL-3PHGANINV. TI's latest advertised MotorControl SDK 6.00.00.00 (2026-03-31) feature list says Universal Motor Control SysConfig Lab supports F280013x, F280015x, F28P55x, F28P65x and F28E12x; it does not list F280039C in that specific support statement. This is not proof that F280039C was removed or is wholly incompatible, but current 6.00 F280039C + BOOSTXL project support is unconfirmed. The export-controlled installer was not inspected.
- Inspected public TI motor-control-sdk full tree has no F28003x Universal Lab project/HAL/SysConfig. Exact GPIO23 ownership, target ePWM TZ sources/actions/ISR and re-arm flow are unverified.
- SENS007 nEn_uC physically maps to GPIO23 at Site-1 pin 11; GPIO22 is pin 12. Generic command-switch example configures GPIO23 input and conflicts if used simultaneously; reserve GPIO23 for nEn_uC, relocate/disable command switch in future source-reviewed firmware.
- ePWM CBC/OST semantics in SPRAD12A are generic only, not proof of target app configuration.
- SENS007 OCP comparator/OR/U12/U4 path is combinational inhibit, not a documented MCU-visible latch; comparator deassertion may permit re-enable if host enable remains asserted. R79 must remain fitted. Require host disable and supervised explicit re-arm.
- TMP302 active-low OUT has sensor 5°C/10°C hysteresis, not software latch. GPIO48 handling and firmware recovery are unverified; require software-latched OT, PWM safe state, host disable and explicit acknowledgement/re-arm after cooling.
- Detailed source links and caveats in `SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md` §10. No source package, firmware, tests or CI definitions changed. No hardware activity. **NO STACK / NO POWER** remains.


## 15. Chapter 16 전류 루프와의 인터페이스 교차 검토

- EVM 가이드 SLUUBP1A Rev. A와 SENS007 Rev. A는 세 상의 INA240 인라인 전류 피드백 채널을 문서화한다. 이는 3-inline sensing topology다. Chapter 16의 single-DC-link-shunt 두 active-vector reconstruction 규칙을 이 EVM에 적용하지 않는다.
- 세 채널이 실제 MCU에서 동시 샘플되는지, ADC SOC trigger/sequence, acquisition window, DMA buffer, sample-to-PWM update latency 및 current polarity/calibration은 정확한 F280039C SDK application source와 타깃 설정으로 확인해야 한다. 현재 확인되지 않았으므로 TBD다.
- EVM의 3.5-A SDK table, product-page 7-A RMS/phase claim 및 guide의 12-A OCP/1-A hysteresis는 서로 다른 조건/목적의 자료다. Chapter 16 current-reference supervisor의 AEL current/thermal limits로 사용하지 않는다.
- SENS007 OCP comparator chain은 U16/U12 logic을 통해 U4 PWM buffer OE를 제어한다. 이를 MCU-visible latched fault, ePWM Trip Zone input, direct gate-driver shutdown 또는 STO로 표현하지 않는다. Chapter 16에서 요구하는 host disable, software fault latch, downstream safe-state 확인 및 explicit re-arm은 별도 펌웨어/시스템 요구사항이다.
- No actual ADC aperture, current reconstruction, PWM delay, deadtime, OCP response, thermal limit or current rating was measured. **NO STACK / NO POWER**.
