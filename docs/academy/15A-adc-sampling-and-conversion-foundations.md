# 보충 강의 — ADC 표본화·변환의 기초와 설계 검토법

> **핵심 질문:** 연속적으로 변하는 전압을 MCU가 읽을 수 있는 숫자로 바꿀 때, 그 숫자는 어느 시각의 전압이며 얼마나 믿을 수 있을까?

## 안전·적용 범위

- 이 문서는 ADC의 일반 원리와 설계 검토 방법을 설명하는 교육 자료다.
- 특정 MCU의 레지스터 의미, ADC 클록, SOC 배정, ACQPS, 변환 지연, 트리거 번호 또는 성능을 정의하지 않는다.
- AEL-002의 실제 ADC 설정은 정확한 TMS320F28003x SPRUIW9C Rev.C 본문·그림·필드 표와 해당 데이터시트/실리콘 리비전의 확인 전까지 TBD다.
- IA=A0, IB=B0, IC=C0, VBUS=A1은 후보 핀 매핑일 뿐 확정 배선이 아니다.
- NO-CHARGE / NO STACK / NO POWER. 실물 보드 측정·전원 인가·모터 구동·플래싱·HIL은 이 자료의 범위가 아니다.

## 학습 목표

1. 표본화, 양자화, 부호화의 차이를 설명한다.
2. ADC 코드와 입력 전압의 관계를 이상적인 모델로 계산한다.
3. 표본/유지 회로가 왜 유한한 acquisition time을 요구하는지 설명한다.
4. 소스 임피던스와 샘플 커패시터가 정착 오차에 미치는 영향을 계산한다.
5. Nyquist 조건과 anti-alias filter의 역할 및 한계를 설명한다.
6. 다중 채널 순차 표본화의 시간차와 동시 표본화의 차이를 구분한다.
7. PWM 이벤트, ADC aperture, 변환 완료, 데이터 소비 시점을 구분한다.
8. 데이터시트/TRM 근거가 없는 MCU별 값은 TBD로 남긴다.

---

## 1. 먼저 직관: 사진 한 장과 자

전압은 시간에 따라 계속 변하는 파도와 같다. ADC는 파도를 매 순간 기록하지 않고, 정해진 순간에 값을 찍는다. 이 순간의 측정을 **표본화(sampling)**라고 한다.

그 순간의 전압을 잠깐 저장하는 동작은 카메라가 셔터를 누르는 것과 비슷하다. ADC 내부의 표본/유지(sample-and-hold, S/H) 회로가 입력 전압을 작은 커패시터에 저장하고, 변환기가 그 값을 숫자로 바꾼다.

마지막으로 연속적인 전압을 유한한 단계 중 하나로 반올림하는 과정이 **양자화(quantization)**다. 눈금이 촘촘한 자일수록 더 세밀하게 읽을 수 있지만, 자의 눈금이 촘촘하다고 측정 시점이 정확해지는 것은 아니다.

ADC 결과의 품질은 적어도 다음 세 문제를 구분해야 한다.

- **언제 측정했는가?** 표본 시점과 지터
- **입력값이 제대로 저장됐는가?** S/H 정착과 source impedance
- **숫자로 얼마나 세밀하게 표현했는가?** 분해능과 양자화 오차

분해능만 높여도 다른 두 문제가 자동으로 해결되지는 않는다.

## 2. 표본화·양자화·부호화

### 2.1 표본화

연속 시간 입력을 (v(t)), 표본 간격을 (T_s)라 하면 이상적인 표본은

\[
v[n]=v(nT_s),\qquad f_s=\frac{1}{T_s}
\]

- (n): 정수 표본 번호
- (T_s): 표본 주기, s
- (f_s): 표본화 주파수, Hz

표본 시점이 일정하지 않고 조금씩 흔들리는 현상은 **표본 지터(sampling jitter)**다. 입력 신호의 기울기가 큰 순간에는 작은 시간 오차도 큰 전압 오차가 될 수 있다.

1차 근사로

\[
\Delta v\approx\frac{dv}{dt}\Delta t
\]

이다. 따라서 ADC 정확도를 논할 때 전압 오차뿐 아니라 aperture 시점과 시간 지터도 살펴야 한다.

### 2.2 이상적인 양자화

이상적인 N-bit ADC는 (2^N)개의 코드 상태를 갖는다. 입력 범위가 \(V_{min}\)에서 \(V_{max}\)까지라면 한 코드 폭(LSB)의 이상적 크기는

\[
V_{LSB}=\frac{V_{max}-V_{min}}{2^N}
\]

이다. 이상적 반올림 양자화기의 양자화 오차는 보통 ±0.5 LSB 이내로 표현한다. 이는 이상적인 모델의 결과이며, 실제 ADC의 offset, gain error, INL, DNL, noise, reference error를 포함한 전체 오차 한계가 아니다.

**가상 예제:** 입력 범위가 0~3.3 V이고 N=12라고 가정하면

\[
V_{LSB}=\frac{3.3}{4096}=0.000805664\ldots\,V
\]

즉 약 0.806 mV/code다. 이상적 반 LSB는 약 0.403 mV다. 이 숫자는 계산 연습용이며 AEL-002의 ADC 입력 범위나 분해능을 뜻하지 않는다.

### 2.3 코드에서 전압을 역산할 때의 주의

이상적인 unipolar ADC의 간단한 근사식은

\[
V_{in}\approx V_{min}+Code\cdot V_{LSB}
\]

이다. 그러나 실제 변환기의 endpoint 정의, 코드 전이점, 입력 범위, differential/unipolar 방식, signed representation 및 제조사 보정식에 따라 정확한 식이 달라질 수 있다. 실제 MCU 결과를 해석할 때는 해당 문서의 transfer characteristic을 사용한다.

## 3. 표본/유지 회로와 acquisition time

### 3.1 왜 입력 전압을 저장해야 할까?

ADC가 변환하는 동안 입력 전압이 계속 움직이면 변환 중 값이 달라질 수 있다. 표본/유지 회로는 입력을 일정 순간에 샘플 커패시터에 저장해 변환기가 읽는 동안 값을 유지한다.

개념적인 등가 회로는 다음과 같다.

\[
V_{source}\rightarrow R_{source}\rightarrow R_{switch}\rightarrow C_{sample}
\]

실제 회로에는 amplifier 출력 임피던스, 배선 저항·인덕턴스, 내부 스위치, 기생 커패시턴스, charge injection, reference 및 ADC 내부 구조가 더해진다. 위 회로는 정착 시간을 이해하기 위한 1차 모델이다.

### 3.2 RC 정착의 일반식

입력 전압이 계단처럼 바뀌고, 1차 RC 회로가 초기 오차 (V_0)에서 최종값으로 수렴한다고 가정하면 잔류 오차의 크기는

\[
|V_{error}(t)|=|V_0|e^{-t/(R_{eq}C_{eq})}
\]

이다.

초기 step 크기에 대한 잔류 오차 비율을 \(\epsilon\) 이하로 만들려면

\[
t_{acq}\ge -R_{eq}C_{eq}\ln(\epsilon)
\]

가 필요하다.

이상적인 N-bit ADC에서 step 크기의 반 LSB까지 정착시키는 단순 모델을 가정하면

\[
\epsilon=\frac{1}{2^{N+1}}
\]

이므로

\[
t_{acq}\ge (N+1)\ln(2)\,R_{eq}C_{eq}
\]

가 된다.

**중요한 한계:** 이 식은 단순 1차 RC와 step 입력을 가정한 교육용 하한 계산이다. 실제 ADC의 acquisition 설정을 이 식 하나로 결정할 수 없다. 내부 sample capacitor, switch resistance, 입력 driver의 안정도, 채널 간 전압 step, charge kickback, 온도·공정, 입력 범위, 데이터시트의 settling definition을 확인해야 한다.

### 3.3 채널을 바꿀 때 생기는 문제

멀티플렉서가 채널 A에서 채널 B로 바뀌면 샘플 커패시터는 이전 채널의 전압을 일부 기억하고 있을 수 있다. 채널 A와 B의 전압 차가 크거나 소스 임피던스가 높으면 acquisition 시간 안에 충분히 정착하지 못할 수 있다.

따라서 채널별 평균 입력만 보는 것으로 충분하지 않다. 다음 조건을 따로 검토한다.

- 직전 채널과 현재 채널의 최악 전압 차
- 각 채널의 source impedance와 buffer amplifier 출력 특성
- acquisition 시작 시점의 초기 전하 상태
- acquisition time 및 채널 전환 순서
- ADC 입력에 연결된 RC 필터와 amplifier 안정도
- 데이터시트가 정의한 허용 정착 오차와 시험 조건

### 3.4 설계 검토 순서

1. 센서와 divider의 출력 임피던스를 계산한다.
2. 필터 저항·커패시터와 buffer amplifier의 출력 임피던스를 포함한다.
3. ADC 입력 등가 회로 및 정착 요구사항을 정확한 MCU 문서에서 확인한다.
4. 채널 전환 시 최악 step과 source impedance corner를 정의한다.
5. 정착 오차 예산을 ADC LSB 또는 시스템 허용 오차에 연결한다.
6. 필요한 경우 buffer, RC 값, 채널 순서, 표본 시점을 재검토한다.
7. 실제 측정이 허용된 단계에서만 계측 검증을 계획한다. 이 프로젝트의 현재 NO POWER 게이트에서는 물리 시험을 수행하지 않는다.

## 4. Nyquist 조건과 aliasing

표본화 주파수가 입력 신호의 두 배보다 낮으면 서로 다른 아날로그 주파수가 동일하거나 비슷한 표본열로 보일 수 있다. 이 현상을 **에일리어싱(aliasing)**이라고 한다.

이상적으로 대역 제한된 신호의 최고 주파수를 \(f_{max}\)라 하면 기본 Nyquist 조건은

\[
f_s>2f_{max}
\]

이다. 이는 이상적인 band-limited 신호에 대한 이론적 조건이다. 실제 회로에서는 입력 잡음과 고주파 간섭이 완전히 사라지지 않고, 필터는 유한한 차단 기울기와 위상 지연을 갖는다. 따라서 anti-alias filter는 ADC 표본화 이전에 관심 대역 밖 신호를 충분히 줄여야 한다.

**오해 방지:** PWM 주파수의 두 배를 ADC 표본화 주파수로 정하면 항상 충분하다는 규칙은 없다. 측정하려는 전류·전압 신호의 대역폭, PWM ripple, 스위칭 노이즈, 필터 차수, 허용 alias error, 제어 대역폭을 함께 정의해야 한다.

## 5. 순차 표본화와 동시 표본화

### 5.1 순차 표본화

한 ADC 모듈이 채널을 차례로 읽는다면 각 채널의 실제 aperture 시점은 서로 다르다. 채널 A와 B의 표본 시점 차가 \(\Delta t\)일 때, 주파수 \(f\)의 사인파는

\[
\Delta\phi=2\pi f\Delta t
\]

만큼 위상이 달라진다.

따라서 두 전류가 빠르게 변하는 시스템에서 순차 표본을 같은 시각의 값처럼 취급하면 재구성 오차가 발생할 수 있다. 시간차가 허용 가능한지는 전류 변화율, 전기 주파수, PWM 상태 및 제어 오차 예산으로 판단한다.

### 5.2 동시 표본화

여러 sample-and-hold 경로가 같은 기준 이벤트에서 표본을 잡으면 채널 간 시간차를 줄일 수 있다. 그러나 “동시”의 실제 보장 범위, aperture skew, 각 ADC 모듈의 변환 처리 방식은 특정 MCU 문서로 확인해야 한다. 여러 채널이 같은 PWM 이벤트를 공유한다는 사실만으로 정확한 동시 표본화가 보장되지는 않는다.

### 5.3 모터 전류 측정과의 연결

3상 전류 \(i_a,i_b,i_c\)를 FOC에 사용한다면 각 값의 측정 시각과 부호 방향이 중요하다. 3선식 모터에서 이상적으로

\[
i_a+i_b+i_c=0
\]

를 이용할 수 있지만, 서로 다른 시각의 표본, offset, gain mismatch, 전류 경로 및 센서 대역폭 차이가 있으면 합이 0에서 벗어날 수 있다. 이 식을 사용하기 전에 시스템의 전류 경로와 표본 시점 가정을 검증해야 한다.

## 6. PWM 이벤트에서 제어 계산까지: 시간축 구분

ADC 기반 제어는 하나의 “샘플 시점”으로 뭉뚱그릴 수 없다. 적어도 다음 시점을 구분한다.

1. **PWM trigger event:** 타이머/주변장치가 표본 요청을 발생시키는 시점
2. **Acquisition start:** S/H가 입력을 추적하기 시작하는 시점
3. **Aperture / hold instant:** 입력값이 샘플 커패시터에 고정되는 유효 시점
4. **Conversion complete:** 디지털 변환 결과가 준비되는 시점
5. **Data available / transfer:** CPU 또는 DMA가 결과를 읽을 수 있는 시점
6. **Control calculation complete:** FOC 계산 결과가 준비되는 시점
7. **PWM shadow-load boundary:** 새 비교값이 실제 PWM 동작에 반영되는 경계

trigger event가 곧 aperture instant인 것은 아니다. conversion complete가 곧 PWM update 완료인 것도 아니다. 각 지연과 변동은 정확한 주변장치 문서와 스케줄 분석으로 확인한다.

## 7. ADC 측정 오차 예산

실제 측정 오차는 한 가지 원인만으로 설명되지 않는다.

| 오차 원인 | 의미 | 검토 방법 |
|---|---|---|
| Offset error | 입력 0 근처의 일정한 편차 | calibration 범위와 온도 변화 |
| Gain error | 변환 기울기의 차이 | 기준점 여러 개에서 비교 |
| INL / DNL | 이상적 코드 전이에서의 비선형성 | 데이터시트 보장 조건 |
| Quantization | 유한한 코드 단계 | LSB와 signal range |
| Reference error | 기준전압 오차·잡음 | reference 정확도·부하·decoupling |
| Input settling | acquisition 중 충분히 정착하지 못함 | source impedance·RC·채널 step |
| Noise | 표본마다 변하는 잡음 | 대역폭·필터·레이아웃·측정 조건 |
| Timing jitter | 표본 시점 흔들림 | aperture 사양·trigger jitter |
| Aliasing | 대역 밖 신호가 관심 대역으로 접힘 | anti-alias filter와 sampling plan |

오차 항목을 단순히 모두 더하거나 RSS로 합산하기 전에 오차의 성격을 구분해야 한다. 독립 랜덤 오차, 상관 오차, 보정 가능한 편차, 최악값 한계는 서로 다르다. 불확도 예산에는 계산식과 가정, 입력 근거를 함께 기록한다.

## 8. 연습문제

### 문제 1 — LSB 계산

0~2.5 V 범위를 10-bit 이상적 ADC로 변환한다. LSB 크기와 이상적 반 LSB를 계산하라.

**풀이**

\[
V_{LSB}=\frac{2.5}{2^{10}}=\frac{2.5}{1024}
=2.44140625\,mV
\]

반 LSB는 약 1.221 mV다. 실제 ADC 정확도 보장값은 아니다.

### 문제 2 — RC 정착

교육용 1차 모델에서 \(R_{eq}=2\,k\Omega\), \(C_{eq}=20\,pF\)라 가정한다. 1% 잔류 오차까지 정착하는 데 필요한 최소 시간을 구하라.

\[
t=-RC\ln(0.01)
\]

\[
RC=(2000)(20\times10^{-12})=40\,ns
\]

\[
t=40\,ns\times4.60517\approx184.2\,ns
\]

이는 가상 회로의 수학적 결과일 뿐 실제 MCU acquisition 설정값이 아니다.

### 문제 3 — 채널 시간차

두 채널의 aperture 차가 1 μs이고 신호 주파수가 5 kHz라면 위상차는 얼마인가?

\[
\Delta\phi=2\pi(5000)(1\times10^{-6})
=0.031416\,rad\approx1.8^\circ
\]

### 문제 4 — Nyquist 조건

관심 신호 대역이 8 kHz까지라고 가정할 때 이상적 최소 표본화 조건은 무엇인가? 실제 설계에서 이 값만으로 충분한가?

