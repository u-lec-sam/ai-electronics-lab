# ADC 입력 소스 구동과 acquisition settling — 장치 독립 학습 자료

**문서 유형:** 한국어 교육용 설계 검토 노트  
**적용 범위:** ADC 입력 소스 임피던스, 샘플링 커패시터, acquisition window, settling error budget  
**성숙도:** 일반 1차 모델 / 부품 선택 및 MCU 설정 승인 자료 아님  
**안전:** NO-CHARGE / NO STACK / NO POWER

## 1. 학습 목표와 적용 한계

ADC는 입력 전압을 순간적으로 읽는 이상적인 전압계가 아니다. 많은 SAR ADC 입력단에는 채널 선택 스위치와 샘플링 커패시터가 있으며, acquisition 구간 동안 입력 소스가 커패시터를 충전한다. 소스가 충분히 빠르게 전하를 공급하지 못하면 표본 전압이 실제 입력에 도달하지 못한 채 acquisition 구간이 끝날 수 있다.

이 문서는 그 현상을 이해하기 위한 단순화된 1차 RC 모델을 제시한다. 실제 MCU의 입력 회로, 스위치 저항, 샘플 커패시터, 내부 기생성분, 권장 소스 임피던스, acquisition 설정 범위는 해당 부품의 정확한 데이터시트/TRM에서 확인해야 한다. 이 노트만으로 ACQPS나 외부 RC 값을 결정하지 않는다.

## 2. 직관: 작은 물통과 좁은 수도관

- 샘플링 커패시터는 짧은 시간 동안 전하를 받아야 하는 작은 물통에 비유할 수 있다.
- 센서와 증폭기 출력 임피던스, 직렬 저항 및 내부 스위치 저항은 물통을 채우는 통로의 저항에 비유할 수 있다.
- acquisition time은 물통을 채우도록 허용된 시간이다.
- 통로가 좁거나 시간이 짧으면 커패시터 전압은 입력 전압에 충분히 가까워지지 않는다.

중요한 점은 ADC 변환 시간 전체가 아니라, 실제 입력이 샘플링 커패시터에 연결되어 정착할 수 있는 acquisition 구간이 핵심이라는 것이다. 변환이 끝난 뒤 결과를 읽는 시간은 이미 발생한 acquisition settling 오차를 되돌리지 않는다.

## 3. 단일 시정수 RC 모델

입력 전압이 일정한 값으로 바뀌고, 샘플링 커패시터가 등가 저항을 통해 충전된다고 단순화한다.

- \(V_{IN}\): 입력의 최종 전압
- \(V_C(0)\): acquisition 시작 시 커패시터 전압
- \(R_{EQ}\): 해당 조건에서 커패시터가 바라보는 총 등가 저항
- \(C_{EQ}\): 단순 모델의 등가 커패시턴스
- \(\tau=R_{EQ}C_{EQ}\): RC 시정수
- \(t_{ACQ}\): 유효 acquisition 시간

이 모델에서 acquisition 종료 시 전압 오차는

\[
e(t_{ACQ}) =
\left|V_{IN}-V_C(0)\right|
e^{-t_{ACQ}/\tau}
\]

이다.

초기 오차를 \(E_0=|V_{IN}-V_C(0)|\)로 놓으면

\[
E_{end}=E_0e^{-t_{ACQ}/(R_{EQ}C_{EQ})}
\]

가 된다. 이 식은 단일 RC, 일정한 입력, 선형 저항, 이상적인 스위치 동작을 가정한 설명 모델이다.

실제 회로에서 \(R_{EQ}\)와 \(C_{EQ}\)는 단순히 외부 저항·커패시터 하나씩을 뜻하지 않는다. 소스 출력 임피던스의 주파수 의존성, ADC 내부 스위치, 배선·패키지 기생성분, 외부 필터, 증폭기 안정성 및 kickback을 함께 고려해야 한다.

## 4. 정착 시간과 허용 오차

허용 종료 오차를 \(E_{ALLOW}\)라 하면

