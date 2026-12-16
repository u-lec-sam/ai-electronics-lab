# AEL-002 CTRL-03 ADC 필터 설계공간 및 샘플 메모리 트레이드오프

**문서 ID:** AEL2-CTRL03-ADC-003 Rev.A0  
**상태:** 계산 기반 설계공간 검토 / 값·부품 승인 전  
**범위:** AMC1300B → OPA320 → F280039C ADC 후보 경로  
**안전:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. 핵심 결론

현재 native CTRL-03의 100 Ω / 1 nF는 단순 RC pole이 약 **1.592 MHz**다. 별도 초기 anti-alias 설계 가정인 100–200 kHz와 일치하지 않는다. 100 Ω을 고정한 단순 산술상 100–200 kHz pole에는 약 **7.96–15.9 nF**가 필요하다.

그러나 C를 키우면 ADC 샘플 커패시터의 이전 채널 메모리 교란은 감소하는 반면, 신호 경로의 RC step settling과 대역폭/위상 지연이 악화된다. OPA320의 capacitive-load 안정성, ADC SOC 순서, PWM aperture 및 current-loop phase budget도 함께 검증해야 한다.

**결정:** schematic의 100 Ω / 1 nF를 바꾸지 않는다. 8.2/10/15 nF는 설계공간 계산용 후보일 뿐 BOM/회로 승인값이 아니다. ADC 핀, C_P, ACQPS, OPA 모델, bias, PWM sampling window가 닫히기 전에는 확정하지 않는다.

## 2. 입력 근거 및 적용 범위

기존 AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md의 공식 TI 근거를 이어받는다.

- TI SPRSP61C Rev.C §6.13.3.2.1 및 Tables 6-13/6-14: 12-bit 3.3-V ADC, 3.3-V internal-reference mode의 R_ON=860 Ω, C_H=7.5 pF, pin/mux 의존 C_P.
- TI SPRSP61C Rev.C Table 6-18: t_SH=(ACQPS+1)×SYSCLK period; SOC별 acquisition window.
- TI SPRACT6A Rev.A: ADC sample-and-hold 입력, channel-to-channel memory 및 정착 모델.
- TI SBOS513F Rev.F §7.3.8: OPA320 capacitive-load 안정성은 series isolation, noise gain, 회로 구성과 부하에 의존.

계산에 사용한 3.3 V full-scale step, 12-bit resolution, 100 Ω series resistor, 100–200 kHz target은 각각 모델 입력 또는 초기 AEL 설계 가정이다. 실제 운전조건이나 부품 보증값으로 승격하지 않는다.

## 3. 단순 RC pole 설계공간

단순 1차 근사: fc = 1 / (2π R C)

R=100 Ω일 때:

| C 후보 | 단순 pole | 해석 |
|---:|---:|---|
| 1 nF (현재 placeholder) | 1.592 MHz | 초기 100–200 kHz 가정과 불일치 |
| 8.2 nF | 194.1 kHz | 목표 상단 부근 |
| 10 nF | 159.2 kHz | 목표 범위 내부 |
| 15 nF | 106.1 kHz | 목표 하단 부근 |
| 100 nF | 15.9 kHz | 샘플 charge memory 감소용 비교점이나 목표 대역폭과 크게 다름 |

이 표는 op-amp 출력 임피던스, capacitor ESR/ESL, PCB parasitic, ADC switch 동작을 포함하지 않은 단순 pole이다. 실제 anti-alias 응답이나 OPA320 안정성을 입증하지 않는다.

## 4. ADC sample-memory 초기 charge-sharing 비교

이전 분석과 동일한 단순화 모델을 사용한다.

- Cnode = CF + CP
- ΔV0 = CH × ΔVstep / (CF + CP + CH)
- CH=7.5 pF, ΔVstep=3.3 V
- 기존 전체 sensitivity envelope 3.0–77.5 pF는 다양한 PZ 채널을 아우르는 범위다. Pin 20은 Table 6-10의 A11/B10/C0와 Table 6-14의 A11/B11/C0 alias가 충돌한다. B10을 선택하면 C_P는 TBD지만, 후보 ADC-C0 또는 ADC-A11은 Table 6-14에 명시되어 4.0 pF (CMPSS disabled) / 6.5 pF (CMPSS enabled)를 사용할 수 있다. 실제 후보 채널은 별도 AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md 참조.
- 12-bit 3.3-V ADC의 0.5 LSB는 3.3/(2×4096)=0.4028 mV.

| 외부 CF | 초기 ΔV0 범위(대략) | 0.5-LSB 기준 대비 |
|---:|---:|---|
| 1 nF | 22.8–24.5 mV | 약 56.6–60.8배 |
| 8.2 nF | 3.0 mV | 약 7.5배 |
| 10 nF | 2.47 mV | 약 6.1배 |
| 15 nF | 1.65 mV | 약 4.1배 |
| 100 nF | 0.247 mV | 약 0.61배 |

표의 ΔV0는 sample capacitor가 이전 채널 전압을 유지한 상태에서 채널을 바꾸는 조건의 이상적 초기 charge-sharing 근사다. 실제 F28003x의 acquisition 초기조건, OPA320 source recovery, ADC input mux, CP pin/mux, sampling sequence에 따라 결과가 달라진다. 100 nF 행도 실제 정착/정확도 통과를 의미하지 않는다.

## 5. 서로 다른 두 정착 문제를 분리

### 5.1 ADC 내부 sample capacitor의 순간 charge-sharing

기존 note의 2-capacitor submodel은 R_SER=100 Ω, R_ON=860 Ω, C_H=7.5 pF와 외부 CF/CP를 사용한다. 이 모델의 time constant는 대략 7.15 ns 부근이며, 초기 ΔV0가 작아질수록 0.5-LSB 이내까지 필요한 시간이 줄어든다.

