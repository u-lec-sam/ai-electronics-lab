# AEL-002 CTRL-03 ADC 정착 및 저항비 최악조건 분석

**문서 ID:** AEL2-CTRL03-ADC-002 Rev.A0  
**기준 HEAD:** 2b550f8a9afe4801f60c266b05f21c5724c5f5dc  
**상태:** 데이터시트 기반 모델·계산 / 부품·값 승인 전  
**안전:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. 목적과 결론

이 문서는 native CTRL-03의 AMC1300B → OPA320 차동 출력 → F280039C ADC 경로에 대해 두 가지 미완성 검증을 분리한다.

1. ADC 샘플 커패시터의 채널 간 전압 변화와 획득 구간 정착.
2. 네 저항 차동 증폭기의 저항비 오차가 AMC1300B 출력 공통모드를 ADC 오차로 바꾸는 양.

**결론:** 기존 R301–R304=100 Ω, C301–C304=1 nF placeholder는 그대로 둔다. 실제 ACQPS, ADC 핀, CMPSS mux 상태, resistor tolerance grade, RC 목표 대역폭, shunt 정격은 아직 확정하지 않는다. 계산 결과는 설계 검토용 MODEL_DERIVED이며 실제 정확도 보증이 아니다.

## 2. 추적된 입력과 출처

| 항목 | 근거 | 이 문서에서 쓰는 값 |
|---|---|---|
| ADC 해상도 / 입력 범위 | TI SPRSP61C Rev.C §6.13.3.2.1, p.127 | 12-bit, internal 3.3-V range 0–3.3 V |
| 75 ns 최소 sample window | 같은 문서 p.127 | source impedance ≤50 Ω 조건 및 ≥1 ADCCLK 조건 |
| ADC 내부 모델 | 같은 문서 Table 6-13, p.129 | 3.3-V internal-reference mode: RON=860 Ω, CH=7.5 pF, nominal RS=50 Ω |
| ADC pin capacitance | 같은 문서 Table 6-14, p.129 | pin 및 comparator mux 상태에 따라 CP=3.3–11.6 pF |
| 정착 기준 | TI SPRACT6A Rev.A §1.1, p.3 및 §2 | 일반적으로 S+H capacitor를 acquisition window 내 0.5 LSB까지 정착 |
| OPA320 출력 안정성 | TI SBOS513F Rev.F §7.3.8, p.19 | capacitive load, output impedance, noise gain, 회로 구성 및 부하가 안정도에 영향 |
| native 회로 placeholder | CTRL-03 schematic, R301–R304/C301–C304 | 100 Ω / 1 nF, 모두 AEL_ASSUMPTION |

## 3. ADC 입력 모델과 pin capacitance

F28003x ADC 입력은 단순한 고정 저항 입력이 아니다. 샘플 스위치의 ON 저항 RON, 내부 샘플 커패시터 CH, 핀 기생 커패시턴스 CP, 외부 필터, 증폭기 출력 임피던스가 함께 작용한다.

3.3-V internal-reference mode에서 TI가 제시한 값은 RON=860 Ω, CH=7.5 pF, nominal source impedance RS=50 Ω이다. 100-pin PZ 패키지의 CP 예시는 다음과 같다.

| ADC 채널 그룹 | CMPSS comparator disabled | CMPSS comparator enabled |
|---|---:|---:|
| A0/B15/C15/DACA_OUT | 9.1 pF | 11.6 pF |
| A1/B7/DACB_OUT | 7.4 pF | 9.9 pF |
| A2/B6/C9 | 4.1 pF | 6.6 pF |
| A3 | 3.3 pF | 5.8 pF |

따라서 실제 IA/IB/IC/VBUS 핀과 comparator mux 상태가 결정되지 않은 현재에는 CP를 하나의 숫자로 고정할 수 없다. ADC 입력 과전압은 CMPSS mux 및 이후 변환에 영향을 줄 수 있으므로, 보호 클램프/입력 제한도 pin-level로 별도 검토해야 한다.