\[
E_0e^{-t_{ACQ}/\tau}\le E_{ALLOW}
\]

이므로

\[
t_{ACQ}\ge
\tau\ln\left(\frac{E_0}{E_{ALLOW}}\right)
\]

이다. 단, \(E_0>E_{ALLOW}>0\)인 경우다.

이 관계에서 바로 읽을 수 있는 설계 직관은 다음과 같다.

- 등가 저항이 커지면 \(\tau\)가 커져 더 긴 정착 시간이 필요하다.
- 등가 커패시턴스가 커져도 \(\tau\)가 커져 더 긴 시간이 필요하다.
- 더 작은 허용 오차를 요구할수록 더 긴 시간이 필요하다.
- acquisition 시작 시 커패시터와 입력의 차이가 클수록 더 긴 시간이 필요하다.

### 4.1 N-bit 변환의 0.5 LSB 예시

이상적인 N-bit full-scale 범위를 \(V_{FS}\)라 하면 1 LSB는

\[
V_{LSB}=\frac{V_{FS}}{2^N}
\]

이다. full-scale step에 가까운 최악의 초기 오차 \(E_0=V_{FS}\)에서 0.5 LSB 이내를 목표로 하는 순수 RC 모델의 조건은

\[
V_{FS}e^{-t_{ACQ}/\tau}
\le \frac{1}{2}\frac{V_{FS}}{2^N}
\]

따라서

\[
t_{ACQ}\ge (N+1)\ln(2)\,\tau
\]

가 된다.

이 식은 이상적인 단일 RC 모델에서 full-scale step을 0.5 LSB 이내로 정착시키기 위한 수학적 결과다. 실제 ADC의 총 오차 보증, 권장 acquisition 설정 또는 시스템 정확도 규격을 뜻하지 않는다. ADC 내부 비이상성, 기준전압 오차, offset/gain, noise, distortion, 채널 전환 조건 등은 별도로 평가해야 한다.

## 5. 교육용 수치 예제 — 가상 모델만 사용

다음 값은 단순 계산 연습을 위한 가상 값이며 특정 MCU·센서·증폭기 또는 AEL-002 부품값이 아니다.

- 가상 \(R_{EQ}=2.0\,k\Omega\)
- 가상 \(C_{EQ}=20\,pF\)
- 가상 acquisition 시간 \(t_{ACQ}=1.0\,\mu s\)

시정수는

\[
\tau=R_{EQ}C_{EQ}
=(2.0\times10^3)(20\times10^{-12})
=40\,ns
\]

이다.

full-scale 초기 오차를 가정한 종료 오차 비율은

\[
\frac{E_{end}}{E_0}
=e^{-1000/40}
=e^{-25}
\approx 1.39\times10^{-11}
\]

이다.

이 숫자는 1차 수학 모델의 결과일 뿐이다. 실제 ADC 입력에서 이 수준의 정착을 보장한다는 의미가 아니다. 특히 실제 소스가 증폭기라면 출력의 large-signal slew, closed-loop settling, capacitive-load stability 및 sampling kickback이 RC 단순 모델보다 먼저 제한 요인이 될 수 있다.

## 6. 채널 전환과 memory effect

멀티플렉서가 채널 A에서 채널 B로 전환되는 상황을 생각한다.

- 직전 채널 A의 전압과 새 채널 B의 전압이 크게 다르면 acquisition 시작 시 초기 오차 \(E_0\)가 커질 수 있다.
- 채널 B의 소스 임피던스가 높거나 acquisition 시간이 짧으면 샘플링 커패시터가 B의 전압까지 충분히 이동하지 못할 수 있다.
- 그 결과 이전 채널의 전압이 다음 채널 결과에 영향을 준 것처럼 보이는 channel memory 또는 crosstalk 현상이 나타날 수 있다.