**답:** 이상적 이론 조건은 16 kHz 초과다. 실제 설계에서는 필터 전이대역, 감쇠, 잡음, PWM ripple, 허용 alias error를 추가로 정의해야 한다.

### 문제 5 — 설계 근거 분류

다음 중 특정 TMS320F28003x 레지스터 설정을 확정할 근거가 되는 것은 무엇인가?
- A. 다른 C2000 제품군의 예제 코드
- B. 검색 결과에 표시된 표 제목과 페이지 번호
- C. 해당 제품군·문서 개정의 공식 TRM 필드 설명과 데이터시트 조건
- D. 임의의 계산 예제

**답:** C만이 해당 레지스터 의미를 확인하는 1차 근거가 될 수 있다. 실제 설계값은 주변 회로·타이밍 요구사항까지 함께 검토해야 한다.

## 9. AEL-002 적용 상태

| 항목 | 상태 |
|---|---|
| IA=A0, IB=B0, IC=C0 | 후보 매핑, 미확정 |
| VBUS=A1 | 후보 매핑, 미확정 |
| SOC allocation | TBD |
| ADC module clock / prescaler | TBD |
| Resolution / signal mode | TBD |
| Acquisition window | TBD |
| Trigger source / phase | TBD |
| Priority / arbitration | TBD |
| Interrupt / overflow handling | TBD |
| DMA / ISR ownership | TBD |
| VBUS sampling cadence | TBD |
| PWM deadline / sample aperture | TBD |
| TI SPRUIW9C Rev.C Chapter 16 evidence | OPEN / NOT RETRIEVED |
| Physical verification | 금지 — NO POWER |

이 보충 강의는 Chapter 10의 실시간 시간축과 Chapter 15의 전류센싱·AFE 설계를 연결한다. 위의 일반 원리는 특정 F28003x 레지스터 필드나 ADC 설정을 대신하지 않는다.

## 용어 정리

- 표본화(sampling): 연속 신호를 정해진 시점에서 읽는 과정
- 양자화(quantization): 연속 값을 유한한 단계로 근사하는 과정
- 부호화(encoding): 양자화된 단계에 디지털 코드를 부여하는 과정
- 표본/유지(sample-and-hold): 입력을 샘플링하고 변환 중 일정하게 유지하는 회로
- 획득 시간(acquisition time): S/H 입력이 요구 정확도로 정착하도록 허용하는 시간
- 에일리어싱(aliasing): 표본화 때문에 서로 다른 주파수가 구분되지 않는 현상
- 에일리어싱 방지 필터(anti-alias filter): 표본화 전 대역 밖 신호를 감쇠하는 필터
- aperture: ADC가 입력을 유효하게 고정하는 시간적 순간/구간
- source impedance: 신호원이 ADC 입력에 제공하는 등가 출력 임피던스
- LSB: ADC 코드 한 단계의 이상적 전압 폭

## 완료 기준

- [ ] 표본화·양자화·부호화를 구분해 설명할 수 있다.
- [ ] LSB, RC settling, 채널 시간차를 단위와 함께 계산할 수 있다.
- [ ] 이상적 Nyquist 조건과 실제 anti-alias 설계의 차이를 설명할 수 있다.
- [ ] trigger, aperture, conversion complete, PWM update를 구분할 수 있다.
- [ ] 일반 원리와 특정 MCU의 사실을 혼동하지 않는다.
- [ ] 미확인 F28003x ADC 설정을 TBD로 유지한다.


## 10. TI SPRUIW9C Rev.C 문서 탐색 지도와 현재 근거 경계

공식 TI PDF의 목차에서 Chapter 16의 실제 구조를 확인할 수 있다. 이는 설계 검토 순서를 세우는 데 유용하지만, 목차만으로 세부 동작이나 레지스터 필드 의미를 확정할 수는 없다.

| 절 | 주제 | 인쇄 페이지 |
|---|---|---:|
| 16.1 | ADC 소개 | 1850 |
| 16.2 | ADC 구성: 클록·분해능·기준전압·신호 모드 | 1853 |
| 16.3 | SOC 동작 원리, 트리거, S/H, 입력 모델, 채널 선택 | 1856–1858 |
| 16.4 | SOC 구성 예제 | 1859–1861 |
| 16.5 | ADC 변환 우선순위 | 1861 |
| 16.6 | Burst Mode | 1864–1865 |
| 16.7 | EOC 및 인터럽트 | 1866–1867 |
| 16.8 | PPB 후처리 | 1868–1871 |
| 16.9 | 입력 Open/Short 감지 | 1872–1873 |
| 16.10–16.11 | 전원 인가 순서 및 ADC 보정 | 1874 |
| 16.12 | ADC 타이밍 | 1875–1877 |
| 16.13 | 동기화·획득창·동시 표본화 등 추가 정보 | 1878–1885 |
| 16.14 | 소프트웨어 예제 | 1886 |
| 16.15 | ADC 레지스터 | 1891–2025 |

**현재 출처 상태:** TI 공식 제품 페이지는 SPRUIW9C Rev.C의 PDF 및 HTML 제공을 표시한다. 공식 PDF는 열리지만 사용 가능한 추출 본문은 Chapter 3 / 인쇄 페이지 약 198에서 끝나며, Chapter 16은 인쇄 페이지 1849부터 시작한다. 따라서 Chapter 16 본문은 아직 검토하지 못했다. Figure 16-12–16-18과 Table 16-35–16-69의 목차 캡션/페이지 위치는 확인했지만, 실제 그림과 레지스터 필드 표는 확보하지 못했다.

- TRM OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1은 후보 매핑만 유지한다.
- SOC, ADC clock/prescaler, resolution, signal mode, ACQPS, trigger/phase, priority, interrupt, DMA/ISR 설정은 모두 TBD.
- SPRSP61C Rev.C Figure 6-45 선행조건을 유지한다.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. 실제 보드 측정·통전·모터 구동·플래싱·HIL 금지.

**1차 출처:** TI TMS320F28003x Technical Reference Manual SPRUIW9C Rev.C, https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf ; 제품 문서 페이지 https://www.ti.com/product/TMS320F280039.


## 2026-12-08 — live refresh and official TI PDF extraction audit (current session)

### GitHub state and exact-head validation
- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `agent/ael-002-48v-modular-servo-brief` HEAD `4d2455b69ddafdfc968b2e1e47aa07735756c236`; PR #4 `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open/Draft/Unmerged; no merge/rebase.
- Enumerated all 11 branch refs; all report `protected=false`.
- Latest compare: PR #3 1,911 ahead / 2 behind / 199 files; PR #4 150 ahead / 3 behind / 11 files.
- Exact-head Actions runs and jobs each inspected once, no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48013978883` SUCCESS 9/9; PR #3 PR `48013988743` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. All listed jobs completed successfully, including KiCad jobs for both PR #3 and PR #4.
- Combined commit-status API has zero contexts for all three exact SHAs; record separately from Actions results.

### Official TI-only SPRUIW9C Rev.C investigation
- Opened TI-hosted PDF through two official indexed variants: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` and `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ts=1781643365273`. The latter extraction reports 13,456 lines, but visible body still reaches only Chapter 3 / printed page approximately 150; the Chapter 16 content is not included in extracted body. Earlier extraction variant reported 10,116 lines and likewise stopped far before Chapter 16.
- Confirmed Chapter 16 TOC metadata: starts printed p.1849; 16.1 p.1850; 16.2 p.1853; 16.3 p.1856–1858; SOC examples 16.4 pp.1859–1861; ADC timing 16.12 pp.1875–1877; register tables begin 16-35 at p.1916 and continue through Table 16-69 p.1988. Figure 16-12 and 16-13 captions are at pp.1876–1877. These are TOC/caption locators only.
- PDF find operations on the 13,456-line extraction return Chapter 16 headings and register-table names only; `ACQPS` and target body phrases do not occur in extracted text. Thus no Chapter 16 prose or register field rows were extracted.
- Screenshot requests for PDF page indices 1875 and 1915 returned inaccessible/internal errors. Do not treat page indices as evidence of page artwork. No guessed URL/GUID/page endpoint and no nonofficial/other-MCU substitution.
- Official TI Driverlib F28003x ADC module guide search result states the `sampleWindow` parameter is in SYSCLK cycles, with 1–512 cycle range, at least one ADCCLK cycle and a datasheet minimum-ns requirement. This is official supporting collateral but does not replace SPRUIW9C Chapter 16 text or authorize a selected ACQPS. Record as collateral only, not as TRM table content.
- TI SPRSP61C Rev.C Table 6-18 remains a separate datasheet cross-check for tSH=(ACQPS+1) SYSCLK cycles and approximately 5 ns pre-end sample-capacitor capture; not TRM evidence and not configuration approval.
- Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual fields/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

### Academy and design boundary
- Updated this evidence note in the Korean-first ADC foundations lesson 15A as an explicit source-status update; general sampling theory remains distinct from device-specific facts.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only. All other ADC settings TBD, including SOC, clock/prescale, resolution/mode, ACQPS, trigger/phase, priority, interrupt and DMA/ISR.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.

### Next action
Continue only with verifiable TI-hosted Chapter 16 delivery routes or page-level content. If the official artifact remains inaccessible, keep the blocker explicit and proceed only with Korean general ADC fundamentals, never device-specific bitfields or settings inferred from TOC or adjacent MCU documents.


## 공식 TRM 증거 상태와 ADC 기초 원리 보충 — 2026-12-08

### 이번 공식 문서 재확인 결과
TI 공식 SPRUIW9C Rev.C PDF의 목차에서 ADC 장(Chapter 16)이 인쇄 p.1849부터 시작하는 것과 관련 표·그림의 제목 및 페이지 위치는 확인했다. 그러나 목차의 제목은 본문 설명이나 레지스터 비트 정의가 아니다. PDF 텍스트 추출은 해당 장의 실제 본문까지 도달하지 못했고, 해당 페이지 열기/이미지 추출도 실패했다. 따라서 Figure 16-12–16-18 그림 자체와 Table 16-35–16-69의 필드, 접근 권한, 리셋값은 아직 검증되지 않았다.

### 장치와 무관한 일반 원리
- **샘플링(sampling)**은 연속적으로 변하는 아날로그 전압을 특정 시점의 값으로 취하는 과정이다. 샘플 시점이 달라지면 같은 파형이라도 얻는 숫자가 달라질 수 있다.
- **샘플 앤드 홀드(sample-and-hold)**는 입력 전압을 짧은 획득 구간 동안 내부 커패시터에 따라가게 한 다음, 변환이 진행되는 동안 그 전압을 유지하는 개념이다. 획득 구간과 변환 구간은 같은 뜻이 아니다.
- 입력 소스의 출력 임피던스, 외부 RC 필터, 배선/기생 성분, ADC 입력 구조는 내부 샘플 커패시터가 목표 전압에 충분히 가까워지는 데 영향을 줄 수 있다. 그러므로 획득 시간을 임의로 짧게 정하면 측정 오차가 커질 수 있다.
- 여러 입력을 순서대로 측정할 때 각 측정은 서로 다른 시점에 이루어진다. 빠르게 변하는 신호에서는 채널 간 시간차가 제어 알고리즘의 오차로 나타날 수 있다.
- 변환 완료(EOC), 인터럽트 발생 시점, CPU가 결과를 읽는 시점은 서로 구분해서 이해해야 한다. 이 개념 설명은 특정 F28003x 레지스터 비트나 설정값을 뜻하지 않는다.

> **장치별 설정 금지선:** 위 원리는 학습용 일반 설명이다. 이 문서만으로 F280039C의 ADC clock, resolution, SOC, trigger, ACQPS, priority, interrupt, DMA/ISR 설정을 선택하지 않는다. IA=A0, IB=B0, IC=C0, VBUS=A1은 후보만 유지하고 나머지는 TBD다. TRM OPEN / NOT SIGNED OFF.

공식 출처: TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev.C, https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (목차/페이지 인덱스 확인만; Chapter 16 본문 증거로 사용하지 않음).


## 2026-12-08 공식 TI HTML 문서 뷰어 확인

TI의 F280039C 제품 페이지에서 SPRUIW9C Rev.C 문서가 PDF와 HTML 두 형식으로 제공되는 것을 확인했다. HTML 뷰어는 Chapter 16의 목차 구조를 노출하며, 16.1–16.15와 함께 16.3.3 ADC Acquisition (Sample and Hold) Window, 16.12 ADC Timings, 16.15 ADC Registers 등의 절 제목을 확인할 수 있다.

그러나 현재 확인 가능한 HTML 추출은 목차/개요에 한정된다. TI가 제공한 관찰 가능한 section GUID 경로를 열어도 본문이 노출되지 않았고, `ADCCTL1` 문자열 검색도 일치 결과가 없다. 따라서 이 경로는 공식 문서 제공 경로의 존재를 확인한 것이지, Chapter 16 본문·레지스터 정의를 확보한 것은 아니다.

- Chapter 16 실제 본문: NOT RETRIEVED
- Figures 16-12–16-18 artwork: NOT RETRIEVED
- Tables 16-35–16-69 필드/접근/리셋 행: NOT RETRIEVED
- TRM: OPEN / NOT SIGNED OFF

공식 링크: [TI F280039C 제품 페이지](https://www.ti.com/product/TMS320F280039C), [TI SPRUIW9C HTML 뷰어](https://www.ti.com/document-viewer/lit/html/SPRUIW9), [관찰된 TI section route](https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1). HTML 뷰어의 목차는 본문 근거로 간주하지 않는다.

장치별 설정 제한은 그대로 유지한다. IA=A0, IB=B0, IC=C0, VBUS=A1은 후보 전용이며 나머지 ADC 설정은 TBD다. 이 학습 문서는 F280039C ADC 설정을 승인하지 않는다.


## 2026-12-08 live refresh — exact-head CI and TI HTML recheck

- Live refs: `main` = `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` = `717169dd3e801cf5797b95a1b8bb22fa88be8088`; PR #4 branch `agent/mandatory-session-closeout` = `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open / Draft / Unmerged. No merge or rebase. Branch inventory: 11; all report `protected=false`. Compare to main: PR #3 1,914 ahead / 2 behind; PR #4 150 ahead / 3 behind.
- Exact-head Actions: main Push `47047728894` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no applicable files); PR #3 Push `48019459357` SUCCESS (9/9) and PR `48019467911` SUCCESS (9/9); PR #4 Push `48004195004` SUCCESS (2/2) and PR `48004204452` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no KiCad changes). Each surfaced run and job list inspected once; no polling. PR #3 KiCad job includes netlist export, hierarchical ERC and C11 disposable-copy checks. This is software/document validation, not physical hardware testing. Combined commit-status contexts are empty and separate from Actions.
- TI official HTML pages reopened: `https://www.ti.com/document-viewer/lit/html/SPRUIW9` and observed `https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1`. Both accessible extractions still render the document outline/TOC, not Chapter 16 body content. The outline lists 16.1–16.15, including SOC/sample-and-hold, timing, calibration and ADC registers, but is not technical prose or register data. Searching the opened document for `ADCCTL1` returns no match. No additional section-body URL/GUID was observed or guessed.
- Retrieval remains: SPRUIW9C Rev.C Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. Official HTML route confirmed, but output remains outline-only. TRM OPEN / NOT SIGNED OFF. No other MCU family or nonofficial source substituted.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: continue TI-hosted HTML navigation only when an actual section link/body response is observable; otherwise maintain the evidence blocker and work only on device-independent Korean ADC fundamentals. Re-fetch changed blobs and inspect exact-head CI before claiming persistence.


## 2026-12-08 — TI 공식 HTML 재탐색 및 장치 독립적 ADC 원리