## 4. 채널 전환 charge-sharing의 1차 근사

외부 ADC capacitor를 CF=1 nF placeholder, 내부 sample capacitor를 CH=7.5 pF로 놓는다. 채널 변경 시 sample capacitor가 이전 채널의 전압을 유지한다고 가정한 단순 charge-sharing 초기값은 다음과 같다.

- Cnode = CF + CP
- 초기 오차 크기: ΔV0 = ΔVstep × CH / (Cnode + CH)

ΔVstep=3.3 V full-scale step, CP=3.3–11.6 pF를 넣으면:
- 초기 ADC 입력 노드 교란: 약 24.29–24.49 mV
- 3.3-V / 4096 = 0.8057 mV/LSB 기준: 약 30.1–30.4 LSB

이는 ADC sample capacitor가 이전 채널 전압을 갖는 경우의 단순화된 초기 charge-sharing 추정이다. TI SPRACT6A는 ADC 구조에 따라 sample capacitor의 시작 전압이 이전 채널에 가까울 수도 있고 방전 상태일 수도 있음을 설명한다. 그러므로 실제 F28003x의 초기 상태를 확인하기 전에는 이 가정을 사실로 단정하지 말고 두 초기조건을 모델링한다.

두 커패시터 사이의 등가 정전용량을 Ceq=CH×Cnode/(CH+Cnode)로 두고, Rsource=100 Ω placeholder와 RON=860 Ω만 직렬 경로에 둔 이상화 모델에서는:
- Ceq ≈ 7.444 pF
- τ ≈ (100+860) Ω × Ceq ≈ 7.15 ns
- ΔV0에서 0.5 LSB 이내로 감소하는 이상화 시간은 약 29.3 ns

**이 29.3 ns는 ACQPS 제안값이 아니다.** OPA320의 유한 대역폭·출력 임피던스, 출력 전류, 실제 capacitor ESR/공차/전압계수, PCB 기생성분, ADC pin mux, input protection, 채널 시퀀스 및 sampling aperture를 제외한 2-capacitor 근사다. TI가 명시한 75 ns 최소 sample window는 RS≤50 Ω에서만 적용되며, 현재 100 Ω 직렬 placeholder만으로 그 조건을 충족하지 않는다. 실제 ACQPS는 TBD로 유지한다.

## 5. OPA320 및 외부 필터 결합

현재 100 Ω × 1 nF의 단순 1차 pole은 fc=1/(2πRC)=1.592 MHz다. 별도 문서의 초기 100–200 kHz anti-alias 가정과는 8–16배 차이가 난다. 이 숫자는 현재 placeholder의 산술 결과이지, 필터 목표를 충족했다는 뜻이 아니다.

OPA320 데이터시트는 capacitive load의 pole이 출력 임피던스 및 feedback loop와 결합해 phase margin을 줄일 수 있으며, 안정성은 noise gain·회로 구성·부하에 달려 있다고 설명한다. 현재 1 nF는 OPA 출력에서 100 Ω을 거쳐 ADC 노드에 위치하지만, 이 사실만으로 안정성이나 settling을 보증하지 않는다.

완전 모델에는 OPA320 open-loop/macromodel, noise gain 및 실제 supply, 출력 임피던스, 100 Ω series element, 1 nF shunt capacitor와 실제 capacitor parasitics, ADC RON/CH/CP 및 채널 간 full-scale step, 실제 SYSCLK/ADCCLK/ACQPS/SOC trigger/PWM quiet window, 반복 동일 채널과 다중 채널 scan의 서로 다른 초기조건, source/filter/ADC settling, phase delay, noise attenuation 및 amplifier recovery를 포함한다.

## 6. 네 저항 차동 증폭기의 ratio corner

현재 네트워크 후보는 10 kΩ과 6.98 kΩ의 두 쌍이며, nominal ratio k=6.98/10=0.698이다. 네 저항의 개별 절대 공차가 각각 ±t이고 서로 독립적이라고 가정하면, 한 저항비의 최악 범위는:
- rmin = k(1−t)/(1+t)
- rmax = k(1+t)/(1−t)

