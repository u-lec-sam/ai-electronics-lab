# AEL-002 CTRL-02 / CTRL-03 회로 설계 기준 및 검증 계약

**문서 ID:** AEL2-CTRL-IF-002/003 Rev.A0  
**상태:** 네이티브 계층형 KiCad 캡처 완료 / 전원·신호 공급원 및 ERC 잔여 항목 검토 중  
**기준:** AEL2-PB-001 Rev.A  
**안전:** **NO STACK / NO POWER** — 실물 조립·통전·모터 구동·HIL 금지. 문서·CAD·계산·SIL만 수행한다.

## 1. 공통 경계와 가정

- MCU: TI TMS320F280039C PZ 100-pin 후보. 정확한 주문 코드·핀 mux·land pattern은 TI 근거 문서에서 별도 검증한다.
- MCU I/O domain은 +3V3_MCU 및 MCU GND. gate-driver-side supply/reference와 power-stage domain은 분리한다.
- PWM 16 kHz center-aligned, 8–20 kHz 설정 범위는 AEL_ASSUMPTION.
- 3-shunt current sense, 5 mΩ shunt 후보는 AEL_ASSUMPTION.
- AEL2-PB-001의 1P220/3P380 bus 및 switch class는 입력별 별도 전력 모듈 가정이다. CTRL-02/03에서 HV domain을 MCU에 직접 연결하지 않는다.

## 2. CTRL-02 — PWM / Trip / Gate-enable

### 2.1 회로 토폴로지

1. U1 ePWM outputs: EPWM1A/B, EPWM2A/B, EPWM3A/B. 상보 PWM과 dead-band는 MCU ePWM 내부에서 생성한다.
2. U2/U3/U4 digital isolator candidates: ISO7741F-class (3 forward + 1 reverse) ×2. 6 PWM forward channels와 최대 2 fault-return reverse channels의 초기 후보이며 exact suffix/revision/package는 미선정.
3. Isolator outputs: PWM_UH/UL, PWM_VH/VL, PWM_WH/WL. 출력측은 gate-driver logic domain. 각 출력의 reset/default level은 gate-driver input pull network와 함께 정의한다.
4. 별도 GATE_EN_ISO. 기본 OFF는 출력측 hardware pull-down으로 보장한다. MCU reset/boot/clock fault 동안 enable되지 않아야 한다.
5. Fault return: nFAULT_ISO and nDESAT/OCP_ISO are candidate signal interfaces only. Exact ePWM Trip Zone routing/configuration, external output type and active polarity remain unverified until the driver and MCU contracts are established.
6. **Required architecture target — NOT CAPTURED / NOT VERIFIED:** a hardware fault latch and independent gate-driver inhibit must block gate drive independently of PWM firmware. The current native schematic does not instantiate this latch/inhibit path. MCU diagnostics and re-arm requests are not substitutes; reset alone must not clear a future hardware latch.
7. MCU-side/isolator-side PWM, GATE_EN, fault return에 testpoint를 둔다. 이는 전력 도메인 접근이나 통전 허가가 아니다.

### 2.2 논리 계약

| Signal | 방향 | Active state | Reset/default | 처리 |
|---|---|---|---|---|
| PWM_UH/UL, VH/VL, WH/WL | MCU→isolator | PWM waveform | gate disabled, output-low candidate | ePWM complementary pair |
| GATE_EN | MCU→isolator | High=request enable | output-side pull-down | 모든 self-check 후 enable |
| nFAULT | gate interface→MCU | Low=fault candidate | pull-up only if open-drain | candidate fault-return interface; exact MCU route and hardware latch NOT CAPTURED / NOT VERIFIED |
| nDESAT/OCP | gate interface→MCU | Low=severe fault candidate (polarity TBD) | default state, polarity and loss-of-supply behavior TBD against an exact selected driver; fail-safe behavior NOT VERIFIED | independent inhibit is REQUIRED ARCHITECTURE / NOT CAPTURED / NOT VERIFIED |
| TRIP_LATCH_CLEAR | MCU→TRIP_LATCH_CLEAR request net only | pulse/request | TBD | target physical latch/clear circuit, clear interlock, accepted-clear feedback and safe re-arm contract NOT CAPTURED / NOT VERIFIED |

미확정: gate-driver part, isolated supply voltage, logic thresholds, fault polarity/type, pulse width, propagation delay, CMTI, isolation working voltage, creepage/clearance, connector pinout.

### 2.3 시간 예산

- 16 kHz PWM period = 1/16,000 = 62.5 µs; 8–20 kHz는 125–50 µs.
- isolator + driver + logic + channel skew 합계의 초기 목표를 ≤1.0 µs로 둔다(AEL_ASSUMPTION). dead-time은 선택된 소자/driver의 worst-case turn-off/on delay와 온도 편차로 별도 계산한다.
- channel-to-channel skew ≤25 ns는 provisional target이지 isolator 보증값이 아니다.
- fault response의 `detect + isolation + Trip Zone + gate disable`은 구성·측정된 AEL signal chain이 아닌 conceptual candidate-path study budget이다. ≤2 µs는 AEL_ASSUMPTION이며 complete route/timing budget은 NOT CAPTURED / NOT VERIFIED; switch short-circuit withstand와 대조해야 한다.

### 2.4 Firmware mapping

- hal_pwm.c: ePWM timebase, complementary outputs, dead-band, shadow load, safe startup.
- fault_trip.c: intended software fault capture/state and Trip Zone request handling. Hardware set-dominant latch, clear interlock and independent inhibit are NOT CAPTURED / NOT VERIFIED; MCU software cannot implement or certify them.
- gate_enable.c: clock, ADC calibration, DC-bus valid, no fault, explicit arm request 조건.
- safety_state.c: SAFE_OFF → SELF_TEST → READY → ENABLE_REQUESTED → RUN_PERMITTED; severe fault는 LATCHED_FAULT로 이동.
- Host tests: reset, missing clock, invalid ADC, active fault, communication loss 시 enable request가 발생하지 않는지 확인. 이는 hardware safety timing 인증이 아니다.

## 3. CTRL-03 — Current / DC-link Voltage AFE

### 3.1 3상 전류 채널

각 U/V/W phase:
- 5 mΩ, 4-terminal/Kelvin, 2 W nominal shunt candidate.
- AMC1300B-class isolated amplifier candidate, ±250 mV input class. Exact suffix/revision, isolation rating, CMTI, bandwidth, output common-mode, supply, package는 미확정.
- OPA320-class differential-to-single-ended stage candidate, gain G=16 및 Vmid=1.65 V는 AEL_ASSUMPTION. Matched resistor network와 offset/gain error, output swing, stability 검증 필요.
- ADC signals: IA_ADC, IB_ADC, IC_ADC. MCU-side analog return과 anti-alias RC를 채널별로 정의한다.
- Clamp는 op-amp absolute maximum과 fault-energy 계산 후 선택한다. 임의의 diode-to-3V3 injection은 금지한다.
- Zero-current calibration, phase polarity/order, saturation/invalid flag를 포함한다.

### 3.2 worked current-sense calculation

3P380 가정 연속전류 9 Arms:
- Vshunt,rms = I×R = 9×0.005 = 45 mV RMS.
- Ipeak = √2×9 = 12.73 A; Vshunt,peak = 12.73×0.005 = 63.6 mV.
- Pshunt,avg = I²R = 9²×0.005 = 0.405 W.
- 150% (13.5 Arms): 0.911 W. 200% (18 Arms): 1.62 W before waveform/duty/thermal derating. 2-W part는 후보일 뿐 pulse/thermal/PCB review 전 승인하지 않는다.
- G=16, Vmid=1.65 V이면 9-Arms sine peak에서 Vadc=1.65±1.018 = 0.632–2.668 V. nominal 0–3.3 V 범위 안이지만 tolerance/transient/overload 검증이 필요하다.
- 200% overload sine peak 약 25.46 A → shunt peak 127.3 mV, amplified excursion 2.037 V. 1.65-V midpoint 기준 clipping 가능성이 있으므로 overrange flag가 필요하고 gain/range 재검토가 필요하다.

### 3.3 DC-link voltage channel

- AMC1311-class isolated voltage-sense amplifier candidate + isolated-side HV resistor divider.
- 별도 scaling profile: 1P220 380 V nominal / 420 V provisional trip; 3P380 650 V nominal / 700 V provisional trip. 하나의 divider ratio를 두 변형에 무비판적으로 공유하지 않는다.
- Divider는 series resistor chain으로 구성하고 총 저항·소자당 전압/전력·pulse rating·TCR·creepage·open/short fault를 계산한다.
- ADC net은 VBUS_1P220_ADC 및 VBUS_3P380_ADC 또는 variant-coded single channel. HV negative를 MCU AGND에 직접 연결하지 않는다.
- Bus-valid window, OV/UV threshold, debounce/blanking, plausibility checks를 포함한다. Hardware OV protection은 software ADC loop만으로 대체하지 않는다.