따라서 settling 검토에는 평균적인 채널 입력 변화만이 아니라, 가능한 채널 전환 순서와 최대 전압 차이를 포함해야 한다. 채널 순서를 임의로 바꾸거나 dummy conversion을 추가하는 것은 장치의 변환 스케줄, latency, trigger 및 정확한 ADC 동작 근거를 확인한 뒤에만 검토할 수 있다. 이 노트는 그런 설정을 지시하지 않는다.

## 7. 외부 RC 필터는 항상 정착을 개선하지 않는다

ADC 입력 앞의 커패시터는 고주파 잡음이나 순간적인 charge demand를 완화하는 데 도움을 줄 수 있지만, 동시에 소스 증폭기가 구동해야 하는 부하를 증가시킨다.

검토해야 할 상호작용:

1. 센서 출력 임피던스와 외부 직렬 저항
2. 외부 shunt capacitor와 ADC 내부 sampling capacitor
3. 증폭기의 출력 임피던스 및 주파수 응답
4. 증폭기의 capacitive-load 안정성과 ringing
5. 입력 필터의 pole/zero 및 위상 지연
6. acquisition 시간과 채널 전환 시 초기 전압 차
7. 샘플링 순간의 charge kickback 및 반복 샘플링 패턴

단순히 커패시터를 크게 하면 모든 문제가 해결된다고 볼 수 없다. 필터의 잡음 감쇠와 제어 대역폭, 위상 지연, 소스 구동 능력, acquisition settling을 하나의 전달 경로로 평가해야 한다.

## 8. 오차 예산 분리

ADC 입력 오차를 검토할 때 settling 오차 하나로 모든 오차를 대표하지 않는다. 최소한 아래 항목을 분리해 기록한다.

| 오차 항목 | 의미 | 근거 상태 예시 |
|---|---|---|
| Sensor offset/gain | 센서 전달 특성 오차 | DATASHEET / MEASURED |
| Analog amplifier | offset, gain, noise, bandwidth, settling | DATASHEET / MODEL_DERIVED |
| External filter | attenuation, phase, transient response | MODEL_DERIVED / MEASURED |
| ADC acquisition settling | 샘플링 커패시터의 정착 오차 | DATASHEET_LIMIT / MODEL_DERIVED |
| ADC offset/gain/linearity | 변환기 정적 오차 | DATASHEET_LIMIT |
| Reference | 기준전압 초기 정확도와 drift/noise | DATASHEET_LIMIT / MEASURED |
| Quantization | 이상적 양자화 모델의 오차 | MODEL_DERIVED |
| Sampling-time error | 입력 기울기와 aperture time 오차의 상호작용 | MODEL_DERIVED |
| Random noise/jitter | 확률적 또는 bound 기반 변동 | DATASHEET / MEASURED |

오차 항목이 독립이라는 근거가 있을 때만 RSS 조합을 고려한다. 상관관계가 불명확하거나 안전·정확도 상한을 보수적으로 평가해야 한다면 worst-case bound를 별도로 유지한다. RMS 값과 peak bound를 같은 열에서 섞지 않는다.

## 9. 설계 검토 체크리스트

- [ ] ADC 입력 등가 회로를 공식 문서에서 확인했는가?
- [ ] 샘플링 커패시터 및 내부 스위치 특성의 출처·조건·revision을 기록했는가?
- [ ] 센서·증폭기의 출력 임피던스가 주파수와 동작 조건에 따라 어떻게 달라지는지 확인했는가?
- [ ] 채널 전환 시 최대 입력 전압 차와 이전 채널 상태를 정의했는가?
- [ ] acquisition 시간과 실제 입력 연결 구간을 구분했는가?
- [ ] 외부 RC가 증폭기 안정성 및 신호 대역폭에 미치는 영향을 확인했는가?
- [ ] settling 오차와 jitter·reference·noise·quantization 오차를 분리했는가?
- [ ] 가정값과 실제 데이터시트 제한값을 명확히 구분했는가?
- [ ] 불명확한 값은 TBD로 남겼는가?

## 10. 연습문제와 해설

**문제 1.** 가상 RC 시정수가 \(25\,ns\)이고 초기 오차가 1 V일 때, \(100\,ns\) 후 남는 오차는?