이 근사는 amplifier를 이상적인 source 뒤의 100 Ω으로 취급한다. OPA320의 closed-loop bandwidth, output impedance, slew/recovery, 실제 load와 feedback network는 포함하지 않는다. ACQPS 선정이나 전체 ADC settling sign-off에 사용할 수 없다.

### 5.2 외부 R_SER–CF 필터의 신호 step settling

외부 단순 RC의 시간상수는 τ=R_SER×CF다. full-scale step이 0.5 LSB 이내로 줄어드는 이상적 1차 settling 시간은 t≈τ×ln(8192)=9.01τ다.

| C 후보 | τ | 이상적 full-scale → 0.5 LSB |
|---:|---:|---:|
| 1 nF | 0.10 µs | 0.90 µs |
| 8.2 nF | 0.82 µs | 7.39 µs |
| 10 nF | 1.00 µs | 9.01 µs |
| 15 nF | 1.50 µs | 13.52 µs |
| 100 nF | 10.0 µs | 90.1 µs |

이 step 응답은 ADC 내부 sample-memory의 7.15-ns 근사와 다른 현상이다. 큰 CF가 charge-sharing을 줄이더라도 외부 신호가 다음 sampling aperture까지 충분히 회복하지 못할 수 있다. 16 kHz PWM을 단지 설계 비교용으로 가정하면 주기는 62.5 µs지만, 실제 sampling instant와 quiet window는 정해지지 않았다. 이 표만으로 어느 후보가 적합하다고 판정하지 않는다.

## 6. ADC acquisition 조건과 설계 게이트

- TI가 제시한 75 ns 최소 sample window는 source impedance ≤50 Ω 조건이다. 현재 100 Ω series placeholder만으로 그 조건을 만족하지 않으므로 75 ns를 기본 ACQPS로 복사하지 않는다.
- 실제 t_SH=(ACQPS+1)×T_SYSCLK와 최소 1 ADCCLK 조건을 함께 확인한다.
- ADC-A0/B0/C0/A1은 source-backed 후보 채널이며 아직 SysConfig/firmware에 할당되지 않았다. Pin 20의 B10 C_P만 alias conflict로 TBD이고, ADC-C0 후보는 4.0/6.5 pF가 표에 명시되어 있다. CMPSS mux selection과 SOC scheduling은 여전히 후보/TBD.
- SPRZ496E Rev.E의 ADC/CMPSS AGPIO charge disturbance, CMPSS filter/latch sequencing, fractional ADCCLK divider 및 DMA stale-result advisory를 반영한다.
- PWM-triggered SOC의 실제 quiet window, 채널 scan order, previous-channel worst-case voltage, 반복 동일 채널 조건을 모두 모델링한다.
- OPA320 공식 SBOM437G Rev.G 모델을 확보·검증하기 전까지 full closed-loop transient는 BLOCKED / NOT RUN이다. Rev.F 또는 제3자 모델로 대체하지 않는다.

## 7. 다음 검증 순서

1. ADC-A0/B0/C0/A1 후보와 CMPSS3/2/1 mux 경로를 TI Table 6-10/6-14 및 SPRZ496E Rev.E Table 3-2로 검토한다. ADC-B10은 C_P alias conflict가 해결되기 전까지 사용하지 않는다.
2. 실제 SYSCLK/ADCCLK, SOC order, PWM trigger phase, ADC reference mode를 정의한다. 근거가 없으면 TBD 유지.
3. 공식 OPAx320 SBOM437G Rev.G 모델을 취득해 revision과 pin mapping을 검사한다.
4. 현재 1 nF와 계산 후보 8.2/10/15 nF를 동일 testbench에서 비교한다. startup/bias settling, 양·음 full-scale step, small step, same-channel repeat, worst C_P, OPA output recovery, noise/attenuation, phase delay를 기록한다.
5. 각 SOC acquisition window 말단에서 0.5 LSB 및 system error allocation을 만족하는지 검증한다.
6. 안정성/settling/phase margin/anti-alias가 모두 근거로 확인된 후에만 schematic 값 변경을 검토한다.

## 8. 금지 및 미확정

Bias source, final ADC channel/SOC allocation, CMPSS filter/threshold, ACQPS, ADCCLK divider, RC value, OPA supply, resistor MPN, shunt rating, ground tie, footprint를 임의로 선택하지 않는다. 현재 native CAD는 수정하지 않았다.

**NO-CHARGE. NO STACK / NO POWER.** 물리 조립, 전원 인가, 모터 구동, flashing, HIL 및 hardware test 없음.

## 9. 출처

1. TI SPRSP61C Rev.C, TMS320F28003x Real-Time Microcontrollers, §6.13.3.2.1–6.13.3.2.3, Tables 6-13/6-14/6-18: https://www.ti.com/lit/ds/symlink/tms320f280039.pdf
2. TI SPRACT6A Rev.A, ADC Input Circuit Evaluation for C2000 MCUs: https://www.ti.com/lit/an/spract6a/spract6a.pdf
3. TI SBOS513F Rev.F, OPAx320 Precision, 20-MHz, CMOS, Zero-Drift, Low-Noise, RRIO Operational Amplifiers: https://www.ti.com/lit/ds/symlink/opa320.pdf
4. TI SPRZ496E Rev.E, TMS320F28003x Real-Time MCUs Silicon Errata: https://www.ti.com/lit/er/sprz496/sprz496.pdf

**데이터 분류:** TI 문서 한계/명목값은 DATASHEET_LIMIT / DATASHEET_NOMINAL, 위 산술은 MODEL_DERIVED, 설계 목표와 candidate C values는 AEL_ASSUMPTION이다.