### 3.4 ADC acquisition/filter

- 16-kHz PWM 기준 ADC sample은 center-aligned carrier의 정의된 quiet window에 동기화한다.
- Anti-alias pole 100–200 kHz 및 settling error ≤0.1% FS는 초기 AEL_ASSUMPTION. Amplifier output impedance, ADC sample/hold, acquisition window, ISR timing으로 최종 R/C를 계산한다.
- ADC SOC와 ePWM event는 동일 timebase에서 생성한다. Sample timestamp와 PWM sector를 기록한다.

### 3.5 Firmware mapping

- current_sense.c: ADC raw, offset calibration, gain/offset, phase order, validity.
- vbus_sense.c: variant scaling, plausibility, UV/OV, bus state.
- adc_trigger.c: ePWM SOC, acquisition window, conversion completion, overrun.
- fault_trip.c: intended software fault capture/state and candidate comparator/Trip Zone request mapping. The exact comparator source, GPIO/Input X-BAR selection, direct TZ vs ePWM X-BAR route, ePWM instance, TZSEL source, TZCTL action, qualification mode and register configuration are NOT CAPTURED / NOT VERIFIED (see `docs/experiments/2026-12-15-ael002-ctrl02-fault-trip-audit.md`). ADC는 feedback/supervision이며 short-circuit protection의 유일 경로가 아니다.
- Host tests: gain/offset, ADC saturation, invalid sample, phase permutation, divider variant mismatch, threshold hysteresis, fault latch.

## 4. KiCad native capture tranche

- CTRL-02_PWM_TRIP.kicad_sch: U201–U203 isolator candidates, pull-default assumptions, testpoints and fault/enable/clear request signal labels. A physical fault latch, set-dominant logic, latch feedback, clear interlock and independent gate-driver inhibit are NOT CAPTURED / NOT VERIFIED. Connector pin numbers는 계약 전 부여하지 않는다.
- CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch: 3 shunt/isolator/amplifier channels, bus voltage variant boundary, ADC RC, reference/offset, testpoints.
- Exact orderable part/package drawing 확인 전 symbol/footprint는 candidate/provisional. Optional network는 DNP로 표시.
- Parent hierarchical labels와 child sheet pins 일치, netlist pin-to-net 검증, exact SHA ERC/DRC artifact 필요.
- PCB routing/copper/stack-up/clearance/manufacturing release는 이 단계 범위 밖이다.

## 5. Acceptance checklist

- [ ] TI MCU exact pin/mux와 ADC limits citation.
- [ ] Isolator/amplifier exact suffix/revision datasheet review.
- [ ] PWM polarity/default inhibit/asynchronous trip review.
- [ ] Worst-case propagation/fault response budget.
- [ ] Shunt pulse/thermal rating/Kelvin geometry.
- [ ] AFE gain/offset/noise/bandwidth/common-mode/ADC settling.
- [ ] 380-V/650-V divider variants and fault review.
- [ ] Native hierarchical KiCad sheets, pin-to-net, ERC/DRC.
- [ ] Firmware host tests and register configuration review.
- [ ] NO STACK / NO POWER.

## 6. Unresolved gates

Exact gate driver and power-board contract; isolated gate-side supply/reference; short-circuit withstand; shunt placement/thermal geometry; exact amplifier suffix/revision; motor overload waveform and current-loop bandwidth; variant-specific divider; isolation working voltage/overvoltage category/pollution degree/creepage/clearance; connector/cable/fault polarity.


## Runtime policy ↔ CTRL-02/03 circuit ownership

The portable CTRL-01 runtime callbacks are now mapped to the existing CTRL-02/03 schematic blocks:

- Gate disable / release: CTRL-01 GATE_EN_MCU through CTRL-02 U203 to isolated GATE_EN_ISO; R201 output-side pull-down remains a 10-kΩ assumption only.
- Fault inputs: CTRL-02 U201/U202 isolated fault returns to GPIO12/GPIO11 (Fault A/B).
- Clear request: GPIO13 through U203 to the labelled TRIP_LATCH_CLEAR_ISO request net only. No independent physical fault-latch/clear path is captured; a GPIO write is not confirmation that any external latch accepted reset.
- Arm evidence: CTRL-03 phase-current, bus-voltage and temperature AFE outputs plus CTRL-01 eQEP feedback. Require freshness, range and sensor plausibility; exact thresholds remain TBD.
- Diagnostics: verify analog reference, AFE-side supply, sensor open/short behavior and fault returns before READY_DISABLED.

The runtime core deliberately does not invent ADC scaling, bus thresholds, current limits, temperature limits or encoder standards. Existing 5-mΩ/2-W shunt, 100-Ω/1-nF ADC filter and composite AFE values remain assumptions/candidates pending selected-part datasheets and acquisition/thermal calculations.


## 4. Physical package pin mapping — datasheet cross-check, 2026-12-04

This section replaces the earlier logical-only pin placeholders as the source of truth for symbol pin numbers. It does **not** authorize a footprint, BOM, routing, power-up or gate-driver interface. All pin numbers below are top-view package pin numbers from the cited TI datasheets.

### 4.1 ISO7741F, DW 16-pin — CTRL-02

Exact candidate orderable: ISO7741FDWR. Package class: DW, 16-pin wide-body SOIC. The ISO7741 channel arrangement is 3 forward channels (side 1 → side 2) plus 1 reverse channel (side 2 → side 1).

| Pin | Name | Electrical role | Direction / domain |
|---:|---|---|---|
| 1 | VCC1 | Supply | MCU-side |
| 2, 8 | GND1 | Ground | MCU-side |
| 3 | INA | Input A | MCU → field |
| 4 | INB | Input B | MCU → field |
| 5 | INC | Input C | MCU → field |
| 6 | OUTD | Output D | Field → MCU |
| 7 | EN1 | Output enable 1 | Controls side-1 output (OUTD) |
| 9, 15 | GND2 | Ground | Field-side |
| 10 | EN2 | Output enable 2 | Controls side-2 outputs (OUTA/B/C) |
| 11 | IND | Input D | Field → MCU |
| 12 | OUTC | Output C | MCU → field |
| 13 | OUTB | Output B | MCU → field |
| 14 | OUTA | Output A | MCU → field |
| 16 | VCC2 | Supply | Field-side |

The signal pin mapping is A: 3→14, B: 4→13, C: 5→12, D: 11→6. EN1=7 and EN2=10 were absent from the previous 12-pin logical symbol; that symbol is not package-compatible and must not receive a footprint.

**Enable semantics:** TI states the side's output pins are enabled when its EN input is HIGH or OPEN, and become high-impedance when EN is LOW. Therefore the safe design candidate is to provide a defined LOW bias for both EN1 and EN2 on their own ground domains, and to require an explicit, hardware-qualified enable path before either can go HIGH. This is not yet a verified safe state: the external gate-driver input truth table and its own bias network must establish that isolator high-impedance cannot cause switching. Do not infer LOW=OFF or Hi-Z=OFF. The exact ISO7741F fail-safe output behavior and power sequencing must also be checked in the selected suffix/revision datasheet before sign-off.

For the current three-device allocation:
- U201 and U202: six PWM commands on forward channels A/B/C; one independent fault return on reverse channel D per device.
- U203: GATE_EN and TRIP_LATCH_CLEAR on two forward channels; one forward spare; reverse channel reserved.
- EN1/EN2 and supply pins are explicit on all three symbols. No channel is silently repurposed as a safety latch or hardware inhibit.

### 4.2 AMC1300B, DWV 8-pin — CTRL-03 phase current

| Pin | Name | Electrical role |
|---:|---|---|
| 1 | VDD1 | Isolated field-side supply |
| 2 | INP | Differential shunt input, noninverting |
| 3 | INN | Differential shunt input, inverting |
| 4 | GND1 | Field-side analog ground |
| 5 | GND2 | MCU-side analog ground |
| 6 | OUTN | Differential output, inverting |
| 7 | OUTP | Differential output, noninverting |
| 8 | VDD2 | MCU-side supply |

AMC1300B is the B-grade device; do not silently substitute AMC1300 (non-B), because supply and accuracy specifications differ. The AMC1300 family has a ±250 mV differential input range and nominal fixed gain 8.2. The exact input common-mode/current path requirement must be honored: TI requires either INP or INN to have a DC current path to GND1. Shunt placement (low-side, inline or other) and field-side reference remain TBD; this interface cannot be connected to an arbitrary phase node.

