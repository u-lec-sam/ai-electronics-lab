# ADC 학습 노트 02 — Aperture, aliasing, and measurement-time boundaries

## 목적과 적용 범위

이 노트는 특정 MCU나 ADC의 설정을 정의하지 않는 장치 독립 교육 자료다. 연속 신호를 표본화할 때 **표본화 주파수**, **실제 aperture 시각**, **채널 간 시각 차이**, **아날로그 anti-alias filtering**이 서로 다른 문제임을 구분한다.

- 이 문서의 수치 예제는 가상의 교육용 값이다.
- 특정 MCU의 ADC clock, SOC, ACQPS, trigger, priority, resolution, register 값 또는 성능을 정의하지 않는다.
- AEL-002의 IA=A0, IB=B0, IC=C0, VBUS=A1은 후보 매핑만 유지한다. 실제 ADC 설정은 모두 TBD다.
- NO-CHARGE / NO STACK / NO POWER. 실물 측정, 통전, 모터 구동, 플래싱, HIL은 범위 밖이다.

## 1. 세 가지 시간을 구분한다

ADC 측정 흐름에서 적어도 다음 시각을 따로 기록한다.

1. **Trigger time**: 변환 요청 이벤트가 발생한 시각.
2. **Aperture / sample time**: 입력이 실제로 표본화되는 유효 시각 또는 구간.
3. **Result-ready time**: 변환 결과가 읽을 수 있게 되는 시각.

인터럽트 발생 또는 결과 레지스터 갱신 시각을 aperture 시각과 동일하다고 가정하면 안 된다. 변환 지연과 인터럽트 설정은 표본화 이후에 발생할 수 있다.

일반적인 기록 모델:

\[
t_{ap,i}=t_{trig,i}+\Delta t_{trigger\rightarrow aperture,i}
\]

여기서 \(i\)는 채널 또는 변환 경로다. 지연항은 장치별 문서와 실제 구성으로 검증되어야 하며, 이 식 자체는 특정 장치의 지연값을 제공하지 않는다.

## 2. 채널 간 aperture skew가 전류 오차가 되는 과정

두 전류 채널이 실제로 다른 시각에 표본화되면, 같은 순간의 전류 벡터를 얻은 것이 아니다.

\[
\Delta t_{AB}=t_{ap,B}-t_{ap,A}
\]

전류가 해당 구간에서 거의 선형으로 변한다고 가정할 수 있을 때만 1차 근사로

\[
\Delta I_{time}\approx \left|\frac{dI}{dt}\right|\,|\Delta t_{AB}|
\]

를 사용할 수 있다.

**가상 예제:** 전류 기울기가 3 A/µs이고 aperture 차이가 0.4 µs라면 시간차에 의한 차이는 약 1.2 A다. 이 숫자는 계산 예제일 뿐 AEL-002의 실제 전류 기울기나 허용오차가 아니다.

전류 기울기가 일정하지 않거나 스위칭 에지·불연속 구간을 포함하면 단순 선형 근사 대신 실제 파형과 보수적인 경계를 사용해야 한다.

## 3. 표본화 주파수와 aliasing은 aperture skew와 다른 문제다

이상적인 균일 표본화에서 표본화 주파수 \(f_s\)는 표본 간격 \(T_s\)와

\[
f_s=\frac{1}{T_s}
\]

의 관계다. 대역 제한 신호를 손실 없이 복원하려면 신호의 최고 주파수 성분보다 표본화 주파수가 충분히 높아야 한다. 이상적 조건을 단순화하면

\[
f_s>2f_{max}
\]

로 표현한다. 이 식은 실제 시스템에서 anti-alias filter의 천이대역, 감쇠, 신호 외 간섭 및 sampling clock 오차를 대신하지 않는다.

**Aliasing:** 표본화 전 아날로그 신호의 높은 주파수 성분이 표본화 후 낮은 주파수로 접혀 보이는 현상이다. 디지털 필터는 이미 접혀 들어온 성분을 원래 주파수로 되돌릴 수 없다. 따라서 ADC 앞단의 아날로그 필터가 필요하다.

