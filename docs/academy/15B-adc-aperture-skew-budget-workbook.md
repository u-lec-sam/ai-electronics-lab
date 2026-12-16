# ADC aperture-skew error budget workbook — 장치 독립 학습 자료

**문서 유형:** 한국어 교육용 계산 워크시트  
**적용 범위:** 일반 ADC 측정 체인과 다중 채널 시간 정합성  
**성숙도:** 교육용 모델 / 설계 승인 자료 아님  
**안전:** NO-CHARGE / NO STACK / NO POWER

이 문서는 ADC 제조사·MCU에 종속되지 않는 시간 오차 예산 작성법을 다룬다. 특정 ADC의 트리거, SOC, clock, acquisition setting, aperture skew 또는 register semantics를 규정하지 않는다.

## 1. 이번 학습의 핵심

여러 채널을 같은 시각에 읽었다고 생각하더라도 실제 표본 시각은 서로 다를 수 있다. 그 차이를 전압 오차 또는 전류 오차로 환산하고, 허용 가능한 시간 차이를 역으로 구하는 것이 목표다.

세 가지 시간을 따로 기록한다.

- **Reference event:** PWM edge, timer event 또는 외부 기준처럼 설계자가 기준으로 삼은 사건
- **Aperture:** ADC 입력이 실제로 표본화되는 유효 시각
- **Data availability:** 변환 결과가 소비 가능한 상태가 되는 시각

결과를 읽는 시각이나 인터럽트가 발생한 시각을 실제 aperture로 대체하면 안 된다.

## 2. 시간 오차를 입력 전압 오차로 환산

입력 전압을 \(v(t)\), 실제 aperture와 기준 시각의 차이를 \(\Delta t\)라고 하자. 작은 시간 오차에 대한 1차 근사는

\[
\Delta v \approx \frac{dv}{dt}\Delta t
\]

이다. 해당 구간에서 최대 기울기 상한이 \(S_{v,\max}\)로 근거 있게 정해졌다면,

\[
|\Delta v| \leq S_{v,\max}|\Delta t|
\]

로 보수적인 1차 경계를 둘 수 있다.

여기서 \(S_{v,\max}\)의 단위는 V/s다. 이 근사는 시간 오차가 충분히 작고 기울기 상한이 유효할 때만 사용한다. 스위칭 edge, ringing 또는 급격한 비선형 천이 구간에서는 실제 파형 또는 더 보수적인 경계가 필요하다.

### 2.1 허용 전압 오차에서 시간 한계 역산

시간 오차에 배정한 입력 환산 오차 한도가 \(V_{err,allow}\)라면,

\[
|\Delta t|_{max} \leq
\frac{V_{err,allow}}{S_{v,\max}}
\]

이다. 단위 확인:

\[
\frac{V}{V/s}=s
\]

이 결과는 ADC 하드웨어의 보장 skew가 아니다. 시스템이 허용하는 시간 오차 예산으로부터 역산한 설계 요구조건이다.

## 3. 전류 센싱 체인으로 환산

전류 \(i(t)\)가 센서와 아날로그 프런트엔드를 거쳐 ADC 입력 전압 \(v(t)\)로 변환된다고 하자. 단순 선형 모델에서

\[
v(t)=V_0+K_i i(t)
\]

이며, \(K_i\)는 전체 전류-전압 변환 이득(V/A)이다. 이득이 일정하면

\[
\frac{dv}{dt}=K_i\frac{di}{dt}
\]

이고, 시간 오차에 따른 전류 차이의 1차 근사는

\[
|\Delta i|\approx
\left|\frac{di}{dt}\right||\Delta t|
\]

가 된다. 선형 이득이 일정하지 않거나 필터·증폭기의 동특성이 중요한 경우에는 단순 \(K_i\) 모델만으로 충분하지 않다. 실제 주파수 응답과 파형을 포함한 모델이 필요하다.

## 4. 다중 채널에서 common jitter와 differential skew 구분

채널 \(k\)의 aperture를 다음처럼 표현할 수 있다.

\[
t_k=t_{ref}+j_{common}+s_k+j_k
\]

- \(t_{ref}\): 공통 기준 사건
- \(j_{common}\): 모든 채널에 공통으로 작용하는 시간 변동
- \(s_k\): 채널별 고정 또는 조건 의존 지연
- \(j_k\): 채널별 독립 또는 비공통 시간 변동

두 채널 \(a,b\) 사이의 상대 aperture 차이는

\[
\begin{aligned}
\Delta t_{ab}
&=t_a-t_b\\
&=(s_a-s_b)+(j_a-j_b)
\end{aligned}
\]

이다. 완전히 공통인 \(j_{common}\)은 차분에서 상쇄된다. 따라서 다음 둘을 혼동하지 않는다.

1. **절대 sampling jitter:** 외부 기준 시각 대비 표본이 얼마나 흔들리는가
2. **채널 간 differential skew:** 두 채널이 서로 다른 시각을 표본화하는 정도

다상 전류의 동시성 평가에는 채널 간 differential skew가 직접 중요하다. 절대 jitter는 기준 PWM 사건과 측정값 사이의 위상·시간 정확도에 여전히 영향을 줄 수 있다.

## 5. 교육용 수치 예제 — 시간 예산 역산

아래 숫자는 계산 방법을 설명하기 위해 만든 가상 값이며 특정 MCU, 센서, PWM 또는 AEL-002 설정이 아니다.

- ADC 입력 환산 시간 오차 예산: \(V_{err,allow}=8\,mV\)
- 해당 구간의 최대 입력 기울기: \(S_{v,\max}=0.4\,V/\mu s\)