### 4.3 OPA320, DBV 5-pin — differential-to-single-ended stage

| Pin | Name | Electrical role |
|---:|---|---|
| 1 | OUT | Output to ADC conditioning |
| 2 | V− | Lowest supply |
| 3 | +IN | Noninverting input |
| 4 | −IN | Inverting input |
| 5 | V+ | Highest supply |

OPA320 is a single-channel RRIO amplifier, not a differential amplifier by itself. The schematic must show a four-resistor matched-ratio difference stage (or another explicitly justified topology) that converts AMC1300B OUTP/OUTN into a single-ended ADC signal with a defined midscale bias. A 7-pin AMC1300B+OPA320 composite symbol is not a physical device and must be split into two exact symbols plus the resistor network.

### 4.4 AMC1311B, DWV 8-pin — CTRL-03 DC-link voltage

| Pin | Name | Electrical role |
|---:|---|---|
| 1 | VDD1 | High-side / bus-side supply |
| 2 | IN | High-impedance analog input |
| 3 | SHTDN | Shutdown input, active HIGH; internal pull-up, 100 kΩ typical |
| 4 | GND1 | High-side analog ground |
| 5 | GND2 | MCU-side analog ground |
| 6 | OUTN | Inverting output |
| 7 | OUTP | Noninverting output |
| 8 | VDD2 | MCU-side supply |

SHTDN must not be treated as an unspecified NC: its internal pull-up means an open pin requests shutdown. If measurement is required, its LOW/enable policy must be explicit and referenced to GND1; controlled enable and default-shutdown are preferred until the isolated supply and diagnostic policy are defined. The 2-V input range is not the DC-link voltage range; an external divider and protection network are mandatory.

### 4.5 Provenance-tagged first-order calculations

The following are analytical checks, not approved ratings or component values. They retain the current 5 mΩ shunt and 380/650 V DC-link examples only as `AEL_ASSUMPTION`.

**Current shunt and AMC1300B input:**
- `V_SHUNT = I × R_SHUNT`.
- With `R_SHUNT = 5 mΩ`, the AMC1300B ±250 mV input limit corresponds to `I_PEAK = 0.250 / 0.005 = 50 A` (MODEL_DERIVED from the assumed shunt and datasheet input range).
- At 50 A instantaneous current, `P = I²R = 12.5 W`. For a 50 A-peak sine, `I_RMS = 35.36 A` and average shunt loss is `I_RMS²R = 6.25 W`.
- A nominal 2 W shunt at 5 mΩ corresponds to only `I_RMS = sqrt(2/0.005) = 20 A` at 2 W dissipation, before temperature, PCB copper, pulse-energy and derating corrections. Therefore “5 mΩ / 2 W” is not consistent with continuous 50 A-peak sinusoidal operation. Pulse overload capability requires the selected shunt's pulse curve and thermal model; no overload claim is made.

**AMC1300B output and ADC conditioner:**
- Nominal differential output magnitude at full ±250 mV input is `8.2 × 0.250 = ±2.05 V` (MODEL_DERIVED; confirm output common-mode/headroom and exact device grade).
- For an illustrative 3.3 V ADC only, choose a conceptual midscale bias `V_BIAS = 1.65 V` and differential attenuation `k = 0.70`: `V_ADC = 1.65 V + 0.70 × V_DIFF`, yielding approximately 0.215…3.085 V for ±2.05 V differential input. This is an illustrative headroom exercise, not a selected resistor ratio or confirmed F280039C ADC range. Actual resistor matching, amplifier input/output headroom, noise, bandwidth, source impedance, ADC acquisition and protection must be calculated together.

**AMC1311B divider starting equation:**
- `V_IN = V_BUS × R_BOTTOM / (R_TOP + R_BOTTOM)`.
- For a MODEL_DERIVED 90%-of-full-scale target of 1.8 V into a 2.0 V input at assumed 380 V and 650 V buses, the divider ratios are respectively `1.8/380 = 0.004737` and `1.8/650 = 0.002769`.
- These are different input-variant design points, not a common released divider. Resistor count/series voltage rating, working voltage, power, tolerance, surge/transient protection, input impedance, fault-open behavior, creepage/clearance and calibration remain to be solved. The 380 V and 650 V values remain product-baseline assumptions, not confirmed LS ratings.

### 4.6 Mandatory symbol and capture acceptance checks

1. Replace the CTRL-02 12-pin logical isolator with a 16-pin ISO7741F symbol including EN1/EN2 and exact pin numbers 1–16. Preserve three-forward/one-reverse signal direction.
2. Split each CTRL-03 composite into exact AMC1300B 8-pin, OPA320 5-pin and AMC1311B 8-pin symbols; show all supplies, grounds, shutdown and analog pins.
3. Keep MCU AGND/GND2 separate from field-side GND1. Never bridge the isolation barrier with a net label or accidental global ground.
4. Keep footprints blank until the exact orderable suffix, package drawing/land pattern and board isolation geometry are independently checked.
5. Add strict netlist tests for every physical symbol pin and intentional NC. A successful hierarchy-label audit is not a substitute for exported pin-to-net validation.
6. Leave gate-driver output bias, EN1/EN2 resistor values, shunt rating, ADC RC values and bus-divider resistor values as TBD/AEL_ASSUMPTION until the missing electrical contracts are supplied.

### Datasheet sources

- TI, ISO774x datasheet Rev. K, SLLSEP4K, §4 Figures 4-2 and Table 4-1: https://www.ti.com/lit/ds/symlink/iso7741.pdf
- TI, AMC1300 datasheet Rev. D, SBAS895D, §6 Figure 6-1 and Table 6-1: https://www.ti.com/lit/ds/symlink/amc1300.pdf
- TI, OPA320 datasheet Rev. F, SBOS513F, §5 Figure 5-1 and Table 5-1: https://www.ti.com/lit/ds/symlink/opa320.pdf
- TI, AMC1311x datasheet Rev. C, SBAS786C, §6 Figure 6-1 and Table 6-1: https://www.ti.com/lit/ds/symlink/amc1311.pdf

## 2026-12-04 — physical child-sheet migration tranche

### CTRL-02 — ISO7741FDWR DW-16 package capture

The native child sheet now replaces U201–U203's former 12-pin logical blocks with the AEL-002_CTRL02_CTRL03:ISO7741F_DW16 package symbol. All 16 physical pins on each instance have explicit global-net labels at the package pin coordinates.

- Pins 1/2/8/7: MCU-side VCC1/GND1 and EN1 held LOW.
- Pins 9/10/15/16: field-side GND2 and VCC2; EN2 held LOW.
- Pins 3/4/5 map to the three MCU-to-field inputs INA/INB/INC.
- Pins 12/13/14 map to the three field-side outputs OUTC/OUTB/OUTA.
- Pins 11/6 map the reverse IND/OUTD fault return.
- U201 = PWM_UH/PWM_UL/PWM_VH + fault A; U202 = PWM_VL/PWM_WH/PWM_WL + fault B; U203 = gate enable/trip-clear/spare + spare fault.

EN1 pin 7 is tied to GND_MCU; EN2 pin 10 is tied to GND_GATE_ISO_TBD. This explicitly commands both output domains disabled/high-impedance. It does not prove a safe gate-driver state: external gate-driver input bias, polarity and default-off behavior still require the exact driver MPN and truth table. R201 remains a 10-kΩ assumption and is not accepted as a safety proof.

### CTRL-03 — physical isolated amplifier and ADC-conditioning chain

The four former logical AFE blocks are now represented by:
- U3U/U3V/U3W: three AMC1300B DWV-8 package symbols.
- U4U/U4V/U4W: three OPA320 DBV-5 package symbols.
- U3VBUS: one AMC1311B DWV-8 package symbol.
- U4VBUS: one OPA320 DBV-5 package symbol, because AMC1311B also presents a differential output while the C2000 ADC interface is presently represented as single-ended.

All physical package pins are explicitly labelled. AMC1300B field-side pins use +3V3_FIELD_AFE_TBD / GND_FIELD_AFE_TBD; MCU-side pins use +3V3_MCU / AGND. AMC1311B SHTDN pin 3 is tied LOW to field-side GND1 for normal measurement operation; this is not a fault shutdown control. AMC1311B pin 4 is the field-side return for the TBD divider.

Each OPA320 uses a four-resistor difference-amplifier topology:
- RINP = 10 kΩ from OUTP to the non-inverting node.
- RREF = 6.98 kΩ from ADC_BIAS_1V65_TBD to the non-inverting node.
- RINN = 10 kΩ from OUTN to the inverting node.
- RFB = 6.98 kΩ from OPA output to the inverting node.