두 ratio가 서로 반대 방향의 최악 코너에 놓일 때, 이상적 차동 증폭기 common-mode coefficient의 최악 절대값은:
- A_CM,max = (rmax−rmin)/(1+rmin)
- A_D ≈ k = 0.698
- Network CMRR ≈ 20 log10(A_D/A_CM,max)

아래는 resistor tolerance를 선택했다는 뜻이 아닌 민감도 비교다. 각 resistor의 독립 tolerance 가정이며 matched network의 ratio tracking specification을 대신하지 않는다.

| 각 저항 독립 공차 가정 | A_CM,max | 이상적 network CMRR | VCM=1.49 V일 때 출력 공통모드 오차 |
|---:|---:|---:|---:|
| ±0.1% | 0.001646 | 약 52.55 dB | 약 2.452 mV |
| ±0.5% | 0.008255 | 약 38.54 dB | 약 12.301 mV |
| ±1.0% | 0.016579 | 약 32.49 dB | 약 24.703 mV |
| ±2.0% | 0.033438 | 약 26.39 dB | 약 49.823 mV |

이 표는 이상적 op-amp 및 네 저항만을 포함한 독립 tolerance corner다. OPA320의 intrinsic CMRR, AMC1300B gain/offset error, 저항 TCR/ratio tracking, bias source error, ADC offset/gain/reference error, noise, temperature drift를 합산하지 않았다.

### 5 mΩ shunt placeholder에 대한 조건부 환산

AMC1300B nominal gain 8.2, OPA difference gain 0.698, VCM=1.49 V, shunt=5 mΩ를 모두 임시 입력으로 두면 shunt-equivalent current error = A_CM,max × VCM / (0.698 × 8.2 × 5 mΩ)이다.
- ±0.1% 독립 저항 공차 가정: 약 0.086 A
- ±0.5% 독립 저항 공차 가정: 약 0.430 A
- ±1.0% 독립 저항 공차 가정: 약 0.863 A
- ±2.0% 독립 저항 공차 가정: 약 1.741 A

이는 **실제 회로 정확도 예측이 아니다.** 5 mΩ은 승인된 shunt MPN/정격이 아니고, AMC1300B의 공통모드 범위와 OPA 입력 범위/전원·출력 headroom, bias source, resistor network 온도 추적성도 아직 확인되지 않았다. 이 계산의 목적은 독립 resistor tolerance를 무심코 선택하면 공통모드 오차가 전류 오차로 크게 변환될 수 있음을 보여주는 것이다.

## 7. 설계 진행 전 필요한 증거

- IA/IB/IC/VBUS exact ADC pin mapping과 각 pin의 CP 및 CMPSS mux state.
- ADC reference mode, SYSCLK, ADCCLK, SOC sequencing 및 실제 ACQPS.
- OPA320 실제 supply/부하/macromodel 및 안정도 분석.
- 저항 네트워크의 정확한 주문 가능 MPN, 절대 공차, ratio tolerance, ratio tracking/TCR.
- bias generator의 source impedance, noise, accuracy, startup/fault behavior.
- shunt MPN, tolerance/TCR, pulse/RMS rating, Kelvin geometry와 전류 범위.
- RC target bandwidth, anti-alias/noise spectrum, PWM switching transient 및 FOC phase budget.
- full-scale channel step과 repeated-sample의 transient simulation, 0.5-LSB 또는 system allocation 내 정착 증거.

**금지:** 임의 bias source, ADC pin, CMPSS mux, RC 값, resistor tolerance grade, shunt rating, ground tie 또는 PWR_FLAG를 추가하지 않는다. 모든 항목은 근거가 생길 때까지 TBD다.

## 8. 출처

1. TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev.C, §6.13.3.2.1–6.13.3.2.3, pp.127–130: https://www.ti.com/lit/ds/symlink/tms320f280039.pdf
2. TI, *ADC Input Circuit Evaluation for C2000 MCUs*, SPRACT6A Rev.A, §1.1 p.3 and §2 pp.6–12: https://www.ti.com/lit/an/spract6a/spract6a.pdf
3. TI, *OPAx320x Precision, 20-MHz...*, SBOS513F Rev.F, §7.3.8 p.19: https://www.ti.com/lit/ds/symlink/opa320.pdf
4. TI, *AMC1300 Precision, ±250-mV Input, Reinforced Isolated Amplifier*, SBAS895D Rev.D, Table 5 p.3 and §7.9: https://www.ti.com/lit/ds/symlink/amc1300.pdf

**분류:** 데이터시트 값은 DATASHEET_LIMIT / DATASHEET_NOMINAL, 위 계산은 MODEL_DERIVED, tolerance 및 5 mΩ 환산은 명시적 AEL_ASSUMPTION이다.


## 2026-12-07 exact-HEAD research addendum — full PZ pin/mux audit and transient-model boundary

### 1. Exact 100-pin PZ ADC pin and CMPSS cross-reference

Primary source: TI SPRSP61C Rev. C, Table 5-1 pp.16–19, Table 6-14 pp.129–130, Figure 6-37 p.116. The following is a package-pin cross-reference only. It does **not** allocate IA/IB/IC/VBUS, select a CMPSS instance, or establish any HPMXSEL/LPMXSEL register value.

| 100-PZ pin | ADC channel(s) / alternate function | CMPSS pin functions or analog-mux group | C_P pF, comparator disabled / enabled |
|---:|---|---|---:|
| 14 | A6 | CMPSS1 HP2 / LP2 | 3.2 / 5.7 |
| 15 | B2, C6 | CMPSS3 HP0 / LP0 | 3.9 / 6.4 |
| 16 | B3; VDAC | CMPSS3 HN0, HP3, LN0, LP3; VDAC alternate | 75 / 77.5 |
| 17 | A2, B6, C9 | CMPSS1 HP0 / LP0 | 4.1 / 6.6 |
| 18 | A3, B9, C7 | A3: CMPSS3 HP5 / LP5; B9/C7 are shown in the analog mux grouping | 3.3 / 5.8 |
| 19 | A14, B14, C4 | CMPSS3 HP4 / LP4 | 3.8 / 6.3 |
| 20 | A11, B10, C0 | CMPSS1 HN1, HP1, LN1, LP1 | **TBD — source label conflict below** |
| 21 | B12, C2 | CMPSS3 HN1, HP1, LN1, LP1 | 3.6 / 6.1 |
| 22 | A1, B7; DACB_OUT alternate | CMPSS1 HP4 / LP4 | 7.4 / 9.9 |
| 23 | A0, B15, C15; DACA_OUT alternate | CMPSS3 HP2 / LP2 | 9.1 / 11.6 |
| 28 | A12, C5 | A12: CMPSS2 HN1, HP1, LN1, LP1; C5 is also in the CMPSS2 analog mux group | A12 3.4 / 5.9; C5 3.6 / 6.1 |
| 29 | C1 | CMPSS4 HP2 / LP2 | 3.0 / 5.5 |
| 30 | B11 | CMPSS4 HP5 / LP5 | 3.0 / 5.5 |
| 31 | A7, C3 | CMPSS4 HN1, HP1, LN1, LP1 | 3.8 / 6.3 |
| 32 | B5 | CMPSS1 HP5 / LP5 | 3.5 / 6.0 |
| 35 | A5 | CMPSS2 HP5 / LP5 | 3.5 / 6.0 |
| 36 | A4, B8 | CMPSS2 HP0 / LP0 | 3.8 / 6.3 |
| 37 | A8 | CMPSS4 HP4 / LP4 | 4.1 / 6.6 |
| 38 | A9 | CMPSS2 HP2 / LP2 | 3.1 / 5.6 |
| 39 | B4, C8 | CMPSS4 HP0 / LP0 | 3.8 / 6.3 |
| 40 | A10, B1, C10 | CMPSS2 HN0, HP3, LN0, LP3 | 4.7 / 7.2 |
| 41 | B0, C11 | CMPSS2 HP4 / LP4 | 4.1 / 6.6 |
| 42 | C14 | CMPSS4 HN0, HP3, LN0, LP3 | 4.2 / 6.7 |

