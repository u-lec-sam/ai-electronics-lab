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