\[
E=1\cdot e^{-100/25}=e^{-4}\approx18.3\,mV
\]

**문제 2.** 동일한 초기 오차와 시정수에서 acquisition 시간을 2배로 늘리면 오차가 선형으로 절반이 되는가?

해설: 아니다. 오차는 시간에 대해 지수적으로 감소한다. \(E(t)=E_0e^{-t/\tau}\)이므로 시간 2배의 효과는 \(E(2t)=E_0e^{-2t/\tau}\)이다.

**문제 3.** 같은 acquisition 시간에서 \(R_{EQ}\)를 2배로 만들면 단순 모델의 시정수는 어떻게 되는가?

해설: \(C_{EQ}\)가 일정하다면 \(\tau=R_{EQ}C_{EQ}\)도 2배가 된다. 따라서 같은 시간 동안의 정착은 더 나빠진다.

**문제 4.** 이전 채널과 새 채널의 전압 차가 커지면 어떤 모델 항목이 직접 커지는가?

해설: acquisition 시작 시 초기 오차 \(E_0=|V_{IN}-V_C(0)|\)가 커진다. 따라서 같은 \(\tau\)와 \(t_{ACQ}\)에서도 종료 오차가 커진다.

## 11. AEL-002 적용 경계

이 자료는 장치 독립 교육용 1차 모델이다. 다음 항목을 확정하지 않는다.

- IA=A0, IB=B0, IC=C0, VBUS=A1은 candidate-only.
- VBUS/A1과 IA/A0는 ADCA 후보 모듈을 공유한다. 동시 sampling/aperture를 가정하지 않는다.
- SOC allocation/order, trigger/phase, priority/arbitration, ADC clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA, sample rate, PWM phase, aperture skew 및 result handling은 계속 TBD.
- SPRSP61C Rev.C Figure 6-45의 명시된 preconditions를 유지한다. SOC0-first를 그 조건 밖으로 일반화하지 않는다.
- SPRUIW9C Rev.C Chapter 16의 실제 본문·그림·필드 표를 확보하고 검토하기 전까지 TRM OPEN / NOT SIGNED OFF.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- 이 문서의 수치 예제는 가상이며 AEL-002 부품값, 성능 보증 또는 ADC 설정으로 전용하지 않는다.

**NO-CHARGE / NO STACK / NO POWER.** 문서 기반 계산·검토만 수행한다. 실물 조립, PCB 라우팅, 전원 인가, 모터 구동, 펌웨어 플래싱, HIL 또는 하드웨어 시험을 허가하지 않는다.


## 12. Acquisition settling: derive the time requirement, do not guess it

A useful first-order teaching model is a source resistance driving a sampling capacitor through an effective switch resistance. Define:

- \(R_{src}\): sensor, amplifier and external series resistance as seen by the ADC input
- \(R_{sw}\): effective sampling-switch resistance in the simplified model
- \(C_s\): sampling capacitor in the simplified model
- \(\Delta V_0\): initial difference between the capacitor voltage and the new input voltage
- \(t_{acq}\): time available for acquisition

For a single-pole linear RC model,

\[
\tau=(R_{src}+R_{sw})C_s
\]

and the residual settling error is

\[
|E(t_{acq})|=|\Delta V_0|e^{-t_{acq}/\tau}.
\]

If the permitted settling error is \(E_{allow}\), solving the inequality gives

\[
t_{acq}\geq \tau\ln\left(\frac{|\Delta V_0|}{E_{allow}}\right),
\qquad 0<E_{allow}<|\Delta V_0|.
\]

This equation is a derivation from an ideal first-order model, not an ADC manufacturer's guaranteed acquisition-time formula. It omits nonlinear switch behavior, charge injection, parasitic capacitance, amplifier slew and recovery, frequency-dependent output impedance, reference disturbance and any device-specific sampling topology. Replace it with the manufacturer's input model and timing limits before using it for a real device.

### 12.1 Half-LSB illustration

