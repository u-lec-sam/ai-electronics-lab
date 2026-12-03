# AEL-002 CTRL-02 / CTRL-03 회로 설계 기준 및 검증 계약

**문서 ID:** AEL2-CTRL-IF-002/003 Rev.A0  
**상태:** 상세 회로 설계 입력 / KiCad native capture 대기  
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
5. Fault return: nFAULT_ISO 및 nDESAT/OCP_ISO 후보를 ePWM Trip Zone async input과 GPIO 진단으로 분기한다. 출력 타입과 active polarity는 driver 선정 후 고정한다.
6. Hardwired inhibit: fault latch와 gate-driver disable 경로는 PWM firmware와 독립적으로 gate drive를 차단한다. MCU는 진단·재무장 요청만 수행한다. reset alone은 fault latch를 지우지 않는다.
7. MCU-side/isolator-side PWM, GATE_EN, fault return에 testpoint를 둔다. 이는 전력 도메인 접근이나 통전 허가가 아니다.

### 2.2 논리 계약

| Signal | 방향 | Active state | Reset/default | 처리 |
|---|---|---|---|---|
| PWM_UH/UL, VH/VL, WH/WL | MCU→isolator | PWM waveform | gate disabled, output-low candidate | ePWM complementary pair |
| GATE_EN | MCU→isolator | High=request enable | output-side pull-down | 모든 self-check 후 enable |
| nFAULT | gate interface→MCU | Low=fault candidate | pull-up only if open-drain | async Trip Zone + latch |
| nDESAT/OCP | gate interface→MCU | Low=severe fault candidate | fail-safe by selected driver | independent inhibit |
| TRIP_LATCH_CLEAR | MCU→fault logic | pulse/request | inactive | fault source inactive일 때만 허용 |

미확정: gate-driver part, isolated supply voltage, logic thresholds, fault polarity/type, pulse width, propagation delay, CMTI, isolation working voltage, creepage/clearance, connector pinout.

### 2.3 시간 예산

- 16 kHz PWM period = 1/16,000 = 62.5 µs; 8–20 kHz는 125–50 µs.
- isolator + driver + logic + channel skew 합계의 초기 목표를 ≤1.0 µs로 둔다(AEL_ASSUMPTION). dead-time은 선택된 소자/driver의 worst-case turn-off/on delay와 온도 편차로 별도 계산한다.
- channel-to-channel skew ≤25 ns는 provisional target이지 isolator 보증값이 아니다.
- fault response는 detect + isolation + Trip Zone + gate disable의 worst-case 합으로 계산한다. ≤2 µs는 study target일 뿐이며 switch short-circuit withstand와 대조해야 한다.

### 2.4 Firmware mapping

- hal_pwm.c: ePWM timebase, complementary outputs, dead-band, shadow load, safe startup.
- fault_trip.c: Trip Zone one-shot/cycle-by-cycle, fault capture, set-dominant latch, reset/re-arm.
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
- fault_trip.c: comparator/Trip Zone route. ADC는 feedback/supervision이며 short-circuit protection의 유일 경로가 아니다.
- Host tests: gain/offset, ADC saturation, invalid sample, phase permutation, divider variant mismatch, threshold hysteresis, fault latch.

## 4. KiCad native capture tranche

- CTRL-02_PWM_TRIP.kicad_sch: U2/U3/U4 isolator candidates, pull defaults, testpoints, fault latch/clear, interface labels. Connector pin numbers는 계약 전 부여하지 않는다.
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
- Clear request: GPIO13 through U203 to the independent fault-latch clear path. A GPIO write is not confirmation that the external latch reset.
- Arm evidence: CTRL-03 phase-current, bus-voltage and temperature AFE outputs plus CTRL-01 eQEP feedback. Require freshness, range and sensor plausibility; exact thresholds remain TBD.
- Diagnostics: verify analog reference, AFE-side supply, sensor open/short behavior and fault returns before READY_DISABLED.

The runtime core deliberately does not invent ADC scaling, bus thresholds, current limits, temperature limits or encoder standards. Existing 5-mΩ/2-W shunt, 100-Ω/1-nF ADC filter and composite AFE values remain assumptions/candidates pending selected-part datasheets and acquisition/thermal calculations.