For matched ratios, the idealized transfer is:

V_OUT = V_REF + (R_FB / R_INN) × (V_OUTP − V_OUTN)

The nominal ratio is 0.698. All 16 resistors are marked AEL_ASSUMPTION and have blank footprints. ADC_BIAS_1V65_TBD is a named interface only; no reference generator or buffer has been designed. The ideal transfer does not account for resistor mismatch, amplifier input bias/offset, output swing, noise, stability, load or ADC acquisition settling.

The existing 100-Ω / 1-nF ADC RC placeholders remain unchanged and unapproved. The 5-mΩ / 2-W shunt remains an unapproved placeholder; at 5 mΩ, 2 W corresponds to 20 A RMS before derating, not a 50-A-peak continuous thermal rating.

### Validation boundary

- KiCad source S-expression balance: passed authoring-time check for CTRL-02, CTRL-03 and the new physical symbol library.
- Coordinate/pin-label audit: CTRL-02 48/48 isolator pins; CTRL-03 24/24 AMC1300B pins + 4/4 AMC1311B pins + 20/20 OPA320 pins. Every placed resistor network pin is also labelled by its named net.
- Added evals/test_ael002_ctrl02_ctrl03_physical_sheets.py for package-pin coordinate, net-name, enable, ground-domain, difference-network and hierarchy contracts.
- Updated scripts/validate_ael002_netlist.py to check the full physical pin-to-net assignments and 16 added resistors after KiCad hierarchical netlist export.
- Updated .github/workflows/ci.yml so the KiCad CLI global symbol table and SVG export include the new physical symbol library.
- These are source-level authoring checks only. No KiCad CLI export, ERC/DRC, Python test run or exact-head CI pass is claimed until a run for the final SHA is observed.

No footprints, BOM release, isolation approval or fabrication readiness. **NO STACK / NO POWER**.


## 5.1 계층 간 리턴 경로 수정 및 ERC 원인 분류 — 2026-12-04

이번 수정은 물리적 MCU 리턴과 아날로그 리턴을 올바른 계층 네트에 연결한다. ERC를 억제하지 않고 실제 회로의 기준점을 연결한다.

1. **CTRL-02 U201/U202/U203 pin 2, 8 (GND1):** ISO7741F의 MCU측 GND1은 MCU 로직 기준 GND다. 이전 `GND_MCU` global label은 root sheet의 `GND`와 별도 네트였으므로, 10개 라벨을 `GND`로 통일했다. MCU 3.3-V domain과 같은 리턴으로 연결되며, 기존 root GND PWR_FLAG/return declaration을 공유한다. 이 변경은 gate-side GND2를 MCU GND에 연결하지 않는다.
2. **CTRL-03 U3U/U3V/U3W/U3VBUS pin 5 (GND2):** AMC1300B/AMC1311B의 GND2는 절연 증폭기 출력측(저전압 MCU측) 아날로그 리턴이다. Root sheet의 MCU VSSA/VREFLO 및 C11 AGND local labels 6개를 global AGND labels로 바꾸어 child-sheet `AGND`와 연결했다. **AGND와 digital GND의 단일점 결합은 여전히 미정**이며 이번 변경에서 서로 단락하지 않았다.
3. 이 두 연결을 통해 이전 ERC 오류 중 `U201 pin 2`의 `power_pin_not_driven`과 `U3U pin 5`의 `power_pin_not_driven`은 실제 기존 return reference에 연결되어 해결 대상에서 제외된다. 새 exact-head KiCad ERC가 두 오류가 사라졌는지 확인해야 한다.

### 남아 있는 8개 ERC 오류 — 현재는 의도적으로 미연결

| Ref / pin | Physical pin role | Net | 실제 공급원/계약 상태 |
|---|---|---|---|
| U1 / 17 | F280039C ADC input A2/B6/C9 | TEMP_SENSE_ADC_MCU | 센서/온도 입력 conditioning 회로 미선정 |
| U201 / 16 | ISO7741F VCC2 | +3V3_GATE_ISO_TBD | gate-side isolated supply source 미설계 |
| U201 / 9 | ISO7741F GND2 | GND_GATE_ISO_TBD | gate-side isolated return 미설계 |
| U201 / 11 | ISO7741F IND (reverse-channel input) | GATE_FAULT_A_ISO | gate-driver A fault output/polarity 계약 미선정 |
| U202 / 11 | ISO7741F IND (reverse-channel input) | GATE_FAULT_B_ISO | gate-driver B fault output/polarity 계약 미선정 |
| U3U / 1 | AMC1300B VDD1 | +3V3_FIELD_AFE_TBD | 각 phase shunt의 floating high-side supply 미설계 |
| U3U / 4 | AMC1300B GND1 | GND_FIELD_AFE_TBD | 각 phase shunt의 high-side Kelvin reference/return 미설계 |
| U3VBUS / 2 | AMC1311B IN | VBUS_DIVIDER_HV_P_TBD | 고전압 분압기/저항 스트링/전압 한계 검증 전, 입력 소스 미구현 |

ISO7741F Rev.K Figure 4-2/Table 4-1은 pin 11 IND가 reverse-direction input임을 명시한다. 따라서 U201/U202 pin 11에 출력 구동원이 없는 것은 ERC 오탐이 아니라 gate-driver fault output 계약이 아직 없다는 뜻이다. AMC1300B Rev.D Figure 6-1/Table 6-1은 pins 1/4가 high-side VDD1/GND1, pin 5가 low-side GND2임을 명시한다. AMC1311B Rev.C Figure 6-1/Table 6-1은 pin 2가 고임피던스 입력 IN이고 pins 1/4가 VDD1/GND1임을 명시한다.

**금지된 해결법:** field-side supply/ground에 임의 PWR_FLAG 추가, fault inputs에 임의 pull-up/driver 추가, HV divider 값/저항 스트링 임의 확정, AGND-GND 단락, ERC 예외 확대. 실제 source topology와 부품이 승인되기 전까지 TBD로 유지한다.

### 근거 자료
- TI ISO774x datasheet Rev. K, SLLSEP4K, §4 Figure 4-2/Table 4-1: https://www.ti.com/lit/ds/symlink/iso7741.pdf
- TI AMC1300 datasheet Rev. D, SBAS895D, §6 Figure 6-1/Table 6-1 and §9.2.2: https://www.ti.com/lit/ds/symlink/amc1300.pdf
- TI AMC1311x datasheet Rev. C, SBAS786C, §6 Figure 6-1/Table 6-1 and §9.2.1: https://www.ti.com/lit/ds/symlink/amc1311.pdf

**검증 관문:** source-level net labels and Python contracts are authored. Do not claim the two ERC errors cleared until KiCad 9.0.8 exact-head export confirms it. **NO STACK / NO POWER**.


## 5.2 8개 ERC 소스 계약 재검토 — TI 원문 Rev. C/K/D 기준

이 절은 ERC를 줄이기 위해 net을 임의로 연결하지 않고, 각 미해결 핀의 실제 의미와 아직 빠진 시스템 계약을 분리한다.