For an ideal N-bit unipolar converter with input span \(V_{FS}\), one LSB is \(V_{FS}/2^N\). If a full-span step is the initial error and the settling allocation is half an LSB,

\[
E_{allow}=\frac{V_{FS}}{2^{N+1}},
\qquad
t_{acq}\geq (N+1)\ln(2)\,\tau.
\]

Thus the idealized illustration gives approximately \(9.01\tau\) for 12 bits and \(11.78\tau\) for 16 bits. These are not F280039C ACQPS recommendations, not measured performance, and not proof of N-bit total accuracy. The half-LSB allocation covers only this simplified settling term; offset, gain, INL/DNL, noise, reference error and sampling-time error need separate budget entries.

### 12.2 Why channel history matters

When a multiplexed input changes from one channel to another, the sampling capacitor may begin near the previous channel's voltage. In the simple model, that history appears as \(\Delta V_0\). A larger channel-to-channel voltage step increases the required settling time logarithmically for a fixed \(\tau\) and error allocation. A larger effective source resistance or capacitance increases \(\tau\) linearly.

An external capacitor can act as a local charge reservoir, but it is not a free improvement: it changes the network poles, transient charge sharing and amplifier load. A multi-pole network cannot generally be certified by substituting a single guessed RC constant. Model the complete source/filter/input network and verify amplifier stability before selecting component values.

### 12.3 Worked example (hypothetical only)

Assume, solely for arithmetic practice, \(R_{src}+R_{sw}=2\,k\Omega\) and \(C_s=10\,pF\). Then \(\tau=20\,ns\). For a hypothetical 12-bit full-span step and half-LSB settling allocation,

\[
t_{acq}\geq 9.01\times20\,ns\approx180.2\,ns.
\]

Every input in this example is invented for teaching. It is not a TMS320F280039C electrical parameter, not a sensor/amplifier selection, and not an AEL-002 design value.

### 12.4 Review checklist

- [ ] Use the exact MCU revision's official input model, switch/capacitor limits and acquisition timing definition.
- [ ] Identify source impedance over the relevant frequency and operating range, not only its DC value.
- [ ] Evaluate the worst channel-to-channel voltage step and sampling history.
- [ ] Include external RC poles, charge sharing, amplifier capacitive-load stability and recovery.
- [ ] Allocate settling error separately from quantization, noise, reference, offset/gain, linearity and aperture-time error.
- [ ] Keep peak bounds, RMS noise and statistical assumptions in separate fields.
- [ ] Mark every assumed or model-derived value with provenance; never promote an example to a device guarantee.

### 12.5 AEL-002 boundary

IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. All ADC clock/prescale, reference, resolution, signal mode, trigger, SOC assignment/order, priority, ACQPS, interrupt/DMA, sample rate, PWM phase, aperture and result handling remain TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. The SPRUIW9C Rev.C Chapter 16 body, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED; **TRM OPEN / NOT SIGNED OFF**. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.

**NO-CHARGE / NO STACK / NO POWER.** This is device-independent education and document review only; it authorizes no assembly, routing, energization, motor drive, flashing, HIL or hardware test.


## 13. 오차 예산을 합산할 때 지켜야 할 규칙

ADC의 전체 오차를 하나의 숫자로 만들기 전에 각 오차의 성격과 통계적 의미를 구분한다. 서로 다른 오차를 근거 없이 RSS(root-sum-square)로 합치거나, 모든 항목을 무조건 최악값으로 더하면 실제 의미와 다른 결과가 나올 수 있다.

### 13.1 결정론적 상한과 확률적 잡음

각 오차 항목 \(e_i\)가 절댓값 상한 \(B_i\)로 보장되고, 그 상한들이 같은 조건에서 동시에 적용될 수 있다면 보수적인 최악값 경계는

\[
|e_{total}|\leq\sum_i B_i
\]

로 둘 수 있다. 이 합은 보수적이며, 항목 사이의 상관관계나 상쇄를 가정하지 않는다.