**Source discrepancy — do not silently normalize:** Table 5-1 pp.17–18 identifies the pin-20 group as A11/B10/C0, while Table 6-14 p.130 prints A11/B11/C0 with C_P = 4.0/6.5 pF. Table 5-1 separately identifies B11 at pin 30. Therefore the 4.0/6.5-pF row is **not** assigned to B10 or pin 20 in this design record. Keep pin-20 C_P unresolved pending TI errata/clarification or another authoritative source. This is a source-table alias conflict, not permission to choose a different pin.

Comparator-enabled C_P values are the datasheet's comparator-enabled condition; they do not by themselves specify which CMPSS high/low mux selector is programmed. The exact HPMXSEL/LPMXSEL field values, comparator instance, ADC module/channel, pin mux mode, and simultaneous ADC/CMPSS use remain TBD.

### 2. Acquisition-window semantics and bounded two-capacitor submodel

TI SPRSP61C Rev. C Table 6-18 defines t_SH = (ACQPS + 1) × SYSCLK period and notes that the sample capacitor is captured approximately 5 ns before the end of the S+H window. ACQPS is per SOC. The sample window must also be at least one ADCCLK cycle. No ACQPS is selected here.

For 3.3-V internal-reference mode, Table 6-13 gives R_ON = 860 Ω, C_H = 7.5 pF, and nominal source impedance R_S = 50 Ω; Table 6-14 supplies pin-dependent C_P. The 75-ns minimum in the ADC operating-conditions table is conditional on R_S ≤ 50 Ω. The current 100-Ω series-resistor placeholder alone exceeds that condition, before adding amplifier output impedance and interconnect. Thus 75 ns is not a valid default for this candidate network.

For transparent comparison only, the existing placeholder C_F = 1 nF, R_SER = 100 Ω, full-scale prior-channel step ΔV = 3.3 V, C_H = 7.5 pF, R_ON = 860 Ω, and PZ C_P values can be reduced to the following switched-capacitor submodel:

- Initial instantaneous charge-sharing disturbance: ΔV_0 = C_H × ΔV / (C_F + C_P + C_H).
- Equivalent capacitance during the simplified switch-closing transient: C_EQ = C_H × (C_F + C_P) / (C_F + C_P + C_H).
- First-order time constant: τ = (R_SER + R_ON) × C_EQ. This deliberately treats the amplifier as an ideal source behind the explicit 100-Ω placeholder; OPA320 closed-loop dynamics and frequency-dependent output impedance are not included.
- Illustrative 0.5-LSB threshold for a 3.3-V, 12-bit conversion: V_ERR = 3.3 / (2 × 4096) = 0.4028 mV.
- Simplified settling estimate: t_0.5LSB = τ × ln(ΔV_0 / V_ERR).

Across the sourced PZ C_P range 3.0–77.5 pF, this submodel gives ΔV_0 ≈ 24.49–22.81 mV, τ ≈ 7.147–7.150 ns, and t_0.5LSB ≈ 29.36–28.86 ns. These are MODEL_DERIVED estimates under a stated previous-channel initial condition, not measured results, not an ACQPS recommendation, and not a complete OPA320+ADC simulation. Channel sequence matters: TI SPRACT6A and SPRACV0A describe S+H charge memory and muxed-sample channel-step behavior; actual previous sample voltage and sequence must be represented in the eventual model.

### 3. OPA320 dynamic model requirements and current blocker