단위를 먼저 맞춘다.

\[
8\,mV=0.008\,V
\]

\[
0.4\,V/\mu s=400{,}000\,V/s
\]

따라서 허용 시간 차이는

\[
|\Delta t|_{max}
\leq\frac{0.008\,V}{0.4\,V/\mu s}
=0.020\,\mu s
=20\,ns
\]

이다.

해석: 이 가상 시스템은 해당 구간의 기울기 가정 아래에서 시간 오차에 8 mV만 배정했으므로 aperture 오차를 20 ns 이하로 제한해야 한다. 이는 ADC가 20 ns skew를 보장한다는 뜻이 아니며, 실제 하드웨어가 만족하는지 확인해야 할 요구조건이다.

## 6. 시간 오차 예산 작성 순서

1. 측정하려는 물리량과 ADC 입력 전압 사이의 전달 관계를 정의한다.
2. 제어에 의미 있는 표본 구간과 reference event를 정의한다.
3. 각 채널의 최대 \(\left|dv/dt\right|\) 또는 \(\left|di/dt\right|\) 근거를 정한다.
4. 전체 오차 허용량에서 offset, gain, noise, settling, reference, quantization 등 다른 항목을 분리한다.
5. 시간 오차에 실제로 배정할 잔여 오차를 정한다.
6. 허용 오차를 시간 한계로 역산한다.
7. 채널 간 고정 skew, 비공통 jitter, 공통 jitter를 구분한다.
8. 여러 오차의 상관관계가 확인되지 않았다면 독립 RSS를 임의 적용하지 않는다.
9. 실제 부품·동작 조건·문서 개정·계산 버전을 연결해 기록한다.
10. 측정 또는 공식 데이터시트 근거가 없으면 해당 항목을 TBD로 남긴다.

### 6.1 기록 템플릿

| 항목 | 값 | 단위 | 근거/상태 |
|---|---:|---|---|
| Reference event | TBD | — | TBD |
| Channel A aperture | TBD | s | TBD |
| Channel B aperture | TBD | s | TBD |
| Fixed channel skew | TBD | s | TBD |
| Common jitter | TBD | s RMS / bound | TBD |
| Differential jitter | TBD | s RMS / bound | TBD |
| Maximum input slope | TBD | V/s 또는 A/s | TBD |
| Time-error allocation | TBD | V 또는 A | TBD |
| Derived maximum time error | TBD | s | MODEL_DERIVED |
| Actual device guarantee | TBD | s | DATASHEET_LIMIT 필요 |

## 7. 실수하기 쉬운 점

- 동일 trigger 신호가 입력되었다고 동일 aperture를 보장하지 않는다.
- 같은 시각에 결과를 읽었다고 같은 시각에 취득된 데이터가 되는 것은 아니다.
- 두 채널의 result-ready 차이를 aperture skew로 간주하지 않는다.
- 채널 간 skew와 모든 채널에 공통인 jitter를 한 숫자로 합쳐 상대 오차라고 부르지 않는다.
- 평균 기울기만 사용해 최악의 스위칭 구간을 숨기지 않는다.
- 시간 오차 예산을 ADC resolution 또는 LSB 개수와 혼동하지 않는다.
- 계산으로 얻은 요구조건을 부품/MCU의 보장 성능으로 기록하지 않는다.

## 8. 연습문제와 해설

**문제 1.** 입력 기울기의 상한이 가상으로 \(0.25\,V/\mu s\), 시간 오차 배정이 \(5\,mV\)라면 허용 시간 오차는?

해설:

\[
\Delta t_{max}
=\frac{0.005\,V}{0.25\,V/\mu s}
=0.020\,\mu s
=20\,ns
\]

**문제 2.** 두 채널의 aperture가 모두 같은 양만큼 12 ns 이동했다. 두 채널 사이의 skew는 증가하는가?

해설: 이상적으로 공통 이동만 있다면 상대 차이는 변하지 않는다. 그러나 기준 사건에 대한 절대 sampling time은 12 ns 이동했다.

**문제 3.** A와 B의 aperture 차이가 15 ns이고, 입력 전류 기울기의 크기가 \(3\,A/\mu s\)라면 1차 근사 전류 차이는?

해설:

\[
|\Delta i|\approx
3\,A/\mu s\times0.015\,\mu s
=0.045\,A
=45\,mA
\]

이는 주어진 가정의 1차 계산 결과이며 실제 장치 오차 보증값이 아니다.

## 9. AEL-002 적용 경계

이 워크시트의 수식과 절차는 일반 교육·검토용이다. 다음 항목은 계속 유지한다.

- IA=A0, IB=B0, IC=C0, VBUS=A1은 candidate-only.
- VBUS/A1과 IA/A0는 ADCA 후보 모듈을 공유하므로 동시 aperture를 가정하지 않는다.
- SOC allocation/order, trigger/phase, priority/arbitration, ADC clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA, sample rate, aperture skew 및 result handling은 TBD.
- SPRSP61C Rev.C Figure 6-45의 명시된 preconditions를 유지한다.
- SPRUIW9C Rev.C Chapter 16의 실제 본문·그림·필드 표를 확보하기 전까지 TRM OPEN / NOT SIGNED OFF.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- 이 문서의 모든 수치는 가상 예제이며 AEL-002의 측정 사양이나 설정으로 전용하지 않는다.

**NO-CHARGE / NO STACK / NO POWER.** 이 자료는 계산·문서 검토만을 위한 것으로 실제 장치 구동, 전원 인가, 물리 조립 또는 하드웨어 시험을 허가하지 않는다.