- TI 공식 HTML 뷰어 `https://www.ti.com/document-viewer/lit/html/SPRUIW9`와 실제로 관찰한 section URL `https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1`를 다시 열었다. Chapter 16 목차 16.1–16.15는 보이나 본문 prose, figure artwork, register field rows는 반환되지 않았다. 추가 section GUID/URL은 관찰되지 않아 생성하거나 추측하지 않았다.
- Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.
- 일반 학습 원리: 이상적 N-bit 단극성 ADC의 이상적 코드 간격은 (1\,LSB=V_{FS}/2^N)로 설명할 수 있다. 이상적 반올림 양자화 모델에서 양자화 오차는 ±0.5 LSB 이내로 모델링하지만, 실제 시스템 오차에는 reference, offset/gain, INL/DNL, noise, 입력 settling, 외부 AFE 오차 등이 추가된다. 실제 endpoint와 성능 보장은 대상 장치의 공식 문서로 확인해야 한다.
- 기존 15A의 표본화, sample-and-hold, RC 정착, source impedance, aliasing, 순차/동시 표본화, PWM 시간축, 측정 오차 예산은 장치 독립적인 학습 내용으로 유지한다. 이 원리로 F280039C의 SOC, ADC clock, resolution/mode, ACQPS, trigger, priority, interrupt, DMA/ISR 또는 channel mapping을 결정하지 않는다.
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; 나머지 ADC 설정 모두 TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — live GitHub refresh and exact-head validation