TI SBOS513F Rev. F specifies 20-MHz GBW, 10-V/µs slew rate, and unity-gain 2-V step settling of 0.25 µs to 0.1%, 0.32 µs to 0.01%, and 0.5 µs to 0.0015% under the datasheet test conditions. It lists 47° phase margin at 5-V supply and 50-pF capacitive load; the capacitive-load section says unity-gain stability with a pure capacitive load is approximately up to 1 nF, and shows 10–20-Ω series isolation as one technique to reduce overshoot/ringing. These values are not interchangeable with the present difference-amplifier configuration or the 100-Ω + 1-nF ADC network. TI's ADC-drive application section discusses ADC sampling rates up to 1 MSPS; F28003x datasheet maximum sample-rate entries reach 4 MSPS under specified clock conditions. No rate compatibility is inferred without the actual configured rate and full circuit model.

TI product page lists the OPAx320 PSpice Model Rev. G (SBOM437G). The model ZIP retrieval was attempted but was not accessible through the current download route; no model file was imported and no SPICE transient was run. Therefore the full OPA320 closed-loop + series network + F28003x R_ON/C_H/C_P switched-capacitor transient remains **not yet simulated**. The next engineering step is to obtain and inspect the official SBOM437G model through an accessible source, verify model revision/pin mapping, then simulate (a) startup/bias settling, (b) full-scale and small channel-to-channel steps in both polarities, (c) repeated same-channel sampling, (d) worst sourced C_P/comparator states, (e) OPA output recovery/current and phase-margin/load cases, and (f) 0.5-LSB/system-error settling against each candidate SOC window. Do not substitute a one-pole approximation for this full model.

### 4. Resistor-ratio tracking contract (not an MPN selection)

For the existing nominal ratio k = 6.98 kΩ / 10 kΩ = 0.698, define the two difference-amplifier ratios as a = R2/R1 and b = R4/R3. The ideal common-mode transfer coefficient is:

A_CM = (b − a) / (1 + b).

Thus the relevant matching requirement is the tracking error between the two ratios, not merely the individual absolute tolerance of four independent resistors. For small mismatch around a ≈ b ≈ k, A_CM ≈ (b − a)/(1 + k), and network CMRR is approximately 20 log10(A_D / |A_CM|) for the actual differential gain A_D. This is resistor-network CMRR only; OPA320 intrinsic CMRR, AMC1300B gain/offset, bias source, ADC reference/offset/gain, PCB leakage and temperature gradients remain separate error terms.

For a defined common-mode voltage ceiling V_CM,max and allocated output common-mode error V_ERR,CM,max, the symbolic acceptance condition is:

|b − a| ≤ V_ERR,CM,max × (1 + b) / V_CM,max.

Temperature tracking must also bound the difference between the two ratio TCRs; to first order, ratio drift is proportional to k × (TCR_b − TCR_a) × ΔT. No numeric error budget, ratio tolerance, ratio-TCR limit, resistor MPN, shunt, or VBUS divider is approved. Keep them TBD until the system common-mode range, current accuracy budget, temperature range, source impedance and exact part data are known.

### 5. Exact schematic and CI evidence at parent HEAD

At parent SHA 26dc11823ede7e01cd2f5053d1c65bd4f2d3c107, the exact-head Push and PR CI runs both completed successfully: Push 47726637564 (9/9 jobs) and PR 47726643564 (9/9 jobs). The Push KiCad 9.0.8 artifact is ID 16019039906, ZIP SHA-256 57a3105786e3a49dd52e35e40753428ec67dc13c628050ae4b26c52bb825a915. It contains 3 sheets / 59 components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 geometry violations / 40 unconnected pads / 0 footprint errors. The four native CAD blobs were re-fetched at this HEAD and are unchanged: root schematic e5e20988baa8b3299ce3f2c768c663b5d2c270a5, CTRL-02 866e2fe0af6741bea2ddefd99115b23367d1c1bb, CTRL-03 6f7abf612f607ce4e3a7a677f1550e196cdf900b, PCB 829e1ad6262d2393179ed3f40c51d44f942d8375. The artifact's C11 library-refresh disposable-copy comparison remains inconclusive (mismatch 0→1); original board/library hashes are unchanged. No native CAD file was modified.