| ERC 대상 | TI 원문에서 확인한 사실 | 설계 결론 |
|---|---|---|
| U1 pin 17 / TEMP_SENSE_ADC_MCU | F28003x SPRSP61C Rev. C Table 6-10에서 PZ-100 pin 17은 A2/B6/C9 다중 ADC 입력이다. 내부 온도 센서는 별도 내부 경로 C12로 연결되며 §6.13.4에서 junction temperature 측정용으로 설명된다. | pin 17은 외부 아날로그 입력으로만 취급한다. 보드/모터 온도 센서가 아직 없으므로 외부 센서 입력은 미구현 상태. MCU 내부 온도 센서 C12를 power-stage 온도 센서로 오인하지 않는다. |
| U201 pin 16 / +3V3_GATE_ISO_TBD | ISO7741F Rev. K Figure 4-2/Table 4-1의 pin 16은 VCC2, pin 9/15는 GND2다. 각 측은 별도 전원·리턴 도메인이다. | 3.3 V는 부품 동작 전압 범위에 들어가는 후보일 뿐, gate-side 전원 공급원/절연 방식/리턴 기준은 선택되지 않았다. |
| U201 pin 9 / GND_GATE_ISO_TBD | ISO7741F pin 9는 GND2이며 VCC2의 기준 리턴이다. | 실제 gate-side supply의 return contract가 정해질 때까지 미연결 유지. |
| U201 pin 11 / GATE_FAULT_A_ISO | ISO7741F pin 11 IND는 reverse-channel input이며 pin 6 OUTD가 MCU-side output이다. ISO7741F 자체는 logic isolator이지 gate-driver fault source가 아니다. | 정확한 gate-driver MPN, FLT/FAULT output type, polarity, pull-up domain, fault-latch/recovery behavior가 정해지지 않아 source 미선정. |
| U202 pin 11 / GATE_FAULT_B_ISO | U201과 동일한 reverse-channel input 구조. | Gate-driver B의 실제 fault output 계약이 없으므로 미연결 유지. |
| U3U pin 1 / +3V3_FIELD_AFE_TBD | AMC1300B Rev. D §1/§9.2.2는 high-side VDD1에 3.3 V 또는 5 V를 사용하는 구성을 제시하고, high-side supply를 floating gate-driver supply에서 얻는 예시를 보여준다. | 3.3 V라는 전압 가정은 datasheet-supported지만, 실제 phase-shunt common-mode에 따라 움직이는 isolated/floating source가 설계되지 않았다. rail label만으로 source를 해결하지 않는다. |
| U3U pin 4 / GND_FIELD_AFE_TBD | AMC1300B Rev. D Table 6-1에서 pin 4는 high-side GND1, pin 5는 low-side GND2다. INP/INN 중 하나는 GND1으로 DC current path를 가져야 한다(§9.2.2/layout guidance). | shunt 위치, Kelvin sense, phase reference, input bias path 및 floating return을 함께 설계해야 한다. GND1을 MCU AGND/GND에 연결하지 않는다. |
| U3VBUS pin 2 / VBUS_DIVIDER_HV_P_TBD | AMC1311B Rev. C Table 6-1에서 pin 2는 analog input, §1은 2-V high-impedance input, §9.2.1은 high-impedance resistive divider application을 제시한다. | divider topology와 resistance values, string voltage/pulse ratings, power, tolerance, transient protection, fault-open behavior, bus maximum은 아직 결정되지 않았다. 입력에 DC link를 직접 연결하지 않는다. |

### 중요하게 구분할 사항

- **MCU die temperature와 power-stage temperature는 다른 물리량이다.** F280039C 내부 Temp Sensor(C12)는 MCU junction temperature 측정 경로다. pin 17의 A2/B6/C9는 별도 외부 ADC input이다. 어느 쪽도 모터 권선/IGBT/MOSFET/히트싱크 온도를 자동으로 측정하지 않는다.
- **ISO7741F는 절연 데이터 경로이지 절연 전원 공급기가 아니다.** VCC1/GND1과 VCC2/GND2 각각의 supply를 실제로 공급해야 하며, gate-driver output fault source도 외부에서 제공해야 한다.
- **AMC1300B의 3.3-V high-side 동작은 field-side supply source를 자동 제공하지 않는다.** TI typical application이 floating gate-driver supply를 활용할 수 있음을 보여주지만, 현재 gate driver, phase topology, shunt reference와 supply implementation이 미확정이므로 그대로 복사해 연결하지 않는다.
- **AMC1311B의 2-V input은 분압기 설계 완료를 뜻하지 않는다.** 실제 bus operating envelope와 fault/transient requirements 없이 저항 개수·값·정격을 확정하지 않는다.

### 원문 자료 / 검증 범위

1. TI TMS320F28003x datasheet SPRSP61C Rev. C, Table 6-10 (PZ pin 17), §6.13.4 (internal Temp Sensor C12): https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
2. TI ISO774x datasheet SLLSEP4K Rev. K, Figure 4-2/Table 4-1: https://www.ti.com/lit/ds/symlink/iso7741.pdf
3. TI AMC1300 datasheet SBAS895D Rev. D, Table 6-1, §9.2.2: https://www.ti.com/lit/ds/symlink/amc1300.pdf
4. TI AMC1311x datasheet SBAS786C Rev. C, Table 6-1, §9.2.1: https://www.ti.com/lit/ds/symlink/amc1311.pdf

**판정:** 8개 ERC 항목 모두 실제 외부 source / supply / reference contract가 없는 상태다. 이 재검토로 전기적 연결을 임의 추가하지 않는다. NO STACK / NO POWER.


## 2026-12-07 native hierarchical capture and ERC evidence

The root schematic links both child sheets. KiCad 9.0.8 exact candidate netlist export lists three sheets and 59 components / 141 nets, including U201/U202/U203 ISO7741F-class candidates, three phase-current shunt + AMC1300B + OPA320 channels, and the AMC1311B + OPA320 VBUS channel. This is native functional candidate capture, not an approved BOM or finished interface. Footprints are intentionally blank for unapproved package selections; candidate parts are excluded from board/BOM until exact suffix and power-domain contracts are reviewed.