- Verified refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `f3172067392c349d6bb63160259d32f8ec3640c9` on `agent/ael-002-48v-modular-servo-brief`; PR #4 `e24134876728467a15a8d512511eb3c2ee1813e5` on `agent/mandatory-session-closeout`. Both PRs Open / Draft / Unmerged. Branch count 11; all `protected=false`. Compare: PR #3 1,915 ahead / 2 behind; PR #4 150 ahead / 3 behind. No merge/rebase.
- Exact-head Actions: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48020446871` SUCCESS 9/9; PR #3 PR `48020456249` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. Every surfaced run's jobs inspected once; no polling. PR #3 KiCad job passed CLI setup, custom symbol/footprint checks, netlist export, hierarchical ERC and disposable-copy C11 checks. main and PR #4 KiCad install/ERC/DRC skipped because no applicable KiCad changes. Combined commit-status contexts empty; separate from Actions.
- TI official HTML output remains outline-only; actual Chapter 16 prose, Figures 16-12–16-18 and Tables 16-35–16-69 remain NOT RETRIEVED. No nonofficial or other-MCU substitution.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; TRM OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 11. 센서 스케일링과 오차 전파 — 장치 독립 예제

ADC가 읽는 값은 대개 센서의 물리량 자체가 아니라 AFE가 변환한 전압이다. 따라서 ADC 코드의 불확도와 센서·저항·증폭기의 오차를 분리한 뒤 최종 물리량으로 전파해야 한다.

### 11.1 저항 분압기의 이상 모델

상단 저항을 \(R_T\), 하단 저항을 \(R_B\), 입력 전압을 \(V_{in}\)이라 하면 무부하 이상 모델은

\[
V_{ADC}=V_{in}\frac{R_B}{R_T+R_B},\qquad V_{in}=V_{ADC}\frac{R_T+R_B}{R_B}
\]

이다. 실제 회로에서는 ADC 입력 부하, 저항 허용오차와 온도계수, 필터 커패시터, 보호소자 누설, PCB 오염 및 buffer 입력 특성을 추가로 검토해야 한다. 이 식은 특정 회로의 값이나 부품 선택을 승인하지 않는다.

### 11.2 불확도 전파

일반적인 변환 관계를 \(y=f(x_1,x_2,\ldots,x_n)\)라 두면, 작고 독립적인 표준 불확도에 대한 1차 근사 합성 표준 불확도는

\[
u_y\approx\sqrt{\sum_i\left(\frac{\partial f}{\partial x_i}u_{x_i}\right)^2}
\]

로 계산할 수 있다. 입력 오차가 상관되어 있으면 공분산 항을 포함해야 한다. 데이터시트의 최대 허용오차를 독립 랜덤 오차처럼 RSS 합산해서는 안 되며, 최악값 보증이 필요한 한계에는 별도의 worst-case 분석을 사용한다.

### 11.3 설계 기록 체크리스트

각 오차 항목에 (1) 근거 문서와 조건, (2) 단위, (3) 최대값인지 표준불확도인지, (4) 상관관계, (5) 보정 가능 여부, (6) 최종 물리량 환산 민감도를 기록한다. ADC reference, offset/gain, INL/DNL, quantization, source settling, AFE gain/offset, sensor accuracy를 하나의 숫자로 뭉개지 않는다.

이 절은 장치 독립 교육 내용이다. AEL-002의 IA/IB/IC/VBUS 후보 핀, SOC, ADC clock, resolution/mode, acquisition window, trigger, priority, interrupt 또는 DMA/ISR 설정은 승인하지 않는다.


## 12. ADC 입력 정착시간 — 장치 독립 1차 RC 모델

ADC의 샘플링 스위치가 켜지는 동안 내부 샘플 커패시터는 입력 신호를 따라 충전되어야 한다. 센서 출력 저항, 직렬 저항, 외부 필터와 내부 샘플 커패시터의 조합이 충분히 빠르지 않으면 변환 결과에 정착 오차가 남는다.

### 12.1 단일 시정수의 개념 모델

입력 변화량을 \(\Delta V\), 등가 저항을 \(R_{eq}\), 등가 커패시턴스를 \(C_{eq}\)로 단순화하면 \(\tau=R_{eq}C_{eq}\)이고, 이상적인 1차 응답의 잔류 오차 크기는

\[
|e(t)|=|\Delta V|e^{-t/\tau}
\]

이다. 이는 입력이 계단 형태로 변하고, 선형·시간불변 단일 RC만 존재한다고 가정한 교육용 근사다. 실제 SAR ADC 입력은 스위치 저항, 샘플 커패시터, charge injection, 킥백, 입력 버퍼와 시간에 따라 달라지는 등가 회로를 포함할 수 있으므로 데이터시트의 입력 모델과 settling 조건을 우선해야 한다.

### 12.2 반 LSB 기준의 예시 유도

N비트 ADC의 이상적 전체 입력 범위를 \(V_{FS}\)라 하고, full-scale step을 반 LSB 이하로 정착시키려는 단순 모델이라면

\[
V_{FS}e^{-t_{acq}/\tau}\leq\frac{V_{FS}}{2^{N+1}}
\]

이므로

\[
t_{acq}\geq (N+1)\ln(2)\,\tau
\]

가 된다. 이 관계는 단일 RC full-scale step의 교육용 경계식이지, 특정 MCU의 권장 acquisition window나 실제 ADC 성능 보증식이 아니다. 다중 pole, 불완전한 입력 step, 잡음·오프셋·INL, 기준전압 오차, 샘플링 스위치 동작은 별도 분석 대상이다.

### 12.3 설계 검토 순서

1. 센서의 출력 임피던스와 최대 신호 변화량을 정의한다.
2. 외부 직렬 저항·필터 커패시터·버퍼를 포함한 AFE 전달함수를 정리한다.
3. ADC 공식 입력 모델의 조건과 acquisition-time 제한을 확인한다.
4. 채널 전환 직후의 worst-case 입력 차이와 다중 SOC 스케줄을 평가한다.
5. 오차 예산에서 정착 오차를 quantization·noise·gain/offset 오차와 분리한다.
6. 요구 정착시간이 PWM/제어 주기와 양립하는지 검토하되, 실제 장치 레지스터 값은 공식 근거가 확보될 때까지 TBD로 둔다.

**AEL-002 결정 보류:** IA=A0, IB=B0, IC=C0, VBUS=A1은 후보일 뿐이다. SOC 수, 채널 순서, ADC clock, resolution/mode, trigger, acquisition window, interrupt/DMA는 본 절로 승인하지 않는다.

## 13. ADC 샘플 커패시터 부하와 소스 임피던스 — 장치 독립 모델

ADC 입력은 이상적인 전압계처럼 입력 전류가 항상 0인 부하가 아니다. 많은 SAR 구조에서는 획득 구간에 스위치가 내부 샘플 커패시터를 입력에 연결하므로, 입력 소스가 그 커패시터를 충전해야 한다.

### 13.1 소스 임피던스가 정착에 미치는 영향

단일 등가 저항 R_source + R_switch와 샘플 커패시턴스 C_SH로 단순화하면

τ = (R_source + R_switch) C_SH

이며, 입력 계단 변화 후 남는 이상적 1차 오차는

|e(t)| = |ΔV| exp(-t/τ)

로 근사할 수 있다. 이 식은 단일 RC 모델일 때만 적용한다. 실제 입력 모델은 스위치 비선형성, 샘플 커패시터의 전압 의존성, 기생 커패시턴스, charge injection, kickback 및 외부 필터를 포함할 수 있다.

### 13.2 채널 전환 직후의 전하 공유 직관

이전 채널 전압 V_prev, 새 채널 전압 V_new, 내부 샘플 커패시턴스 C_SH, 새 입력의 등가 소스 커패시턴스 C_S가 순간적으로 전하를 공유한다고 단순화하면

V(0+) ≈ (C_SH·V_prev + C_S·V_new) / (C_SH + C_S)

로 설명할 수 있다. 이는 채널 간 잔류 전압(memory effect)을 이해하기 위한 이상화된 직관 모델이며, 특정 ADC의 내부 스위치 동작이나 정확한 입력 모델이 아니다. 실제 회로에서는 소스 저항이 획득 구간 동안 전하를 공급하고 전압이 시간에 따라 정착한다.

따라서 인접 SOC 채널의 전압 차가 크거나 소스 임피던스가 높으면, 충분한 정착 시간이 없는 경우 이전 채널의 영향이 측정 오차로 나타날 수 있다. 채널 순서만 바꾸면 해결된다고 가정하지 말고, worst-case 채널 전압 차·소스 임피던스·외부 필터·획득 시간의 조합을 평가해야 한다.

### 13.3 AFE 설계의 상충 관계

- 직렬 저항을 키우면 입력 보호와 필터 설계에 도움이 될 수 있지만, 샘플 커패시터 충전 속도를 늦출 수 있다.
- 입력 커패시터를 키우면 짧은 샘플링 펄스 동안 전하 저장소 역할을 할 수 있지만, 센서의 구동 부하와 필터 대역폭·위상 지연을 바꾼다.
- 버퍼 증폭기는 ADC 입력을 구동하는 임피던스를 낮출 수 있지만, 안정성·출력 전류·settling·입력 공통모드·전원 시퀀스·노이즈를 별도로 검토해야 한다.
- RC 필터의 차단 주파수만 맞추는 것으로 ADC 획득 정착이 보장되지는 않는다. 시간영역 acquisition transient와 주파수영역 신호 대역폭을 함께 검토해야 한다.

### 13.4 검토·기록 항목

1. 센서 출력 임피던스 범위와 신호 변화율
2. AFE 직렬 저항, 필터 커패시터, 보호소자 및 버퍼 모델
3. ADC 입력 모델에서 제공되는 샘플 커패시턴스·스위치 저항·획득 제한의 조건
4. 채널 전환 직후 가능한 최대 전압 차이와 순서
5. 정착 오차, 잡음, 양자화, 기준전압, AFE gain/offset 및 센서 오차를 분리한 오차 예산
6. 버퍼를 쓸 경우 안정성·부하 구동·settling 검증 근거

AEL-002 설정 보류: IA=A0, IB=B0, IC=C0, VBUS=A1은 후보만 유지한다. ADC 입력 모델의 실제 수치, SOC 순서, ADC clock, resolution/mode, acquisition window, trigger, priority, interrupt 및 DMA/ISR은 공식 F280039C 근거가 확인될 때까지 TBD다. 본 절은 장치 독립 교육이며 회로·레지스터 설정을 승인하지 않는다.
## 14. 오차 예산: 허용오차, 표준불확도, worst-case를 구분하기

측정 오차를 한 숫자로 합치기 전에 각 항목의 성격을 분리한다.

- **보증 한계 / 허용오차**: 데이터시트가 보장하는 최대·최소 범위. 분포가 주어지지 않으면 곧바로 표준편차로 취급하지 않는다.
- **표준불확도 u(x)**: 측정량 x의 표준편차에 대응하는 불확도 표현. 독립적인 항목은 감도계수와 함께 RSS(root-sum-square)로 결합할 수 있다.
- **Worst-case bound**: 모든 오차 항목이 불리한 방향으로 동시에 놓이는 경계 분석. RSS와 다른 목적이며, 서로 대체하지 않는다.
- **Bias와 random variation**: 보정으로 제거 가능한 일정한 offset과 반복 측정에서 달라지는 잡음을 구분한다.

### 14.1 분압기 비율의 불확도 전파 예

분압기 비율 k = R_B / (R_T + R_B), ADC 입력 전압 V_ADC = k V_IN으로 둔다. 저항값의 작은 변화에 대한 감도계수는

∂k/∂R_B = R_T / (R_T + R_B)^2

∂k/∂R_T = -R_B / (R_T + R_B)^2

이다. R_T와 R_B의 표준불확도가 서로 독립이라고 가정하면

u(k) = sqrt[(∂k/∂R_B · u(R_B))^2 + (∂k/∂R_T · u(R_T))^2]

이고, V_IN과 k도 독립이라고 가정할 때

u(V_ADC) = sqrt[(k · u(V_IN))^2 + (V_IN · u(k))^2]

로 근사할 수 있다. 상관관계가 있으면 공분산 항을 포함해야 하며, 이 RSS 식을 그대로 적용하면 안 된다.

**교육용 수치 예시(실제 AEL-002 부품 선정 아님):** R_T=R_B=10 kΩ, 각 저항 허용오차 ±1%이고, 이 허용오차 안에서 값이 균일 분포한다고 추가 가정한다. 그러면 각 표준불확도는 u(R)=100 Ω/√3=57.7 Ω이고, k=0.5이다. 각 감도계수의 절댓값은 25 µ/Ω이므로 u(k)≈0.00204 (분압비 절대 표준불확도)이다. 즉 분압비 0.5에 대한 상대 표준불확도는 약 0.408%다.

같은 저항 허용오차의 독립적인 최악 조합을 별도로 계산하면 R_B=10.1 kΩ, R_T=9.9 kΩ일 때 k≈0.505이고 반대 조합에서는 k≈0.495다. 따라서 분압비의 worst-case 편차는 약 ±0.005다. 이 ±0.005와 RSS 결과 0.00204는 서로 다른 질문에 답하는 값이며, 하나를 다른 하나 대신 사용하지 않는다.

이 예시에는 ADC offset/gain/INL, reference 오차, 입력 누설, 획득 정착, 열 드리프트, PCB 누설, 센서 오차 및 보정 잔차가 포함되지 않았다. 실제 예산에서는 각 항목의 정의·조건·분포·상관관계·온도 범위·대역폭을 추적해야 한다.

### 14.2 AEL-002 측정 오차 예산 템플릿

| 항목 | 기록할 값 | 결합 원칙 |
|---|---|---|
| 센서 gain/offset | 조건이 명시된 보증 한계 또는 교정 결과 | bias와 random을 분리 |
| 분압 저항 비율 | 실제 저항·공차·온도계수·추적성 | 상관관계 포함한 민감도 전파 |
| AFE 증폭기 | offset, bias current, gain error, noise, drift | 조건별 max와 noise density 구분 |
| ADC reference | initial accuracy, drift, noise, loading | system reference path 전체 검토 |
| ADC core | offset, gain, INL, noise, quantization | 데이터시트 정의와 측정 조건 유지 |
| Sampling/settling | source impedance, acquisition interval, channel step | dynamic error로 별도 평가 |
| PCB/environment | leakage, contamination, thermal gradient, EMI | 환경·레이아웃 조건 명시 |
| Calibration | standard uncertainty, residual, temperature coverage | calibration uncertainty와 residual 분리 |

모든 항목에 대해 provenance class와 출처·revision·page/table·조건을 연결한다. DATASHEET_MAX를 표준불확도로 변환하려면 분포 가정이 필요하며, 그 가정을 문서화한다.

**AEL-002 설정 보류:** 본 절의 저항 예시는 교육용이다. IA=A0, IB=B0, IC=C0, VBUS=A1은 후보만 유지하고 모든 ADC·AFE 실부품값 및 설정은 승인된 근거가 확보될 때까지 TBD다.

## 15. 표본 시각 오차와 clock jitter — 장치 독립 모델

ADC가 입력을 샘플링하는 순간에 아주 작은 시간 오차가 있으면, 입력 신호의 기울기가 큰 순간일수록 전압 오차도 커진다. 이를 이해하려면 먼저 입력을 시간의 함수로 쓴다.

\[
v(t)=V_{pk}\sin(2\pi f_{in}t)
\]

실제 표본 시각이 이상적인 시각에서 \(\Delta t\)만큼 어긋났다면, 작은 시간 오차에 대한 1차 근사는 다음과 같다.

\[
\Delta v \approx \frac{dv}{dt}\Delta t
=2\pi f_{in}V_{pk}\cos(2\pi f_{in}t)\Delta t
\]

따라서 같은 시간 오차라도 입력 주파수 \(f_{in}\)가 높거나 파형의 순간 기울기가 클수록 전압 오차가 커진다. 사인파의 영점 부근은 기울기가 크고, 꼭대기 부근은 기울기가 0에 가까워진다.

### 15.1 RMS jitter와 이상적인 jitter-limited SNR

표본 시각 오차가 평균 0인 작은 랜덤 오차이고 RMS 값이 \(\sigma_t\)라고 하자. 이상적인 단일 사인파에서 jitter만 고려한 근사 SNR은 다음과 같다.

\[
\mathrm{SNR}_{jitter}\approx -20\log_{10}(2\pi f_{in}\sigma_t)\;\mathrm{dB}
\]

이 식은 입력이 사인파이고, 작은 랜덤 시간 오차가 신호와 독립이며, 다른 오차원이 없다는 이상 모델이다. ADC의 양자화·열잡음·왜곡·reference 오차·AFE 잡음·샘플 정착 오차를 포함한 실제 시스템 SNR로 해석하면 안 된다.

**교육용 예:** 입력 주파수 20 kHz, 총 RMS 표본 시간 불확도 1 ns라면

\[
2\pi f_{in}\sigma_t
=2\pi(20\,000)(1\times10^{-9})
\approx1.2566\times10^{-4}
\]

\[
\mathrm{SNR}_{jitter}\approx78.0\;\mathrm{dB}
\]

이는 특정 MCU나 AEL-002의 clock 성능 수치가 아니다. 단지 입력 주파수가 높아지거나 시간 불확도가 커지면 jitter 한계가 빠르게 나빠진다는 계산 예다.

### 15.2 여러 jitter 원인의 결합

서로 독립인 랜덤 시간 오차만 RSS로 결합할 수 있다.

\[
\sigma_{t,total}=\sqrt{\sigma_{clock}^2+\sigma_{aperture}^2+\sigma_{distribution}^2}
\]

clock source, clock distribution, ADC aperture 등 항목의 정의와 측정 대역폭이 같아야 하며, 상관관계가 있으면 공분산 항을 포함해야 한다. 데이터시트의 peak-to-peak jitter, cycle-to-cycle jitter, period jitter, RMS phase jitter는 서로 다른 측정 정의이므로 단위를 시간으로 바꿨다는 이유만으로 같은 값처럼 합산하지 않는다.

### 15.3 anti-alias filter와 jitter를 혼동하지 않기

- Anti-alias filter는 Nyquist 대역 밖의 아날로그 성분이 표본화 후 대역 안으로 접혀 들어오는 것을 줄인다.
- Clock jitter는 표본 시각의 불확도로, 이미 대역 안에 있는 신호에도 기울기에 비례하는 오차를 만든다.
- 필터의 차수와 차단 주파수는 alias 억제, 통과대역 진폭/위상, 잡음 대역폭, 과도응답, 소스 임피던스 및 ADC acquisition 정착을 함께 고려해 정한다.
- 디지털 평균이나 oversampling은 이미 alias된 성분을 원래 주파수로 되돌리지 못한다.

### 15.4 설계 검토 기록

| 항목 | 기록할 내용 |
|---|---|
| 입력 대역 | 관심 신호의 최대 주파수와 진폭 |
| 샘플 시각 | 트리거 기준 시각, 실제 aperture 정의, 시간 변동 |
| clock jitter | RMS/peak-to-peak 등 원래 정의, 적분 대역폭, 출처 |
| ADC aperture jitter | 데이터시트 정의와 조건 |
| 결합 | 독립성 가정 또는 공분산 근거 |
| 필터 | 통과대역 오차, stopband 감쇠, 위상/과도응답 |
| 전체 오차 | jitter, alias, noise, settling, gain/offset을 분리 |

**적용 보류:** 이 절은 일반적인 신호처리·계측 모델이다. F280039C의 aperture jitter나 ADC clock 경로 사양을 대신하지 않는다. 해당 수치는 SPRUIW9C Rev.C 및 정확한 부품 문서에서 확인되기 전까지 TBD다.

### 연습문제 6 — 시간 jitter의 영향

20 kHz 사인파를 RMS jitter 2 ns로 표본화한다고 가정한다. 다른 잡음이 없는 이상적인 jitter-only 모델의 SNR을 구하라.

**풀이:** \(2\pi f\sigma_t=2\pi(20\,000)(2\times10^{-9})\approx2.5133\times10^{-4}\). 따라서 \(\mathrm{SNR}_{jitter}\approx72.0\,\mathrm{dB}\). 이는 실제 ADC의 보장 성능이 아니라 시간 오차의 영향만 분리한 교육용 상한 모델이다.


## 16. 아날로그 anti-alias filter 설계의 균형

### 16.1 왜 디지털 필터보다 먼저 아날로그 필터인가?

ADC는 연속 신호를 표본으로 바꾸는 순간, Nyquist 주파수 \(f_N=f_s/2\)보다 높은 아날로그 성분을 낮은 주파수 위치로 접어 넣을 수 있다. 이를 aliasing이라고 한다. 일단 서로 다른 아날로그 주파수가 같은 디지털 주파수로 겹치면, 변환 뒤의 디지털 필터만으로 원래 주파수를 구별해 복원할 수 없다.

따라서 anti-alias filter는 ADC 앞의 아날로그 경로에서 불필요한 고주파 에너지를 줄이는 역할을 한다. 단, "Nyquist보다 높은 모든 성분을 완전히 제거"하는 이상적인 벽돌벽 필터는 실제로 구현할 수 없다. 실제 설계는 관심 신호 대역, 샘플링 주파수, 허용 passband 오차, 필요한 stopband 감쇠, 필터 차수와 부품/증폭기 한계를 함께 정하는 절충이다.

### 16.2 1차 RC 저역통과의 기본식

이상적인 소스 저항 \(R\)과 커패시터 \(C\)로 구성된 1차 RC 저역통과를 생각하자.

\[
f_c=\frac{1}{2\pi RC},\qquad
|H(f)|=\frac{1}{\sqrt{1+(f/f_c)^2}}
\]

진폭 응답을 dB로 나타내면

\[
A_{dB}(f)=20\log_{10}|H(f)|
=-10\log_{10}(1+(f/f_c)^2)
\]

이다. 차단 주파수 \(f_c\)에서 크기는 \(1/\sqrt{2}\), 즉 약 -3.01 dB다. 1차 필터의 고주파 감쇠 기울기는 충분히 높은 주파수에서 약 -20 dB/decade다.

### 16.3 수치 예제 — 단일 RC가 모든 요구를 해결하지 못하는 이유

교육용 가정을 둔다.

- 표본화 주파수 \(f_s=20\,\mathrm{kHz}\), 따라서 \(f_N=10\,\mathrm{kHz}\)
- 관심 신호 대역: DC–2 kHz
- 단일 RC의 \(f_c=5\,\mathrm{kHz}\)

그러면

| 주파수 | 의미 | 1차 RC 진폭 응답 |
|---:|---|---:|
| 2 kHz | 관심 대역 끝 | 약 -0.64 dB |
| 5 kHz | 차단 주파수 | 약 -3.01 dB |
| 10 kHz | Nyquist | 약 -6.99 dB |
| 100 kHz | 고주파 간섭 예 | 약 -26.03 dB |

이 예제는 관심 대역 끝에서 이미 약 0.64 dB가 줄고, Nyquist에서 약 7 dB만 줄인다. 특정 시스템이 요구하는 alias 억제량이 40 dB 또는 60 dB라면 단일 1차 RC만으로는 충분하지 않다. 또한 100 kHz 성분은 20 kHz 표본화에서 낮은 주파수로 접혀 들어갈 수 있으므로, Nyquist 바로 위만 검사해서는 안 된다.

**핵심:** 차단 주파수를 낮추면 고주파 감쇠는 좋아지지만 관심 대역의 진폭/위상 오차가 커진다. 차단 주파수를 높이면 통과대역은 평탄해지지만 alias 억제는 약해진다.

### 16.4 차수를 높일 때 생기는 새로운 비용

이상적인 독립 1차 stage를 \(n\)개 cascade하면 크기 응답은 각 stage 크기의 곱이고 dB 감쇠는 합산된다. 하지만 실제 회로에서는 다음 사항이 중요하다.

- 각 RC stage의 로딩 때문에 단순히 각 차단 주파수를 곱셈/합산한 응답이 되지 않을 수 있다. 버퍼 또는 정확한 다단 전달함수 해석이 필요하다.
- 2차 이상 필터는 더 가파른 stopband 감쇠를 얻을 수 있지만, Q에 따라 passband peaking과 step overshoot가 생길 수 있다.
- 차수가 높아질수록 위상 지연과 group delay가 커질 수 있다. 시간 정렬이 중요한 전류/전압 채널 사이에서는 진폭 응답만으로 판단하면 안 된다.
- 저항 열잡음, 증폭기 전압/전류 잡음, 바이어스 전류 오차 및 부품 공차가 추가된다.
- 증폭기 기반 active filter는 GBW, slew rate, 출력 구동 능력, capacitive-load 안정성, common-mode/output swing 및 전원 범위를 확인해야 한다.
- ADC의 sample-and-hold 입력은 샘플 순간에 동적 부하가 된다. 필터 출력 임피던스가 높으면 acquisition settling이 나빠질 수 있으므로 필터 설계와 ADC 입력 구동을 따로 최적화하면 안 된다.

### 16.5 필터 사양을 먼저 문장으로 쓰기

필터 차수나 부품값을 먼저 정하지 말고 다음을 요구사항으로 기록한다.

| 요구 항목 | 설계 질문 |
|---|---|
| Passband | 실제 측정하려는 최대 신호 주파수는 얼마인가? 허용 진폭/위상 오차는? |
| Sampling | 표본화 주파수와 변동 범위는? 동기 표본화인가? |
| Stopband | 어떤 주파수 성분이 alias 위험을 만드는가? 각 간섭 대역의 최소 감쇠는? |
| Dynamic range | 최대 신호와 간섭이 합쳐져도 AFE/ADC 입력이 포화되지 않는가? |
| Noise | 저항·증폭기·reference 잡음이 목표 입력 환산 잡음보다 작은가? |
| Settling | 입력 step 또는 채널 전환 후 acquisition 시점까지 필요한 정확도로 정착하는가? |
| Timing | 필터 group delay와 채널 간 delay mismatch가 제어/계측에 허용되는가? |
| Tolerance | R/C 공차와 온도 계수에 따른 차단 주파수 및 Q 변화를 계산했는가? |

### 연습문제 7 — 단일 RC의 감쇠 계산

\(f_c=4\,\mathrm{kHz}\)인 이상적인 1차 RC에서 \(f=12\,\mathrm{kHz}\)의 진폭 감쇠를 dB로 구하라.

**풀이:** \(f/f_c=3\)이므로 \(A_{dB}=-10\log_{10}(1+3^2)=-10\log_{10}(10)=-10\,\mathrm{dB}\). 이는 해당 주파수의 진폭이 입력의 약 0.316배가 된다는 뜻이다. 필터 하나의 이 수치만으로 실제 anti-alias 성능을 승인할 수는 없다.

**AEL-002 적용 보류:** 실제 current/voltage sensor bandwidth, PWM ripple spectrum, control-loop phase budget, sample rate, source impedance, ADC acquisition time 및 allowable alias energy가 검증되기 전까지 filter order, R/C, op amp 및 cutoff는 모두 TBD다.


## 17. Filter order, Q, phase and group-delay tradeoffs

A filter is not described completely by its cutoff frequency. Its magnitude response, phase response, transient behavior, component sensitivity and source/load interaction all matter.

### 17.1 What filter order changes

For an ideal low-pass filter whose asymptotic poles are all first-order, each pole contributes approximately -20 dB/decade after its corner region. An idealized n-pole response therefore approaches -20n dB/decade. This is a slope, not a guarantee of a particular attenuation at every stopband frequency.

Increasing order can improve rejection of high-frequency interferers, but it also adds:
- more phase rotation and potentially more group delay;
- more components and tolerance accumulation;
- additional amplifier noise, bias and stability constraints in active implementations;
- more sensitivity to loading and parasitic capacitance;
- possible passband peaking or time-domain overshoot if damping is inadequate.

### 17.2 Second-order low-pass model and Q

A normalized second-order low-pass can be written as

\[
H(s)=\frac{\omega_0^2}{s^2+(\omega_0/Q)s+\omega_0^2}
\]

where \(\omega_0=2\pi f_0\) is the natural angular frequency and Q is the quality factor. Q describes damping: a higher Q means less damping and can create a resonant bump near the corner; a lower Q gives a more heavily damped response.

For common textbook prototypes:
- Butterworth: maximally flat magnitude in the passband; a second-order section has \(Q=1/\sqrt{2}\approx0.707\).
- Bessel: prioritizes a smooth, nearly constant group delay in the passband and a well-behaved time response; its magnitude rolls off more gently for a comparable order.
- Chebyshev: obtains a steeper transition for a given order by accepting passband or stopband ripple, depending on the type.

These are prototype families, not a universal ranking. Choose the response from the signal's amplitude-error, timing and alias-rejection requirements.

### 17.3 Phase and group delay

The phase response is \(\phi(\omega)\). Group delay is

\[
\tau_g(\omega)=-\frac{d\phi(\omega)}{d\omega}
\]

A constant group delay across the useful band mostly shifts a waveform in time. A frequency-varying group delay distorts waveform shape because different frequency components are delayed by different amounts.

For multiple measurement channels, the important quantity may be channel-to-channel delay mismatch, not only each channel's absolute delay. A matched filter topology and component tolerance analysis are needed when phase-current or voltage channels are compared at a common control instant. A filter can meet a magnitude mask and still fail a timing requirement.

### 17.4 A practical comparison sequence

1. Define the useful signal band and maximum allowed magnitude error.
2. List out-of-band interferers and their amplitudes; derive the required attenuation before they can alias into the band of interest.
3. Compare Butterworth, Bessel and Chebyshev responses against both magnitude and group-delay limits.
4. Evaluate Q tolerance, passband peaking, step overshoot and settling.
5. Include loading, source impedance, amplifier GBW/slew rate/noise and ADC acquisition loading.
6. Recalculate worst component corners and channel mismatch; do not select an order or Q from the nominal curve alone.

## 18. Sample-and-hold acquisition settling — device-independent model

An ADC input often behaves like a switched capacitor: during the acquisition interval, an internal sampling capacitor is connected to the external signal path. The source must transfer enough charge before the sampling switch opens. A high source impedance, large filter resistance, large sampling capacitance, short acquisition interval or large channel-to-channel voltage step can leave a residual error.

### 18.1 Single-pole settling approximation

For a simple first-order equivalent with time constant \(\tau=R_{eq}C_{eq}\), the residual error after a step is

\[
e(t)=e_0e^{-t/\tau}
\]

To reduce a full-scale step residual below half an LSB for an ideal N-bit converter,

\[
\frac{|e(t)|}{V_{FS}}\leq\frac{1}{2^{N+1}}
\quad\Rightarrow\quad
t_{acq}\geq (N+1)\ln(2)\,R_{eq}C_{eq}
\]

This idealized model gives about 9.01 time constants for 12 bits and 11.78 time constants for 16 bits. It is a teaching bound, not a device-specific acquisition-time recommendation.

### 18.2 Why the real path is more complicated

The effective resistance may include sensor output resistance, divider resistance, filter resistance, amplifier output impedance and switch resistance. The effective capacitance may include the ADC sample capacitor, external capacitor, pin parasitics and amplifier/load capacitance. The ADC's switched-capacitor input can also disturb the amplifier output; amplifier recovery and stability must be checked.

When scanning channels, a large voltage difference between consecutive channels can make the previous sample's residual charge visible in the next conversion. A dummy conversion or longer acquisition window can sometimes help, but the correct remedy depends on the actual ADC architecture and timing rules. Do not assume such a remedy without the target device's official documentation.

### 18.3 Settling verification checklist

- State the maximum source impedance across signal and temperature range.
- Obtain the target ADC's sample-capacitance, switch-resistance and acquisition specifications from the exact device manual/datasheet.
- Calculate the worst channel step, including full-scale transitions.
- Include external filter impedance and amplifier closed-loop output impedance.
- Check amplifier settling, slew rate, output swing, capacitive-load stability and recovery.
- Allocate a residual-error budget in input-referred volts or LSB.
- Verify channel order and acquisition timing only after the device-specific register documentation is available.

**AEL-002 hold:** F280039C acquisition window, ADC clock, SOC order, trigger, resolution and mode remain TBD. The equation above must not be used to invent a register value.

## 19. Complete measurement uncertainty budget — worked generic example

An uncertainty budget is a structured accounting of how imperfect knowledge and measurement variation affect a reported result. It is not the same as a list of worst-case component tolerances. Every term needs a definition, unit, input-referred value, evaluation method, distribution or limit, temperature/bandwidth condition, correlation assessment and evidence source.

### 19.1 Separate error, uncertainty and tolerance

- Error is the difference between a measured value and a reference value.
- A tolerance or maximum error limit is a specification boundary; it is not automatically a one-standard-deviation uncertainty.
- Standard uncertainty \(u_i\) is expressed like a standard deviation. A rectangular bound \(\pm a\) may be converted to \(u=a/\sqrt{3}\) only when a uniform distribution is justified.
- Type A evaluation uses statistical analysis of repeated observations.
- Type B evaluation uses other information such as calibration certificates, data sheets, resolution, environmental bounds or engineering models.

Keep known correction terms separate from the uncertainty remaining after correction. Do not count the same source twice.

### 19.2 Combine independent standard uncertainties

If input-referred terms are independent, the combined standard uncertainty is

\[
u_c=\sqrt{\sum_i u_i^2}
\]

If terms are correlated, use the covariance form

\[
u_c^2=\sum_i c_i^2u_i^2+
2\sum_{i<j}c_ic_j\,\mathrm{cov}(x_i,x_j)
\]

where \(c_i\) is the sensitivity coefficient mapping input quantity \(x_i\) into the reported result. For a directly input-referred voltage contribution, the sensitivity coefficient is already included in the listed value.

A conservative bounded-error calculation is different: if independent sign and probability information is unavailable, add the applicable absolute bounds arithmetically. Do not RSS worst-case limits merely because the RSS result is smaller.

### 19.3 Synthetic worked example (not a product specification)

Assume an imaginary instrument reports a voltage near 5 V. The following values are deliberately synthetic, already referred to the input, and are used only to demonstrate arithmetic.

| Contribution | Evaluation class | Standard uncertainty (mV) | Comment |
|---|---|---:|---|
| Sensor calibration residual | Type B | 1.50 | After applying the calibration correction |
| Divider ratio | Type B | 0.80 | Includes the stated ratio uncertainty |
| Amplifier offset/drift | Type B | 0.60 | Integrated over the assumed temperature range |
| Reference uncertainty | Type B | 0.50 | Input-referred contribution |
| ADC quantization | Type B | 0.289 | Uniform quantization model with 1 mV LSB: LSB/√12 |
| Analog noise | Type A | 0.70 | RMS estimate over the defined measurement bandwidth |
| Repeatability | Type A | 0.90 | Standard error of the reported mean, not raw sample standard deviation |
| Residual temperature effect | Type B | 0.40 | After correction and within the assumed range |
| Residual acquisition settling | Type B | 0.50 | Verified residual bound converted under an explicit distribution assumption |

If, and only if, these standard uncertainties are independent and the listed definitions do not overlap,

\[
u_c=\sqrt{1.50^2+0.80^2+0.60^2+0.50^2+0.289^2+
0.70^2+0.90^2+0.40^2+0.50^2}
\approx2.30\;\mathrm{mV}
\]

For an illustrative coverage factor \(k=2\),

\[
U=k u_c\approx4.60\;\mathrm{mV}
\]

The expanded uncertainty is therefore reported as approximately 4.6 mV only under the stated assumptions. The factor \(k=2\) is not automatically a guaranteed 95% interval for every distribution or small sample count; effective degrees of freedom and coverage probability may require a more careful treatment.

### 19.4 Keep bounded systematic effects visible

Suppose a separate review identifies uncorrected signed bias limits of ±0.8 mV for residual gain, ±0.6 mV for residual offset and ±0.4 mV for an environmental gradient. If their signs are unknown and no justified probability model exists, the conservative bound is ±1.8 mV by arithmetic addition. Do not silently mix this bound into the 2.30 mV RSS budget or count the same offset/drift terms again.

The report should state both the stochastic/standard uncertainty result and any remaining bounded bias. If a defensible distribution is later assigned to a bounded term, document the rationale before converting it to standard uncertainty.

### 19.5 Complete budget record template

| Field | Required record |
|---|---|
| Measurand | Exact quantity, operating point and reference plane |
| Measurement model | Equation mapping sensors, divider, AFE, reference and ADC code to the measurand |
| Correction | Applied offset/gain/temperature/calibration corrections |
| Contribution | Unique physical source; avoid duplicate accounting |
| Sensitivity | Derivative of result with respect to the input contribution |
| Evaluation | Type A or Type B and method |
| Distribution | Normal, rectangular, triangular, measured distribution, or justified bound |
| Standard uncertainty | Input-referred value and unit |
| Correlation | Shared reference, common temperature, common clock, common calibration or other covariance |
| Conditions | Temperature, supply, frequency, bandwidth, source impedance, sample timing |
| Provenance | DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED or MEASURED, plus document revision/page/table |
| Combination | RSS with covariance, Monte Carlo, or conservative bounded sum |
| Coverage | Combined standard uncertainty, coverage factor, degrees of freedom and expanded uncertainty |
| Residual risk | Unmodelled effects, excluded terms and validity range |

### 19.6 Final review rules

1. Convert every term to the same measurand and reference plane before combining.
2. Apply sensitivity coefficients; do not add raw component tolerances directly when the circuit gain or transfer function scales them.
3. Separate repeatability/noise from calibration bias, drift and maximum specification limits.
4. Include covariance for common references, shared thermal effects, shared clock paths and correlated calibration terms.
5. Use Monte Carlo or nonlinear propagation when linear sensitivity approximations are invalid.
6. State bandwidth and averaging interval because noise and repeatability depend on them.
7. Recompute at operating corners; a nominal-point budget is not a worst-case guarantee.
8. Keep unknown contributions visible as TBD rather than setting them to zero.

**AEL-002 application hold:** This example is not an AEL-002 error budget. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. Sensor transfer functions, divider values, AFE, reference, ADC mode/resolution, sample timing, bandwidth, temperature range and calibration process are not approved. All device-specific values remain TBD.


## 20. Sampling jitter and timing uncertainty

Sampling jitter is uncertainty in the instant at which the ADC captures the input. It differs from quantization error: quantization changes the reported amplitude code, while timing error samples the waveform slightly early or late.

### 20.1 Convert time error into voltage error

For a small sampling-time displacement Δt, a first-order Taylor approximation gives

\[
\Delta v \approx \frac{dv}{dt}\Delta t
\]

If timing error is zero-mean random jitter with standard deviation σ_t, and the local signal slope is effectively fixed over the jitter interval,

\[
u_{v,\mathrm{jitter}}\approx\left|\frac{dv}{dt}\right|\sigma_t
\]

For a sine wave v(t)=Vp sin(2π f_in t), the maximum slope magnitude is 2π f_in Vp. The approximate random-jitter-limited SNR for a full-scale sine is

\[
\mathrm{SNR}_{jitter}\approx-20\log_{10}(2\pi f_{in}\sigma_t)\;\mathrm{dB}
\]

This random-jitter model does not describe deterministic periodic timing modulation as broadband noise; deterministic jitter can create discrete sidebands/spurs and must be analyzed separately.

### 20.2 Synthetic numerical example

Assume only for illustration: f_in=10 kHz and RMS random sampling jitter σ_t=1 ns, with an ideal full-scale sine and no other noise or distortion.

\[
2\pi f_{in}\sigma_t=2\pi(10^4)(10^{-9})\approx6.28\times10^{-5}
\]

\[
\mathrm{SNR}_{jitter}\approx84.0\;\mathrm{dB}
\]

At 100 kHz with the same 1 ns jitter, the estimate falls by 20 dB to approximately 64.0 dB. These are synthetic teaching values, not ADC performance or timing specifications.

### 20.3 Identify timing contributors without double counting

Potential contributors include reference-clock phase noise and distribution jitter; timer/PWM event quantization; trigger-path propagation variation; ADC aperture uncertainty; and supply/substrate coupling that modulates clock or trigger thresholds.

Do not blindly RSS every item. Determine whether each is random, deterministic, bounded, periodic, independent or correlated. Check whether a published aperture-jitter number already includes internal clock contributions; avoid counting the same clock path twice.

For independent zero-mean random timing terms:

\[
\sigma_{t,total}=\sqrt{\sigma_{t,1}^2+\sigma_{t,2}^2+\cdots+\sigma_{t,n}^2}
\]

For correlated terms, include covariance. For deterministic bounded timing errors without a justified probability model, preserve a separate worst-case bound rather than silently converting it into RMS jitter.

### 20.4 Add jitter to the measurement uncertainty budget

Translate timing uncertainty to input-referred voltage using the maximum or appropriately evaluated local signal slope. For PWM-synchronous sampling, distinguish commanded trigger-time uncertainty, physical ADC-aperture uncertainty relative to that trigger, and actual waveform movement caused by switching and analog settling. The last item is not necessarily clock jitter; it may be deterministic signal disturbance or model error and deserves its own term.

A complete budget should include random aperture/clock/trigger jitter (standard uncertainty in seconds, then input-referred volts using signal slope) and a separate row for deterministic trigger-phase or switching-coupling bounds. State bandwidth, waveform slope, trigger relationship, distribution, correlation and evidence source.

### 20.5 Device-independent verification checklist

1. Define the measurand and exact physical sampling instant.
2. Specify input bandwidth and maximum signal slope.
3. Separate random phase noise/jitter from deterministic periodic modulation and bounded trigger displacement.
4. Obtain clock, trigger and aperture specifications from the exact target-device documentation; do not substitute generic family values.
5. Check common-clock correlations across simultaneously sampled channels.
6. Translate time uncertainty into volts or the measurand using the sensitivity derivative.
7. Combine independent standard uncertainties with RSS, correlated terms with covariance, and unsupported bounded errors with conservative arithmetic bounds.
8. Verify that signal settling and switching transients are not mislabeled as jitter.

**AEL-002 hold:** No SYSCLK, ADCCLK, PWM period, trigger phase, ADC aperture uncertainty, SOC assignment or sampling-jitter limit is selected. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. Every other ADC setting remains TBD.


## 21. ADC source, filter and acquisition co-design

The analog front end and the ADC sample-and-hold circuit are one coupled system. Designing the external low-pass filter in isolation can produce a clean-looking Bode plot while still allowing acquisition kickback, channel memory or amplifier recovery error at the sampling instant.

### 21.1 A useful generic equivalent circuit

Model the sensor and its output impedance as a Thevenin source. Add any divider and series filter resistance, the amplifier's closed-loop output impedance, the ADC sampling switch resistance, and the effective sampling capacitance. An external capacitor at the ADC pin may act as a local charge reservoir. The exact values and topology are device- and circuit-specific; this equivalent is a reasoning aid, not an ADC input model for a named MCU.

For a first-order external RC section,

\[
f_c=\frac{1}{2\pi R_f C_f}
\]

Reducing the cutoff can improve out-of-band attenuation, but increasing R_f also increases source impedance and can make the acquisition transient harder to settle. Increasing C_f can reduce the immediate voltage disturbance from a sampling event, but increases the time needed for the sensor or amplifier to restore the node after a disturbance. The filter, buffer and acquisition window therefore need a joint error-and-timing budget.

### 21.2 Charge sharing intuition and its limits

A simplified charge-sharing picture is useful: if an external capacitor C_f at voltage V_in is suddenly connected to a sampling capacitor C_s initially at V_prev, the idealized immediate shared voltage is

\[
V_{share}=\frac{C_fV_{in}+C_sV_{prev}}{C_f+C_s}
\]

and the initial disturbance from V_in is

\[
|\Delta V|=\frac{C_s}{C_f+C_s}|V_{in}-V_{prev}|
\]

This deliberately simplified relation ignores switch charge injection, nonlinear capacitance, amplifier dynamics, parasitics and the actual ADC input network. It explains why a larger local reservoir can reduce the instantaneous kick, but it does not prove that a selected capacitor is stable, accurate or suitable. The amplifier must recover before the next relevant sample, and the external capacitor must not destabilize its output stage.

### 21.3 Channel-to-channel memory

A multiplexed ADC may sample a new channel after the sampling capacitor held charge from the previous channel. If the channel voltage step is large, residual memory can appear as a code error on the next channel. A simple single-pole model gives a decaying residual:

\[
e(t)=e_0e^{-t/\tau}
\]

The worst case is not necessarily a steady reading on one channel; it may be a full-scale transition from the preceding channel, combined with the highest source impedance and the shortest available acquisition interval. Evaluate the largest plausible channel-to-channel step, not only each channel's own small-signal bandwidth.

A dummy conversion, channel reordering, a stronger buffer or a longer acquisition interval may be possible remedies in some architectures. None is universal. Select a remedy only after the exact converter's input model, conversion scheduling and timing rules are confirmed.

### 21.4 Filter delay versus the physical sampling instant

An analog filter changes both amplitude and phase. Group delay is frequency-dependent for many practical filters, so a filtered phase-current waveform may represent an earlier physical instant than an unfiltered or differently filtered voltage waveform. In a control system, this mismatch can look like a sensor timing error even when the ADC trigger itself is perfectly repeatable.

Keep three effects separate:

1. **Analog path delay:** sensor, amplifier and filter phase/group delay.
2. **Acquisition settling:** residual error while the sampling network acquires the instantaneous input.
3. **Sampling-time uncertainty:** random aperture/clock/trigger jitter and bounded trigger displacement.

Do not correct one category by silently changing another. For multi-channel comparisons, evaluate differential group delay and channel mismatch across the useful signal band, not only the nominal cutoff frequency.

### 21.5 PWM-synchronous measurement and disturbance separation

In a switching converter, the input may contain repeatable switching ripple and edge-related transients. Sampling at a repeatable PWM phase can make some disturbance deterministic and phase-locked; it does not make that disturbance disappear. Random timing jitter instead changes the sampling instant from cycle to cycle. A fixed trigger offset, edge-coupled spike, filter recovery tail and random aperture jitter are different error mechanisms and should occupy separate rows in the analysis.

A conceptual timing review should identify the switching edges, sensor/AFE response, quiet measurement interval, ADC acquisition interval and the physical instant represented by the filtered signal. Do not assign a PWM trigger phase or ADC SOC schedule from this generic discussion; the target device's verified timing documentation and the actual power-stage constraints are prerequisites.

### 21.6 Worked generic design review (hypothetical values only)

Suppose an imaginary sensor path uses R_f=1 kΩ and C_f=1 nF. Its one-pole corner is approximately 159 kHz. This number alone says nothing about whether the ADC acquisition will settle. If a hypothetical 20 pF sampling capacitor at a different initial voltage is connected to the 1 nF reservoir, the ideal charge-sharing fraction is about 1.96% of the channel-to-channel voltage step. The real result can differ because the ADC switch, amplifier, pin parasitics and layout are not represented.

The correct next calculation is not to copy that fraction into an accuracy claim. Instead, build a time-domain source-recovery model, include the actual worst-case channel step, check amplifier stability with the external capacitance, and compare the residual at the end of the real acquisition interval with the allocated input-referred error. Until the exact converter model and timing are known, this example remains a teaching illustration only.

### 21.7 Integrated review checklist

- Draw the sensor/divider/filter/buffer/ADC input equivalent circuit and mark every impedance and capacitance source.
- Check passband magnitude, stopband attenuation, filter order/Q, group delay and component corners.
- Check amplifier noise, bandwidth, slew rate, output swing, settling and capacitive-load stability.
- Model the ADC's actual sampling network and worst preceding-channel voltage.
- Check acquisition settling at worst source impedance, temperature and component tolerance.
- Separate deterministic switching disturbance, analog delay, acquisition residual and random timing jitter.
- Translate each contribution to the same input-referred measurand before building the uncertainty budget; include covariance for shared references, clocks and thermal effects.
- Keep any unknown device parameter or unverified timing setting explicitly TBD.

**AEL-002 hold:** This section selects no R, C, amplifier, cutoff, filter order/Q, ADC acquisition duration, SOC sequence, trigger phase or sampling rate. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. All other ADC settings remain TBD.



## 7. 표본 시각 오차와 sampling jitter

ADC가 읽는 값은 단순히 "해당 PWM 주기의 전류"가 아니라 실제 aperture 시각의 입력값이다. 트리거 경로 지터, 타이머/클록 지터, ADC aperture 불확도, 동기화 오차를 구분한다.

입력이 \(v(t)\), 명목 표본 시각이 \(t_s\), 실제 시각 오차가 \(\delta t\)이면 작은 시간 오차에 대한 1차 근사는 다음과 같다.

\[
\delta v \approx \left.\frac{dv}{dt}\right|_{t_s}\delta t
\]

따라서 시간 오차의 표준불확도가 \(u_t\)일 때, 해당 시점의 기울기를 알고 있는 조건부 전압 표준불확도는

\[
u_{v,jitter}\approx \left|\frac{dv}{dt}\right|u_t
\]

이다. 기울기가 큰 스위칭 에지 근처에서 같은 지터가 더 큰 전압 오차를 만든다. 반대로 ripple이 작고 기울기가 완만한 구간을 표본화하면 시간 지터 민감도가 줄어든다. 단, 스위칭 과도구간을 피하는 것만으로 입력 settling이나 aliasing 문제가 해결되는 것은 아니다.

정현파 \(v(t)=A\sin(2\pi f_{in}t)\)의 최대 기울기는 \(2\pi f_{in}A\)이다. 작은 무작위 RMS aperture jitter \(\sigma_t\)만 존재한다고 가정한 이상적 jitter-limited SNR 근사는

\[
SNR_{jitter}=-20\log_{10}(2\pi f_{in}\sigma_t)
\]

이다. 이는 입력이 단일 정현파이고 지터가 독립적인 작은 무작위 시간 오차라는 가정의 한계식이다. PWM 트리거의 결정적 위상 오차, 주기적 지터, 클록 위상잡음, 다중 톤 입력에는 그대로 적용하지 않는다.

여러 시간 오차가 서로 독립이고 표준불확도로 표현될 수 있을 때만

\[
u_t=\sqrt{u_{trigger}^2+u_{clock}^2+u_{aperture}^2+u_{sync}^2}
\]

로 결합한다. 공통 클록에서 유래한 상관 오차는 공분산 항을 포함해야 한다. 고정 지연 또는 알려진 PWM 위상 편차는 무작위 지터와 합쳐 RSS 처리하지 말고 별도의 보정/최악조건 항목으로 관리한다.

## 8. 필터 차수, Q, 진폭 응답과 group delay

필터는 단지 "차단 주파수" 하나로 설명할 수 없다. 적어도 통과대역 이득, 차단대역 감쇠, 위상, group delay, 과도응답, 부품 공차 및 소스/부하 임피던스를 함께 본다.

### 8.1 차수와 감쇠 기울기

서로 독립적으로 버퍼링되어 상호 부하가 무시되는 이상적 1차 pole \(n\)개를 직렬 연결한 경우, 충분히 높은 주파수에서 점근 감쇠 기울기는 약 \(20n\) dB/decade이다. 실제 passive RC ladder는 각 단이 서로 로딩하므로 각 단의 독립 전달함수를 단순 곱한 값과 달라질 수 있다.

- 1차: 완만한 감쇠, 낮은 복잡도와 비교적 단순한 위상.
- 2차 이상: 더 가파른 stopband 감쇠가 가능하지만 위상 회전, group-delay 변화, 부품 민감도와 과도응답을 검토해야 한다.
- 차수를 올리는 목적은 alias 대역 감쇠 요구를 만족시키는 것이지, 높은 차수가 언제나 더 좋은 측정이라는 뜻은 아니다.

### 8.2 2차 표준 저역통과와 Q

대표적인 2차 저역통과 전달함수는

\[
H(s)=\frac{\omega_0^2}{s^2+\frac{\omega_0}{Q}s+\omega_0^2}
\]

이다. 여기서 \(\omega_0=2\pi f_0\), \(Q\)는 감쇠 정도를 나타내는 무차원 품질계수다. 동일한 \(f_0\)라도 Q가 달라지면 차단 부근의 peak, 감쇠 속도, 위상 및 step 응답이 달라진다.

- Butterworth: 통과대역 진폭이 최대 평탄(maximally flat). 2차의 Q는 \(1/\sqrt{2}\approx0.707\).
- Bessel: 통과대역 group delay의 평탄성과 파형 보존을 중시한다. 같은 차수의 Butterworth보다 차단대역 감쇠가 완만할 수 있다.
- Chebyshev: 허용 ripple을 대가로 더 가파른 전이대역을 얻는다. ripple과 위상/과도응답을 수용할 수 있는지 검토한다.

Q가 큰 공진형 응답은 차단 주파수 부근의 peak와 ringing을 만들 수 있다. 따라서 ADC anti-alias filter를 선택할 때 차단대역 감쇠만 비교하지 말고 step settling 및 control phase budget을 함께 확인한다.

### 8.3 위상과 group delay

주파수 응답을 \(H(j\omega)=|H(j\omega)|e^{j\phi(\omega)}\)로 쓰면 group delay는

\[
\tau_g(\omega)=-\frac{d\phi(\omega)}{d\omega}
\]

이다. group delay는 특정 주파수 부근의 신호 포락선/좁은 대역 성분이 지연되는 정도를 나타낸다. 순수 시간 지연 \(T\)는 \(\phi=-\omega T\), \(\tau_g=T\)로 일정하다.

단일 1차 RC 저역통과의 시간상수를 \(\tau=RC\)라 하면

\[
\tau_g(\omega)=\frac{\tau}{1+(\omega\tau)^2}
\]

이다. 즉 지연은 주파수에 따라 달라진다. 여러 stage가 이상적으로 cascade되면 위상과 group delay는 각 stage의 값을 더하지만, 실제 회로의 상호 로딩·증폭기 feedback·기생성분을 포함한 전체 전달함수로 계산해야 한다.

제어 루프에서 필터 위상은 전류 피드백의 유효 위상을 늦춘다. 특정 제어 대역 \(f_c\)에서 필터 위상 \(\phi(f_c)\)와 group delay를 확인하고, 센서/절연 증폭기/ADC aperture/계산/ PWM update 지연을 포함한 전체 지연 예산에 반영한다. group delay 하나만으로 임의의 비정현파 파형의 모든 지연을 대체하지 않는다.

## 9. 완전한 측정 불확도 예산

불확도 예산은 "오차 항목을 모두 더한 숫자"가 아니다. 각 항목의 정의, 입력 근거, 확률 모델, 감도계수, 상관관계, 온도/주파수/진폭 조건을 기록한다.

측정 결과 \(y=f(x_1,\ldots,x_m)\)에 대해 각 입력의 표준불확도를 \(u(x_i)\), 감도계수를 \(c_i=\partial f/\partial x_i\)라 하면 1차 불확도 전파는

\[
u_c^2(y)=\sum_i c_i^2u^2(x_i)+2\sum_{i<j}c_ic_j\,cov(x_i,x_j)
\]

이다. 독립 항목이라는 근거가 있을 때만 공분산 항을 0으로 놓고 RSS(root-sum-square)로 결합한다. 확장불확도는 \(U=k u_c\)로 표현하며, \(k\approx2\)를 약 95% 포함구간으로 해석하는 것은 분포·자유도·모델 가정이 적절할 때뿐이다.

| 예산 항목 | 대표 입력 | 확인할 조건·주의 |
|---|---|---|
| 센서/절연 증폭기 gain | gain error, drift, nonlinearity | 온도, 입력 범위, common-mode, 주파수 |
| 센서/증폭기 offset | initial offset, offset drift | startup, 온도, 교정 후 잔차 |
| Shunt / divider | tolerance, TCR, self-heating | Kelvin 연결, 전력, 열구배, 장기 drift |
| 저항비 / bias | ratio tolerance, tracking, bias accuracy | 절대 공차만으로 CMRR을 추정하지 않기 |
| ADC reference | initial accuracy, drift, noise | 내부/외부 기준, 부하와 온도 |
| ADC transfer | offset, gain, INL, DNL | 데이터시트 보증 범위와 코드 의존성 |
| 양자화 | ideal code width | 이상적 uniform quantization이면 \(u_q=LSB/\sqrt{12}\); 실제 ADC noise와 중복 계산 주의 |
| ADC noise | input-referred RMS noise 또는 PSD | bandwidth, sample rate, averaging, correlation |
| Analog filter | gain/phase tolerance, component drift | 주파수별 전달함수, loading, group delay |
| Acquisition settling | residual settling error | source impedance, full-scale channel step, acquisition window |
| Sampling time | trigger/clock/aperture uncertainty | 입력 기울기에 따른 \(u_{v,jitter}\), deterministic skew 별도 |
| Aliasing | out-of-band interference | 입력 스펙트럼과 필터 stopband attenuation |
| Digital processing | coefficient quantization, rounding, scaling | fixed-point/float, overflow, numerical noise |
| Calibration | reference uncertainty, fit residual | 교정 범위, 추적성, 보정 이후 drift |

실무 예산은 다음 순서로 만든다.

1. 측정량과 기준 시각, 부호, 대역폭, 온도 범위를 정의한다.
2. 오차 원인을 sensor → analog front-end → filter → ADC aperture/acquisition → conversion → digital processing 순서로 나눈다.
3. 각 항목을 datasheet limit, model-derived, calibration-derived, measured로 구분한다. 실제 측정하지 않은 값을 measured로 기록하지 않는다.
4. 무작위 표준불확도와 결정적 worst-case limit을 분리한다. 보증 최대오차를 근거 없이 Gaussian 표준편차로 바꾸지 않는다.
5. 상관 항목의 covariance를 검토하고, 독립성이 입증된 항목만 RSS 결합한다.
6. 입력 크기/주파수/온도/채널 전환에 따른 감도계수를 계산한다.
7. 시스템 허용오차를 센서·AFE·필터·정착·ADC·시간·연산 블록에 할당하고 잔여 예산을 확인한다.
8. 보정 전/후, nominal/corner, random/deterministic 결과를 별도 표로 보존한다.

## 10. 학습용 계산 예제 — 지터와 group delay

**예제 A — sampling jitter**

단일 정현파 입력 주파수를 10 kHz, RMS aperture jitter를 10 ns라고 가정한다. 이 값은 계산 연습용이다.

\[
2\pi f\sigma_t=2\pi(10^4)(10^{-8})\approx6.283\times10^{-4}
\]

\[
SNR_{jitter}\approx64.0\ dB
\]

입력 주파수가 100 kHz로 10배 증가하고 jitter가 같으면 이론상 jitter-limited SNR은 약 20 dB 감소한다. 이는 입력 주파수가 높아질수록 같은 시간 불확도가 더 큰 오차를 만든다는 뜻이다.

**예제 B — 1차 RC group delay**

\(R=1\,k\Omega\), \(C=10\,nF\)라는 교육용 회로라면 \(\tau=10\,\mu s\), \(f_0\approx15.9\,kHz\)다. DC 부근 group delay는 약 10 µs이고, \(f=f_0\)에서 위 식의 group delay는 약 5 µs다. 단순 RC조차 주파수에 따라 지연이 다르다.

## 11. AEL-002 적용 경계

이 강의의 식은 device-independent 원리와 교육용 근사다. AEL-002의 ADC register field, ADC clock, SOC trigger, ACQPS, sample order 또는 PWM phase를 확정하지 않는다.

- IA=A0, IB=B0, IC=C0, VBUS=A1: candidate-only.
- 그 밖의 ADC 설정: TBD.
- SPRUIW9C Rev.C Chapter 16 본문/그림/필드 표: OPEN / NOT RETRIEVED.
- OPAx320 SBOM437G Rev.G: BLOCKED / NOT RUN.
- 실제 ADC/AFE 측정, 전원 인가, 모터 구동, flashing, HIL: 금지.

**NO-CHARGE / NO STACK / NO POWER.**


## 12. ADC acquisition settling: source impedance와 sample capacitor

ADC 입력을 이상적인 무한 입력저항으로 보면 안 된다. 많은 SAR ADC 입력은 acquisition 구간에 내부 sampling switch를 통해 sample-and-hold capacitor \(C_{SH}\)를 외부 신호원에 연결한다. 이때 신호원은 센서 출력저항, divider 저항의 Thevenin 등가, 증폭기 출력 임피던스, 직렬 저항, 외부 필터와 배선/기생 성분을 포함한다.

단순화한 1차 모델에서 총 유효 저항을 \(R_{EQ}\), 샘플 커패시터를 \(C_{SH}\)라 두면

\[
\tau=R_{EQ}C_{SH}
\]

이고, acquisition 시작 시 전압 차이가 \(\Delta V_0\)인 경우 남은 settling 오차는

\[
|e(t)|=|\Delta V_0|e^{-t/\tau}
\]

이다. 목표 잔류 오차 \(E_{max}\)를 만족시키려면

\[
t_{acq}\ge R_{EQ}C_{SH}\ln\left(\frac{|\Delta V_0|}{E_{max}}\right)
\]

가 필요하다. 이 식은 단일 선형 RC, 일정한 입력, 충분히 단순화된 스위치 저항 모델에서만 성립한다. 실제 ADC는 switch resistance, 입력 kickback, 내부 buffer, parasitic capacitance, 비선형 입력 구조와 데이터시트 조건을 확인해야 한다.

### 12.1 N-bit, half-LSB 기준의 교육용 근사

Full-scale step이 \(V_{FS}\)이고 이상적인 N-bit ADC의 1 LSB가 \(V_{FS}/2^N\)이면 half-LSB settling target은

\[
E_{max}=\frac{V_{FS}}{2^{N+1}}
\]

이다. \(\Delta V_0=V_{FS}\)인 최악 full-scale step을 가정하면

\[
t_{acq}\ge (N+1)\ln(2)R_{EQ}C_{SH}
\]

가 된다. 즉 필요한 시간상수 개수는 \(N\)에 따라 증가한다. 이것은 acquisition 시간을 정하는 보편 공식이 아니라 단순 1-pole 모델의 교육용 출발점이다. ADC의 실제 보증 조건과 입력 모델이 우선한다.

예를 들어 12-bit 모델이면 계수는 \(13\ln 2\approx9.01\) time constants다. 이 수치는 예시 모델의 결과이며 특정 MCU의 acquisition window 설정값이 아니다.

### 12.2 채널 전환과 memory effect

멀티플렉서가 다른 채널을 선택하면 \(C_{SH}\)는 이전 채널의 전압을 일부 기억할 수 있다. 다음 채널의 입력이 이전 채널과 크게 다를수록 \(|\Delta V_0|\)가 커지고 필요한 settling time도 증가한다.

- 큰 전압 step 뒤의 채널이 더 불리할 수 있다.
- 고임피던스 divider나 센서는 낮은 임피던스 버퍼보다 settling이 느릴 수 있다.
- 채널 순서를 바꾸면 worst-case step이 달라질 수 있으나, 순서 변경만으로 충분한 정착을 보장하지 않는다.
- dummy conversion, 반복 샘플, 채널 grouping은 가능한 기법이지만 ADC 아키텍처와 공식 문서가 허용하는 경우에만 적용한다.
- 여러 SOC를 연속 배치하면 acquisition window뿐 아니라 conversion scheduling과 trigger queue도 검토해야 한다.

### 12.3 외부 RC 필터와 acquisition 입력의 상호작용

ADC 핀 앞의 series resistor \(R_S\)와 shunt capacitor \(C_F\)는 외부 저역통과 필터를 만든다. 하지만 acquisition 순간 ADC 내부 capacitor가 연결되면 입력에서 순간적인 전하를 요구한다. 따라서 외부 필터는 noise/aliasing을 줄이는 동시에 acquisition settling을 느리게 만들 수 있다.

실제 source network는 단일 \(R_SC_F\)만으로 끝나지 않는다. 다음을 포함한 전체 임피던스를 검토한다.

- 센서/분압기의 Thevenin source impedance
- series isolation resistor
- shunt capacitor와 capacitor ESR/ESL
- amplifier open-loop output impedance와 closed-loop bandwidth
- amplifier capacitive-load stability와 settling
- ADC sampling switch 및 \(C_{SH}\)
- trace, connector, protection device의 기생 성분

외부 필터의 cutoff frequency가 충분히 낮다는 사실만으로 ADC acquisition settling이 보장되지 않는다. 필터 응답과 acquisition charge transient는 서로 다른 검증 항목이다.

## 13. ADC 드라이버 증폭기와 settling

증폭기를 ADC 앞에 둔다고 source impedance 문제가 자동으로 사라지지는 않는다. 증폭기는 ADC의 동적 입력 부하를 구동해야 하며, 큰 입력 step 이후 충분히 빨리 정착해야 한다.

검토 항목:

1. Closed-loop bandwidth와 gain 설정에서의 small-signal settling.
2. Large-signal slew rate 및 overload recovery.
3. 출력 전류와 capacitive load 구동 능력.
4. ADC acquisition kickback에 대한 출력 회복.
5. Noise density, integrated noise와 noise gain.
6. 입력 common-mode/output swing, offset, bias current, drift.
7. RC isolation network가 증폭기 안정도와 phase margin에 미치는 영향.
8. 데이터시트 settling 조건의 step 크기, 허용 오차, 부하, 공급전압과 온도.

Small-signal bandwidth만으로 large-signal settling을 추정하지 않는다. Slew-rate 제한 구간과 최종 선형 settling 구간을 구분한다. 출력에 series resistor를 추가하면 안정성이 좋아질 수 있지만 ADC의 acquisition time과 divider ratio/thermal noise에 새로운 영향을 주므로 양쪽을 함께 검토한다.

## 14. 통합 설계 절차 — filter, acquisition, timing

ADC 입력 경로를 설계할 때 다음 순서를 사용한다.

1. 측정 대역, 최대 입력 slew rate, full-scale step, 허용 alias 성분과 제어 위상 예산을 정의한다.
2. 센서/분압기의 Thevenin source impedance와 공차·온도 변화를 구한다.
3. anti-alias filter의 order, passband ripple, stopband attenuation, phase/group delay를 정한다.
4. ADC acquisition 순간의 입력 부하 모델과 sample capacitor 조건을 공식 데이터시트/TRM에서 확보한다.
5. 최악 채널 간 전압 step과 source impedance를 사용해 acquisition settling 오차를 계산한다.
6. 필요하면 buffer amplifier를 검토하고 large-signal 및 capacitive-load settling 조건을 확인한다.
7. trigger timing, aperture jitter, conversion completion, interrupt/DMA latency와 PWM update timing을 분리해 시간 예산을 만든다.
8. gain/offset/noise/INL/reference/filter/settling/jitter 항목의 uncertainty budget에 중복 없이 반영한다.
9. nominal과 worst-case corner, 온도, 채널 순서, 입력 주파수, step amplitude를 구분해 문서화한다.
10. 근거 문서가 없거나 모델이 단순화된 항목은 TBD/assumption으로 표시한다.

**중요한 분리:** analog filter의 group delay는 주파수별 위상 기울기이고, acquisition settling은 표본 순간의 잔류 오차이며, aperture jitter는 표본 시각 불확도다. 셋은 서로 영향을 줄 수 있지만 같은 현상이나 같은 예산 항목이 아니다.

이 장의 모델은 device-independent 교육용이다. F280039C ADC의 \(C_{SH}\), switch resistance, ACQPS, clock divider, SOC priority, trigger latency 및 timing 값을 확정하지 않는다. 해당 값은 SPRUIW9C Rev.C의 실제 본문·그림·필드 정의를 회수하고 조건을 확인하기 전까지 TBD다.

## 11. 표본 지터: 시간 오차가 전압 오차가 되는 이유

### 11.1 기울기와 시간 오차
표본 시각이 기준 시각에서 Δt만큼 흔들리면 작은 오차 근사에서 Δv ≈ (dv/dt) × Δt다. 단위는 V/s × s = V다. 같은 지터라도 입력 파형의 기울기가 클수록 전압 오차가 커진다.

### 11.2 사인파 입력의 지터 한계
입력이 v(t)=A sin(2πf_in t)이고, 작은 무작위 aperture jitter가 입력과 독립이며 RMS 시간 지터가 σ_t라고 가정하면 지터 제한 SNR의 근사식은 다음과 같다.

SNR_jitter ≈ −20 log10(2π f_in σ_t) dB

f_in은 입력 사인파 주파수(Hz), σ_t는 RMS 시간 지터(s)다. 사인파·작은 무작위 지터·지터 지배 조건의 근사이며 ADC 전체 SNR이나 제어 시스템 오차를 뜻하지 않는다. 클록 위상잡음, 결정적 지연 변동, 입력 잡음과 ADC 자체 잡음은 스펙트럼 및 상관성을 따로 검토한다.

**가상 예제:** f_in=20 kHz, σ_t=10 ns이면 2πfσ_t≈0.001257이고 SNR_jitter는 약 58.0 dB다. AEL-002 실제 클록/트리거 사양이 아니다.

### 11.3 설계 검토
- 입력 최대 관심 주파수와 최대 기울기를 정의한다.
- PWM 타이머, trigger 경로, clock source의 지터/스큐 사양을 출처와 함께 확보한다.
- 공통 클록에서 유래한 상관 지터와 독립 지터를 구분한다.
- 아날로그 settling error와 aperture jitter error를 별도 예산으로 둔다.
- MCU 문서에 없는 지터 수치를 확정하지 않는다.

## 12. 필터 차수, Q, 위상 및 group delay

### 12.1 차수와 감쇠 기울기
이상적인 N차 저역통과 필터는 충분히 높은 주파수에서 점근 감쇠 기울기가 대략 −20N dB/decade다. 1차는 −20 dB/decade, 2차는 −40 dB/decade다. 이는 차단 주파수 근처의 실제 감쇠량이나 위상 응답을 대신하지 않는다. 차수를 높이면 대역 밖 성분을 더 가파르게 줄일 수 있지만 부품 오차, 안정도, 위상 변화, 과도응답 및 증폭기 구동 조건을 함께 검토해야 한다.

### 12.2 2차 표준형과 Q
대표적인 2차 저역통과 표준형은 다음과 같다.

H(s)=ω₀² / (s² + (ω₀/Q)s + ω₀²)

ω₀는 고유 각주파수(rad/s), Q는 무차원 품질계수다. Q는 pole 감쇠와 공진성/peaking에 영향을 준다. Q가 큰 경우 차단 부근 peaking 또는 ringing이 커질 수 있다. “2차 필터”라는 차수만으로 Butterworth, Bessel, Chebyshev 응답을 단정하지 않는다.

### 12.3 Group delay
위상 응답을 φ(ω)라 하면 group delay는 τ_g(ω)=−dφ(ω)/dω다. 위상은 rad, 각주파수는 rad/s이므로 단위는 s다. Group delay는 주파수에 따라 달라질 수 있다. 관심 대역에서 평탄하지 않으면 파형 모양과 채널 간 상대 시점에 영향을 줄 수 있다.

ADC 제어에서 다음을 구분한다.
1. 아날로그 필터의 주파수별 위상/group delay
2. 센서·증폭기 자체 지연과 settling
3. ADC acquisition/hold 시점과 변환 지연
4. ISR/DMA 처리 지연 및 PWM 반영 경계

이들을 하나의 ADC latency로 합치면 보상해야 할 지연과 주파수 의존 오차가 가려진다.

### 12.4 필터와 acquisition settling의 상호작용
ADC 핀 앞 커패시터는 외부 RC 필터의 일부이면서 내부 샘플 커패시터가 전하를 주고받는 순간의 저장소가 될 수 있다. 큰 커패시터만 추가한다고 모든 문제가 해결되지는 않는다. 직렬 저항, amplifier 안정도, charge kickback, 필터 pole, 채널 변경 step 및 acquisition time을 함께 모델링한다.

| 항목 | 기록할 내용 |
|---|---|
| 신호 대역 | 관심 대역, 최대 입력 주파수, PWM ripple |
| 필터 | 토폴로지, 차수, pole/zero, Q, 부품 공차 |
| 진폭 | 통과대역 이득, 차단 주파수, alias 감쇠 |
| 시간 | group delay, settling, 채널 간 skew |
| ADC 인터페이스 | source impedance, kickback 모델, acquisition 요구 |
| 구동기 | 출력 임피던스, slew rate, capacitive-load 안정도 |
| 코너 | 온도, 공차, 전원, 입력 step, 부하 조건 |

## 13. 완전한 측정 불확도 예산

### 13.1 오차와 불확도
오차(error)는 측정값과 기준값의 차이다. 불확도(uncertainty)는 측정 결과에 합리적으로 부여할 수 있는 정량적 분산/범위다. 알려진 offset이나 gain 편차를 보정하지 않은 채 무작위 잡음처럼 RSS에 섞지 않는다.

### 13.2 독립 표준 불확도의 RSS
측정 결과 y=f(x₁…xₙ)가 서로 독립인 입력량으로 구성되고 각 표준 불확도 uᵢ가 독립이라고 가정하면 1차 전파식은 다음과 같다.

u_c(y)=sqrt(Σᵢ[(∂f/∂xᵢ)uᵢ]²)

상관된 입력량이 있으면 공분산 항을 포함한다. 일반적인 행렬식은 u_c²(y)=J Σ Jᵀ다. J는 민감도 계수 Jacobian, Σ는 입력량 공분산 행렬이다. 강한 비선형성·비대칭 분포에서는 Monte Carlo 등 다른 전파 방법이 필요할 수 있다.

### 13.3 ADC 측정 체인의 예산 항목
전류 측정 체인이라면 다음을 각각 근거와 단위로 기록한다.
- 션트 저항 초기 공차, 온도계수(TCR), 자기발열
- 증폭기 gain error, offset, drift, input noise, CMRR 및 대역폭
- 기준전압 초기 오차, 온도 drift, 잡음 및 부하 영향
- ADC offset/gain, INL/DNL, 양자화 및 입력 잡음
- 센서/필터 대역폭, group delay, settling 잔류 오차
- aperture jitter와 채널 간 시간 skew
- PCB 열 구배, 접지/리턴 경로, 공통모드 간섭 및 기생성분
- calibration 기준기와 교정 절차의 불확도

데이터시트 조건이 다르면 같은 온도·주파수·입력 범위로 환산 가능한지 확인한다. 보장 최대값, 전형값, 통계적 표준편차, 모델 추정값을 같은 종류의 수치처럼 섞지 않는다.

### 13.4 RSS와 최악값 합산
- 독립 랜덤 표준 불확도: RSS 전파 가능
- 상관된 오차: 공분산/상관계수 반영
- 부호를 모르는 최대 오차 한계: 요구 보증 방식에 따라 최악값 합산 고려
- 보정 가능한 systematic error: 보정값과 잔여 불확도를 분리
- 양자화: 이상적 uniform 분포 가정이 타당할 때만 u_q=LSB/sqrt(12) 사용
- 측정 기준기: 교정 성적서 불확도와 추적성 포함

RSS는 자동으로 더 작은 결과를 주는 합산법이 아니다. 독립성 가정이 성립하지 않으면 사용할 수 없다.

### 13.5 예산표 템플릿
| 항목 | 추정/보장값 | 분포·성격 | 민감도 | 표준 불확도 기여 | 상관 항목 |
|---|---:|---|---:|---:|---|
| Shunt tolerance | TBD | TBD | TBD | TBD | TCR |
| Amplifier gain/offset | TBD | TBD | TBD | TBD | Temperature |
| Reference | TBD | TBD | TBD | TBD | ADC gain |
| ADC INL/noise | TBD | TBD | TBD | TBD | Reference |
| Settling | TBD | TBD | TBD | TBD | Source/filter |
| Jitter/skew | TBD | TBD | TBD | TBD | Clock tree |
| Calibration chain | TBD | TBD | TBD | TBD | Reference |

### 13.6 연습문제
**문제 A — 지터 SNR:** 10 kHz 사인파와 5 ns RMS 무작위 aperture jitter가 주어졌다. 2πfσ_t≈3.142×10⁻⁴이므로 지터 제한 SNR은 약 70.1 dB다. 가정은 작은 무작위 지터 및 지터 지배 조건이다.

**문제 B — 독립 불확도:** 두 독립 표준 불확도 기여가 3 mV와 4 mV라면 결합 표준 불확도는 sqrt(3²+4²)=5 mV다. 두 값이 상관되면 이 계산은 충분하지 않다.

**문제 C — 필터 차수:** 1차와 3차 저역통과 필터의 고주파 점근 감쇠 기울기는 각각 −20 dB/decade와 −60 dB/decade다. 차단 부근 감쇠와 위상 지연은 별도로 계산한다.

## 14. 설계 검토 완료 기준 추가
- [ ] 지터의 시간-전압 변환과 사인파 지터 SNR 근사를 설명할 수 있다.
- [ ] 필터 차수와 Q가 진폭·위상·과도응답에 미치는 영향을 구분한다.
- [ ] group delay와 ADC conversion latency를 구분한다.
- [ ] 외부 RC 필터와 acquisition settling의 상호작용을 설명한다.
- [ ] 독립 RSS, 상관 불확도, 최악값 한계, 보정 가능한 편차를 구분한다.
- [ ] 각 불확도 항목의 근거 개정·조건·단위·분포를 추적한다.
- [ ] 특정 MCU 지터·필터·ADC 레지스터 값을 출처 없이 정하지 않는다.


## 15. 다중 채널 표본 시각과 동시 샘플링

### 15.1 채널 수와 표본 시각은 같은 개념이 아니다

ADC 채널이 여러 개 있다고 해서 모든 채널이 같은 순간의 신호를 기록하는 것은 아니다. 입력 채널마다 독립된 sample-and-hold 경로가 있는 구조, 여러 채널이 하나의 변환기를 순서대로 공유하는 구조, 여러 ADC 모듈이 공통 트리거를 받는 구조는 표본 시각 관계가 서로 다르다.

다음 세 시점을 구분한다.

1. **Trigger time:** 변환 요청이 발생한 시각
2. **Sampling aperture:** 각 채널의 sample-and-hold가 입력을 실제로 취득하는 유효 시각
3. **Result-ready time:** 변환 결과를 읽을 수 있게 되는 시각

공통 trigger를 사용하더라도 모듈 동기화, trigger 전달 지연, 우선순위 대기, acquisition window 및 내부 파이프라인에 따라 aperture가 달라질 수 있다. 변환 완료 시각이 같다는 사실만으로 표본 aperture가 같다고 결론 내리지 않는다.

### 15.2 시간 차이가 전류 측정 오차가 되는 이유

두 채널의 실제 표본 시각 차이를 Δt라고 하자. 신호가 해당 구간에서 충분히 매끄럽다면 작은 시간 차이에 대한 1차 근사는 다음과 같다.

Δi ≈ (di/dt) × Δt

단위는 A/s × s = A다. 따라서 같은 Δt라도 전류 기울기 |di/dt|가 큰 구간에서 채널 간 불일치가 커진다. PWM 스위칭 에지 직후처럼 전류 기울기와 공통모드 교란이 큰 구간에서는 단순 평균 전류만으로 aperture 적합성을 판단하면 안 된다.

사인파를 예로 들면 시간 차이에 대응하는 위상 차이는 다음과 같다.

Δθ = 2π f Δt  [rad]
Δθ_deg = 360° × f × Δt

여기서 f는 분석 대상 신호의 주파수(Hz), Δt는 초(s)다. 이 식은 사인파 성분의 시간-위상 관계이며 PWM 리플, 비정현파 과도응답 또는 ADC의 실제 지연을 대신하는 모델은 아니다.

### 15.3 동시 샘플링과 순차 샘플링

- **동시 샘플링:** 여러 채널이 공통 기준 시각에 가까운 aperture를 갖도록 설계한다. 다상 전류의 같은 순간 상태를 비교하는 데 유리하지만 실제 skew와 모듈 동기화 한계를 확인해야 한다.
- **순차 샘플링:** 한 변환기 또는 한 sample-and-hold 경로가 채널을 차례로 취득한다. 채널별 aperture 차이가 생기므로 최대 채널 간 Δt와 신호 기울기를 오차 예산에 넣는다.
- **동시 trigger:** 여러 변환 블록에 요청을 함께 보내는 제어 방식이다. 그 자체가 동시 aperture 보증은 아니다.
- **동시 result-ready:** 결과가 비슷한 시각에 준비되는 현상이다. 실제 취득 시각과 동일한 개념이 아니다.

### 15.4 AEL-002에 적용할 검토 항목

IA/IB/IC의 후보 채널을 비교할 때 다음을 별도로 기록한다.

| 검토 항목 | 필요한 근거 또는 계산 |
|---|---|
| 공통 trigger | PWM event 정의, 전달 경로 및 동기화 조건 |
| Aperture skew | 모듈 간 최대/최소 차이와 문서상 조건 |
| Acquisition window | 각 SOC의 취득 시작·종료 및 source settling |
| 전류 기울기 | 운전점·PWM 상태별 최대 |di/dt|의 모델 근거 |
| 시간 오차 예산 | Δi ≈ (di/dt)Δt 및 다른 오차 항목과의 관계 |
| 같은 모듈의 추가 채널 | 변환기 공유에 따른 순차 취득과 우선순위 |
| 결과 소비 시점 | EOC/interrupt/DMA/result latch의 데이터 일관성 |

현재 IA=A0, IB=B0, IC=C0, VBUS=A1은 채널 후보일 뿐이다. VBUS/A1은 IA/A0와 같은 ADC-A 후보이므로 같은 모듈에서의 동시 취득을 가정하지 않는다. 실제 SOC 배치, trigger, 우선순위 및 aperture skew는 SPRUIW9C Rev.C의 해당 본문·그림·필드 정의를 회수하고 확인할 때까지 TBD다.

### 15.5 학습 예제

가상의 전류 기울기가 2 A/µs이고 두 채널의 aperture 차이가 100 ns라고 가정한다.

100 ns = 0.1 µs
|Δi| ≈ 2 A/µs × 0.1 µs = 0.2 A

이 값은 시간 차이가 만드는 1차 근사 오차 예제일 뿐 AEL-002의 실제 전류 기울기, ADC skew 또는 허용 오차가 아니다. 실제 설계에서는 출처가 있는 skew 한계와 운전점별 전류 기울기를 사용한다.

### 15.6 설계 검토 완료 기준 추가

- [ ] Trigger time, sampling aperture, result-ready time을 구분한다.
- [ ] 공통 trigger와 동시 aperture를 같은 의미로 취급하지 않는다.
- [ ] 채널 간 skew를 |di/dt|와 연결해 전류 오차로 환산한다.
- [ ] 같은 ADC 모듈을 공유하는 채널의 순차 취득 가능성을 검토한다.
- [ ] 실제 F280039C skew·SOC·trigger 설정은 SPRUIW9C Rev.C 근거 확보 전까지 TBD로 둔다.


## 16. 연습: 공통 trigger와 실제 aperture 비교

### 16.1 먼저 시간표를 그린다

다음 표는 특정 MCU나 AEL-002의 실제 설정이 아닌 **가상 교육 예제**다. 여러 변환 블록이 공통 요청을 받더라도 실제 입력 취득 시각이 같다고 미리 가정하지 말고, 각 경로의 aperture를 따로 적는다.

| 경로 | Trigger 수신 | 실제 aperture | Result-ready |
|---|---:|---:|---:|
| 경로 A | 0 ns | 40 ns | 900 ns |
| 경로 B | 0 ns | 55 ns | 915 ns |
| 경로 C | 0 ns | 60 ns | 920 ns |

이 예제에서 세 경로의 trigger 수신 시각은 같지만 aperture는 서로 다르다. A와 C의 aperture skew는 60 ns − 40 ns = 20 ns다. Result-ready 시간 차이는 20 ns이지만, result-ready 차이를 aperture skew의 대용값으로 사용해서는 안 된다.

### 16.2 전류 오차로 바꿔 본다

해당 순간의 전류 기울기가 가상으로 1.5 A/µs라고 하자.

20 ns = 0.020 µs 이므로,

Δi ≈ (1.5 A/µs) × (0.020 µs) = 0.030 A

즉 약 30 mA의 1차 시간차 오차가 계산된다. 이 값은 예제의 가정에서만 성립한다. 실제 설계에서는 검증된 aperture skew 한계와 각 운전점의 최대 |di/dt|를 사용해야 한다.

### 16.3 스스로 확인하기

1. 공통 trigger인데도 경로 A와 C의 aperture가 다른 이유를 설명하라.
2. Result-ready 시각이 같아지도록 소프트웨어에서 읽는 순서를 바꾸면 aperture가 같아지는가?
3. |di/dt|가 두 배가 되면 같은 skew에 의한 1차 전류 오차는 어떻게 바뀌는가?

**정답:** (1) trigger 이후 각 경로의 동기화·대기·취득 시작 및 내부 경로가 다를 수 있기 때문이다. (2) 아니다. 결과를 읽는 순서는 이미 끝난 아날로그 취득 시각을 바꾸지 않는다. (3) 1차 근사 오차도 두 배가 된다.

### 16.4 AEL-002 적용 경계

IA=A0, IB=B0, IC=C0 및 VBUS=A1은 계속 후보 매핑이다. ADCA 후보 모듈에서 A0와 A1의 실제 취득 관계는 TRM 근거 없이 동시라고 가정하지 않는다. SOC 번호, trigger, module clock, priority, ACQPS, aperture skew 및 result handling은 모두 TBD다. 이 교육 예제의 숫자는 설계 입력이나 승인값으로 전용하지 않는다.


## 17. Aperture skew를 불확도 예산으로 관리하기

앞 절에서는 두 채널의 aperture 차이가 전류 오차로 이어지는 1차 근사를 살펴봤다. 이번 절에서는 설계자가 그 시간차를 어떻게 **근거가 있는 상한값**으로 관리할지 연습한다. 아래 식은 특정 MCU의 내부 구조를 묘사하는 식이 아니라, 측정 시각 차이를 정리하기 위한 일반적인 시간 예산 모델이다.

### 17.1 시간 기준점을 분리한다

채널 (k)의 실제 aperture 시각을 다음처럼 기록할 수 있다.

\[
t_{ap,k}=t_{trig,k}+\delta_{sync,k}+\delta_{path,k}+\delta_{start,k}
\]

- (t_{trig,k}): 해당 채널/변환 경로가 받은 외부 또는 내부 trigger 기준 시각
- (\delta_{sync,k}): trigger가 해당 경로에서 유효해지기까지의 동기화 지연
- (\delta_{path,k}): 경로별 전달·분배 차이를 나타내는 분석용 항
- (\delta_{start,k}): acquisition 시작 시각과 실제 aperture 기준점 사이의 차이를 나타내는 분석용 항

이 항목들은 검토를 빠뜨리지 않기 위한 **회계용 분해**다. 실제 실리콘이 이 네 개의 독립 블록으로 구성됐다는 뜻이 아니다. 제조사 문서가 다른 정의를 사용하면 그 정의를 우선한다.

두 채널 (i,j) 사이의 aperture skew는

\[
\Delta t_{ij}=t_{ap,i}-t_{ap,j}
\]

이다. 공통 trigger를 사용했다는 사실만으로 (Delta t_{ij}=0)이라고 놓을 수 없다. 각 지연 항의 정의와 실제 경로가 확인돼야 한다.

### 17.2 최악값 시간 예산을 만든다

각 차이 항에 대해 근거가 있는 절대 상한 (B_m)을 확보했다면, 보수적인 최악값 예산은

\[
|\Delta t_{ij}|\leq\sum_m B_m
\]

처럼 합산할 수 있다. 이 합은 항목 간 독립성이나 확률 분포를 가정하지 않는 상한 방식이다. 같은 오차 원인을 두 번 세지 않도록 항목 정의를 먼저 고정하고, 데이터시트의 min/typ/max 조건과 동작 온도·전압·클록 조건을 함께 기록한다.

반대로 각 항목을 RMS로 RSS 합산하려면 오차가 서로 독립 또는 비상관이라는 근거와 확률 모델이 필요하다. 단지 숫자가 여러 개 있다는 이유로 RSS를 사용하지 않는다. 상관관계를 모르면 worst-case bound를 유지한다.

### 17.3 시간 오차를 신호 오차로 환산한다

신호 기울기의 검증된 상한이 (S_{max}=max|di/dt|)라면, 작은 시간차에서 전류 오차의 1차 상한은

\[
|\Delta i|\lesssim S_{max}|\Delta t_{ij}|
\]

이다. 전압 신호라면 (S_{max}=max|dv/dt|)로 바꾼다. 이 근사는 aperture 주변에서 기울기 변화가 충분히 작다는 조건의 1차 모델이다. 큰 비선형 구간에서는 실제 파형 또는 더 높은 차수 모델로 확인한다.

**가상 계산 예:** 시간 skew 상한이 8 ns이고 최대 전류 기울기가 2 A/µs라고 가정하면,

\[
|\Delta i|\lesssim 2\,\frac{A}{\mu s}\times0.008\,\mu s=0.016\,A
\]

즉 16 mA의 1차 오차 상한이다. 두 입력은 교육용 가정이며 F280039C의 skew 또는 AEL-002 운전점 수치가 아니다.

### 17.4 측정 시간 예산표

| 항목 | 상한 또는 분포 | 필요한 근거 | 상태 |
|---|---|---|---|
| Trigger 간 차이 | TBD | 실제 trigger 배선/발생원 및 사양 | 미확인 |
| 경로 동기화 차이 | TBD | 해당 MCU Rev.C 본문·그림·전기적 조건 | 미확인 |
| 경로별 acquisition 시작 차이 | TBD | ADC timing 정의 및 관련 그림 | 미확인 |
| Aperture 정의/위치 | TBD | 제조사 timing diagram의 기준점 | 미확인 |
| 최대 (|di/dt|) | TBD | 실제 운전점·전류 파형 또는 검증 모델 | 미확인 |
| 총 skew 및 전류 오차 | TBD | 위 항목의 근거 있는 조합 | 계산 보류 |

각 값은 출처와 조건이 확인되기 전까지 빈칸 또는 TBD로 남긴다. DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED, MEASURED는 서로 다른 provenance다. 시뮬레이션 결과를 측정값으로, 일반 모델의 숫자를 데이터시트 보증값으로 승격하지 않는다.

### 17.5 검토 질문

1. 두 채널이 같은 PWM 이벤트에 연결되어 있다면 어떤 증거가 있어야 aperture 동시성을 주장할 수 있는가?
2. 경로별 지연의 상한을 모르는 상태에서 RSS 합산이 왜 정당화되지 않는가?
3. Result-ready 차이만으로 aperture skew를 계산할 수 없는 이유는 무엇인가?

**정답 요지:** (1) 실제 trigger-to-aperture 관계와 채널/모듈 간 timing bound를 정의한 해당 장치의 공식 근거가 필요하다. (2) 독립성·분포 가정이 없고 미확인 상관관계가 최악 오차를 키울 수 있기 때문이다. (3) 변환 완료 및 결과 전달 지연은 aperture 이후의 별도 시간 성분이기 때문이다.

### 17.6 AEL-002 적용 경계

IA=A0, IB=B0, IC=C0, VBUS=A1은 후보 매핑만 유지한다. 모든 채널의 trigger, SOC, priority, clock/prescale, ACQPS, aperture 위치/skew, sample rate, PWM phase 및 result handling은 TBD다. 이 절의 분해식과 8 ns / 2 A/µs 예제는 device-independent 교육 모델이며 AEL-002 설정값이 아니다. SPRUIW9C Rev.C 실제 본문·그림·필드 표를 확보하기 전에는 설정을 승인하지 않는다.


## 18. F28003x ADC의 모듈 공통 설정과 SOC별 설정 구분

이 절은 F280039C가 포함된 TI SPRSP61C Rev.C 데이터시트의 ADC 아키텍처 설명을 학습용으로 정리한다. **SPRUIW9C Rev.C TRM Chapter 16의 레지스터 정의를 대체하지 않는다.**

### 18.1 먼저 설정 소유 범위를 구분한다

TI 데이터시트 §6.13.3.1 Table 6-12는 ADC 설정의 소유 범위를 다음과 같이 나눈다.

| 항목 | 데이터시트가 명시한 범위 |
|---|---|
| ADC clock | ADC 모듈별 |
| Resolution | 12-bit 고정 |
| Signal mode | single-ended 고정 |
| Reference source | 모든 모듈에 대해 external 또는 internal 선택 |
| Trigger source | SOC별 |
| Converted channel | SOC별 |
| Acquisition window duration | SOC별 |
| EOC location | ADC 모듈별 |
| Burst mode | ADC 모듈별 |

데이터시트의 주의사항은 모듈별 설정값을 서로 다르게 쓰면 ADC들이 비동기 동작할 수 있다는 것이다. 따라서 여러 SOC를 계획할 때는 SOC마다 독립적인 항목과 모듈 전체에 적용되는 항목을 먼저 분리해야 한다. 'SOC별 설정'이라는 이유만으로 모든 타이밍이 서로 독립적이라고 해석해서는 안 된다.

### 18.2 단일 종단 입력의 기준점을 읽는다

같은 데이터시트 §6.13.3.1.1은 ADCINx 한 핀으로 입력을 취득하고 VREFLO를 기준으로 삼는 single-ended 방식을 명시한다. 따라서 입력 전압을 기술할 때 ADCINx 자체의 절대 전압만 적지 말고, VREFLO 기준의 입력 범위와 VREFHI 상한 조건을 함께 추적해야 한다. 실제 허용 범위와 오차는 해당 데이터시트의 전기적 특성 및 운전 조건을 별도로 확인해야 한다.

### 18.3 AEL-002 적용 경계

- 이 데이터시트 근거로 확정할 수 있는 것은 ADC 설정의 모듈/SOC 소유 범위와 single-ended 입력 기준이다.
- SOC 번호 배치, 우선순위, trigger 선택·위상, acquisition window 수치, ADC clock/prescale, EOC/interrupt/DMA 동작, aperture skew 및 샘플링 타이밍은 이 절에서 정하지 않는다.
- IA=A0, IB=B0, IC=C0, VBUS=A1은 계속 후보 매핑이다. 특히 A0와 A1이 같은 ADCA 후보라는 이유로 동시에 취득된다고 가정하지 않는다.
- 실제 레지스터 필드·접근 속성·reset 값·타이밍 그림은 SPRUIW9C Rev.C Chapter 16 원문 확인이 필요하다. 해당 장은 계속 **OPEN / NOT SIGNED OFF**다.

**출처:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Datasheet*, SPRSP61C Rev.C, §6.13.3.1 Table 6-12 및 §6.13.3.1.1, printed p.126. 공식 PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf. 이 출처는 F280039C가 포함된 데이터시트이며 TRM SPRUIW9C와 별도 문서다.