### 6. Safety truth table cross-check retained

TI ISO774x Rev. K Table 7-2 p.29 confirms: with VCCI/VCCO powered and EN high/open, normal input logic is transferred; an open INx selects the F-suffix default LOW; VCCI unpowered with VCCO powered and EN high/open selects default LOW; EN low forces output Z (high impedance); VCCO unpowered makes output undetermined. A strongly driven input can weakly power a floating VCC through the protection diode and cause an undetermined output. This is an isolator logic truth table, not a complete gate-driver safe-off proof. Current EN1/EN2 LOW therefore means Hi-Z, not guaranteed LOW. Gate-driver MPN/input default, independent hardware disable, output-side supply/UVLO, gate discharge behavior, fault polarity, trip path and total shutdown latency all remain TBD.

**No schematic/PCB changes, no new nets, values, grounds, flags, pull-ups/down, bias source, or footprints were made. NO-CHARGE. NO STACK / NO POWER.**


## 2026-12-07 addendum — authoritative PZ pin-20 cross-check and Rev.E silicon errata

### A. Pin 20 alias: package mapping is corroborated; C_P remains unresolved

Three official TI references corroborate the physical ADC pin mapping:
1. SPRSP61C Rev.C Table 5-2 p.37 lists ADCINB10 at 100-PZ pin 20 and ADCINB11 at pin 30; C0 is also pin 20.
2. SPRR444A, LAUNCHXL-F280039C schematic p.4, routes ADCINA11/B10/C0 through R22 to MCU_A11/B10/C0 and separately routes ADCINB11 through R85.
3. SPRSP61C Rev.C Figure 6-37 p.116 lists A11/B10/C0 in the CMPSS1 analog input mux group and B11 in the CMPSS4 group.

Thus B10=pin 20 and B11=pin 30 are corroborated. The remaining conflict is narrower: SPRSP61C Table 6-14 p.130 prints the parasitic-capacitance row as A11/B11/C0 (4.0 pF comparator disabled / 6.5 pF enabled), while Table 5-2 and Figure 6-37 identify pin 20 as A11/B10/C0 and pin 30 as B11. The separate Table 6-14 B11 row lists 3.0/5.5 pF. Do not decide whether the 4.0/6.5-pF row is intended for B10 or another alias. Keep C_P for B10/pin 20 TBD until corrected authoritative clarification. Pin mapping is corroborated; capacitance assignment is not.

### B. Newly reviewed silicon errata: ADC/CMPSS interaction is safety-relevant

Primary source: TI SPRZ496E Rev.E, TMS320F28003x Real-Time MCUs Silicon Errata, revised Aug. 2026, silicon revision 0.

- §3.2, CMPSS AGPIO/ADC sampling advisory, pp.18–19: AGPIO has an extra 53-Ω series switch and a low-capacitance node shared by ADC and CMPSS. Sampling can disturb the node based on prior ADC S+H voltage and cause a false CMPSS event up to 50 ns.
- Listed mitigation options: choose an AIO pin when ADC and CMPSS both use the signal; configure CMPSS digital filter to at least 50 ns; or precondition ADC S+H with a polarity-aware dummy conversion. These are alternatives, not selected settings. Do not invent a dummy source or filter.
- §3.2, CMPSS COMPxLATCH clear advisory, pp.17–18: LATENCY = 1 + (1 × FILTER_PRESCALE) + (FILTER_THRESH × FILTER_PRESCALE) CMPSS module clock cycles. Clearing while the digital-filter output remains 1 can set it again on the next clock. Confirm filter output is 0 before clearing; for PWMSYNC clear, trip condition must have cleared at least LATENCY cycles before sync.
- §3.2, ADC fractional divider advisory, p.12: fractional ADCCTL2.PRESCALE settings such as SYSCLK/1.5 and /2.5 degrade ADC performance; even divider encodings produce integer ratios. No ADCCLK or PRESCALE selected.
- §3.2, ADC DMA stale-result advisory, p.12: stale DMA reads are possible only with the documented combination of late interrupt, PRESCALE > 2, DMA trigger from ADCINT, immediate ADCRESULT read, and idle DMA. Keep as future firmware/trigger review item.
- §3.2 ePWM advisories, pp.22–23: active trip transition near blanking-window end can cause output glitch; first three ePWM cycles after blanking-window start are not blanked; one-shot/CBC asynchronous forced-trip behavior has a configuration caveat. Include these in future CTRL-02 trip-latency/blanking proof. Current path is not proven safe.