The exact KiCad 9.0.8 artifact on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` (after the tracked C11 pad-angle correction) reports 8 errors / 130 warnings. The eight errors are U1.17 external temperature-sense input; U201.16 isolated gate-side supply, U201.9 isolated return, U201.11 external gate fault; U202.11 external gate fault; U3U.1 field-side AFE supply; U3U.4 field-side return; and U3VBUS.2 HV divider input. Warnings are 103 `endpoint_off_grid`, 24 `global_label_dangling`, and 3 `same_local_global_label`. DRC on that artifact reports 0 violations / 40 unconnected pads / 0 footprint errors, with C11 mismatch 0 and `FootprintNeedsUpdate=false`. Do not blanket-allow warnings or add arbitrary sources/flags. This exact artifact does not validate later documentation/helper commits; inspect CI and artifact for the current exact HEAD.


## 2026-12-07 physical-symbol capture reconciliation

The root schematic hierarchically links CTRL-02 and CTRL-03. The current CTRL-02 child sheet has three ISO7741F DW-16 package-mapped symbol instances (48/48 pins documented in the capture experiment); CTRL-03 has three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 package-mapped instances (52/52 pins documented). This supersedes earlier logical-symbol pin-count warnings, but does not approve footprints or BOM. All external supply/return, fault, phase, bias, divider, ADC and connector contracts remain TBD. **NO STACK / NO POWER**.

## 2026-12-07 — CTRL-03 analog/ADC budget cross-check

Added source-backed companion analysis: projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md.

Key findings:
- AMC1300B Rev.D gives ±250 mV input, nominal gain 8.2, input offset max ±0.2 mV, gain error max ±0.3%, output common-mode 1.39–1.49 V, and minimum output bandwidth 250 kHz. Do not substitute non-B AMC1300.
- OPA320 Rev.F gives 1.8–5.5 V supply, 20 MHz typical GBW, 10 V/µs typical slew, 150 µV maximum offset, and rail-to-rail behavior under specified test conditions. These figures do not establish actual circuit settling/stability.
- With the existing illustrative k=0.698, 1.65-V bias and 3.3-V ADC assumption, full-scale AMC1300B differential output ±2.05 V maps nominally to 0.2191–3.0809 V. This is conditional arithmetic, not proof that the bias source or OPA supply exists.
- The native 100 Ω / 1 nF placeholder gives an ideal single-pole estimate of 1.592 MHz, not the separately stated 100–200 kHz initial anti-alias target. This is a demonstrated arithmetic inconsistency; no tracked schematic value was changed.
- F28003x Rev.C's 75 ns minimum acquisition window is conditional on source impedance ≤50 Ω. The candidate's 100 Ω series resistor already exceeds that condition before OPA output impedance and filter dynamics. Its ADC model lists 860 Ω switch resistance and 7.5 pF sampling capacitance for the 3.3-V internal-reference mode. The final ACQPS must be derived from the complete driver/filter/S+H model, not copied from the 75 ns floor.
- The 1.65-V internal VREFHI output in the F28003x 3.3-V ADC range is not automatically a valid bias generator. Bias source implementation, accuracy, noise, impedance and startup behavior remain TBD.

No values, sources, footprints, grounds or PCB wiring were changed. Exact ADC pin mapping, CMPSS mux state, ADC clock/reference mode, bias source, OPA loading, RC, shunt MPN/thermal rating and VBUS divider remain unresolved. **NO STACK / NO POWER**.


## 2026-12-07 — ADC S+H charge-sharing and resistor-ratio corner analysis

- Added AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md.
- F28003x PZ ADC CP is channel/CMPSS-mux dependent (3.3–11.6 pF in the cited Table 6-14 examples). Exact ADC pins and mux states remain TBD.
- Conditional two-capacitor charge-sharing estimate using CF=1 nF, CH=7.5 pF, CP=3.3–11.6 pF and a previous-channel full-scale 3.3-V step: about 24.29–24.49 mV initial node disturbance (30.1–30.4 ideal 12-bit LSB). A simplified 100 Ω + 860 Ω model gives about 29.3 ns to 0.5 LSB, but excludes OPA320 dynamics and is not an ACQPS selection.
- The 75-ns datasheet sample-window floor remains conditional on source impedance ≤50 Ω; current 100-Ω series placeholder does not meet that condition.
- Independent resistor tolerance corners for the 10-kΩ/6.98-kΩ four-resistor network show that even illustrative ±1% discrete tolerances can yield ~32.49 dB ideal network CMRR and ~0.863-A shunt-equivalent error under the explicitly assumed AMC1300B gain 8.2 and 5-mΩ shunt. No tolerance grade or MPN selected.
- No schematic values, sources, grounds, footprints or PCB data changed.

## 2026-12-07 — ISO7741F output-enable and safe-off contract

- Added AEL-002_CTRL02_FAILSAFE_CONTRACT.md based on TI ISO774x Rev.K (Aug. 2026).
- Important distinction: ISO7741F default LOW applies when input is open or VCCI is unpowered and the output is enabled. EN LOW forces Hi-Z; VCCO unpowered means output undetermined.
- Current CTRL-02 candidate ties EN1/EN2 LOW, therefore outputs are Hi-Z. This does not prove gate-driver safe-off. The exact gate-driver input bias/default, independent disable path, isolated supply UVLO/sequencing, fault source/polarity and hardware trip latency remain TBD.
- TI 3.3-V timing includes tDO 0.1–0.3 µs after VCC falls below 1.7 V; ISO7741F Hi-Z→HIGH 3.2–8.5 µs and Hi-Z→LOW 17–30 ns. These are component timing, not complete system shutdown latency.
- No external pull-up/down, power source, fault source, ground tie or schematic wiring added.


## 2026-12-07 — F28003x Rev.E errata review (ADC/CMPSS/ePWM)

Latest TI silicon errata reviewed: SPRZ496E Rev.E (Aug. 2026), applicable to F28003x silicon revision 0:
- AGPIO pins shared between ADC sampling and CMPSS comparison can exhibit a false CMPSS event up to 50 ns due to S+H charge disturbance through the 53-Ω AGPIO switch. AIO use, ≥50-ns CMPSS filtering, or polarity-selected S+H preconditioning are documented options; none selected until exact pin type/mux is established.
- CMPSS latch clear/re-arm must respect LATENCY = 1 + FILTER_PRESCALE + FILTER_THRESH × FILTER_PRESCALE module clocks and filter-output state. A clear while filter output remains asserted can relatch.
- ADC fractional ADCCLK dividers can degrade performance. DMA stale-result conditions and ADCINT continuation requirements must be checked when firmware trigger/read architecture is defined.
- ePWM blanking/trip errata affect future hardware shutdown proof: first three blanking cycles are not blanked; trip transition near blanking expiration may glitch; asynchronous forced one-shot/CBC behavior has a documented caveat.

Pin 20 is listed as A11/B10/C0 in SPRSP61C Rev.C Table 6-10, while Table 6-14 labels the C_P row A11/B11/C0; B11 is separately pin 30 in Table 6-10. Therefore ADC-B10 C_P remains unresolved, but ADC-C0 or ADC-A11 on the same pin has documented C_P=4.0/6.5 pF (CMPSS disabled/enabled). Candidate phase-current mapping is IA→ADC-A0 (pin 23), IB→ADC-B0 (pin 41), IC→ADC-C0 (pin 20), VBUS→ADC-A1 (pin 22); this is documented, not yet committed to SysConfig/firmware. Table 6-10 marks these as AIO pins; SPRZ496E Rev.E Table 3-2 says AIO + ADC + CMPSS use does not require the AGPIO-specific workaround. See AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md. Full OPA320 transient remains blocked until official SBOM437G Rev.G is acquired and inspected. No design value or mux approved.


## 2026-12-07 — CTRL-03 ADC filter design-space follow-up

Added [AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md](AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md) to separate ADC sample-capacitor charge memory from the external R_SER–C_F signal-filter settling problem.

- Existing 100 Ω / 1 nF placeholder has a simple 1.592-MHz pole, not the separate 100–200-kHz initial anti-alias assumption.
- With 100 Ω held only for arithmetic, 8.2/10/15 nF yield approximately 194/159/106 kHz.
- Larger C_F reduces the ideal previous-channel sample-memory disturbance (about 22.8–24.5 mV at 1 nF to about 1.65–3.0 mV at 8.2–15 nF), but the external full-scale-to-0.5-LSB RC settling estimate grows to about 7.4–13.5 µs.
- These are MODEL_DERIVED comparisons, not component choices, ACQPS values, or a full OPA320/ADC transient. OPA320 Rev.G model remains unavailable; pin-20 B10 C_P remains TBD.
- No schematic, PCB, net, value, supply, bias or footprint changed. **NO STACK / NO POWER**.


## 2026-12-11 — ISO7741F per-domain bypass capacitors captured

**Primary source:** Texas Instruments, *ISO774x High-Speed, Robust-EMC Reinforced and Basic Quad-Channel Digital Isolators*, Rev.K (SLLSEP4K, August 2026), §8.2.1 Table 8-1 and §8.2.2 Figure 8-2. Official PDF: https://www.ti.com/lit/ds/symlink/iso7741.pdf.

- TI specifies 0.1 µF from VCC1 to GND1 and 0.1 µF from VCC2 to GND2 for each ISO774x device. Figure 8-2 specifies a maximum 2-mm distance from each corresponding VCC pin.
- Added six generic 100-nF schematic-only capacitors: C201/C203/C205 on the MCU-side +3V3_MCU–GND domain, and C202/C204/C206 on the isolated-side +3V3_GATE_ISO_TBD–GND_GATE_ISO_TBD domain. Each ISO7741F has one bypass capacitor on each side.
- The capacitor instances intentionally have no footprint and are marked not-on-board pending exact capacitor MPN, package, voltage rating, placement and isolation-layout review. The 2-mm requirement is a PCB placement constraint, not proven by schematic capture.
- The isolated-side supply and return remain TBD. No supply source, ground tie, isolation rating, or gate-driver safe-off behavior is inferred. **NO STACK / NO POWER**.


## 2026-12-11 — CTRL-03 source-backed supply decoupling captured

**Primary sources**
- TI AMC1300 Rev.D (SBAS895D, revised May 2022), §10 Power Supply Recommendations and Figure 10-1: https://www.ti.com/lit/ds/symlink/amc1300.pdf
- TI AMC1311 Rev.C (SBAS786C, revised June 2022), §10 Power Supply Recommendations and Figure 10-1: https://www.ti.com/lit/ds/symlink/amc1311.pdf
- TI OPA320 Rev.F (SBOS513F, revised December 2016), §9 Power Supply Recommendations, §10.1 Layout Guidelines and Figure 49: https://www.ti.com/lit/ds/symlink/opa320.pdf

**Native capture**
- For each of U3U/U3V/U3W (AMC1300B) and U3VBUS (AMC1311B), added a 100-nF and a 1-µF bypass capacitor in parallel on each supply domain: VDD1/+3V3_FIELD_AFE_TBD to GND_FIELD_AFE_TBD, and VDD2/+3V3_MCU to AGND. References C401–C416.
- For U4U/U4V/U4W/U4VBUS (OPA320), added one 100-nF bypass capacitor across +3V3_MCU and AGND per amplifier, C417–C420. V− remains on AGND; no capacitor or new supply is introduced across the same ground net.
- All 20 capacitors are schematic-only, have no footprint and are marked not-on-board. Their exact MPN/package/voltage rating, ESR, effective capacitance under DC bias, footprint and PCB placement remain TBD. TI specifically warns that MLCC effective capacitance can fall below nominal under DC bias for AMC1300/AMC1311.

**Important unresolved analog-reference contract**
- AMC1300 Rev.D §10 / Figure 10-1 says GND1 is referenced by a separate trace to the shunt's INN-side outer lead; INN itself uses the inner Kelvin lead. The current AEL shunt model distinguishes current-path PHASE_x_OUT_TBD from Kelvin SHUNT_x_N. Do not short GND_FIELD_AFE_TBD to AGND or to SHUNT_x_N at the IC. The exact outer-lead connection and isolated supply/reference architecture remain OPEN.
- AMC1311 high-side reference and divider return also remain TBD. No supply source, divider ratio, phase reference, or isolation connection is inferred.
- No PCB placement/routing, ground-plane tie, or physical test. **NO STACK / NO POWER**.


## 7. Session 149 interface/power architecture gate review

The native hierarchical capture is a functional candidate representation, not a completed electrical design. The remaining interface dependencies are now grouped by owning boundary:

| Interface | MCU-side owner | External / isolated-side owner | Required contract before component closure |
|---|---|---|---|
| Six complementary PWM commands | CTRL-01 ePWM and CTRL-02 isolator input domain | Selected gate-driver input and its supply/reference | Exact driver input thresholds/current, polarity, default state, minimum pulse, dead-time, isolation and propagation/skew |
| GATE_EN | CTRL-01 reset/safety state and CTRL-02 forward channel | Gate-driver enable/inhibit and hardware pull network | Driver default-off behavior, independent inhibit, power-up/down and brownout behavior |
| Fault returns | CTRL-02 reverse-channel candidate / ePWM Trip Zone capability (route not configured) | Gate-driver FAULT/DESAT/READY outputs | Exact output type, voltage, active polarity, pull-up source, pulse width, GPIO/X-BAR selection, direct-vs-ePWM-X-BAR path, TZSEL/TZCTL and latch/re-arm semantics |
| Phase-current A/B/C | CTRL-03 AMC1300B VDD2/GND2 and OPA/ADC chain | Three phase-referenced AMC1300B VDD1/GND1 domains and Kelvin shunts | Shunt outer/inner lead mapping, floating supply/reference, common-mode, bias, gain and full ADC settling model |
| DC-link voltage | CTRL-03 AMC1311B VDD2/GND2 and ADC | Variant-specific HV divider and AMC1311B field-side reference/supply | Bus operating/fault envelope, divider voltage/power/pulse ratings, isolation and open/short diagnostics |

No interface in this table authorizes a pinout, connector, final MPN, supply rail or physical connection. Existing candidate-only channel mapping and ADC gates remain unchanged. In particular SPRUIW9C Rev.C Chapter 16 is OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings are TBD.


## 2026-12-14 — Session 150 source-bound interface decision and AFE reference gates

### 7.1 CTRL-02 gate-driver decision matrix — no exact driver selected

The repository identifies the ISO7741F family as the PWM/fault digital-isolation candidate, but ISO7741F is an isolator, **not the gate driver**. The CTRL-02 capture/design record does not select an exact gate-driver MPN, suffix, package or revision. Therefore no gate-driver input thresholds, output current, UVLO thresholds, DESAT behavior, fault pulse width, propagation delay, short-circuit withstand time, bias voltage or EN polarity can be promoted to confirmed design values.

| Contract item | Repository-backed fact | Missing exact-driver evidence | Current disposition |
|---|---|---|---|
| Six PWM inputs | Three complementary ePWM pairs; ISO7741F-class forward channels are candidate path | Driver input VIH/VIL, input current, minimum pulse, polarity, interlock behavior, input clamp limits | Functional mapping only; electrical interface BLOCKED |
| PWM safe state | Output-low is recorded as a candidate; separate gate-enable path and independent inhibit are intended | Driver input behavior when low, floating, unpowered, UVLO, or isolator VCC2 absent; external pull values and gate output state | Must remain candidate; no safe-state proof |
| GATE_EN | Separate isolated enable request; output-side pull-down concept | Exact EN/INH pin truth table, active level, internal pulls, power-up/down behavior and independent inhibit path | Logic request only; polarity/value TBD |
| Fault return | nFAULT / DESAT-OCP and reverse isolator are candidates; asynchronous MCU Trip Zone is a documented capability, not a configured AEL route | Fault output type (open-drain/push-pull), active level, pull-up domain, exact GPIO/X-BAR path, trip source/action, qualification, latching, pulse/stretch, blanking, propagation and reset semantics | Names and route candidates only; no signal electrical contract; MCU trip route NOT CAPTURED / NOT VERIFIED |
| Timing/dead-time | 16-kHz PWM is an AEL_ASSUMPTION; earlier ≤1-µs path and ≤25-ns skew values are provisional targets | Worst-case driver turn-on/off, isolator delay/skew, temperature, supply, gate resistor and switch limits | No dead-time or protection latency sign-off |
| Protection | Independent hardwired inhibit and set-dominant latch are architecture goals | DESAT/OCP thresholds, blanking, soft turn-off, fault energy, SCWT, latch clear prerequisites | Hardware protection implementation BLOCKED |
| Isolation/power | ISO774x Rev.K SLLSEP4K is cited for the isolator family | Exact gate-driver isolation rating, working voltage, CMTI, isolated supply and system insulation coordination | No barrier or supply rating approved |

**Required evidence to select a driver:** exact orderable MPN and datasheet revision; input/output truth tables; recommended application schematic; supply and UVLO limits; output stage source/sink limits; DESAT/OCP/soft-shutdown behavior; fault output electrical type and timing; propagation/skew over operating conditions; short-circuit withstand and thermal constraints; isolation/CMTI/working-voltage ratings; package drawing and land pattern. Until then, keep all numeric timing/logic values tagged AEL_ASSUMPTION or TBD.

**Firmware boundary:** firmware may request disable, capture faults, latch a software state and request re-arm. It cannot replace the asynchronous hardware inhibit or prove the external latch cleared. GPIO13 clear-request does not prove reset completion. The current state machine and host tests are functional-policy evidence only, not hardware safety timing or fault-energy certification.

### 7.2 CTRL-03 AMC1300B phase-current reference contract

The device-pin map and cited TI AMC1300 Rev.D SBAS895D source are not a completed phase-shunt topology. The following distinctions are mandatory:

1. Each U/V/W channel has a separate field-side VDD1/GND1 domain and an MCU-side VDD2/GND2 domain. Do not share a floating field return between phases unless a selected topology and common-mode analysis explicitly prove that relationship.
2. The four-terminal shunt's two force terminals carry phase current. The two Kelvin sense terminals are a separate low-current measurement pair; route them as a differential pair to INP/INN. Do not treat the force-current copper drop as part of the measured shunt voltage.
3. TI's AMC1300 family input requirement states that either INP or INN must have a DC current path to GND1. The exact connection must be resolved from the selected AMC1300B suffix/revision, shunt placement and phase common-mode. This requirement is **not** permission to bond GND1 to MCU AGND, DC-link negative, another phase return, or PE.
4. Low-side, inline and other phase-referenced placements remain distinct candidates. For each, document which shunt terminal is the reference-side terminal, which input has the required DC path, the resulting input common-mode, switching-node transient and isolation stress. No placement is selected here.
5. Preserve separate output differential measurement OUTP/OUTN, MCU-side reference and downstream OPA320 difference-stage. The illustrative gain/bias calculation is not a resistor network selection or ADC range confirmation.

Acceptance evidence per phase: exact shunt orderable part and terminal drawing; force/Kelvin pin assignment; exact amplifier suffix and datasheet revision; field supply/reference source; INP/INN common-mode/DC-path analysis; isolation/working-voltage/CMTI; differential output and OPA320 input/output headroom; ADC acquisition/settling; thermal/pulse/overload analysis. Until complete, U/V/W phase reference and grounding remain BLOCKED and existing grounding gates are unchanged.

### 7.3 CTRL-03 AMC1311B divider and shutdown contract

- AMC1311B DWV pin mapping identifies VDD1/IN/SHTDN/GND1 on the bus-side domain and GND2/OUTN/OUTP/VDD2 on the MCU-side domain. The 2-V input range applies at IN, not across the DC link.
- The cited TI AMC1311x Rev.C SBAS786C source is the device-family reference. Verify exact suffix, pin function, absolute maximum, recommended operating conditions and transfer characteristics before any production calculation.
- SHTDN is active HIGH with an internal pull-up (100-kΩ typical in the current pin-source note). An open/floating pin therefore cannot be treated as an enabled measurement state. Keep the shutdown/default policy and control reference to GND1 explicit; do not silently mark SHTDN NC.
- Keep existing 1P220 380-V nominal / 420-V provisional-trip and 3P380 650-V nominal / 700-V provisional-trip examples as AEL_ASSUMPTION only. Existing divider ratios 0.004737 and 0.002769 remain MODEL_DERIVED 90%-of-2-V-input examples, not released resistor ratios or LS ratings.
- For a future divider, calculate from the maximum continuous bus plus defined transient/fault envelope, not nominal voltage alone. Record R_TOP total and per-resistor split, R_BOTTOM, input current, per-element voltage/power/pulse energy, tolerance/TCR drift, amplifier input loading, open/short behavior, creepage/clearance, working voltage, surge protection and calibration uncertainty. No numerical resistor or divider change is made in Session 150.
- HV negative/GND1 must not be tied to MCU AGND/GND2. The field-side supply/reference and isolation coordination remain independent gates.

### 7.4 Source/evidence boundary

The only directly cited source families in this design note are TI ISO774x Rev.K SLLSEP4K, AMC1300 Rev.D SBAS895D, OPA320 Rev.F SBOS513F and AMC1311x Rev.C SBAS786C. These source citations do not imply the exact gate driver, shunt, amplifier suffix, isolated supply, divider or PCB insulation system is selected. Repository/source evidence is L1/L2; no L3/L4 host rendering or physical validation is claimed.


## Session 151 — native CTRL-02/03 source-contract reconciliation (2026-12-14)

Native child-sheet blobs at start HEAD: CTRL-02 `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`; CTRL-03 `587145e424de7bc4075516bf0af03cb3151755d8`. CTRL-02 physical ISO7741F DW-16 pin labels and enable domains are present; external gate-driver behavior and safe-off proof remain BLOCKED. CTRL-03 physical AMC1300B/AMC1311B and OPA320 pin labels are present. However, the AMC1300B GND1 pin is mapped to the standalone `GND_FIELD_AFE_TBD` net, while TI SBAS895D Rev.D §9.2.2 / §10 requires a separate GND1 trace to the outer lead on the INN side of each four-terminal shunt. The current contract does not identify that outer terminal. Treat this as a capture/source-contract gap, not an instruction to tie grounds. AMC1311B SHTDN pin 3 remains LOW to field-side GND1; no divider or reference topology is selected.

TI SLYT762 supports an evidence-based comparison: low-side shunts have near-zero common mode but only observe current while the low-side switch is ON and cannot detect phase-to-GND shorts; in-line shunts give continuous phase current and phase-to-phase/phase-to-GND short detection but require high common-mode capability/CMRR and typically isolation in AC-line-fed inverters. No placement selected. See TI SLYT762 and AMC1300 SBAS895D links in the source review register. No native CAD or validator edits.

## Session 152 — AEL-002 phase-current placement comparison (2026-12-14)

AEL-002 assumptions used for a bounded comparison only: 380-VDC 1P220 and 650-VDC 3P380 links (AEL_ASSUMPTION); 16-kHz PWM (AEL_ASSUMPTION; period 62.5 µs); 5-mΩ / 2-W four-terminal shunt placeholder (AEL_ASSUMPTION); current targets 13.5 Arms / 18 Arms are provisional model assumptions, not motor ratings. No motor phase peak/fault current, modulation range, minimum pulse, dead time, blanking, sample trigger or fault-response budget is signed off.

- **Low-side:** shunt is between a lower inverter switch and power return. TI SLYT762 Table 1 reports near-zero common mode, shoot-through observability, but indirect/discontinuous phase-current information only while the lower switch is ON; it cannot detect phase-to-GND shorts and does not support whole-PWM-period averaging for twice-per-PWM current-loop updates. At 16 kHz the PWM period is 62.5 µs, but the usable low-side measurement window is not equal to 62.5 µs; it depends on modulation, duty, dead time, minimum pulse, blanking and switching transients, all TBD. TI's low-cost argument assumes a non-isolated MCU connected to power GND; AEL currently uses AMC1300B isolation candidates, so that cost conclusion is not transferable without a revised architecture analysis.
- **In-line:** shunt is in series with the motor phase. TI SLYT762 reports direct continuous phase current, PWM-period averaging and phase-to-phase / phase-to-GND short observability, with high common-mode input and CMRR requirements; AC-line-fed inverters typically use isolation. Its Figure 2 illustrates 10 kV/µs common-mode transients as an example, not an AEL requirement. AEL's 380/650-V bus assumptions do not by themselves establish the actual phase common-mode waveform or CMTI margin. AMC1300B's 100-kV/µs minimum CMTI is a device isolation transient rating, not a substitute for verifying shunt terminal voltage, amplifier input conditions, layout and system isolation.
- **Current capture:** the native RSH_U/V/W logical symbol is drawn as a phase-series PHASE_IN/PHASE_OUT placeholder and therefore resembles an inline measurement abstraction; it does not establish actual inverter-to-motor position because the power-stage topology and terminal references are not present. No low-side shunt is captured. No topology is selected.

Open comparison criteria: current reconstruction windows and PWM synchronization; actual common-mode range and dv/dt at the device pins; short-circuit observability and independent protection; field-side supply/reference and isolation boundary; shunt continuous/pulse energy/TCR/thermal impedance; ADC acquisition and OPA320 settling; motor current/overload/fault envelope. Source: TI SLYT762, Table 1 and Figures 1–2, https://www.ti.com/lit/an/slyt762/slyt762.pdf. TI AMC1300 SBAS895D Rev.D §10/Fig.10-1 governs the distinct GND1-to-INN-side outer-terminal trace: https://www.ti.com/lit/ds/symlink/amc1300.pdf. No topology or component value selected.
## Session 153 — current-sense timing, reference and protection boundaries (2026-12-14)

The Session 152 low-side versus in-line comparison is retained and separated into independent design gates:
1. **Sampling window:** low-side current is visible only while the lower switch is ON. At the AEL_ASSUMPTION 16-kHz PWM rate the full period is 62.5 µs, but the valid interval depends on modulation, duty, dead time, minimum pulse, blanking and transient recovery. Do not assign the full period as the sample window. In-line sensing provides continuous phase-current observability across the PWM cycle, subject to analog settling/recovery.
2. **Input common mode vs CMTI:** AMC1300B normal operating common-mode range and its 100-kV/µs minimum CMTI are different specifications. The latter is not an input voltage range, an AEL dv/dt target, or a system insulation rating. Evaluate actual INP/INN/GND1 voltages and transient waveform independently.
3. **Fault observability vs protection:** TI SLYT762 lists low-side shoot-through observability but no phase-to-GND short detection; in-line sensing can observe phase-to-phase and phase-to-GND shorts. These statements do not prove an independent fast protection path. AMC1300B's 3-µs maximum signal-delay condition (50%-input to 90%-output) is only one analog-chain datum. Exact comparator, trip routing, latch, gate-driver shutdown, total latency and switch SCWT remain unresolved.
4. **Shunt thermal/pulse/TCR:** the 5-mΩ/2-W placeholder supports arithmetic only (13.5 Arms → 0.911 W; 18 Arms → 1.62 W; 20 Arms → 2 W ideal). It provides no pulse-energy, overload, thermal impedance, TCR, tolerance, mounting or derating evidence. No 50-A continuous rating is implied.
5. **ADC acquisition/settling:** AMC1300 differential output, OPA320 conversion/filter, source impedance, ADC acquisition aperture, SOC scheduling and sample placement must be budgeted as a cascade. The PWM period is not the ADC acquisition interval. SPRUIW9C Rev.C Ch16 remains OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.

No low-side/in-line/DC-link topology, shunt MPN, ground tie, filter, ADC setting or protection circuit is selected. Exact gate-driver MPN remains BLOCKED; ISO7741F is an isolator only. No native CAD or firmware changes.



## Session 154 — symbolic current-sense timing/error budget

The new Academy worksheet `docs/academy/15D-current-sense-timing-and-error-budget.md` provides a parameterized model for low-side valid sample window, in-line transient exclusion, shunt conversion/loss/pulse energy, TCR, AFE settling, ADC acquisition and independent protection latency. Every missing AEL input remains TBD; no motor-current envelope, modulation, dead time, blanking, ADC timing or protection latency is invented. 16 kHz / 62.5 µs and 5 mΩ / 2 W remain labelled AEL_ASSUMPTION only.

The strict netlist validator's present logical mapping is recorded separately from the physical GND1 contract: AMC1300B pin 4 remains on GND_FIELD_AFE_TBD in the logical contract; no proof exists that this is the INN-side outer shunt lead. No net, validator, schematic, PCB, BOM, ground or firmware changes.



## 7. Capture-evidence clarification — hardwired fault latch is not yet implemented

The CTRL-02 paragraph above describing a hardwired inhibit is the required architecture target, not a statement that the current native KiCad capture already contains that circuit.

At the current reviewed capture:
- The root control-board sheet contains the MCU and CTRL-02 hierarchical sheet; GPIO10–13 gate-enable/fault/clear labels remain `AEL_ASSUMPTION`.
- The CTRL-02 child contains U201–U203 ISO7741F-class candidates, R201 (10-kΩ gate-enable pull-down candidate), and signal labels. It does not contain a separately instantiated fault latch, set-dominant latch logic, latch-state feedback, clear interlock, or independent gate-driver inhibit element.
- `TRIP_LATCH_CLEAR_ISO` is only a request net label. It does not prove a physical latch or accepted clear. R201 does not establish safe behavior across all isolator/driver supply-loss cases.

Accordingly, **hardwired independent fault latch/inhibit = REQUIRED ARCHITECTURE / NOT CAPTURED / NOT VERIFIED**. Gate-driver fault output type/polarity, default state, isolator supply-loss behavior, clear authorization, and MCU Trip routing remain OPEN. Do not claim the present schematic provides hardware fault-latch protection or safe re-arm. No circuit or firmware implementation is authorized by this clarification.