반면 \(n_i\)가 영평균이고 서로 비상관인 확률적 잡음 항목이며 각 RMS 값이 \(\sigma_i\)라면,

\[
\sigma_{total}=\sqrt{\sum_i\sigma_i^2}
\]

라는 RSS 모델을 사용할 수 있다. 이 식은 비상관 조건에 의존한다. 상관 또는 공통 원인이 존재하면 공분산 항을 포함해야 한다.

\[
\sigma_{total}^2=\sum_i\sigma_i^2+2\sum_{i<j}\operatorname{Cov}(n_i,n_j)
\]

평균이 0이 아닌 오프셋, 최대 오차 한계, peak-to-peak noise, RMS noise를 하나의 단위처럼 섞지 않는다.

### 13.2 항목별 예산표 템플릿

| 항목 | 기입할 값 | 확인할 조건 |
|---|---|---|
| Quantization | LSB 또는 별도 양자화 모델 | 변환기 이상 모델과 코드 정의 |
| Acquisition settling | 모델/보장 상한 | 입력 step, source impedance, acquisition window |
| Offset / gain | 제조사 한계 또는 교정 후 잔여값 | 온도, 전원, 교정 조건 |
| INL / DNL | 제조사 정의의 한계 | 코드 범위 및 시험 조건 |
| Reference | 초기 오차, drift, noise를 분리 | reference topology와 온도/부하 |
| Analog noise | RMS 또는 peak-to-peak 명시 | 대역폭, 필터, 측정 정의 |
| Aperture / timing | 시간 오차와 입력 기울기 | 입력 파형과 표본 시점 |
| Sensor / amplifier | 오프셋, 이득, 선형성, noise, settling | 입력 범위, 공통모드, 부하, 온도 |

표의 항목은 체크리스트이지 특정 MCU의 오차 항목이 모두 독립이라는 뜻이 아니다. 데이터시트에서 이미 결합된 성능 지표(예: 특정 조건의 total unadjusted error)를 제공한다면 그 지표에 포함된 개별 항목을 다시 더해 이중 계산하지 않는다.

### 13.3 가상 계산 예제

가정한 결정론적 오차 상한이 각각 0.20 mV, 0.15 mV, 0.10 mV라면 보수적 합은 0.45 mV다. 이는 통계적 표준편차가 아니다.

서로 비상관인 영평균 잡음의 RMS 값이 각각 0.20 mV, 0.15 mV, 0.10 mV라면 RSS는 약 0.269 mV RMS다. 이 수치는 peak bound가 아니며, 독립성/비상관 가정이 깨지면 그대로 사용할 수 없다.

### 13.4 학습 점검

1. 결정론적 최대 오차 세 항목을 RSS로 합산해도 되는가? — 각 항목이 확률적이고 비상관이라는 근거가 없다면 안 된다.
2. RMS 잡음 합산에 비상관 가정이 필요한가? — 필요하다. 상관이 있으면 공분산을 고려한다.
3. 제조사 total error 지표에 이미 포함된 항목을 다시 더해도 되는가? — 중복 계산 위험이 있으므로 정의를 먼저 확인한다.
4. AEL-002의 실제 오차 예산을 이 예제 숫자로 채워도 되는가? — 안 된다. 모든 값은 교육용 가상값이다.

**AEL-002 경계:** 이 절은 일반 오차 예산 방법론만 설명한다. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only, 나머지 ADC 설정 TBD, SPRSP61C Rev.C Figure 6-45 전제조건 유지, TRM OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.



## 14. AEL-002 current-sense timing/error worksheet

The companion worksheet `15D-current-sense-timing-and-error-budget.md` connects the generic ADC acquisition model to the current-sense path without assuming F280039C timing or motor requirements. It keeps low-side conduction window, blanking/AFE recovery, ADC acquisition aperture, analog error terms and independent protection latency as separate symbolic budgets. It does not approve an ACQPS, PWM sample point, filter, topology or component value. All unprovided parameters remain TBD; see 15D for equations and a fill-in table.