### C. Official OPAx320 model and ratio tracking

TI's official OPA320 product page lists OPAx320 PSpice Model Rev.G, SBOM437G.ZIP (30 KB), linked at https://www.ti.com/lit/zip/SBOM437. The listing is authoritative, but the download endpoint returned an access error through the current retrieval route. No ZIP was obtained, inspected or imported; no OPA320 SPICE transient was run. Do not silently substitute Rev.F TINA or third-party models. Full closed-loop OPA320 + ADC switched-capacitor transient remains blocked on acquiring the official Rev.G file.

Schematic placeholders repeat pairs R311/R313/R321/R323/R331/R333/R341/R343 = 10 kΩ and R312/R314/R322/R324/R332/R334/R342/R344 = 6.98 kΩ, all marked AEL_ASSUMPTION. Define a=R_lower/R_upper and b=R_feedback/R_reference; A_CM=(b−a)/(1+b). Around a=b=k=0.698, normalized ratio tracking error ε=(b−a)/k gives |A_CM|≈k|ε|/(1+k). With ideal differential gain A_D=k, network-only CMRR≈20log10((1+k)/|ε|). Sensitivity examples only (not tolerance grades or targets): 1 ppm→124.6 dB; 100 ppm→84.6 dB; 1000 ppm→64.6 dB. Excludes amplifier CMRR, AMC1300B gain/offset, bias, ADC reference/offset/gain, thermal gradients and PCB leakage. No MPN, tolerance or TCR selected.

No CAD changes. Pin mux, simultaneous ADC/CMPSS use, filter, SOC order, ACQPS, ADCCLK divider, bias, resistor MPN/tolerance/TCR, shunt, VBUS divider and safety values remain TBD. NO-CHARGE. NO STACK / NO POWER.


## 2026-12-07 — ratio tracking sensitivity and model retrieval recheck

For nominal ratio k = 0.698, define normalized pair-to-pair tracking error ε = (b − a)/k. With the ideal four-resistor difference network, A_CM ≈ k|ε|/(1+k) and network-only CMRR ≈ 20log10((1+k)/|ε|). Sensitivity (not a component tolerance or system requirement):

| |ε| | Ideal network-only CMRR |
|---:|---:|
| 1 ppm | 124.6 dB |
| 10 ppm | 104.6 dB |
| 100 ppm | 84.6 dB |
| 1,000 ppm | 64.6 dB |

To first order, ratio tracking drift is proportional to the difference between the two ratio TCRs and temperature excursion: ε_T ≈ ΔTCR_ratio × ΔT. For illustration only, 1 ppm/°C over 100°C corresponds to 100 ppm ratio drift and approximately 84.6 dB ideal network-only CMRR; this is not a selected TCR or temperature requirement. OPA320 intrinsic CMRR, AMC1300B gain/offset, bias, ADC reference/offset/gain, thermal gradients, leakage and PCB parasitics remain separate terms. No resistor MPN, tolerance, ratio-tracking grade or TCR is selected.

The official TI product listing still identifies OPAx320 PSpice Rev.G as SBOM437G.ZIP (30 KB). On 2026-12-07, both the official TI download route and the current retrieval tools returned access errors. No model file was acquired, inspected or imported. No full OPA320 + F28003x ADC switched-capacitor transient is claimed; do not substitute Rev.F TINA or third-party models.