**Aperture skew:** 두 채널이 서로 다른 시각에 측정되어 채널 간 비교에 시간 오차가 생기는 현상이다. 높은 표본화 주파수만으로 채널 간 동시성이 보장되지 않는다.

## 4. 설계 검토에서 따로 관리할 항목

| 항목 | 질문 | 필요한 증거 |
|---|---|---|
| Signal bandwidth | 측정할 신호의 유효 대역은? | 센서/시스템 요구와 파형 |
| Sampling rate | 대역 및 제어 요구를 만족하는가? | 표본 주기·스케줄 분석 |
| Analog anti-alias | 접힘 성분을 충분히 억제하는가? | 필터 전달함수·허용 감쇠 |
| Trigger-to-aperture | 이벤트 후 실제 표본은 언제인가? | 해당 ADC의 공식 timing 자료 |
| Channel skew | 각 채널의 aperture 차이는? | 모듈/채널별 timing bound |
| Acquisition settling | 샘플 커패시터가 충분히 정착하는가? | ADC 입력 모델·source impedance·acquisition 조건 |
| Result latency | 결과가 언제 소비 가능한가? | conversion/EOC/interrupt timing |

표본화 주파수, anti-alias 필터, aperture skew, acquisition settling, result latency를 하나의 “ADC 속도” 값으로 뭉뚱그리지 않는다.

## 5. 연습문제

**문제 A.** \(f_s=20\,kHz\)일 때 이상적 Nyquist 경계는 얼마인가?

**풀이:** \(f_s/2=10\,kHz\). 이는 이상적인 대역 경계이며 실제 필터의 통과대역을 10 kHz까지 보장한다는 뜻은 아니다.

**문제 B.** 두 채널의 aperture 차이가 250 ns이고 전류 기울기가 4 A/µs라면 선형 근사 시간 오차는?

**풀이:** \(4\,A/\mu s\times0.25\,\mu s=1\,A\). 입력 기울기가 해당 구간에서 거의 일정하다는 가정이 필요하다.

**문제 C.** 표본화 주파수를 높였는데도 두 채널의 aperture skew가 남을 수 있는가?

**풀이:** 가능하다. 표본화 주파수는 표본 간격을 말하고, 채널 간 aperture 차이는 각 채널의 실제 sample instant 차이를 말한다. 별도 timing evidence가 필요하다.

## 6. AEL-002 적용 경계

- IA=A0, IB=B0, IC=C0, VBUS=A1: 후보 매핑만 유지.
- SOC 수/순서, trigger, priority, ADC clock/prescaler, resolution, signal mode, ACQPS, aperture 위치·skew, sampling rate, interrupt/DMA: 모두 TBD.
- SPRSP61C Rev.C Figure 6-45의 선행조건은 그대로 유지한다.
- SPRUIW9C Rev.C Chapter 16의 실제 본문·그림·레지스터 필드 표를 확인하기 전에는 MCU 설정을 승인하지 않는다.
- OPAx320 SBOM437G Rev.G: BLOCKED / NOT RUN.

## 7. 출처 및 주장 추적성

| 주장 | 근거 유형 | 판정 |
|---|---|---|
| \(f_s=1/T_s\) | 정의/수학적 관계 | 장치 독립 원리 |
| 이상적 Nyquist 경계 \(f_s>2f_{max}\) | 대역 제한 표본화의 이상 조건 | 실제 필터 요구와 분리 |
| \(\Delta I\approx |dI/dt||\Delta t|\) | 1차 선형화 | 기울기가 거의 일정한 구간에 한정 |
| F28003x의 실제 trigger-to-aperture 및 channel skew | TI SPRUIW9C Rev.C Chapter 16 본문/그림 필요 | NOT RETRIEVED |
| F28003x의 SOC/ACQPS/trigger/register 값 | TI SPRUIW9C Rev.C field/description/reset rows 필요 | TBD / NOT APPROVED |

TI 공식 문서의 목차에서 ADC 섹션 및 그림·표 위치를 확인하는 것은 locator evidence다. 목차만으로 위 장치별 timing 또는 register claim을 뒷받침하지 않는다.

**안전 상태:** NO-CHARGE / NO STACK / NO POWER.
