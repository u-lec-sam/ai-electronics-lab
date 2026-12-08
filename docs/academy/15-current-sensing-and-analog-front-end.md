# 15장 — 모터 제어 전류 측정과 아날로그 신호 처리부

> **핵심:** 필드 지향 제어(Field-Oriented Control, FOC)가 사용하는 전류값은 션트 저항(shunt)이나 센서 하나의 출력만으로 결정되지 않는다. 전류 경로와 센서 위치, 아날로그 증폭·필터, ADC 표본/유지(sample-and-hold), PWM 기준 시점, 보정·진단 및 하드웨어 보호 경로가 함께 만드는 측정 결과다.

## 학습 목표

1. 저측 단일·이중·3션트(low-side single/dual/three-shunt), 상 직렬(inline phase) 션트, DC 링크 션트의 관측 가능 구간과 장단점을 비교한다.
2. 션트 저항의 저항값·부담 전압·전력·저항 온도계수(TCR)·공차·기생 인덕턴스와 켈빈 감지(Kelvin sense) 배선을 설계 입력으로 해석한다.
3. 전류 감지 증폭기(current-sense amplifier), 차동·계측 증폭기, 절연 증폭기(isolated amplifier), 홀 효과(Hall-effect) 센서의 공통 모드·절연·대역폭·오차 한계를 비교한다.
4. 이득(gain), 기준 전압·영점 오프셋(reference/offset), 에일리어싱 방지 필터(anti-alias filter), 잡음, ADC 획득 구간 정착(acquisition settling)과 킥백(kickback) 예산을 계산한다.
5. PWM 스위칭 에지와 증폭기 회복 시간을 고려해 ADC 표본화 구간(aperture)을 배치하고 Chapter 10의 ePWM/ADC/ISR/DMA 타이밍과 연결한다.
6. 오프셋·이득·극성·상 순서 보정(calibration), 타당성 검사(plausibility), 포화(saturation), 무효 표본(invalid sample), 비교기 기반 고속 과전류 보호(comparator fast OCP)를 검증한다.
7. 측정 불확도와 고장 주입(fault injection)을 요구사항·시험 증거로 전환한다.

## 1. 전류 측정 경로의 전체 구조

전류는 도선의 단면을 통과하는 전하의 시간 변화율이다. FOC의 \(i_a,i_b,i_c\)는 단순히 ADC 숫자가 아니라, 정해진 방향과 시각에서 측정된 상전류다.

\[
I = \frac{dQ}{dt},\qquad V_{sh}=I R_{sh}
\]

측정 체인:

\[
I_{phase}\rightarrow R_{sh}\rightarrow
\text{아날로그 신호 처리부}\rightarrow
\text{에일리어싱 방지 필터 / ADC 구동부}\rightarrow
\text{ADC 표본/유지}\rightarrow
\text{보정}\rightarrow
(i_a,i_b,i_c,valid,timestamp)
\]

별도 보호 경로는 가능한 한 CPU 소프트웨어의 ADC 처리와 독립적으로 설계한다.

\[
R_{sh}\rightarrow \text{고속 비교기}\rightarrow
\text{하드웨어 트립 / 게이트 차단}
\]

ADC 기반 소프트웨어 OCP는 평균·필터·진단·기록에 유용하지만, 변환·인터럽트·태스크 지연을 기다리는 보호 경로로 오인하면 안 된다.

## 2. 전류 측정 위치와 션트 구성

### 2.1 저측 션트(low-side shunt)

각 인버터 하단 스위치와 DC− 사이에 shunt를 둔다. 공통모드가 낮아 저전압 증폭기와 ADC로 연결하기 쉽다.

- **3-shunt:** 각 하단 leg의 전류를 측정한다. 유효한 PWM 상태와 샘플 시점에 따라 각 상전류를 얻는다. 전류 재구성은 스위칭 상태·전류 방향·blanking·deadtime·최소 샘플 창에 의존한다.
- **2-shunt:** 두 상을 직접 측정하고, 3선식 모터에서 \(i_a+i_b+i_c=0\) 가정이 성립할 때 세 번째를 \(i_c=-(i_a+i_b)\)로 재구성한다. 이 식은 3선식 모터에 중성선 전류 경로가 없고 두 전류를 같은 유효 시각에 표본화했다는 가정에 의존한다. 순차 ADC 표본의 시간차, 누설·공통 모드·센서 오프셋 때문에 실제 합은 정확히 0이 아닐 수 있다.
- **1-shunt:** DC− 또는 DC-link return의 단일 shunt에서 스위칭 상태별 전류 구간을 읽어 상전류를 재구성한다. 활성벡터 구간이 너무 짧거나 modulation 영역/저속/과변조/zero-vector 비중에 따라 관측 창이 사라질 수 있다. 한 PWM 주기 안에서 서로 독립인 활성 벡터 구간의 전류 표본을 확보해야 하는 방식이 일반적이며, 활성 벡터 체류 시간이 너무 짧으면 관측 행렬의 조건이 나빠지거나 재구성이 불가능해진다. PWM 재배치·샘플링 시프트·전류 재구성 알고리즘이 필요하다.

**장점:** 입력 공통모드가 낮고 비용·손실·배선이 단순할 수 있다.  
**주의:** low-side shunt는 스위칭 중 모든 순간의 상전류를 연속 관측하지 못한다. 측정 가능한 구간은 PWM 상태와 전류 경로로 증명해야 한다. shunt가 GND 경로에 들어가면 analog ground와 power return의 전위차·접지 바운스가 제어 신호에 섞일 수 있다.

### 2.2 상 직렬 션트(inline phase shunt)

각 half-bridge 출력과 모터 사이 상 경로에 shunt를 직렬 삽입한다. 상전류를 직접 읽으므로 low-side처럼 특정 하단 스위치 on-window에만 의존하는 관측 제약을 줄인다.

- 상전류의 연속 경로를 측정하기 쉽고, 고성능 FOC에 유리하다.
- shunt 양단의 공통모드가 PWM으로 크게 움직인다. amplifier는 정적 common-mode 범위뿐 아니라 \(dV_{CM}/dt\), transient immunity, recovery, input absolute maximum을 만족해야 한다.
- shunt·배선이 전력 경로에 직렬로 들어가므로 전력 손실, 발열, 기생 L, 스위칭 노이즈를 평가한다.
- differential input trace는 shunt 양단에서 Kelvin으로 분기하고, 두 입력의 임피던스·필터를 대칭으로 유지한다.

### 2.3 DC 링크 션트(DC-link shunt)

DC 버스의 한쪽 경로에서 합성 DC 전류를 측정한다. 부품 수가 적지만 순간 DC-link current와 각 상전류는 같지 않다. 특정 스위칭 상태에서만 DC 링크 전류가 상전류의 부호 있는 조합을 나타낸다. 따라서 PWM 동기 표본화와 스위칭 상태별 전류 재구성이 필수이며, 유효한 독립 표본이 부족한 구간에서는 상전류를 관측할 수 없다고 표시해야 한다. 평균 버스전류·전력 감시와 순간 상전류 FOC 피드백을 구분한다.

### 2.4 절연형 전류 측정(isolated current sensing)

절연형 shunt amplifier/modulator, isolated ADC, Hall sensor 등은 고전위와 제어 MCU 사이의 galvanic isolation을 제공할 수 있다. 단, 부품의 isolation rating 하나만으로 시스템 절연이 완성되지 않는다. working voltage, transient voltage, creepage/clearance, pollution degree, altitude, package, PCB slot, isolation barrier supply, 인증 체계를 함께 검토해야 한다.

### 측정 위치별 구성 비교

| 측정 위치 | 직접 관측 경로 | 주요 장점 | 핵심 제약 |
|---|---|---|---|
| 저측 3션트 | 각 하단 스위치 전류 경로 | 낮은 공통 모드, 3채널 | PWM 유효 표본 창, 접지 바운스 |
| 저측 2션트 | 두 하단 스위치 경로 | 채널·비용 감소 | 세 번째 상 재구성, 센서 불일치 |
| 저측/DC− 1션트 | DC 귀환 경로 | 최소 션트 수 | 활성 벡터 구간, PWM 재구성 복잡 |
| 상 직렬 3션트 | 각 상 도선 | 상전류 직접 측정 | 큰 PWM 공통 모드·dv/dt, 손실 |
| DC 링크 션트 | 버스 전류 | 버스 전력·전류 감시 | 상전류와 같지 않음, 스위칭 상태 의존 |
| 절연형 센서 | 절연 장벽을 건너 측정 | 공통 모드 분리 | 비용·지연·절연 설계·전원 |

어떤 topology가 “최고”인지 일반화하지 않는다. 제어 대역폭, modulation 범위, 최대 전류, 전력 손실, ADC 채널 수, 절연 경계, 비용, 보드 배치, fault response를 요구사항으로 먼저 정한다.

## 3. 션트 저항 설계와 켈빈 배선

### 3.1 저항값과 부담 전압의 선택

\[
V_{sh,pk}=I_{pk}R_{sh},\qquad
P_{sh,avg}=I_{rms}^{2}R_{sh}
\]

저항을 크게 하면 신호가 커져 ADC 분해능/잡음에 유리하지만, 전압 강하와 발열이 커진다. 작게 하면 손실은 줄지만 증폭기 오프셋·잡음, PCB 열기전력, EMI에 비해 유효 신호가 작아진다.\n\n**부담 전압(burden voltage):** 션트를 전류 경로에 삽입해 발생시키는 전압 강하다. 순간 부담 전압은 \(V_{burden}=I R_{sh}\), 저항 손실은 \(P=I_{rms}^{2}R_{sh}\)다. 이 전압 강하는 단순 측정 신호가 아니라 부하·인버터가 사용할 수 있는 전압 여유를 줄인다. 저측 션트는 부하의 기준 접지 전위를 움직일 수 있고, 상 직렬 션트는 모터 상전압 여유와 스위칭 경로에 영향을 준다. 저측 감지에서는 션트 우회 접지 경로로 흐르는 고장 전류가 감지되지 않을 수 있으므로, 모든 고장 전류가 션트를 통과한다는 가정을 회로 경로로 확인한다. 최대 전류에서 부담 전압, 연속 RMS에서 발열, 펄스 전류에서 에너지와 열 임피던스를 각각 검토한다.

최소한 다음을 계산한다.

- 최대 정상·과도 전류에서 shunt voltage와 amplifier input range
- 연속 RMS 전류에서 평균 전력과 terminal temperature
- PWM pulse peak/duration/repetition의 pulse-energy 및 overload curve
- 션트 공차, TCR, 자체 발열, 납땜부·단자 열 전달
- parasitic inductance와 전류 edge의 \(L\,di/dt\) 전압
- 증폭기 입력 공통 모드 범위, 차동 입력 범위, 절대최대 정격, 클램프 전류

정격 전력 숫자만 보고 선정하지 않는다. 제조사 derating curve, terminal temperature 조건, pulse-load curve, PCB copper 조건을 적용한다.

### 3.2 저항 온도계수(TCR)와 온도 오차

저항의 1차 온도 근사는 다음과 같다.

\[
R(T)=R_0[1+\alpha(T-T_0)]
\]

여기서 \(\alpha\)는 TCR(temperature coefficient of resistance, ppm/°C)이다. 저항 합금의 TCR과 단자/전극을 포함한 전체 저항의 TCR은 다를 수 있다. 실제 측정 정확도에는 shunt element만이 아니라 terminal, solder, copper, thermal gradient가 포함된다.

### 3.3 켈빈 감지와 전류·전압 단자 분리

전류가 흐르는 두 force terminal과 전압을 측정하는 두 sense terminal을 분리한다. sense trace는 shunt의 실제 저항 요소 양단에서 짧고 대칭적으로 뽑는다.

- 고전류 copper trace의 전압 강하가 sense 값에 포함되지 않도록 한다.
- sense pair를 differential로 라우팅하고, switching node와 gate-drive loop에서 떨어뜨린다.
- 두 입력의 series R, differential C, common-mode C, via 수, 길이, 열환경을 가능한 한 대칭으로 한다.
- Kelvin trace가 전류 경로를 우회하거나 다른 shunt 사이의 순환전류 경로가 되지 않게 한다.
- 입력 RC는 amplifier의 input bias current, source impedance, stability와 함께 검토한다.

2-terminal shunt에서 pad를 어디서 sense하느냐에 따라 copper/terminal 저항이 결과에 포함될 수 있다. 4-terminal 구조는 이를 줄이는 데 도움을 주지만, PCB footprint와 연결이 잘못되면 이점이 사라진다.

### 3.4 기생 인덕턴스

shunt와 연결부의 기생 인덕턴스는 스위칭 edge에서 다음 전압을 만든다.

\[
V_L=L_{par}\frac{di}{dt}
\]

따라서 실제 sense voltage는 \(IR\)만이 아니라 \(IR+L_{par}di/dt\) 성분을 포함할 수 있다. shunt body의 inductance뿐 아니라 terminal, copper loop, via, force/sense loop geometry를 본다.

## 4. 아날로그 센서와 증폭기 종류

### 4.1 전류 감지 증폭기(current-sense amplifier, CSA)

정밀 내부 저항 네트워크로 shunt 양단의 작은 차동 전압을 증폭한다. low-side, high-side, inline phase 측정용 제품군이 있다.

확인 항목: 입력 공통 모드 범위(input common-mode range), 차동 입력 범위, 절대최대 정격, 직류·교류 공통 모드 제거비(CMRR), PWM 과도 응답, 출력 전압 여유, 이득 오차·드리프트, 입력 오프셋·드리프트, 대역폭, 슬루율, 정착·회복 시간, 기준 입력 동작, 출력 부하·커패시턴스를 확인한다. 작은 신호의 지정 주파수에서 CMRR을 dB로 표현하면 입력 환산 공통 모드 오차는 대략 \(V_{CM,error}=V_{CM}/10^{CMRR_{dB}/20}\)로 볼 수 있다. 이 근사는 선형·소신호 조건에만 적용하며, PWM의 빠른 공통 모드 스텝에 대한 과도 내성(CMTI)이나 출력 회복 시간을 대신하지 않는다.

데이터시트의 “PWM rejection” 표기는 모든 스위칭 에지에서 출력이 즉시 정확하다는 뜻이 아니다. 데이터시트의 공통 모드 스텝 크기·기울기·반복률·전원·부하 조건과 step response/recovery 파형을 확인하고, 에지 이후 무효·블랭킹 구간을 정의해야 한다. 예를 들어 TI INA240은 넓은 입력 공통 모드 범위와 PWM 제거 기능을 명시하지만, 해당 부품의 규격 조건과 시스템 회복 시간은 별도로 확인해야 한다.

**제조사 수치 예시 — INA240 (부품별 명목·보증 조건):** TI의 INA240 데이터시트 SBOS662C Rev. C는 입력 공통 모드 범위 −4 V~80 V, DC CMRR 120 dB 최소/132 dB 대표, 50 kHz AC CMRR 93 dB, 입력 오프셋 ±25 µV 최대, 오프셋 드리프트 250 nV/°C 최대, 이득 오차 0.20% 최대, 이득 드리프트 2.5 ppm/°C 최대를 제시한다. 이득 선택지는 INA240A1/A2/A3/A4 각각 20/50/100/200 V/V다. 대역폭은 −3 dB 기준 400 kHz이며, 2% THD+N 기준은 100 kHz다. INA240A1 출력의 0.5% 최종값 정착 시간 표기 9.6 µs와 A4의 9.8 µs도 함께 확인한다. 이 수치는 데이터시트의 전원·온도·입력·출력 조건과 해당 부품에만 적용한다.

**EVM 설명과 데이터시트 수치의 구분:** BOOSTXL-3PhGaNInv Evaluation Module User Guide (SLUUBP1A Rev. A)는 해당 EVM의 inline shunt/INA240 출력이 공통 모드 과도 이후 통상 약 2 µs 내 정착한다고 설명한다. 반면 INA240 데이터시트의 9.6 µs는 출력이 최종값의 0.5% 이내에 들어오는 별도 settling-time 정의다. 두 숫자는 시험 파형·측정 지점·허용 오차가 같다고 확인되지 않았으므로 서로 대체하거나 평균하지 않는다. AEL-002의 유효 표본 창은 정확한 회로·PWM 에지·부하·ADC 획득 조건으로 다시 계산해야 한다.

### 4.2 차동 증폭기와 계측 증폭기

일반 연산증폭기와 저항 네트워크로 차동 신호를 증폭할 수 있다. 하지만 저항비 mismatch는 CMRR을 악화시키며, 입력 공통모드 범위와 출력 headroom이 전원 레일에 제한된다. instrumentation amplifier는 고입력 임피던스와 정밀도를 제공할 수 있지만, 높은 PWM common-mode와 빠른 dv/dt에 적합한지는 별도 검증해야 한다.

### 4.3 절연 증폭기와 절연 변조기

shunt의 작은 전압을 절연 장벽 너머로 전달한다. 출력은 differential analog 또는 digital bitstream일 수 있다. 정확도·대역폭·지연·CMTI·절연 전압·양측 전원·fail-safe 상태·missing-supply detection을 확인한다. 절연형 디지털 modulator는 decimation filter의 group delay와 oversampling 설정까지 전류 루프의 지연 예산에 포함한다.

### 4.4 홀 효과 전류 센서

도체 전류가 만드는 자기장을 Hall element로 측정한다. 전기적 삽입 저항이 낮고 절연형 구조가 가능하며 DC/AC를 측정할 수 있다. 대신 offset, offset drift, sensitivity error, bandwidth, magnetic hysteresis, external field, conductor position, temperature, core saturation을 고려한다. 전류 경로의 내부 conductor 저항과 온도 상승도 확인한다.

Hall 센서가 항상 shunt보다 부정확하다고 단정하지 않는다. 정확도는 특정 부품, 전류 범위, 온도, 대역폭, 설치 조건의 비교 문제다.

### 센서·증폭기 방식 비교

| 방식 | 공통 모드·절연 | 오차·대역폭의 핵심 | 설계 시 주의점 |
|---|---|---|---|
| 전류 감지 증폭기(CSA) | 부품별 저측·고측 입력 범위와 PWM 과도 내성이 다름 | 고정 이득, 입력 오프셋, CMRR, 대역폭·회복 시간이 데이터시트에 명시됨 | 정확한 부품의 입력 공통 모드·차동 범위·출력 swing·기준 핀 조건을 확인 |
| 차동 증폭기 | 입력 공통 모드가 전원 레일과 저항망에 제한됨 | 저항비 불일치가 CMRR·이득 오차를 악화 | 저항 네트워크 공차·온도 추적성과 입력 보호를 함께 검토 |
| 계측 증폭기 | 높은 입력 임피던스가 장점이나 PWM 공통 모드 범위는 부품별 | 오프셋·이득·CMRR·대역폭·정착 시간의 절충 | 빠른 공통 모드 스텝과 입력 보호·회복을 별도 검증 |
| 절연 증폭기·변조기 | 절연 장벽으로 제어측과 전력측을 분리 | 오프셋·이득·CMTI·대역폭·전달 지연·디지털 필터 군지연 | 절연 등급과 시스템 동작 전압·연면/공간 거리를 구분 |
| 홀 효과 센서 | 전류 도체와 신호측의 갈바닉 절연 가능 | 오프셋 드리프트·감도 오차·자기장 영향·대역폭·전파 지연 | 도체 위치·외부 자기장·포화·내부 도체 발열을 확인 |

## 5. 증폭 이득·오프셋·ADC 입력 범위와 포화

전류의 양의 방향을 션트의 `IN+`에서 `IN−`로 정의하고, 이때 \(V_{sh}=V_{IN+}-V_{IN-}=I R_{sh}\)라고 둔다. 실제 회로의 핀 연결과 전류 방향이 반대라면 이 부호를 인터페이스 계약과 보정 상수에 반영한다.\n\n단일 출력형 CSA의 일반 모델:

\[
V_{out}=V_{ref}+G(I R_{sh}+V_{os,in})+V_{os,out}
\]

- \(G\): amplifier gain (V/V)
- \(V_{ref}\): zero-current output reference
- \(V_{os,in}\): input-referred offset (V)
- \(V_{os,out}\): output-referred offset (V)

ADC 입력 범위 \([V_{min},V_{max}]\)에 대해 양·음 방향 peak current가 clipping되지 않는지 계산한다. 양방향 전류를 측정할 때 \(V_{ref}\)는 중간점 근처일 수 있지만, reference tolerance/noise/drive capability와 output swing margin을 포함한다.

\[
I=\frac{V_{out}-V_{zero}}{G R_{sh}}
\]

여기서 \(V_{zero}\)는 실제 보정한 무전류 출력이며, 명목 기준 전압과 같다고 가정하지 않는다. 입력 환산 오프셋은 대략 \(I_{os,in}=V_{os,in}/R_{sh}\), 출력 환산 오프셋은 \(I_{os,out}=V_{os,out}/(G R_{sh})\)로 전류 오차에 반영된다. 이득·션트 저항의 상대 오차는 전류 환산식의 분모에 들어가므로 부호와 상관관계를 포함한 오차 예산을 작성한다.

**오차 예산의 1차 근사:** 오프셋이 작고 선형 동작 범위에 있을 때 상대 이득·션트 저항 오차와 출력 전압 오차를 분리한다. 전류 오차의 절대 상한은 1차 근사로 \(|\Delta I|\lesssim |\Delta V|/(G R_{sh})+|I|(|\Delta G|/G+|\Delta R_{sh}|/R_{sh})\)처럼 쓸 수 있다. 이 식은 상관·비선형·포화·온도 구간을 포함한 완전 보증식이 아니다. 기준 전압·ADC INL/잡음·필터 지연·공통 모드 과도 오차는 별도 항목으로 예산에 넣는다.\n\n### ADC 코드 계산 예시

이상적인 N-bit unipolar ADC에서:

\[
LSB=\frac{V_{FS}}{2^N}
\]

전류 한 code의 크기는 \(LSB/(G R_{sh})\)다. 이는 quantization step이지 실제 측정 정확도가 아니다. noise, INL, reference error, amplifier offset, gain error, shunt TCR, layout pickup가 더해진다.

## 6. 에일리어싱 방지 필터와 잡음

PWM switching ripple과 edge artifact는 ADC sampling frequency보다 높은 주파수 성분을 포함한다. Nyquist 조건만으로 실제 아날로그 필터가 충분하다고 판단하지 않는다. 측정하려는 current-loop bandwidth, PWM frequency, sampling rate, switching sidebands, amplifier bandwidth, ADC aperture, noise budget을 함께 정한다.

1차 RC low-pass의 차단 주파수:

\[
f_c=\frac{1}{2\pi RC}
\]

주파수 \(f\)에서 크기 응답과 위상:

\[
|H(j2\pi f)|=\frac{1}{\sqrt{1+(f/f_c)^2}},
\qquad \angle H=-\tan^{-1}(f/f_c)
\]

낮은 \(f_c\)는 에일리어싱·잡음을 줄일 수 있지만 전류 루프의 위상 여유를 줄이고 응답을 늦춘다. 필터는 PWM 반송파를 완전히 제거하는 만능 도구가 아니다. 동기 표본화와 에지 블랭킹을 먼저 설계하고, 아날로그 필터는 표본화 대역으로 접혀 들어올 수 있는 잔여 고주파 성분을 충분히 감쇠하는 역할을 한다. PWM과 표본화가 동기화되어도 스위칭 리플·고조파가 항상 사라지는 것은 아니며, 반복성 있는 alias 성분이 제어 대역에 남을 수 있다.

저항의 열잡음 전압밀도는 이상적인 저항 모델에서:

\[
e_n=\sqrt{4kTR}\quad[V/\sqrt{Hz}]
\]

실효 잡음은 대역폭과 필터의 noise bandwidth에 따라 달라진다. amplifier input voltage/current noise, reference noise, ADC noise, ground coupling도 함께 합산한다.

## 7. ADC 획득 구간 정착과 킥백

SAR ADC는 acquisition 구간에 내부 sample-and-hold capacitor를 입력에 연결해 충전한 뒤, 스위치를 열어 변환한다. 입력 source가 너무 높은 임피던스이거나 amplifier가 충분히 빠르게 회복하지 못하면 S/H capacitor가 목표 전압까지 정착하지 못한다.

단순 1차 RC 모델에서 full-scale step을 0.5 LSB 이내로 정착시키려면:

\[
e^{-t_{acq}/\tau}\leq\frac{1}{2^{N+1}},
\qquad
t_{acq}\geq (N+1)\ln 2\,\tau
\]

여기서 \(\tau=R_{eq}C_{eq}\). 실제 ADC input model에는 sampling switch resistance, internal capacitor, pin capacitance, external R/C, amplifier output impedance/bandwidth, channel switching history가 포함된다. 1차 식은 시작점이며, 최종 값은 정확한 MCU datasheet/TRM와 SPICE/bench evidence로 확인한다.

**Kickback:** S/H switch가 닫힐 때 내부 capacitor가 입력 노드와 charge를 주고받아 순간적인 전압 교란을 만든다. 외부 capacitor는 charge reservoir 역할을 할 수 있지만, amplifier stability와 RC settling을 악화시킬 수 있다. source R을 무조건 크게 하거나 C를 무조건 크게 하지 않는다.

**채널 순서:** ADC가 이전 채널 전압을 기억하는 구조라면 큰 입력 step 뒤의 채널은 더 긴 settling을 요구할 수 있다. current phase 채널의 순서, SOC arbitration, acquisition window, simultaneous vs sequential sampling을 실제 MCU 문서와 함께 설계한다.

## 8. PWM 동기 표본화와 Chapter 10 실시간 타이밍

샘플링 시점은 “PWM 주기 중 아무 때나”가 아니다.

1. ePWM time-base와 switching edge를 정의한다.
2. 전류가 유효하게 관측되는 구간을 topology별로 계산한다.
3. switching edge 직후의 ringing, common-mode transient, amplifier recovery, blanking을 피한다.
4. 표본화 구간(aperture) 전체가 안정된 전류 창 안에 들어오는지 확인한다. SAR ADC는 획득 구간 끝에서 S/H 스위치를 열어 전압을 유지하므로, 그 시점을 장치별 capture 시각으로 기록한다. 실제 등가 표본 시각에는 아날로그 필터의 군지연과 증폭기 지연도 별도로 반영한다. 세 상을 순차 변환한다면 채널별 capture timestamp 차이가 전기각·전류 변화율에 만드는 오차를 계산하고, 동시 표본화 여부를 정확한 ADC 구조로 확인한다.
5. ADC acquisition window와 conversion latency, result latch, interrupt/DMA, FOC 계산, PWM shadow-load deadline을 연결한다.
6. 샘플 timestamp는 trigger 시각 또는 실제 aperture/capture 시각으로 일관되게 정의한다. Chapter 09의 sensor timestamp와 혼동하지 않는다.

개념 타임라인:

\`\`\`text
PWM 스위칭 에지 |---- 스위칭 과도 구간 ----| 안정된 전류 관측 창
전류 증폭기 출력 |~~~~ 링잉·회복 구간 ~~~~~~~|---- 정착 ----
ADC 표본/유지    [ 대기 ]                       [ 획득 구간 ]
ADC 포착 시점                                    ^
ADC 변환 결과                                     | 변환 -> 결과 latch
FOC 계산 갱신                                                     -> PWM shadow-load
\`\`\`

샘플 시점이 안정 창 밖이면 숫자가 정상 범위에 있어도 `valid=false`로 처리한다. 보수적인 직렬 시간 예산에서는 유효 전류 벡터의 체류 시간이 \(t_{active}\ge t_{blank}+t_{recovery}+t_{acq}+t_{guard}\)를 만족해야 한다. 각 항은 서로 겹치지 않게 정의해야 하며, 실제 파형에서 블랭킹과 증폭기 회복이 겹친다면 같은 시간을 중복 합산하지 말고 시간축으로 검증한다. 유효 창이 없는 PWM 상태에서는 전류 재구성, 변조 제한, 표본 위치 이동 또는 고장 정책을 명시한다. 이전 샘플을 표시 없이 재사용하지 않는다.

## 9. 영점·이득 보정, 상간 정합과 불확도

### 9.1 영점 오프셋 보정

모터 전류가 0임을 독립적으로 보장하는 승인된 무전류 조건에서 각 채널의 offset을 여러 샘플 평균/통계로 추정한다. PWM switching noise와 ADC offset, amplifier offset, reference drift를 구분한다. 전류가 흐르는 상태에서 평균값을 offset으로 학습하면 실제 DC current를 지워버릴 수 있다.

### 9.2 이득 보정

정확도가 추적 가능한 외부 기준 전류/계측기와 안전한 시험 fixture를 이용해 2점 이상에서 slope/intercept를 추정한다. 단일점 보정은 offset과 gain을 분리하지 못한다. 실제 current range 전체에 대해 선형성·온도·방향을 확인한다.

### 9.3 전류 극성과 상 순서

각 상 전류의 양의 방향, shunt IN+/IN−, amplifier output slope, ADC channel, motor U/V/W, Clarke transform phase order를 하나의 interface contract로 고정한다. 부호 반전 하나는 FOC의 torque 방향/전류 feedback을 잘못 만들 수 있다. 실제 motor power test 전에는 저에너지/무전원 continuity/fixture 기반으로 방향을 확인한다.

### 9.4 상간 측정 경로 정합

세 채널의 gain·offset·filter delay·sample timestamp를 맞춘다. 위상별 amplifier/RC tolerance 차이는 \(i_a+i_b+i_c\) 잔차와 dq current ripple로 나타날 수 있다. 채널별 calibration constant와 validity를 보관하고, filter delay가 다르면 디지털 보상 또는 설계 변경을 검토한다.

### 9.5 측정 불확도 예산

독립 오차의 통계적 결합은 조건이 맞을 때 RSS(root-sum-square)로 근사할 수 있다.

\[
u_c=\sqrt{u_1^2+u_2^2+\cdots+u_n^2}
\]

최악값 보장은 부호/상관관계가 불명확할 때 절대값 합계를 사용한다. 공차를 RSS로 처리할 때는 독립·분포 가정이 실제로 성립하는지 설명한다. 제조사 maximum error를 임의로 1σ 표준편차로 바꾸지 않는다.

## 10. 비교기 고속 과전류 보호와 진단 계층

**고속 보호 경로(fast path):** 션트·센서 → 비교기(comparator) → 하드웨어 트립 경로(예: MCU CMPSS/X-BAR/ePWM Trip Zone 또는 외부 비교기 → 게이트 드라이버 차단). 이 경로가 비동기(asynchronous)인지, 디지털 필터·블랭킹이 있는지, 래치가 set-dominant인지, 트립 극성·리셋 조건·전파 지연·안전 출력 상태를 확인한다. 이 경로는 CPU의 ADC 변환·ISR 실행에 의존하지 않도록 설계하지만, ADC와 같은 션트·아날로그 경로를 공유한다면 센서 단선 등 공통 원인 고장은 별도로 다뤄야 한다.

**진단 경로(slow/diagnostic path):** ADC 전류 표본 → 타당성·열·과부하 모델 → 소프트웨어 고장 래치 → 원격 측정·기록(telemetry/log). ADC 기반 OCP는 고속 하드웨어 차단 경로의 대체물이 아니다.

기본 정책:
- hardware trip은 PWM/gate output을 안전 상태로 강제한다.
- trip source와 timestamp를 기록하고, 자동으로 출력이 다시 켜지지 않게 한다.
- 명시적 fault acknowledgement와 supervised re-arm sequence가 필요하다.
- comparator threshold에는 shunt tolerance, gain/offset, reference tolerance, propagation delay, filter delay, current overshoot를 포함한다.
- comparator input에 RC filter를 추가하면 glitch immunity가 좋아질 수 있지만 trip delay가 늘어난다. 실제 worst-case response time을 측정/계산한다.
- ADC saturation, amplifier clipping, missing sensor, stuck-at, phase sum residual, impossible slew, stale timestamp는 별도의 invalid/fault code로 처리한다.

### F28003x 후보 플랫폼 적용 시 주의사항

AEL-002에서 F280039C는 후보일 뿐 target 확정이 아니다. TI F28003x TRM Rev. C의 ADC SOC/ACQPS와 CMPSS, X-BAR, ePWM Trip Zone 구조는 후보 플랫폼의 설계 참고다. Rev. E silicon errata에는 ADC DMA stale result, fractional ADCCLK divider 성능 저하, CMPSS latch clear, ADC sampling과 AGPIO comparator glitch 관련 advisory가 포함된다. 실제 silicon revision, advisory applicability, workaround, SDK/driverlib version을 exact device 기준으로 확인하기 전에는 설정값이나 안전 성능을 확정하지 않는다.

## 11. 가상 설계 계산 — 모든 수치는 교육용 예시

아래 수치는 가상 계산이며 AEL-002의 션트·증폭 이득·전류 제한·ADC 설정이 아니다. `MODEL_DERIVED` 교육 예제이며 `MEASURED` 결과가 아니다.

### 예제 A — 션트 부담 전압과 발열

가정: \(R_{sh}=2.0\,m\Omega\), \(I_{pk}=20\,A\), \(I_{rms}=12\,A\).

\[
V_{sh,pk}=20\times0.002=0.040\,V=40\,mV
\]
\[
P_{avg}=12^2\times0.002=0.288\,W
\]

20 A가 흐르는 순간의 저항 전력은 \(20^2\times0.002=0.8\,W\). 20 A pulse가 2 ms 지속되면 단순 저항 모델의 pulse energy는 \(0.8\times0.002=1.6\,mJ\). 실제 pulse 반복·열 임피던스·terminal 온도·derating을 확인해야 한다.

### 예제 B — 증폭기 이득과 ADC 입력 여유

가정: \(R_{sh}=2\,m\Omega\), \(G=20\,V/V\), \(V_{ref}=1.65\,V\), 전류 범위 ±20 A.

입력 shunt drop은 ±40 mV. 증폭된 변화는 ±0.8 V이므로 출력은 이상적으로 0.85–2.45 V. 0–3.3 V ADC 범위 안에 있지만, amplifier output swing, transient overshoot, reference tolerance, ADC full-scale margin은 별도 확인한다.

### 예제 C — ADC 전류 환산 최소 코드 간격

12-bit, 3.3-V full scale의 이상적인 code step:

\[
LSB=3.3/4096=0.8057\,mV
\]
\[
I_{LSB}=0.8057\,mV/(20\times2\,m\Omega)
=20.14\,mA
\]

이는 quantization step이다. 실제 RMS noise/accuracy는 이 값보다 클 수 있다.

### 예제 D — 션트 TCR과 저항 공차

가정: shunt 초기 tolerance ±1%, total TCR ±75 ppm/°C, 온도 변화 80°C.

\[
\Delta R/R=75\times10^{-6}\times80=0.006=0.6\%
\]

shunt 저항 오차의 단순 worst-case 합은 ±1.6%다. 독립·확률 모델을 가정한 RSS는 \(\sqrt{1.0^2+0.6^2}=1.166\%\). 실제 보증은 제조사 정의와 온도/terminal 조건에 맞춰 worst-case를 우선 사용한다.

### 예제 E — ADC 획득 구간 정착 시간

가정: 단순화한 \(R_{eq}=1.0\,k\Omega\), \(C_{eq}=12.5\,pF\), 12-bit ADC, full-scale step, 0.5 LSB 오차 목표.

\[
\tau=RC=12.5\,ns
\]
\[
t_{acq}\geq(12+1)\ln2\times12.5\,ns
=112.6\,ns
\]

이 값은 단순 1차 모델의 교육용 결과다. 실제 F28003x ADC 입력 모델과 datasheet minimum S+H time, amplifier output impedance, external RC, channel switching을 사용해야 한다.

### 예제 F — 에일리어싱 방지 RC 필터

가정: \(R=1.0\,k\Omega\), 목표 \(f_c=100\,kHz\).

\[
C=\frac{1}{2\pi R f_c}=1.592\,nF
\]

표준값 1.6 nF를 사용하면 실제 cutoff는 약 99.5 kHz. 이 필터의 저주파 group delay는 약 \(1/(2\pi f_c)=1.59\,\mu s\) 규모이므로 current-loop phase budget과 함께 판단한다.

### 예제 G — 비교기 과전류 임계값

가정: \(R_{sh}=2\,m\Omega\), comparator 입력 기준 \(V_{th}=30\,mV\), gain=1의 shunt 직접 감지.

\[
I_{trip}=V_{th}/R_{sh}=0.030/0.002=15\,A
\]

이 식은 비교기가 션트 전압을 직접 감지하고 이득이 1이며 기준 전압 극성이 정의된 단순 예제다. 비교기가 증폭기 출력을 감지한다면 해당 극성에 맞춰 \(I_{trip}=(V_{th}-V_{zero})/(G R_{sh})\)로 환산한다. 션트 공차·TCR, 비교기 오프셋, 기준 전압 공차, 필터, 전파 지연과 전류 상승분을 포함하면 실제 트립 전류는 달라진다. 예제 임계값은 AEL-002 설정이 아니다.

### 예제 H — 측정 불확도

가정한 독립 표준불확도 성분: shunt 0.6%, gain 0.2%, ADC/reference 0.15%, calibration 0.3%.

\[
u_c=\sqrt{0.6^2+0.2^2+0.15^2+0.3^2}=0.715\%
\]

이 RSS는 각 값이 같은 신뢰수준의 표준불확도이고 서로 독립이라는 가정에서만 의미가 있다. maximum tolerance를 그대로 RSS로 넣은 결과를 보증 정확도로 표현하지 않는다.

## 12. 풀이를 포함한 연습문제

### 문제 1 — 션트 저항 후보 비교
20 A 피크 전류에서 션트 부담 전압을 최대 50 mV로 제한하려 한다. 가능한 최대 저항은?

**풀이:** \(R_{max}=V/I=0.050/20=2.5\,m\Omega\). 이는 부담 전압 제약만 만족하는 저항 상한이다. 열·pulse·noise·offset·TCR을 검토해야 최종값을 고를 수 있다.

### 문제 2 — 연속 손실 전력
문제 1의 2.5 mΩ 후보에 10 A RMS가 흐른다. 평균 shunt power는?

**풀이:** \(P=I^2R=10^2\times0.0025=0.25\,W\). 이론적인 션트 저항 소모 전력이다. 부품 정격 전력은 주변 온도·단자 온도·PCB 열 조건에 따라 감액(derating)한다.

### 문제 3 — 증폭기 출력 전압
\(R=2.5\,m\Omega\), \(G=20\), \(V_{ref}=1.65\,V\), \(I=-12\,A\)일 때 이상 출력은?

**풀이:** shunt 전압은 \(-12\times0.0025=-30\,mV\). 증폭 변화량은 \(-0.6\,V\). 출력은 \(1.65-0.6=1.05\,V\).

### 문제 4 — ADC 코드의 전류 환산값
3.3 V, 12-bit ADC, gain 20, shunt 2.5 mΩ의 ideal current LSB는?

**풀이:** \(LSB=3.3/4096=0.8057\,mV\). 감도 \(G R=20\times0.0025=0.05\,V/A\). \(I_{LSB}=0.0008057/0.05=0.01611\,A=16.1\,mA\).

### 문제 5 — 켈빈 감지 오차
2 mΩ 션트에서 전류 단자 경로의 구리 저항 0.2 mΩ가 측정값에 잘못 포함되면 상대 오차는?

**풀이:** 측정 저항은 2.2 mΩ. 오차는 \(0.2/2.0=10\%\). 4선식 켈빈 감지는 전류 단자 경로의 추가 저항이 전압 측정에 포함되는 것을 줄인다.

### 문제 6 — RC 필터 차단 주파수
R=820 Ω, C=2.2 nF인 1차 RC 필터의 차단 주파수는?

**풀이:** \(f_c=1/(2\pi\times820\times2.2nF)=88.2\,kHz\) (근사). 실제 부품 공차와 증폭기·ADC 입력 임피던스를 포함해 다시 계산한다.

### 문제 7 — ADC 정착 시간
12-bit, 0.5 LSB 기준, \(R_{eq}=600\,\Omega\), \(C_{eq}=20\,pF\)의 1차 정착 최소 시간은?

**풀이:** \(\tau=600\times20pF=12ns\). \(t\geq13\ln2\times12ns=108.2ns\). 실제 ADC 획득 시간은 MCU의 최소 요구 시간과 아날로그 구동 회로의 정착 조건 중 더 엄격한 조건을 만족해야 한다.

### 문제 8 — 2션트 전류 재구성
측정값 \(i_a=4.2A\), \(i_b=-1.7A\)이고 3선식 가정이 성립한다면 \(i_c\)는?

**풀이:** \(i_c=-(4.2-1.7)=-2.5A\). 센서 오차가 있다면 세 상 합 잔차가 0이 아니므로 진단 허용오차와 calibration이 필요하다.

### 문제 9 — TCR에 따른 저항 변화
50 ppm/°C shunt가 100°C 상승했다. 저항 변화율은?

**풀이:** \(50\times10^{-6}\times100=0.005=0.5\%\). 저항이 증가하면 고정 gain 보정에서 측정 current scale error가 반대 방향으로 나타난다(전압/전류 변환식의 분모가 커짐).

### 문제 10 — 비교기 보호 경로 지연 예산
가상 OCP chain: comparator 150 ns, logic route 30 ns, driver disable 250 ns. 총 경로 지연은?

**풀이:** 합계 \(150+30+250=430ns\). 여기에 shunt/amp propagation, input filter, gate discharge, device turn-off, current overshoot 및 계측 불확도를 포함해야 한다. 이 계산만으로 안전 차단 성능을 주장할 수 없다.

## 13. 고장 주입과 검증 서식

실물 인버터에 전력을 인가하지 않고도 호스트 시험(host test), 회로 시뮬레이션, ADC 데이터 재생(replay), 비교기 논리 모델로 많은 결함을 검증할 수 있다. CS-02 등의 fixture 기반 전류 sweep, CS-07의 실제 파형 상관 측정, 실제 trip time, CMTI, EMI, 열, 단락 시험은 별도 승인·fixture·계측·안전 계획 없이는 수행하거나 검증했다고 주장하지 않는다.

| ID | 고장 주입 조건 | 기대 반응 | 증거·검증 자료 |
|---|---|---|---|
| CS-01 | ADC 입력 단선·센서 분리 | 센서 무효 처리, PWM 억제 정책 실행 | ADC 코드, 상태, 고장 기록 |
| CS-02 | 션트 감지 극성 반전 | 기동 타당성 검사 실패, 극성 불일치 진단 | 부호가 정의된 가상 전류 sweep fixture |
| CS-03 | 오프셋 계단 변화·온도 드리프트 | 오프셋 감시 임계 초과, 보정 무효화 | 무전류 기준 기록·온도 모델 |
| CS-04 | 한 상 이득 불일치 | 상전류 합 잔차·보정 불일치 진단 | 3채널 가상 sweep |
| CS-05 | ADC 전원 레일 포화 | 표본 무효, 오래된 표본 대체 금지 | 원시 코드와 포화 플래그 |
| CS-06 | 증폭기 출력 high/low 고정 | 범위·변화율 타당성 고장 | 재생 파형 |
| CS-07 | PWM 에지 과도 성분 주입 | 표본 블랭킹·회복 정책 적용 | 시뮬레이션 파형과 ADC timestamp 정합 |
| CS-08 | 저측 유효 표본 창 밖에서 표본 발생 | 표본 무효·재구성 실패 | PWM 상태와 표본 marker |
| CS-09 | ADC SOC 충돌·결과 지연 | deadline·순번 오류 검출 | SOC 플래그, 결과 순번 |
| CS-10 | 상 채널 교환 | 상 순서 진단 | 가상 fixture 채널 매핑 |
| CS-11 | 비교기 임계값 초과 | CPU 처리보다 하드웨어 트립 우선 | 비교기·트립 timestamp 모델 |
| CS-12 | 임계값 부근 비교기 채터링 | 히스테리시스·래치 정책 적용 | 임계값 ramp 재생 |
| CS-13 | 고장 활성 중 비교기 래치 해제 시도 | 트립 상태 유지 | 상태 전이 기록 |
| CS-14 | 오래된 DMA·ADC 결과 | 순번·timestamp 불일치로 데이터 무효화 | DMA·ADC trace |
| CS-15 | 상전류 합 불일치 | 센서·상 순서 진단 | \(i_a+i_b+i_c\) 잔차 |
| CS-16 | 절연 센서 전원 상실 | fail-safe 무효 상태 | 전원 고장·출력 상태 모델 |

### 요구사항·시험 기록 서식

| 항목 | 필수 기록 내용 |
|---|---|
| 요구사항 ID | 고유 식별자, 측정 가능한 합격 기준 |
| 측정 구성·정확한 부품 | 제조사, 정확한 주문 코드, 보드 리비전 |
| 전류 범위 | 연속 RMS, 피크, 펄스 지속 시간·반복률 |
| 션트 | 저항, 공차, TCR, 전력·과부하 곡선, 인덕턴스 |
| 증폭기·센서 | 공통 모드 범위, CMTI·과도 응답, 이득, 오프셋, 대역폭, 지연 |
| 아날로그 필터 | R/C, 차단 주파수, 공차, 잡음 대역폭, 위상 지연 |
| ADC | MCU·리비전, 채널·핀, 분해능, 기준 전압, 입력 모델·획득 시간 |
| PWM 타이밍 | 반송파, 스위칭 에지, 유효 표본 창, 블랭킹, 트리거 출처 |
| 보정 | 영점, 이득, 극성, 상 순서, 온도 및 보정 이력·추적성 |
| 과전류 보호 | 임계값 범위, 히스테리시스, 필터, 전파 경로, 래치·리셋·재무장 |
| 불확도 | 오차 기여 항목, 상관관계 가정, 최악값과 RSS |
| 시험 증거 | 방법, fixture, 계측기, 교정 상태, 원시 데이터, 합격·불합격 |
| 적용 등급 | 일반 이론 / 후보 부품 / 정확한 타깃 / 실측 하드웨어 |

## 14. AEL-002 적용 범위와 미확인 사항

프로젝트 문서에는 TI BOOSTXL-3PHGANINV 평가 모듈(EVM)의 **특정 구현 예시**가 기록되어 있다. TI SLUUBP1A Rev. A (2018-04)는 세 개의 inline phase shunt, 각 5 mΩ, INA240 gain 20 V/V, 1.65 V midpoint, 3.3 V reference, TLV3201 hardware OCP 12 A/1 A hysteresis 예시를 설명한다. 이 값은 해당 EVM 회로의 문서값이며 AEL-002의 확정 설계나 실제 샘플 측정값이 아니다. TI guide의 inline shunt output recovery 설명은 약 2 µs라는 해당 EVM 설명 조건에 묶여 있으며 다른 amplifier/PCB에 일반화하지 않는다.

AEL-002 프로젝트 README는 초기 통합 검토를 위한 선호 구조로 3상 션트 전류 측정을 기술한다. TI BOOSTXL-3PHGANINV는 3개의 상 직렬 션트와 INA240을 사용하는 별도 EVM이며, AEL-002가 같은 회로·부품·레이아웃을 채택했다는 의미가 아니다. 실제 AEL-002 회로도·BOM·보드 리비전은 승인되지 않았으므로 다음 항목은 계속 **TBD / NOT MEASURED**다.

- 실제 션트 위치·저항값·공차·TCR·펄스 정격·켈빈 감지 footprint
- 증폭기·절연 센서·홀 센서의 정확한 부품 번호, 이득, 기준 전압, 대역폭, CMTI·회복 시간
- MCU와 실리콘 리비전, ADC 핀·채널 경로, 기준 전압, 획득 시간, SOC 중재
- 아날로그 필터, 잡음·위상 지연, PWM 주파수, 유효 표본 창
- 연속·피크·펄스 전류 제한과 하드웨어 OCP 임계값·히스테리시스
- 보정 절차·상수, 상전류 극성·상 순서, 불확도 합격 기준
- 비교기→트립→게이트 차단 전파 시간과 래치 리셋·재무장 동작

### 다음 장과의 연계

- Chapter 08: 상전류 → Clarke/Park 변환 → \(i_d/i_q\) 전류 제어기.
- Chapter 09: timestamp·유효성 정보와 회전자 각도 예측의 시간 정합.
- Chapter 10: ePWM 트리거, ADC 표본화 구간·결과 latch, ISR/DMA 소유권, 최악 실행 시간(WCET).
- Chapter 11: 타입이 지정된 전류 표본, 단위·범위·상태, 포화 산술, 고장 래치.
- Chapter 13: 요구사항 추적성, 고장 주입, 증거 등급.
- Chapter 14: gate-driver disable path와 hardware safe state.

## 15. 학습·설계 검토 완료 기준

- shunt topology별 관측 조건과 blind window를 설명할 수 있다.
- shunt voltage/power/TCR/tolerance/pulse 조건을 계산할 수 있다.
- amplifier common-mode, CMTI, bandwidth, offset, recovery를 데이터시트 조건으로 비교할 수 있다.
- ADC S+H settling과 anti-alias filter를 계산하고 정확한 MCU 자료로 확인할 수 있다.
- PWM edge 이후 유효 sample window와 timestamp를 정의할 수 있다.
- offset/gain/polarity/phase calibration 및 uncertainty budget을 작성할 수 있다.
- fast hardware OCP와 ADC/software diagnostic을 분리하고 fault latch/re-arm을 설명할 수 있다.
- AEL-002 미확인 hardware settings를 TBD로 유지한다.

**안전 상태:** 실제 보드·샘플 revision, jumper/pin/ground, current path, hardware inhibit, approved current-limited procedure가 검증되기 전까지 **NO STACK / NO POWER**. 이 강의와 GitHub CI는 실물 전기·열·EMI·fault response 시험을 대신하지 않는다.

## 참고 자료와 공식 문서

아래 제조사 문서의 공식 제목·문서 번호·개정·확인 위치·적용 한계는 [출처 교차검증 기록부](SOURCE_REVIEW_REGISTER.md)에 주장별로 기록한다. 링크는 문서의 원문 위치로 연결한다.

- Texas Instruments, [BOOSTXL-3PhGaNInv Evaluation Module User Guide (SLUUBP1A Rev. A, 2018-04)](https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf), pp. 2–4.
- Texas Instruments, [BOOSTXL-3PhGaNInv Schematic (SLURAY0A Rev. A)](https://www.ti.com/lit/df/sluray0a/sluray0a.pdf), phase current-sense circuit and SENS007 Rev. A sheets.
- Texas Instruments, [INA240 —4-V to 80-V, Bidirectional, Ultra-Precise Current Sense Amplifier With Enhanced PWM Rejection (SBOS662C Rev. C, revised 2021-12)](https://www.ti.com/lit/ds/symlink/ina240.pdf), §§6–9.
- Texas Instruments, [AMC1302 Precision, ±50-mV Input, Reinforced Isolated Amplifier datasheet (SBAS812D Rev. D)](https://www.ti.com/lit/ds/symlink/amc1302.pdf), §§6–8.
- Texas Instruments, [TMCS1100 1% High-Precision, Basic Isolation Hall-Effect Current Sensor With ±600V Working Voltage datasheet (SBOS820C Rev. C, revised 2025-06)](https://www.ti.com/lit/ds/symlink/tmcs1100.pdf), §§6–9.
- Texas Instruments, [TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (SPRUIW9C Rev. C)](https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf), ADC §§16.3–16.8 and CMPSS/X-BAR/ePWM chapters.
- Texas Instruments, [TMS320F28003x Real-Time Microcontrollers datasheet (SPRSP61C Rev. C)](https://www.ti.com/lit/ds/symlink/tms320f280034.pdf), §6.13, Tables 6-18/6-19.
- Texas Instruments, [TMS320F28003x Real-Time MCUs Silicon Errata (SPRZ496E Rev. E, revised 2026-08)](https://www.ti.com/lit/er/sprz496e/sprz496e.pdf), Table 1-2 and ADC/CMPSS advisories.
- Texas Instruments, [ADC Input Circuit Evaluation for C2000 MCUs (using TINA-TI simulation tool), SPRACT6A Rev. A](https://www.ti.com/lit/an/spract6a/spract6a.pdf), revised 2023-03.
- Texas Instruments, [Low-Side Sensing (SBOA165)](https://www.ti.com/document-viewer/lit/html/sboa165), current-sensing amplifier comparison.
- Texas Instruments, [Understanding and Using SAR ADC SPICE Micromodel (SBAA531, 2021-11)](https://www.ti.com/lit/ab/sbaa531/sbaa531.pdf), §2.1 sample-and-hold model. 이 자료는 범용 SAR ADC SPICE micromodel 설명이며 F28003x의 정확한 입력 파라미터를 대신하지 않는다.
- Texas Instruments, [An Engineer's Guide to Isolated Signal Chain Solutions (SLYY234)](https://www.ti.com/lit/eb/slyy234/slyy234.pdf), current-sensing and isolation sections.
- Texas Instruments, [Optimal Layout Practices for Low-Ohmic Current Sense Resistors in Parallel (SDAA115)](https://www.ti.com/lit/an/sdaa115/sdaa115.pdf), Kelvin and parallel-shunt layout examples.
- Bourns, [CSS2H-2512 series datasheet](https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf), resistance, TCR, tolerance, inductance and power tables.
- Analog Devices, [Measurement Techniques for Industrial Motion Control](https://www.analog.com/en/resources/technical-articles/measurement-techniques-for-industrial-motion-control.html), sensing locations and PWM-synchronized DC-link reconstruction.
- IEC, [IEC 61800-5-1:2022](https://webstore.iec.ch/en/publication/62103), corrected version 2025-12; [IEC 61800-5-2:2016+AMD1:2026 CSV](https://webstore.iec.ch/en/publication/117563). Public catalogue/scope only; no clause-level normative compliance review.


---

## 15.1 AEL-002 CTRL-03 실제 회로 연결 — 센서에서 C2000 ADC까지

이 절은 현재 네이티브 CTRL-03 회로의 부품 핀과 신호 흐름을 Chapter 15의 측정 원리에 연결한다. 회로도에 부품 심벌이 존재한다는 사실은 전원·센서·전력 경로가 완성되었다는 뜻이 아니다. 아직 확정되지 않은 전류 측정 위치와 절연 전원은 계속 TBD로 둔다.

### 15.1.1 실제 저전압 출력 경로

| 단계 | 부품 / 핀 | 신호·기능 | 설계 상태 |
|---|---|---|---|
| 전류 변환 | 5 mΩ shunt 후보 | 상전류를 차동 전압으로 변환 | 후보 가정, 정격 미승인 |
| 절연 측정 | U3U/U3V/U3W AMC1300B pins 2/3 | INP/INN 차동 입력 | shunt 배치와 Kelvin 계약 TBD |
| 절연 측정 | AMC1300B pins 1/4 | VDD1/GND1, shunt 측 전원·리턴 | floating supply/reference TBD |
| MCU 측 리턴 | AMC1300B pin 5 | GND2 | MCU AGND/VSSA에 계층 연결 |
| MCU 측 전원 | AMC1300B pin 8 | VDD2 | +3V3_MCU |
| 차동 출력 | AMC1300B pins 6/7 | OUTN/OUTP | OPA320 차동 입력으로 전달 |
| 단일 종단 변환 | U4U/U4V/U4W OPA320 pins 1–5 | 차동-단일 종단 및 bias | 저항비/바이어스는 설계 가정 |
| MCU 입력 | F280039C ADC | 상전류 표본 | ADC mux, acquisition 및 scaling 검증 필요 |

AMC1300B의 절연 장벽을 기준으로 GND1과 GND2는 서로 다른 전기 도메인이다. CTRL-03의 AMC1300B/AMC1311B GND2를 CTRL-01의 AGND/VSSA와 연결한 것은 MCU측 리턴을 통합한 것이지, field-side GND1을 연결한 것이 아니다. AGND와 digital GND의 단일점 결합 위치·임피던스는 아직 승인되지 않았다.

### 15.1.2 두 전원 도메인을 분리해서 생각하기

중학생 수준으로 비유하면, 절연 증폭기는 서로 다른 두 방을 연결하는 창문과 같다. 창문으로 측정 신호는 전달하지만, 두 방의 바닥(접지)을 뚫어 연결하지는 않는다.

- **Field side:** shunt가 놓인 전류 경로의 전위와 함께 움직일 수 있다. VDD1/GND1 공급원은 shunt 위치와 상전류 토폴로지가 결정된 뒤 설계한다.
- **MCU side:** AMC의 OUTP/OUTN을 OPA320과 ADC로 처리한다. VDD2/GND2는 MCU측 아날로그 전원·리턴 계약을 따른다.
- **절연 장벽:** working voltage, transient, CMTI, creepage/clearance, package, PCB 구조를 함께 검증한다. 부품의 절연 시험 전압만으로 완성품 안전성을 주장하지 않는다.

### 15.1.3 실제 숫자로 션트 후보의 한계 확인

현재 회로에 기록된 5 mΩ / 2 W는 승인된 정격이 아니라 계산을 시작하기 위한 가정이다.

\[
P=I_{RMS}^{2}R,\qquad I_{RMS,max}=\sqrt{P/R}
\]

\[
I_{RMS,max}=\sqrt{2/0.005}=20\ A
\]

즉, 이상적인 2 W 조건만 보더라도 5 mΩ shunt의 연속 RMS 전류는 20 A에 해당한다. 온도 상승, PCB 구리, 단자, 주변 온도, 제조사 derating을 반영하면 허용 전류는 더 낮아질 수 있다.

50 A peak 사인파를 예로 들면:

\[
I_{RMS}=I_{peak}/\sqrt{2}=35.36\ A
\]

\[
P_{avg}=35.36^{2}\times0.005=6.25\ W
\]

순간 peak에서의 저항 손실은 \(50^2\times0.005=12.5\ W\)다. 따라서 “5 mΩ / 2 W”와 “50 A peak 사인파 연속 운전”을 동시에 만족한다고 주장할 수 없다. 실제 모터 전류 파형, 듀티, overload duration, shunt pulse curve와 열 경로를 확보하기 전까지 shunt MPN은 확정하지 않는다.

### 15.1.4 OPA320 차동-단일 종단 회로의 이상식

현재 회로는 OUTP/OUTN의 차이를 ADC가 읽을 수 있는 단일 종단 신호로 바꾸는 4저항 차동 증폭기 후보를 사용한다. 저항비가 일치한다는 이상 조건에서:

\[
V_{ADC}=V_{BIAS}+\frac{R_{FB}}{R_{INN}}(V_{OUTP}-V_{OUTN})
\]

기록된 10 kΩ / 6.98 kΩ 조합의 명목 비율은:

\[
G_D=6.98/10=0.698
\]

이 비율은 부품 정격이나 보증 이득이 아니다. 저항 공차·온도 추적성, OPA320 입력 common-mode와 output swing, 바이어스 source impedance, ADC acquisition time, 입력 보호, 잡음·대역폭을 함께 검증해야 한다. 특히 차동 저항비 불일치는 공통 모드 신호를 ADC 오차로 바꿀 수 있다.

### 15.1.5 DC-link 측정과 상전류 측정을 혼동하지 않기

U3VBUS AMC1311B는 DC-link 분압기와 절연 측정 경로를 위한 후보이다. pin 2 IN은 고임피던스 입력이므로 DC-link 전압을 직접 연결하는 핀이 아니다. 외부 분압기·직렬 저항·과도 보호·전압 정격·고장 개방 시 동작을 설계해야 한다.

\[
V_{IN}=V_{BUS}\frac{R_{BOTTOM}}{R_{TOP}+R_{BOTTOM}}
\]

예를 들어 650 V 버스에서 AMC1311B 입력을 1.8 V로 맞추려면 이상적인 비율은 \(1.8/650=0.002769\)다. 이 비율만으로 저항값이나 직렬 저항 개수를 확정할 수 없다. 저항별 working voltage, pulse/surge rating, 전력, tolerance, temperature coefficient, creepage/clearance, 입력 보호를 따로 계산한다. 이 650 V는 설계 비교용 가정이지 실제 제품 사양 확인 결과가 아니다.

### 15.1.6 표본화 계약과 진단

ADC 숫자에 valid=true를 붙이려면 다음 조건을 모두 확인해야 한다.

1. PWM 스위칭 상태에서 실제 shunt 전류가 관측 가능한 구간인지 확인한다.
2. amplifier common-mode transient 이후 유효 정착 시간이 지났는지 확인한다.
3. ADC acquisition 구간에 source impedance와 RC settling이 허용 오차 안에 들어오는지 확인한다.
4. 세 상 표본의 timestamp 차이가 FOC 계산 허용 범위 안인지 확인한다.
5. gain/offset/polarity/phase-order 보정값의 provenance와 CRC를 확인한다.
6. rail saturation, stale sample, open/short, implausible phase sum을 별도 진단한다.
7. 소프트웨어 ADC 진단과 독립된 hardware trip 경로를 별도 설계·검증한다.

3선식 모터의 이상적인 관계는 \(i_a+i_b+i_c=0\)이다. 그러나 서로 다른 시각에 표본화하거나 센서 오차·공통모드 과도·누설 경로가 존재하면 측정 합은 0에서 벗어난다. 이 편차는 무조건 센서 고장으로 판정하지 말고 시간 정렬, offset, PWM 상태, 실제 중성선/누설 경로를 구분해서 진단한다.

### 15.1.7 CTRL-03 회로와 검증 연결표

| 검증 ID | 확인 내용 | 필요한 증거 |
|---|---|---|
| AFE-01 | shunt 위치와 모든 전류 귀환 경로 | 전력 회로도 및 전류 경로 분석 |
| AFE-02 | shunt RMS/peak/pulse/thermal rating | 정확한 shunt datasheet와 열 계산 |
| AFE-03 | Kelvin sense 대칭과 기생 인덕턴스 | PCB 배치 검토 및 parasitic model |
| AFE-04 | AMC1300B VDD1/GND1 공급원 | exact MPN, isolated supply 및 기준점 계약 |
| AFE-05 | AMC1300B CMTI/settling | datasheet 조건과 PWM transient model |
| AFE-06 | OPA320 resistor ratio/common-mode/output swing | 저항 network 오차 예산과 amplifier datasheet |
| AFE-07 | ADC input range/acquisition | F280039C datasheet와 ADC timing calculation |
| AFE-08 | DC-link divider | resistor string, transient, power, fault-open analysis |
| AFE-09 | sample timestamp/validity | firmware host regression과 deterministic timing analysis |
| AFE-10 | hardware OCP | comparator/driver trip path 및 propagation budget |

**현재 판정:** 이 장은 설계·모델·문서 검토만 허용한다. PCB stack-up, copper routing, 물리 조립, 전원 인가, 모터 구동과 실제 고장 주입 시험은 승인되지 않았다. **NO STACK / NO POWER**.



## 2026-12-07 — CTRL-03 native capture mapping and evidence boundary

The native hierarchical candidate sheet `CTRL-03_CURRENT_VOLTAGE_AFE` is linked from the AEL-002 root schematic. The exact KiCad 9.0.8 netlist checkpoint identifies phase-current candidate channels using shunt inputs and AMC1300B-class isolated amplifiers with OPA320-class output conditioning, plus an AMC1311B-class bus-voltage isolation channel with OPA320-class conditioning. These are captured functional candidates, not a released BOM or validated measurement chain.

Still unresolved: exact orderable part suffixes and packages, field-side supply/return, MCU-side analog supply/return, phase reference, shunt ratings and Kelvin layout, amplifier CMTI/settling under the actual PWM transient, ADC acquisition/filter values, bias source, HV divider topology/rating, connector/cable contracts and hardware fast-trip path. No arbitrary ground tie, PWR_FLAG, supply source, divider ratio or connector pinout is to be inferred from the candidate sheet.

The current staged KiCad evidence is 8 ERC errors / 130 warnings, 40 unrouted PCB pads and a placement-only PCB. This is not a clean ERC, a validated AFE transfer function, or a fabricated-board measurement. **NO STACK / NO POWER**.


## 2026-12-07 — exact-head measurement-chain evidence refresh

The exact candidate SHA 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7 was validated by both Push 47722301587 and PR 47722306531. KiCad 9.0.8 exports the native three-sheet design (59 components / 141 nets). The current staged ERC still has 8 errors / 130 warnings, including unresolved field-side AFE VDD1/GND1 at U3U.1/U3U.4 and the HV divider input U3VBUS.2. The three AMC1300B + OPA320 phase-current channels and AMC1311B + OPA320 VBUS channel remain package-mapped schematic candidates, not a verified measurement chain.

No values or source contracts are inferred from the green CI: isolated field-side supply/return, phase reference, shunt Kelvin geometry/rating, ADC bias, amplifier output scaling, acquisition/filter timing, VBUS divider, external connector, and fast hardware overcurrent path remain TBD. The 40 unconnected PCB pads remain unrouted; no physical ADC transfer, calibration, CMTI transient or motor-current measurement exists. **NO STACK / NO POWER**.

## 15.1.7 AEL-002 CTRL-03: 차동 출력, ADC 범위와 정착 오차 예산

이 절은 현재 native CTRL-03 후보 회로를 TI 데이터시트와 F28003x ADC 모델에 대조한 계산 예시다. 수치는 부품 승인값이 아니며, 계산 결과는 MODEL_DERIVED, 데이터시트 값은 DATASHEET_LIMIT 또는 DATASHEET_NOMINAL, 바이어스·전원은 AEL_ASSUMPTION으로 구분한다. 자세한 추적 기록은 projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md를 참조한다.

### AMC1300B → OPA320 → F280039C 범위 계산

AMC1300B의 입력은 ±250 mV이고 nominal gain은 8.2 V/V다. 따라서 차동 출력은 nominal하게:
\[
V_{OUTP}-V_{OUTN}=8.2\times(\pm0.250)=\pm2.05\ V
\]

현재 네 저항 차동 증폭기 후보는 저항비가 정확히 일치할 때:
\[
V_{ADC}=V_{BIAS}+k(V_{OUTP}-V_{OUTN}),\quad
k=6.98k/10k=0.698
\]

가정한 V_BIAS=1.65 V, OPA 전원 3.3 V, 이상적 저항비라면:
\[
V_{ADC}=1.65\pm(0.698\times2.05)
=0.2191\ldots3.0809\ V
\]

F28003x 3.3-V ADC range의 이상적인 12-bit LSB는:
\[
LSB=3.3/4096=0.8057\ mV
\]
계산된 rail margin은 약 219 mV, 즉 272 LSB다. 그러나 이 계산은 bias source, OPA 출력 부하, resistor mismatch, offset, ADC reference error, transient overshoot를 제외한다. 내부 ADC reference의 VREFHI 출력이 1.65 V라는 사실만으로 이를 외부 차동 증폭기 bias source로 사용할 수 있다고 가정하지 않는다.

### 저항비 불일치가 만드는 공통모드 오차

a=R_FB/R_INN, b=R_REF/R_INP라 두면 이상적인 OPA의 공통모드 이득 계수는:
\[
A_{CM}=(b-a)/(1+b)
\]
즉 네 저항의 nominal value가 비슷하다는 것만으로 충분하지 않고 두 저항비의 공차·온도 추적성이 필요하다. 부품 공차와 bias source impedance가 정해지기 전에는 CMRR/정확도 수치를 주장하지 않는다.

### ADC 입력 필터의 숫자 불일치 찾기

현재 native sheet의 100 Ω 직렬 저항과 1 nF shunt capacitor를 단순 1차 RC로 보면:
\[
f_c=1/(2\pi RC)=1.592\ MHz
\]
설계 문서의 초기 100–200 kHz 목표와 8–16배 차이가 난다. 이는 값 변경 지시가 아니라 현재 문서 요구와 schematic placeholder의 불일치다. OPA 출력 임피던스, ADC 입력 모델, noise spectrum, switching transient, FOC phase delay 및 S+H settling을 함께 모델링하기 전까지 R/C는 TBD로 유지한다.

### F280039C ADC acquisition: 75 ns를 그대로 쓰면 안 되는 이유

TI SPRSP61C Rev.C의 75 ns 최소 sample window는 R_S≤50 Ω 조건이다. 현재 후보의 series resistor만 100 Ω이므로 이 조건을 만족하지 않는다. 3.3-V internal-reference mode의 ADC input model은 R_ON=860 Ω, C_H=7.5 pF를 제시하지만 외부 1 nF capacitor, OPA320 output impedance/bandwidth, ADC pin parasitic C_P, 이전 채널 전압 및 ACQPS까지 포함한 settling 해석이 필요하다. TI SPRACT6A는 S+H capacitor가 acquisition window 내에 일반적으로 0.5 LSB까지 settle해야 한다고 설명한다.

실제 ADC pin mapping과 comparator mux state를 정한 후 전체 회로 모델로 worst-case channel step과 반복 샘플을 검증한다. 그 전에는 ACQPS, RC 값, filter delay 또는 ADC accuracy를 확정하지 않는다.

**현재 결론:** CTRL-03은 package-mapped schematic candidate다. Bias generator, field-side/MCU-side supplies, ADC channel mapping, exact resistor tolerance, RC, shunt thermal rating, VBUS divider, connector와 isolation geometry는 여전히 TBD. **NO STACK / NO POWER**.


## 15.1.8 ADC sample capacitor: channel switching and charge sharing

ADC 핀은 단순히 전압계를 연결한 입력이 아니다. 변환이 시작되면 내부 sample-and-hold(S+H) 커패시터가 입력에 연결되어 충전된다. 내부 커패시터가 직전 채널의 전압을 가지고 있다면 새 채널과 전하를 나누며 순간적인 입력 교란이 생긴다.

현재 후보의 외부 capacitor 1 nF, F28003x 3.3-V reference mode의 내부 CH=7.5 pF, ADC pin CP=3.3–11.6 pF를 넣은 1차 계산은 3.3-V full-scale 채널 전환에서 약 24.3–24.5 mV, 즉 30 LSB 정도의 초기 교란을 보여준다. 이 값은 직전 채널 full-scale 차이와 charge-sharing만 고려한 단순 예시다. OPA320의 출력 임피던스·대역폭, RON, ACQPS, PWM quiet window와 실제 sample-capacitor 초기 상태를 포함한 결과가 아니다.

**핵심:** 0.5 LSB 정착은 내부 ADC 커패시터만의 문제가 아니다. 외부 증폭기, 직렬 저항, 외부 capacitor, ADC pin capacitance, 이전 채널, 실제 획득 시간의 합성 응답이다. 75 ns는 source impedance ≤50 Ω 조건에 묶여 있으므로 현재 100 Ω placeholder에 그대로 적용하지 않는다.

## 15.1.9 네 저항 차동 증폭기: 비율 공차가 만드는 공통모드 오차

차동 증폭기의 네 저항은 각 부품의 절대 공차만으로 평가하면 안 된다. 두 저항비가 서로 다르면 AMC1300B의 출력 공통모드 전압이 차동 출력 오차로 변환된다.

10 kΩ/6.98 kΩ 후보의 nominal ratio는 0.698이다. 네 저항이 각각 독립 ±1%라고 가정한 계산 예시에서는 이상적 network CMRR이 약 32.49 dB까지 낮아질 수 있다. AMC1300B gain 8.2와 가정된 5 mΩ shunt를 이용한 조건부 환산은 약 0.863 A equivalent offset이다. 이는 실제 측정 오차 예측이 아니라, discrete tolerance를 임의 선택하지 말아야 하는 이유를 보여주는 모델이다.

정확한 ratio tolerance, ratio tracking over temperature, resistor network MPN, shunt MPN/TCR, AMC gain/offset, bias accuracy와 ADC error가 정해질 때 전체 오차 예산을 닫는다. 계산과 가정은 AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md에 기록한다.


## 15.1.9 — 2026-12-07 실제 CTRL-03 회로와 exact-head 검증 연결

이번 절의 수식과 절차를 실제 계층 회로의 부품/넷에 연결한다. 기준 회로는 projects/002-modular-servo-drive/hardware/CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch이며, CTRL-01 root schematic에서 계층 연결된다.

| 회로 경로 | 실제 캡처된 후보 | 이 장에서 검증할 내용 |
|---|---|---|
| 상전류 U/V/W | RSH_U/V/W → AMC1300B U3U/U3V/U3W → OPA320 U4U/U4V/U4W → IA/IB/IC ADC labels | Kelvin 위치·전류 부호·션트 손실·절연 전원·차동 출력·저항비·ADC 정착 |
| DC bus | 외부 divider placeholder → AMC1311B U3VBUS → OPA320 U4VBUS → VBUS ADC label | divider working voltage/pulse/power/fault-open, 절연·입력 범위·ADC 보호 |
| MCU ADC interface | 100 Ω series + 1 nF shunt-C placeholders, IA/IB/IC/VBUS outputs | ADC source impedance, external capacitor charge sharing, ACQPS, channel-to-channel memory, PWM aperture |

현재 회로도에 적힌 5 mΩ / 2 W shunt, 10 kΩ / 6.98 kΩ resistor pairs, 100 Ω / 1 nF RC는 후보/교육용 시작값이다. 실제 MPN, tolerance, ratio tracking, TCR, power derating, capacitor effective value, bias source, reference mode, ADC SOC/ACQPS 및 protection clamp는 승인되지 않았다. 특히 100 Ω series resistor가 있다는 사실만으로 F28003x의 75 ns minimum sample-window 조건(R_S ≤ 50 Ω 조건)을 만족한다고 볼 수 없다.

### Exact-head 검증 결과

PR #3 HEAD 79537a6cdec6a148a1f7e6bb89f12ad37603d3d4의 Push run 47738111704와 PR run 47738119024가 각각 9/9 Job 성공했다. KiCad 9.0.8 netlist는 59 components의 260 hierarchical pin-to-net assignments와 14 footprints의 70 schematic-to-PCB pad-net mappings를 확인했다. ERC는 8 errors / 130 warnings(24 dangling labels, 103 off-grid), placement DRC는 0 violations / 40 unconnected pads다. 즉 회로 계층과 일부 net mapping은 검사되었지만, ERC clean이나 PCB 제조 가능을 뜻하지 않는다.

C11 library refresh는 disposable copy에서 mismatch marker 0→1, DRC-mode FootprintNeedsUpdate=false, 상세 WX_STRING_REPORTER unavailable로 inconclusive다. 원본 PCB/library는 변경되지 않았다. 이 결과를 footprint parity 승인으로 승격하지 않는다.

**설계-강의 연결:** 이 장의 §§2–7은 shunt 위치/Kelvin/analog path, §§5–6은 OPA320 ratio·bias·ADC range, §7은 ADC acquisition settling, §§8–10은 calibration/fast-trip, §§14–15.1은 CTRL-03 회로의 source-backed release gates에 직접 적용된다. 다음 안전한 엔지니어링 작업은 field-side supply/reference와 shunt/phase current path의 계약을 공식 부품 자료로 닫고, 그 다음에만 OPA320/ADC 전체 동적 모델을 검증하는 것이다. TI OPAx320 Rev.G 모델이 확보되기 전까지 full switched-capacitor transient는 BLOCKED / NOT RUN이다. **NO STACK / NO POWER**.


## 15.1.10 ADC filter bandwidth와 샘플 메모리의 상충관계

실제 CTRL-03의 R301–R304/C301–C304 후보는 100 Ω / 1 nF다. 이 값의 단순 RC pole은 1.592 MHz다. 별도 초기 anti-alias 설계 가정인 100–200 kHz와 일치하지 않는다. 100 Ω을 계산상 고정하면 8.2 nF ≈194 kHz, 10 nF ≈159 kHz, 15 nF ≈106 kHz다.

하지만 capacitor를 키우는 것이 무조건 좋은 것은 아니다.

- 외부 C가 커지면 ADC 내부 sample capacitor와의 charge-sharing으로 생기는 순간 교란은 작아진다.
- 반대로 외부 R-C 신호 경로의 full-scale step settling은 길어진다. 100 Ω 기준 8.2/10/15 nF의 이상적 0.5-LSB settling은 약 7.39/9.01/13.52 µs다.
- ADC 내부 S+H charge-sharing transient와 외부 anti-alias RC step response는 서로 다른 시간상수/물리현상이다. 하나의 settling 숫자로 합치면 안 된다.
- OPA320 output impedance, closed-loop stability, capacitor parasitics, exact ADC pin C_P, previous-channel voltage, ACQPS, SOC sequence, PWM aperture 및 FOC phase budget을 함께 검증해야 한다.

계산과 조건은 [AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md](../../projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md)에 기록한다. 8.2/10/15 nF는 교육용 설계공간 예시이며 선택값이 아니다. 공식 OPAx320 Rev.G model 확보와 full switched-capacitor transient 전까지 schematic의 100 Ω / 1 nF를 변경하지 않는다. **NO STACK / NO POWER**.


## 15.1.11 실제 MCU ADC 채널과 CMPSS 입력 경로 연결

CTRL-03의 아날로그 신호는 MCU에 도착한 뒤 실제 어느 ADC 모듈의 어느 채널로 들어가는지까지 추적해야 한다. KiCad netlist에서 확인한 F280039C 100-PZ package pin과 TI SPRSP61C Rev.C Table 6-10/6-14를 연결하면 다음과 같은 후보 배치가 가능하다.

| 신호 | MCU package pin | ADC channel 후보 | C_P (CMPSS disabled / enabled) | CMPSS 경로 |
|---|---:|---|---:|---|
| IA | 23 | ADC-A0 | 9.1 / 11.6 pF | CMPSS3 HP/LP MUXSEL=2 |
| IB | 41 | ADC-B0 | 4.1 / 6.6 pF | CMPSS2 HP/LP MUXSEL=4 |
| IC | 20 | ADC-C0 | 4.0 / 6.5 pF | CMPSS1 MUXSEL=1 |
| VBUS | 22 | ADC-A1 | 7.4 / 9.9 pF | CMPSS1 HP/LP MUXSEL=4 |

이 표는 승인된 firmware allocation이 아니라 설계 후보다. IA/IB/IC를 ADC-A/B/C에 하나씩 배치하면 세 전류 채널의 모듈별 trigger/샘플 정렬을 설계할 수 있다. VBUS의 ADC-A1은 IA의 ADC-A0와 같은 ADC-A 모듈이므로 SOC 순서, 우선순위, conversion 간격을 별도로 정해야 한다. 실제 동시 샘플 정렬은 TRM과 SysConfig/펌웨어 타이밍 검증 전까지 보장하지 않는다.

### Pin 20의 B10/B11 문서 충돌

TI Table 6-10은 100-PZ pin 20을 A11/B10/C0로 표기한다. 반면 Table 6-14의 C_P 행은 A11/B11/C0라고 적혀 있다. B11은 Table 6-10에서 별도 package pin 30으로 표시된다. 따라서 ADC-B10을 선택하면 C_P를 확정할 수 없다. 그러나 ADC-C0 또는 ADC-A11을 선택하면 Table 6-14의 같은 행에 명시되어 있으므로 4.0 pF (CMPSS disabled) / 6.5 pF (CMPSS enabled)를 적용할 수 있다. 이번 후보는 ADC-C0이며 B10은 사용하지 않는다.

### AIO와 AGPIO는 다르다

선택한 네 package pin은 Table 6-10에서 각각 AIO231/AIO253/AIO237/AIO232로 표시된다. TI SPRZ496E Rev.E (2026년 8월 개정) Table 3-2는 AIO pin type에서 ADC sampling과 CMPSS comparator input을 함께 사용하는 경우 AGPIO 전용 workaround가 필요하지 않다고 명시한다. 최대 50 ns의 sampling disturbance는 추가 53 Ω switch가 있는 AGPIO 경로에 관한 advisory다. 따라서 이 후보 pin들을 AIO 상태로 유지한다는 전제에서 AGPIO용 50-ns filter/dummy-sample workaround를 자동으로 적용하지 않는다. 핀을 GPIO/AGPIO로 재설정하면 이 판단을 다시 검토해야 한다.

**아직 정하지 않은 것:** SOC index/order, ADC priority, ePWM trigger source/phase, SYSCLK/ADCCLK, reference mode, ACQPS, channel-to-channel previous voltage, CMPSS threshold/filter/latch, fast-trip output path. 75 ns 최소 sample window는 source impedance ≤50 Ω 조건이므로 CTRL-03의 100 Ω series placeholder에 그대로 적용할 수 없다.

자세한 pin/channel/C_P/mux 근거는 [AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md](../../projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md)에 기록한다. 이 section의 채널 배치는 DATASHEET_NOMINAL에 근거한 AEL_ASSUMPTION 후보이며 firmware 승인값이 아니다. **NO STACK / NO POWER**.


## 15.1.12 세 상전류 동시 샘플링과 DC-bus 순차 샘플링

F280039C에는 ADC-A/B/C 모듈이 있고 각 모듈은 하나의 sample-and-hold 회로를 가진다. TI 데이터시트 §6.13.3은 여러 ADC 모듈이 복제되어 있어 여러 ADC의 동시 샘플링 또는 독립 동작이 가능하다고 설명한다. 따라서 IA=A0, IB=B0, IC=C0 후보를 ADCA/ADCB/ADCC의 SOC0에 각각 연결하고 같은 ePWM 이벤트로 시작하는 구성이 합리적인 후보가 된다.

하지만 VBUS=A1은 IA=A0와 같은 ADCA를 사용한다. ADCA는 S+H가 하나이므로 IA와 VBUS를 같은 순간에 샘플할 수 없다. VBUS는 다음 두 방식 중 하나로 검토한다.

1. 같은 ePWM trigger로 ADCA SOC0(IA)와 SOC1(VBUS)을 요청하면 SOC0가 먼저 처리되고 SOC1은 뒤따른다. TI Figure 6-45는 같은 trigger를 받은 SOC0/SOC1이 순차 처리되는 예를 보여준다.
2. VBUS SOC1에 별도의 느린 ePWM 이벤트를 사용해 전류 루프의 매 주기 샘플링과 분리한다.

### 우선순위와 정착 조건

- ADCA SOC0는 IA의 current-sample deadline을 보호하기 위한 high-priority 후보이며, TI Driverlib의 ADC_PRI_SOC0_HIPRI로 구현할 수 있다. 실제 설정은 pending SOC와 round-robin 상태까지 검증한 뒤 확정한다.
- ADC-B/C에도 불필요한 pending SOC가 phase-current sample을 지연시키지 않는지 확인한다.
- 모든 phase SOC에 동일 trigger, 동일 ADC prescale, 동일 ACQPS를 쓰면 aperture alignment를 맞추기 쉽지만, 실제 source settling이 허용하는 값이 우선이다.
- ACQPS는 (ACQPS+1)×T_SYSCLK이며 한 ADCCLK 주기 이상이어야 한다. 100 Ω series placeholder에 75 ns 최소 sample-window 조건(RS≤50 Ω)을 그대로 적용하면 안 된다.
- ADC result latch 이전에 읽으면 이전 값이 반환될 수 있다. DMA stale-result erratum과 ADCINT timing을 함께 검증한다.

후보 구조와 검증 항목은 [AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md](../../projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md)에 기록한다. SOC index, priority, trigger phase, PWM rate, SYSCLK/ADCCLK, ACQPS, VBUS cadence는 아직 승인하지 않았다. **NO STACK / NO POWER**.


## 15.1.13 ADC 동기 샘플링, SOC 중재와 결과 신선도 검증

### 먼저 직관적으로 이해하기

ADC 모듈은 아날로그 전압을 잠깐 붙잡아 두는 작은 표본 보관소(Sample-and-Hold, S+H)를 가진다. F280039C의 ADCA, ADCB, ADCC는 각각 독립된 S+H 회로를 가진다. 그래서 세 상전류를 서로 다른 모듈에 배치하고 같은 ePWM 이벤트를 보내면 같은 제어 시점의 전류를 얻는 설계가 가능하다.

하지만 ADCA 안의 IA(A0)와 VBUS(A1)는 같은 S+H 회로를 공유한다. 한 모듈의 S+H는 한 순간에 두 전압을 동시에 붙잡을 수 없다. 같은 트리거를 주면 두 변환은 순서대로 진행되고, 별도 느린 트리거를 쓰면 VBUS 측정이 전류 샘플 이벤트와 분리된다.

### SOC는 변환 대기표다

SOC(Start of Conversion)는 ADC에 “어느 입력을 언제 측정할지” 등록하는 요청이다. 한 ADC 모듈에 여러 SOC 요청이 동시에 들어오면 우선순위 규칙이 다음 요청을 선택한다. Round-robin은 대기 요청을 순환하며 선택하고, high-priority SOC는 순환 대기열보다 우선한다.

TI 데이터시트 Figure 6-45의 SOC0→SOC1 예시는 무조건적인 순서 규칙이 아니다. 다른 변환/대기 SOC가 없고 round-robin 포인터가 SOC0를 선택하는 조건이 명시되어 있다. Driverlib은 all-round-robin, all-high-priority, SOC0부터 특정 SOC까지 high-priority인 정책을 제공한다. 따라서 ADC_PRI_SOC0_HIPRI는 검토 가능한 정책 후보지만, 실제 펌웨어 설정은 pending SOC와 deadline 분석 후 결정해야 한다.

### 샘플 창과 결과 레지스터

- 샘플 창은 t_SH=(ACQPS+1)×T_SYSCLK이다.
- 샘플 창은 최소 한 ADCCLK 주기 이상이어야 한다.
- TI의 75 ns 최소 조건은 입력 소스 저항 R_S≤50 Ω일 때의 조건이다. CTRL-03의 100 Ω series placeholder와 증폭기 출력 임피던스가 있으므로 이 값을 그대로 채택하면 안 된다.
- S+H가 끝났다고 결과 레지스터가 즉시 새 값으로 바뀌는 것은 아니다. t_LAT 전에 읽으면 이전 변환값을 얻을 수 있다.

### PRESCALE의 “짝수”는 분주비가 아니라 레지스터 코드

SPRZ496E Rev.E는 fractional ADCCLK divider 성능 저하를 피하기 위해 짝수 ADCCTL2.PRESCALE 값을 권고한다. Driverlib의 정수 분주 열거형은 DIV1부터 DIV8까지 각각 레지스터 코드 0, 2, 4, 6, 8, 10, 12, 14에 대응한다. 따라서 “짝수 분주비를 선택한다”는 설명은 틀리다. 짝수인 것은 레지스터 인코딩이며, 실제 분주비에는 1, 3, 5, 7도 포함된다. 이 설계에서는 클록 요구사항이 정해지지 않았으므로 어떤 값도 선택하지 않는다.

### DMA stale-result 주의는 조건부다

ADCINT가 결과 레지스터 갱신보다 먼저 발생할 수 있다. 그러나 TI의 DMA stale-result advisory는 late interrupt, PRESCALE>2, ADCINT에 의해 트리거된 DMA, 다른 값을 읽지 않은 즉시 결과 읽기, DMA가 유휴 상태였다는 조건이 모두 겹칠 때의 문제다. 이 경우 TI는 dummy DMA transaction을 먼저 수행한 뒤 두 번째 DMA 채널에서 실제 결과를 읽는 방법을 제시한다. 해당 advisory는 CPU ISR, CLA task, CPU polling 경로는 영향을 받지 않는다고 명시한다.

### AEL-002의 현재 후보와 미결정 항목

- IA=A0 / IB=B0 / IC=C0: ADCA/B/C에 각각 배치하고 공통 ePWM 트리거를 주는 동시 샘플링 후보.
- VBUS=A1: ADCA S+H를 IA와 공유하므로 순차 또는 저속 별도 트리거 후보.
- SOC 번호, priority, trigger phase, SYSCLK, PRESCALE/ADCCLK, ACQPS, VBUS cadence, reference mode, ADCINT/DMA/ISR 방식은 모두 TBD.
- 세 ADC의 동일 시점 aperture alignment는 TRM과 실제 generated configuration으로 확인해야 한다. 현재 확보된 자료만으로 zero-skew를 주장하지 않는다.
- TI F28003x TRM SPRUIW9 Rev.C는 공식 제품 문서로 목록화되어 있으나 이번 세션에서 PDF 원문 확보가 실패했다. 이 절은 데이터시트/API/errata 교차검토이며 TRM 검증 완료가 아니다.
- 공식 OPAx320 SBOM437G Rev.G가 확보되기 전까지 전체 OPA320/ADC transient는 BLOCKED / NOT RUN이다.

**학습 핵심:** ADC 설정은 단순히 SOC 번호를 정하는 작업이 아니다. 입력 정착, S+H 자원, SOC 중재, 결과 latch, 인터럽트, DMA/ISR, PWM 업데이트 deadline을 하나의 시간 예산으로 묶어야 한다. **NO STACK / NO POWER**.


## 15.1.14 TI TRM 원문 검토 위치와 검증 상태 (2026-12-07)

공식 F28003x TRM 원문을 찾았다: **SPRUIW9C Rev.C**, TI PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. ADC Chapter 16은 인쇄 페이지 1849부터 시작한다.

- §16.5 ADC Conversion Priority — p.1861
- §16.7 EOC and Interrupt Operation — p.1866
- §16.12 ADC Timings — p.1875
- §16.13.1 Ensuring Synchronous Operation — p.1878
- §16.13.2 Choosing an Acquisition Window Duration — p.1881
- §16.13.3 Achieving Simultaneous Sampling — p.1883

현재 검색·열람 경로로 문서의 판본과 목차 위치는 확인했지만, 이 절들의 본문/그림 추출은 아직 완료되지 않았다. 그러므로 “TRM 동기화 규칙 검증 완료”라고 말하면 안 된다. 다른 C2000 제품군 또는 다른 TI MCU의 동기화 규칙을 F280039C에 그대로 옮기지 않는다.

본문과 그림을 확보한 뒤 각 ADC 모듈의 clock/trigger lockstep 조건, SOC 번호와 pending 요청의 영향, ACQPS 일치 조건, simultaneous sampling의 idle 조건을 확인한다. 그 전까지 모든 구체 설정값은 TBD이며 기존 후보 배치도 승인된 설계가 아니다.


## 15.1.15 ADC 동기화 검증 — 데이터시트에서 확인된 선행 조건 (2026-12-07)

이번 검토에서 TI F28003x 데이터시트 **SPRSP61C Rev.C**의 ADC 원문 §6.13.3.1~§6.13.3.2.4를 직접 확보했다. 이것은 TRM SPRUIW9C 본문 검토를 대신하지 않지만, TRM 본문을 기다리는 동안 동기화 판단에 필요한 전제와 시간 정의를 명확히 한다.

### A. ADC 설정은 모듈 공통과 SOC별 설정으로 나뉜다

데이터시트 Table 6-12(인쇄 p.126)는 다음을 구분한다.

| 항목 | 설정 범위 | 동기화에 주는 의미 |
|---|---|---|
| ADC clock | ADC 모듈별 | 모듈별 clock 설정이 다르면 비동기 동작 가능 |
| Trigger source | SOC별 | 세 모듈에 같은 이벤트를 연결했는지 확인 필요 |
| Acquisition window | SOC별 | 각 SOC의 ACQPS가 다르면 sample aperture가 달라질 수 있음 |
| EOC location | ADC 모듈별 | 모듈별 EOC 선택을 별도로 검토 |
| Burst mode | ADC 모듈별 | 모듈 간 설정 차이가 비동기 원인이 될 수 있음 |
| Reference source | 모든 모듈 공통 선택 | 내부/외부 reference 선택이 모듈별 독립이라고 가정하지 않음 |

TI는 표의 주석에서 이 설정들을 ADC 모듈마다 다르게 기록하면 ADC들이 비동기로 동작할 수 있다고 명시하고, 동기/비동기 판정은 TRM §16.13.1을 보라고 지시한다. 따라서 **공통 ePWM trigger 하나만으로 동기 샘플링이 보장된다고 말할 수 없다.** 모듈 clock, 각 SOC trigger, acquisition-window 구성이 함께 검증되어야 한다.

### B. sample aperture와 result latch는 서로 다른 시점이다

SPRSP61C Rev.C Table 6-18/6-19 (인쇄 pp.132–133):

- tSH: S+H window 길이. tSH = (ACQPS + 1) × SYSCLK period. ACQPS는 SOC별 설정이므로 SOC마다 tSH가 달라질 수 있다. 실제 샘플 전압은 S+H window 끝보다 약 5 ns 앞서 capture된다고 명시한다.
- tLAT: S+H 종료 후 결과가 ADCRESULTx에 latch될 때까지의 지연. 그 전에 결과 레지스터를 읽으면 **이전 변환값**을 읽는다.
- tEOC: S+H 종료부터 다음 ADC 변환의 S+H window가 시작될 수 있을 때까지의 시간. 다음 샘플이 이전 결과 latch보다 먼저 시작될 수도 있다.
- tINT: ADCINT flag 설정 시점. INTPULSEPOS=1이면 EOC와 일치하고, INTPULSEPOS=0이면 기본적으로 S+H 종료 시점에 놓이며 ADCINTCYCLE.OFFSET으로 지연 조정할 수 있다. ISR/DMA read가 result latch보다 빠르면 이전 값을 읽을 수 있다.

Table 6-19의 SYSCLK-cycle 예시는 PRESCALE encoding 0,2,4,6,8,10,12,14에 따라 tEOC 11,21,31,41,51,61,71,81 cycles 및 tLAT 13,23,34,44,55,65,76,86 cycles를 제시한다. 이 숫자는 clock 구성별 데이터시트 값이며, 프로젝트 SYSCLK/PRESCALE 미확정 상태에서 임의의 실제 시간으로 환산하지 않는다.

### C. SOC0→SOC1 예제는 명시적인 전제 조건을 갖는다

SPRSP61C Rev.C §6.13.3.2.4, Figure 6-45 (인쇄 p.132)는 같은 trigger를 쓰는 SOC0/SOC1 예제다. 그러나 이 순서는 다음을 모두 전제로 한다.

1. trigger 발생 시 다른 SOC가 변환 중이거나 pending 상태가 아님
2. round-robin pointer가 SOC0을 먼저 선택하는 상태
3. ADCINTSEL이 SOC0 EOC에서 ADCINT flag를 세우도록 설정됨

따라서 SOC0-first는 무조건적 arbitration 규칙이 아니다. pending SOC와 pointer 상태를 포함한 실제 arbitration은 TRM §16.5 및 관련 register description에서 추가 확인해야 한다.

### D. 아직 열려 있는 TRM 검증 게이트

공식 SPRUIW9C Rev.C PDF는 찾았고 목차상 §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883을 확인했다. 다만 현재 TI PDF 텍스트 추출은 본문 초반부에서 끊기며 ADC Chapter 16 본문/그림을 직접 확보하지 못했다. 그러므로 이 작업은 **TRM 목차 확인 + 데이터시트 원문 교차검토**이지, TRM 본문 완독/레지스터 수준 동기화 sign-off가 아니다.

**설계 판정:** IA=A0 / IB=B0 / IC=C0 공통 trigger는 여전히 후보. 모듈별 ADC clock 동일성, SOC별 trigger 연결, ACQPS 일치, module idle/pending 상태 및 실제 trigger-to-aperture 관계가 확인되기 전에는 simultaneous/zero-skew로 승인하지 않는다. VBUS=A1도 같은 ADCA의 S+H 자원을 공유하므로 IA와 동시 acquisition으로 취급하지 않는다. SYSCLK, PRESCALE, SOC 번호, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR은 계속 TBD.


## 2026-12-07 — TI SPRUIW9C Rev.C ADC Chapter 16 retrieval addendum

TI's official SPRUIW9C Rev.C PDF is now directly identified at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Its indexed table of contents confirms the relevant printed pages: §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881 and §16.13.3 p.1883; ADC registers begin at §16.15 p.1891. This is only a section/page-map verification. The document reader could not open the PDF body or page-anchored Chapter 16 content, and the indexed results did not expose Figures 16-12 through 16-18 or register field definitions. Therefore no new register-level or timing conclusion is accepted from SPRUIW9C in this update; the TRM review remains **OPEN**.

The prior SPRSP61C Rev.C evidence remains intact: per-module ADC clock configuration, per-SOC trigger and ACQPS, tSH/tLAT/tEOC/tINT distinctions, and the Figure 6-45 SOC0→SOC1 ordering preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain channel candidates only. No SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline is selected. The official TI Driverlib API guide may be used as an API cross-reference, but it cannot replace the requested TRM body evidence.



## 2026-12-07 follow-up — official TI PDF parser reach and CI recheck

### Official-source retrieval result (SPRUIW9C Rev.C only)

The official TI PDF is accessible at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF reader identifies the document as **TMS320F28003x Real-Time Microcontrollers Technical Reference Manual**, literature number **SPRUIW9C**, revised March 2024. This confirms document identity and revision.

A new full-document open through TI's own PDF URL returned a parsed document of 13,268 lines, but the extracted body stops around printed page 182. The ADC Chapter 16 body (printed pages 1849 onward) is therefore not present in the retrieved text. Searches within the opened PDF locate only table-of-contents entries, not the ADC body. Direct page-anchor opens for printed pages 1876, 1878 and 1930 still return an internal error.

The official TI PDF's indexed table of contents confirms:
- Figures 16-12 and 16-13: 12-bit ADC timing in early/late interrupt modes, printed pages 1876–1877.
- Figures 16-14 through 16-18: synchronous/asynchronous operation examples, printed pages 1878–1881.
- Table 16-44: ADCSOCPRICTL register field descriptions, printed page 1930.
- Tables 16-51 onward: ADCSOCxCTL register field descriptions, beginning printed page 1951.
- Chapter 16 register section starts at printed page 1891.

These are page/title indexes only. No waveform detail, synchronization condition, arbitration behavior, timing field semantics, register bit positions, reset values or field descriptions were extracted from those entries. Do not treat a figure title or table index as its contents.

**Disposition remains OPEN / NOT SIGNED OFF.** The retrieval limitation is the TI PDF text-delivery/parser boundary, not evidence that the manual is unavailable. No nonofficial copy, other MCU family, or API-only substitute was used to fill the gap. Next allowed attempts: official TI document endpoint variants/localized TI-hosted URL and TI official HTML document landing page/download links; if those fail, retain the explicit blocker and do not infer.

### Exact-head CI recheck (before this follow-up commit)

- PR #3 branch was identical to `67e5f95e8e0d899f55b0def11a036dbc27de6777`; exact-SHA Push run `47778793673` and PR run `47778800196` both completed **success**. Jobs scaffold, QRR runtime probe, PWR model validation, RK4 crosscheck, resistive zero-event probe, KiCad, MNA compare, Lian regression and post-QRR slice all succeeded in both runs.
- PR #4 branch was identical to `ff37669bdbb2d6b71997b4d6a8e940b89a6b1931`; exact-SHA Push run `47778812024` and PR run `47778823326` both completed **success**. Scaffold and KiCad jobs succeeded.
- The PR #4 repository contract regression `test_response_delivery_contract_documents_both_controls_and_limit` is present and checks the dual controls, shared canonical prompt, response-rendering limitation, and closeout incident.
- These CI results validate the named pre-follow-up SHAs only. They do not validate the new documentation commit created by this follow-up.

### Preserved project constraints

Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. Do not select SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline. Preserve the separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable; transient status is **BLOCKED / NOT RUN**.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 and PR #4 remain unmerged; do not merge or rebase.



## 2026-12-07 official TI retrieval follow-up — indexed PDF parse and page rendering

Official-source evidence obtained from TI's own PDF delivery URL:
- Canonical TI PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- TI PDF search/index result opened as a document: literature number SPRUIW9C, revised March 2024; extracted document contains 13,454 lines.
- The parser does not expose the ADC body. Its extracted content reaches printed page 188 (System Control and Interrupts / §3.16.3), while Chapter 16 starts at printed page 1849. Searches for ACQPS, ADCSOCxCTL, and the Chapter 16 body return no body matches; hits for ADC timing, priority, synchronization and register names are TOC/index entries only.
- The PDF's TOC directly confirms Figure 16-12 (p.1876), 16-13 (p.1877), 16-14 (p.1878), 16-15 (p.1879), 16-16 and 16-17 (p.1880), 16-18 (p.1881); §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883 and §16.15 p.1891.
- The TOC indexes Table 16-44 ADCSOCPRICTL fields at p.1930 and Table 16-51 ADCSOC0CTL fields at p.1951, with subsequent per-SOC tables. This does not reveal field widths, values, access types or semantics.
- TI's official localized Japanese PDF URL (https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf) also resolves in search to TOC excerpts only; direct open fails. https://www.ti.com/lit/pdf/spruiw9c and the TI HTML document-viewer route are not accessible through the current retrieval interface. Direct PDF page-anchor opens and PDF page screenshots at the Chapter 16 page range return internal errors.
- No actual ADC prose, Figure 16-12–18 artwork, or register field descriptions have been retrieved. The review remains **OPEN / NOT SIGNED OFF**. This is a retrieval/parser limitation; it is not evidence that TI's document itself is unavailable.

Do not infer any technical behavior from TOC titles. Preserve SPRSP61C Rev.C verified facts separately. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only; SYSCLK, PRESCALE, SOC, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR and PWM deadline remain unresolved. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.


## 2026-12-07 exact-HEAD CI and official TI retrieval follow-up

- Refreshed the actual branch ref and PR metadata: PR #3 HEAD `23b6917b543d3adceca647e64186179f2eb4164a`, main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR remains Open/Draft/Unmerged. Compare: 1,752 ahead / 2 behind. No merge or rebase.
- Exact-HEAD Push run 47782751524 and PR run 47782762626 both completed **success**. A single jobs-list inspection showed all returned jobs successful, including scaffold, KiCad, PWR-01/PWR-02 model validation, resistive-zero-event probe, independent MNA comparison, Qrr, RK4, Lian regression and post-Qrr test slice. KiCad steps included schematic netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics/orientation checks. No physical/hardware validation is implied.
- Opened the official TI SPRUIW9C Rev.C PDF route at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; the parser exposed 13,148 indexed lines but only TOC/early content, not the Chapter 16 body. Searches/finds for ACQPS and actual Table 16-44 / Table 16-51 field descriptions returned TOC index hits only or no body match. Official PDF page-anchor opens and screenshots at the Chapter 16 range still fail. The official Japanese TI PDF route also returns TOC excerpts only. No actual Figure 16-12–18 artwork or register field definitions were retrieved.
- This adds no new ADC behavior evidence. Keep the TRM review **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions independently. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline.
- OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 follow-up: refreshed final HEAD CI and TI official-PDF parser boundary

- Refreshed GitHub repository, PR metadata, and actual branch refs. main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 remains Open/Draft/Unmerged at `ac05ac739d47e6f6ef2b4bc973da6b9d6d450a6d` (1,756 ahead / 2 behind); PR #4 remains Open/Draft/Unmerged at `217a04296101f5f8fdaaca6c9e701ba6e47d977f` (48 ahead / 3 behind). No merge or rebase.
- Exact final-HEAD CI inspected once per event: PR #3 Push run 47792311243 and PR run 47792325928 both completed success; all nine returned jobs passed in each run (scaffold, KiCad, PWR model validation, resistive-zero-event probe, independent MNA compare, QRR runtime, post-QRR test slice, RK4 crosscheck, Lian regression). PR #4 Push run 47792339215 and PR run 47792354209 both completed success; scaffold and KiCad jobs passed. PR #4 KiCad install/ERC/DRC substeps were skipped because no KiCad files changed. No polling.
- Further official-TI-only acquisition attempt: the TI product page for TMS320F280039 lists the SPRUIW9C Rev.C TRM as both PDF and HTML documentation (TI product page: https://www.ti.com/product/TMS320F280039). The direct official PDF URL was indexed/opened through two TI-delivered PDF variants: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf and the TI Japan path https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf. The 13,451-line extraction exposes the TOC and body only through printed page 177; the alternate 10,116-line extraction reaches printed page 200. Both stop far before ADC Chapter 16 (begins at printed page 1849). The TOC index does list §16.12 and Figures 16-12 through 16-18, and Table 16-44 / Table 16-51 page locations, but this is index evidence only.
- Official TI HTML document-viewer URL https://www.ti.com/document-viewer/lit/html/SPRUIW9C remains inaccessible; official PDF page screenshots at document pages 1875, 1876 and 1890 return internal errors; direct TI PDF download attempt also failed. Searching exact table/field names on TI's own PDF indexed route returns TOC only; ACQPS has no match in the extracted body. No Chapter 16 prose, timing figure artwork, register bitfield diagrams, or Table 16-44 / 16-51 field descriptions have been retrieved. No other MCU family, E2E copy, or nonofficial copy was used as evidence.
- No new ADC technical conclusion is authorized. TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate mappings only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary unchanged: **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and official TI retrieval attempt

### GitHub verification

- Refreshed main and both PRs from GitHub. Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `16a06c79dbf172913a7f8179abfeceaa22a5bd0c`, Open/Draft/Unmerged, 1,760 ahead / 2 behind. PR #4 branch `agent/mandatory-session-closeout`: HEAD `1b09084973306629b78894ed73e7c77f9a1c71a3`, Open/Draft/Unmerged, 51 ahead / 3 behind. Branch refs match PR metadata. No merge or rebase.
- Exact-head CI (each workflow run and its job list inspected once; no polling): PR #3 Push run `47793947356` and PR run `47793955611` both completed success; all nine jobs passed in each. PR #4 Push run `47793970377` and PR run `47793983077` both completed success; scaffold and KiCad jobs passed in each. These results apply only to the SHAs above, before this documentation update.

### Official TI SPRUIW9C Rev.C retrieval

- TI-hosted PDF indexed result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` returned its Table of Contents only. It confirms the index titles/pages for Figures 16-12 through 16-18 (printed pp.1876–1881), Table 16-44 ADCSOCPRICTL (p.1930), and Table 16-57 ADCSOC0CTL (p.1951). This is navigation/index evidence, not the figure artwork or register-field content.
- Retried the official TI HTML document viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and direct TI PDF page access around printed p.1876. The viewer and PDF page route remain inaccessible through the available reader. No Chapter 16 body, requested figure artwork, or ADC register field definitions were retrieved. No nonofficial copy or other MCU family was used as a substitute.
- Therefore TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC scheduling or hardware design decision is authorized by this retrieval attempt.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 follow-up — second exact-head CI inspection and TI PDF route

- Refreshed repository refs and PR metadata again. Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. Before this note was committed, PR #3 HEAD was `6d4fac344d60eb7cc27e681cd60e1646893ee55c` (Open/Draft/Unmerged; 1,764 ahead / 2 behind); PR #4 HEAD was `587516f0756896bab01383ca9da9f76f2993d695` (Open/Draft/Unmerged; 54 ahead / 3 behind). No merge/rebase.
- Exact-head CI was inspected once, with each job list inspected once and no polling. PR #3 Push `47946563441` and PR `47946567951`: eight of nine jobs completed successfully; `resistive-zero-event-mna-compare` remained in progress in both. PR #4 PR run `47946602618` completed successfully (scaffold and KiCad). PR #4 Push run `47946589685` was pending and exposed no jobs at inspection. These are the observed pre-update states only.
- Official TI PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` exposed the TOC entries: Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14 through 16-18 (synchronous/asynchronous examples), Table 16-50 ADCSOCPRICTL and Table 16-57 ADCSOC0CTL page locations. This remains TOC/index metadata, not actual figure artwork or register field descriptions. A direct open at the Figure 16-12 printed page anchor (1876) returned an internal error. No ADC Chapter 16 body, figure image or field definition was obtained.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary: **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


### TOC figure/table numbering correction (2026-12-08)

The official TI TOC distinguishes register diagrams from field-description tables: **Figure 16-50** is the `ADCSOCPRICTL` register diagram (p.1930), and **Table 16-44** is its field-description table. **Figure 16-57** is the `ADCSOC0CTL` register diagram (p.1951), and **Table 16-51** is its field-description table. Earlier notes that described Table 16-50 or Table 16-57 as the field-description tables conflated Figure and Table numbering and are superseded by this correction. This remains TOC/index metadata only; the actual register field definitions and bitfield semantics have not yet been retrieved. The TRM remains **OPEN / NOT SIGNED OFF**.


## 2026-12-08 — exact-head refresh and TI SPRUIW9C index/body-extraction correction

### GitHub state before this documentation-only update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`, HEAD `2d35241c436aa3cbcdc7121ee32f3f1ba31db675`, Open/Draft/Unmerged, 1,772 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`, HEAD `e0cc53b000863f47a847dc1a57b7200ca3f57f98`, Open/Draft/Unmerged, 60 ahead / 3 behind.
- PR metadata head SHAs matched the corresponding branch refs. No merge or rebase.
- Exact-head Push and PR runs were each inspected once, and each run's job list was inspected once; no polling. PR #3 Push `47947191763` and PR `47947203006` completed success with all nine jobs successful in each, including KiCad, scaffold, PWR model, Lian, RK4, Qrr, resistive zero-event and MNA comparison jobs. PR #4 Push `47947216787` and PR `47947226393` completed success; scaffold passed in both, while KiCad install/ERC/DRC steps were skipped because this PR has no KiCad changes. PR #4 success is not a KiCad validation claim.

### Official TI SPRUIW9C Rev.C evidence and correction

- The official TI PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` is now openable as a PDF text extraction. However, the extracted body ends around printed page 194 (parser total 13,451 lines); Chapter 16 starts at printed page 1849. Thus this route exposes early document body plus the Table of Contents, but not the requested ADC Chapter 16 body, Figures 16-12 through 16-18 artwork, or register field tables. Direct access to printed page 1876 still returns an internal error. No unofficial source or other MCU family was substituted.
- **Corrected Figure/Table numbering from the official TI TOC:** Figure 16-50 is the `ADCSOCPRICTL` register diagram (p.1930), while Table 16-44 is its register-field description. Figure 16-57 is the `ADCSOC0CTL` register diagram (p.1951), while Table 16-51 is its register-field description. Prior notes that called Table 16-50 or Table 16-57 the field-description tables incorrectly conflated figure numbers with table numbers. This correction is TOC/index metadata only; no bit positions, access types, reset values or field semantics have been read from the actual Chapter 16 tables.
- The TOC confirms Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14–18 (synchronous/asynchronous trigger and conversion examples), printed pp.1876–1881. Figure artwork remains unavailable.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, and `VBUS=A1` remain candidates only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC schedule, register setting or hardware design decision is authorized by the TOC-only findings.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation gate

These are documentation-only updates. They create new branch HEADs; the pre-update CI results above do not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once, without polling. Record pending or missing runs honestly.


## 2026-12-08 — subsequent exact-head CI refresh and official TI PDF extraction

### Current repository state (before this documentation update)

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `2365e4896aad7e8d78e4cf19c2627d974cfc33bc`, Open/Draft/Unmerged, 1,776 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `7fa44774a0ded10d1174f0240983ee6321a07350`, Open/Draft/Unmerged, 63 ahead / 3 behind.
- PR metadata HEADs matched branch refs. No merge or rebase.
- Exact-head CI inspected once per event and each job list inspected once; no polling. PR #3 Push run `47949533331`: 8/9 jobs success; `resistive-zero-event-mna-compare` still in progress. PR #3 PR run `47949536885`: 9/9 jobs success. PR #4 Push run `47949554147`: scaffold success; KiCad job completed with install/ERC/DRC steps skipped (no KiCad changes). PR #4 PR run `47949563646`: scaffold success; KiCad install/ERC/DRC steps skipped. Do not interpret skipped KiCad steps as KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route findings

- Official source remains `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The TI-hosted PDF now opens through text extraction with 13,287 lines; however extraction ends around printed page 191 (lines around 12,600), far before ADC Chapter 16 begins at printed page 1849. Direct opens anchored at printed pp.1876 and 1930 return Internal Error. Thus actual ADC Chapter 16 narrative, Figures 16-12–16-18 artwork and field-description tables remain unretrieved.
- Official TI TOC confirms Figures 16-12 and 16-13 are early/late interrupt timing diagrams (pp.1876–1877), and Figures 16-14 through 16-18 are synchronous/asynchronous conversion/trigger examples (pp.1878–1881). This is index metadata only, not diagram content.
- Official TI TOC separately distinguishes register figures from field tables: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = ADCSOCPRICTL field descriptions. Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = ADCSOC0CTL field descriptions. Table 16-57 instead describes ADCSOC6CTL (p.1963). Do not conflate figure numbers and table numbers. These TOC labels do not reveal bitfield definitions, field encodings, reset values or operational semantics.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.
- No ADC schedule or register configuration is approved by TOC-only evidence. No nonofficial copy or other MCU family was used as a substitute.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation

This is a documentation-only update. Previous exact-head CI does not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once without polling; report pending runs honestly.


## 2026-12-08 — latest GitHub/CI refresh and official TI route recheck (09:05 KST)

### Repository state before this documentation update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b` (confirmed as latest main commit in repository commit listing).
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `e015756272b36b4392e1027ed504ac437b73670d`, Open/Draft/Unmerged; compare to main: 1,780 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`: HEAD `51c2138bbf22a34025b52e81fa409c6f3a02de3d`, Open/Draft/Unmerged; compare to main: 66 ahead / 3 behind.
- PR metadata and branch names were refreshed; PR metadata reports the exact HEAD SHAs above. No merge or rebase.

### Exact-head CI (one run lookup and one job-list lookup per run; no polling)

- PR #3 Push run `47950159492`: eight of nine jobs succeeded; `resistive-zero-event-mna-compare` remained in progress. KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparison/diagnostics, scaffold, PWR model, Lian, Qrr, RK4, resistive event probe and post-Qrr slice jobs reported success except the still-running MNA comparison.
- PR #3 PR run `47950168987`: PWR model, Lian, KiCad (including netlist/ERC/DRC and C11 disposable-copy checks), post-Qrr, RK4 and Qrr jobs succeeded; scaffold, resistive-zero-event probe and MNA comparison were still in progress. Do not claim final workflow success.
- PR #4 Push run `47950182786`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR run `47950187650`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. These skips are not KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route recheck

- Official TI product page for TMS320F280039C lists SPRUIW9C Rev.C as a Technical Reference Manual and advertises both PDF and HTML format options (document date 2024-03-28): https://www.ti.com/product/TMS320F280039C
- Official TI PDF TOC search route confirms Figures 16-12 and 16-13 are 12-bit early/late interrupt timing diagrams (printed pp.1876–1877), and Figures 16-14 through 16-18 are basic synchronous, multiple-trigger synchronous, uneven-SOC synchronous, asynchronous trigger-overflow, and non-overlapping synchronous-equivalent examples (pp.1878–1881): https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- The same official TOC confirms the correct diagram/table distinction: Figure 16-50 is the ADCSOCPRICTL register diagram; Table 16-44 is its field-description table (p.1930). Figure 16-57 is the ADCSOC0CTL register diagram; Table 16-51 is its field-description table (p.1951). Table 16-57 instead describes ADCSOC6CTL (p.1963). This is index metadata only.
- Tried the official product-page HTML option, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, and the direct TI HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; both remain inaccessible through the available reader. The official PDF parser exposes TOC/early pages only and direct Chapter 16 page access fails. **No actual Chapter 16 narrative, Figures 16-12–16-18 artwork, or register field definitions/bit semantics were retrieved.** No nonofficial copy or other MCU family was used.
- The official SPRSP61C Rev.C datasheet remains a separate source for already verified device-specific facts and Figure 6-45 preconditions; its timing diagram is not substituted for the requested TRM material. Preserve its preconditions and independently verified facts.
- TRM review remains **OPEN / NOT SIGNED OFF**. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**. No ADC schedule/register decision is authorized by TOC metadata.

### Safety and validation gate

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. These documentation updates create new HEADs; the CI runs above validate only the pre-update SHAs. Inspect new exact-head Push/PR runs once each and their job lists once; do not poll.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh (current session)

### GitHub state at session start

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fba8676651ee12919225b30c1c8b5de470a38de6`, Open/Draft/Unmerged, 1,784 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `902751266363c0775ab5d2a1893f3cb21613e073`, Open/Draft/Unmerged, 69 ahead / 3 behind.
- PR metadata and compare endpoint confirmed both branch refs and ahead/behind counts. No merge/rebase.

### Exact-head CI at session start (each run and its job list inspected once; no polling)

- PR #3 Push `47950707515`: completed success; all nine jobs succeeded, including KiCad.
- PR #3 PR `47950715854`: completed success; all nine jobs succeeded, including KiCad.
- PR #4 Push `47950732944`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR `47950740855`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. Do not represent these skips as KiCad validation.

### New official TI SPRUIW9C Rev.C extraction finding

- Opened the official TI PDF through its indexed result URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf . The accessible extraction contains 13,148 lines and exposes the full TOC through Chapter 16, but the extracted body stops at printed page 197 (Chapter 3), far before ADC Chapter 16 printed pages 1849–2024. This is a materially more precise parser boundary than earlier estimates of approximately p.191.
- Official extracted TOC confirms Chapter 16 starts p.1849; subsections include clock configuration p.1853, SOC principle/trigger/acquisition/channel selection pp.1856–1858, SOC examples pp.1859–1861, conversion priority p.1861, burst mode pp.1864–1865, EOC/interrupt pp.1866–1867, and ADC timings pp.1875–1877. This is TOC metadata only, not chapter-body evidence.
- Figures 16-12 through 16-18 are listed at pp.1876–1881: early/late 12-bit interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and synchronous-equivalent non-overlapping conversions.
- Official TOC register distinction is confirmed: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = its field descriptions (p.1930). Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = its field descriptions (p.1951). Table 16-57 describes ADCSOC6CTL (p.1963), not ADCSOC0CTL.
- Tried direct official PDF page 1876 and official TI HTML document viewer again; both returned an internal/access error. The PDF text extraction still stops at page 197. Therefore **no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions/bit semantics have been retrieved**. No unofficial sources or other MCU families were substituted.
- Keep TRM review **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate-only mapping remains IA=A0, IB=B0, IC=C0, VBUS=A1. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Any commits made for this note require new exact-head Push/PR CI inspection once each, with job lists once and no polling.


## 2026-12-08 — exact-head refresh, TI regional-PDF route and ADC evidence boundary (current session)

### GitHub state at session start
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fa1a60d2dde4bfa481264e39adb34a3d5826d642`, Open/Draft/Unmerged, 1,788 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `8f699cd83ed73d601fb0ae3fbcb50f27559a1957`, Open/Draft/Unmerged, 72 ahead / 3 behind.
- PR metadata and compare counts were refreshed. No merge or rebase.

### Exact-head CI at session start
Each run and its job list were inspected once; no polling.
- PR #3 Push `47953054444`: completed success; all nine jobs passed, including KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparisons/diagnostics, scaffold, PWR models, Lian, Qrr, RK4, resistive-zero-event and MNA comparison.
- PR #3 PR `47953063284`: completed success; all nine jobs passed, including KiCad and the same regression/model families.
- PR #4 Push `47953085006`: completed success; scaffold passed. KiCad job succeeded but Install KiCad CLI, ERC and DRC were skipped because no KiCad files changed.
- PR #4 PR `47953092367`: completed success; scaffold passed. KiCad install/ERC/DRC were skipped because no KiCad files changed. These PR #4 results are not KiCad validation claims.
- Combined commit-status contexts were empty for both heads; workflow-run conclusions above are the exact-head CI evidence.

### Official TI SPRUIW9C Rev.C regional delivery-route recheck
- In addition to the standard official PDF URL `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, the official TI Japan regional URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf` was indexed and opened. It identifies the same TI document: TMS320F28003x Real-Time Microcontrollers TRM, SPRUIW9C, revised March 2024.
- This regional route exposes a 12,865-line PDF extraction and full table of contents. It does not expose the requested ADC chapter body: the readable document body reaches only printed page 188 (System Control and Interrupts, Chapter 3), while ADC Chapter 16 begins at printed page 1849. Searches within this extracted document for `SOC0` and `ACQPS` returned no matching text. The extracted TOC remains navigational metadata only.
- Official TOC evidence confirms Figures 16-12/13 (12-bit early/late interrupt timing) at pp.1876–1877 and Figures 16-14–18 (basic synchronous, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and non-overlapping synchronous-equivalent operation) at pp.1878–1881.
- The TOC separately identifies Figure 16-50 as the `ADCSOCPRICTL` register diagram and Table 16-44 as its field-description table (p.1930); Figure 16-57 as the `ADCSOC0CTL` diagram and Table 16-51 as its field-description table (p.1951). Table 16-57 describes `ADCSOC6CTL` (p.1963). No field semantics, bit positions, access types or reset values were retrieved.
- Direct standard and regional PDF page opens at printed p.1876, official PDF short route `https://www.ti.com/lit/pdf/SPRUIW9C`, and official TI HTML viewer route remain inaccessible through the available reader. The container's direct official-PDF download attempt also failed. No unofficial copy or other MCU family was used.
- **No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions have been retrieved.** TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. No ADC schedule or register-setting decision is authorized by TOC-only evidence.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — refreshed GitHub CI and official TI product-folder route attempt

### Live repository and CI refresh
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `68087309c6fcb6946e287314e9114750a0aecbee`, Open/Draft/Unmerged, 1,792 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `64fa69e63240418999a22b836902fcb251751a68`, Open/Draft/Unmerged, 77 ahead / 3 behind.
- No merge or rebase.
- PR #3 Push `47955543050` and PR `47955553612`: each queried once; 8/9 jobs succeeded and `resistive-zero-event-mna-compare` remained in progress. No failure was reported at inspection.
- PR #4 Push `47955665560`: pending with no jobs yet returned. PR #4 PR `47955671076`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad files changed. This is not an ERC/DRC validation pass.
- No polling.

### Additional official TI route investigation
- Opened the TI TMS320F280037 product folder. Its official documentation index explicitly lists the TMS320F28003x Technical Reference Manual (Rev.C), PDF and HTML, dated March 28, 2024.
- TI product-folder route: `https://www.ti.com/product/TMS320F280037`. The indexed page provides the document listing, but the available link extraction did not yield a usable HTML chapter target.
- Re-opened the official TI PDF with a cache timestamp query. The extraction has 13,148 lines and exposes a substantial TOC, including Chapter 16 and table/figure indices. However, the readable technical body remains limited to early chapters (the latest inspected body section was still Chapter 3, printed p.190); the Chapter 16 body itself is not exposed by this route.
- Official TI HTML document-viewer paths at `/document-viewer/lit/html/SPRUIW9C` and the Japan regional equivalent returned internal errors. Direct page opens for pp.1876 and the official short PDF route also returned internal errors.
- Therefore this attempt still did not retrieve ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or actual register field definitions. TOC titles and page numbers are not treated as technical evidence. TRM review remains **OPEN / NOT SIGNED OFF**.
- No unofficial copy or other MCU family used. Maintain all previous ADC candidate-only and TBD constraints; OPAx320 `SBOM437G Rev.G` remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — latest exact-head CI after documentation writes; precise TI PDF extraction boundary

- After the seven-file documentation update, exact current PR #3 HEAD was `2e7ec56e4665c1399804d582da7eb0b6d62ff78e` (1,796 ahead / 2 behind main). Push run `47956125112` was queued and PR run `47956127739` in progress when inspected once each. Their job lists were also inspected once: Push had only PWR model validation completed successfully and eight jobs in progress; PR run had PWR model validation successful and eight jobs in progress. No failure reported; no polling.
- Exact current PR #4 HEAD was `5e4bb87f37ea332cd2ff376fb6715155f402f213` (80 ahead / 3 behind main). Push run `47956146512` was pending with no jobs returned; PR run `47956156033` was queued with KiCad and scaffold jobs in progress. No failure reported; no polling.
- A fresh open of the official TI PDF extraction at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794210538823#page=70` confirms the extraction contains 13,148 lines, but the final readable technical content ends at printed page 200, still within Chapter 3. The PDF TOC points to ADC Chapter 16 beginning at printed page 1849. Thus the extraction is incomplete by roughly 1,649 printed pages relative to the requested chapter; the chapter's actual text, figures, and field tables are absent from the extracted body.
- The TI product-folder index confirms that the Rev.C TRM has PDF and HTML formats, but the available reader did not expose a usable HTML chapter URL. This is an access/extraction limitation, not evidence that TI does not publish the HTML version.
- TRM review remains **OPEN / NOT SIGNED OFF**. No actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field semantics have been reviewed. Candidate channel mappings and all unresolved configuration constraints remain unchanged.



## 2026-12-08 — SPRUIW9C Rev.C ADC evidence boundary

The official TI PDF TOC locates the requested timing/synchronous-operation figures (Figures 16-12 through 16-18, printed pp.1876–1881), `ADCSOCPRICTL` (Figure 16-50 / Table 16-44, p.1930), and `ADCSOC0CTL` (Figure 16-57 / Table 16-51, p.1951). These entries identify where evidence should be reviewed; they do not disclose the register field definitions or figure content. The accessible official PDF extraction stops at Chapter 3 / printed p.200, while Chapter 16 begins at p.1849. Direct ADC-page open and official PDF download attempts failed. Accordingly, this chapter does not claim that the ADC timing diagrams or field semantics have been reviewed. Candidate channel mappings remain candidates only and all scheduling/register values remain TBD. **TRM review: OPEN / NOT SIGNED OFF.**



## 2026-12-08 — exact-head CI and TI ADC evidence access

PR #3 current branch HEAD `da2f1730901c05f82a359281d8f0e16ad21243db` has exact-head Push `47956929278` and PR `47956936112` completed successfully; all nine jobs in each run passed. The MNA and resistive zero-event probes, Qrr tests, RK4 cross-check, scaffold, regression and KiCad jobs all passed.

The official TI SPRUIW9C Rev.C PDF TOC confirms the location of Figures 16-12–16-18 (pp.1876–1881), `ADCSOCPRICTL` Table 16-44 (p.1930), and `ADCSOC0CTL` Table 16-51 (p.1951). The accessible PDF text extraction still stops at Chapter 3 / printed p.200. Official HTML viewer, ADC page direct-open, PDF screenshot at page index 1875, and direct PDF download did not provide the actual ADC body. TI product metadata confirms the PDF and HTML formats are published; the failure is the current access path, not absence of the HTML edition.

No actual ADC prose, Figures 16-12–16-18 artwork, or field descriptions have been reviewed. **TRM review remains OPEN / NOT SIGNED OFF.** Keep candidate mappings only and all ADC schedule/register values TBD. No substitution with other MCU families or unofficial documents.


## 2026-12-08 — exact-head CI refresh and TI-only ADC retrieval retry

- Live GitHub refs before this note: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `3c08b7e15b1b448fcdb69f0729c9e4fc135d5d00` (Open/Draft/Unmerged, 1,808 ahead / 2 behind); PR #4 HEAD `ff75cface95fa8d1851eef65b00a266346f2208f` (Open/Draft/Unmerged, 89 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 PR run `47960574824`: completed success; all 9 jobs passed. The KiCad job explicitly completed Verify KiCad CLI, custom symbol/footprint library checks, schematic netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy library refresh, FootprintNeedsUpdate diagnosis, pad-orientation normalization, and report upload. The separate regression, PWR model, Lian, Qrr, RK4, resistive zero-event and MNA jobs also passed.
- Exact-head PR #3 Push run `47960563669`: still pending at its single inspection; all 9 jobs were queued. Do not claim Push CI success.
- Official TI route retry: the official TMS320F280039 product page explicitly lists the Rev.C Technical Reference Manual with PDF and HTML formats, dated 2024-03-28: `https://www.ti.com/product/TMS320F280039`. Direct official PDF open, `/lit/ug/spruiw9c/spruiw9c.html`, and `/document-viewer/lit/html/SPRUIW9C` returned access/internal errors. TI-hosted search-indexed PDF results exposed only Chapter 16 TOC entries, not the Chapter 16 body. The TOC confirms figure/table page locators only: Figures 16-12–18 pp.1876–1881; Figure 16-50 / Table 16-44 (`ADCSOCPRICTL`) p.1930; Figure 16-57 / Table 16-51 (`ADCSOC0CTL`) p.1951. No requested figure artwork or field semantics were obtained.
- Search results pointing to other MCU families or unofficial TI-community mirrors were deliberately excluded. No substitute source was used. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- No ADC schedule or register-setting decision is authorized by TOC metadata. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI completion and renewed TI official-route inspection

- Refreshed live refs: `main` `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `24d733aa16aa970daf23c131fbc4840c0a124d33`, Open/Draft/Unmerged, 1,812 ahead / 2 behind; PR #4 HEAD `0fc70d232a320e55b3155b92e7a4bcfbe6d1933f`, Open/Draft/Unmerged, 92 ahead / 3 behind. Branch names verified. No merge/rebase.
- Exact-head PR #3 Push run `47961547234` and PR run `47961554503`: both now completed success, 9/9 jobs each. Both KiCad jobs explicitly passed KiCad CLI verification, AEL-002 schematic netlist export, hierarchical ERC, DRC-if-board, controlled C11 disposable-copy library refresh, pcbnew `FootprintNeedsUpdate` diagnosis, pad-orientation normalization and report upload. Scaffold, PWR model, Lian, Qrr, post-Qrr, RK4, resistive zero-event and independent MNA jobs also passed.
- Exact-head PR #4 Push `47961572305` and PR `47961581129`: both completed success. Scaffold passed; KiCad install/ERC/DRC steps were skipped because this PR contained no KiCad file changes. Do not treat PR #4 as AEL-002 CAD validation.
- Renewed TI official route: opened the official product page and the TI-hosted SPRUIW9C PDF endpoint. The PDF extraction reports 13,287 lines but its technical body still ends at printed p.200 / Chapter 3. ADC Chapter 16 appears in the TOC only (starts p.1849; §16.2–16.7 topics and figure/table page locators). Figures 16-12–16-18 artwork and actual Chapter 16 body/field semantics are not exposed by this delivery response. Direct TI HTML viewer, direct `.html` path, and TI China PDF route all returned access/internal errors. Official product page lists Rev.C PDF and HTML dated 2024-03-28.
- TI evidence URLs: product page `https://www.ti.com/product/TMS320F280039`; official PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; attempted HTML `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`. Search-indexed TI PDF entries only expose the TOC. No unofficial document or different MCU family used.
- Therefore ADC technical evidence is still insufficient: no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field definitions retrieved. TRM review remains **OPEN / NOT SIGNED OFF**. TOC is not technical evidence for register semantics or timing.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh

- Live refs unchanged at inspection: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `01be20a0a40899c00a79b6c1743a1444f6a73cc6` (Open/Draft/Unmerged, 1,816 ahead / 2 behind); PR #4 HEAD `ee7929d074fa84fa2d453c02fe6ed47fd4fe8a0c` (Open/Draft/Unmerged, 95 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 Push `47964189789`: pending at one inspection; jobs endpoint empty. PR run `47964198547`: in progress; Qrr, RK4, Lian, KiCad and PWR-model jobs passed; scaffold, post-Qrr, resistive-zero-event and MNA jobs in progress. KiCad steps passed CLI verification, AEL-002 netlist export, hierarchical ERC, DRC-if-board and disposable-copy C11 diagnostics. No failure observed. No polling.
- Exact-head PR #4 Push `47964214922`: pending; jobs endpoint empty. PR run `47964219166`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad file changes. Not AEL-002 CAD validation.
- New official TI retrieval result: TI-hosted PDF endpoint `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` opens as an indexed PDF result (`SPRUIW9C`, Rev.C, revised March 2024), but the accessible extracted document has 10,116 lines and only reaches printed page 173 / Chapter 3. A direct page-open attempt for PDF page 1876 returned an internal/access error. TI search-indexed results expose the ADC Chapter 16 TOC only: Figure 16-12 p.1876; 16-13 p.1877; 16-14 p.1878; 16-15 p.1879; 16-16/17 p.1880; 16-18 p.1881; Table 16-44 p.1930; Table 16-51 p.1951. This is location metadata, not the artwork or field descriptions.
- Official TI-only targeted queries for `ADCSOC0CTL`/field terms did not surface Rev.C field descriptions. Search hits from other C2000 families, old documents, TI community mirrors and other MCU families were excluded. Do not transfer their register fields or ADC timing to F280039C.
- Therefore actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork and ADC register field semantics remain unavailable. TRM review **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate mappings only: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — correction to PDF extraction endpoint pagination note

- Correction: the preceding session note says the accessible PDF extraction ends at printed p.173. That page number was incorrect. Reopening the tail of the same official TI PDF extraction shows its last parsed content is Chapter 3, Section 3.16.3.11 / Table 3-53, with printed page footer **p.200** (TI PDF extraction lines 10110–10114). The document is still truncated before Chapter 4 and far before ADC Chapter 16 (p.1849). This correction changes no ADC evidence status: no Chapter 16 body, Figures 16-12–16-18 artwork or ADC register field descriptions are available. TRM remains OPEN / NOT SIGNED OFF.
- Source is the official TI SPRUIW9C Rev.C PDF endpoint only. Do not infer any ADC semantics from the TOC. No nonofficial or other-MCU source used.


## 2026-12-08 — exact-head CI completion check and TI official-route retry

- At session refresh, main remained `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `8d571de99281f1c81c96338a68bdd2efe1b25ce8` (Open/Draft/Unmerged, 1,824 ahead / 2 behind); PR #4 HEAD at refresh `c92264d7cc4c81c3e9918e7b217ff975907406ec` (Open/Draft/Unmerged, 101 ahead / 3 behind). No merge/rebase.
- PR #3 exact-head PR run `47964716803` completed success; all listed jobs passed, including Qrr, PWR model, Lian, RK4, post-Qrr, resistive zero-event, MNA and KiCad. KiCad CLI, custom symbol/footprint library configuration, AEL-002 netlist export, hierarchical ERC, DRC-if-board and C11 disposable-copy diagnostics all passed. Exact-head Push run `47964713645` was still in progress at one inspection; all listed jobs passed except MNA compare remained in progress. No polling.
- TI-only retrieval retried via official document-viewer URL, direct HTML URL, direct PDF page 1876 and a PDF query-string URL; all four page opens returned access/internal errors. Targeted TI-domain searches for SPRUIW9C, Figures 16-12–16-18, ADCSOC0CTL and ADCSOCPRICTL did not return target Chapter 16 body, artwork or register-field descriptions. Search hits for F2837xD, F280013x, F28035 or E2E/community mirrors were explicitly excluded; no cross-family substitution.
- Official TI PDF extraction endpoint remains truncated at Chapter 3 / printed p.200. TOC page locators alone do not establish ADC semantics. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C / Figure 6-45 preconditions; candidate-only `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`; SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI SPRUIW9C Rev.C ADC retrieval checkpoint

- Official source identity verified: Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, literature number **SPRUIW9C**, October 2021 / revised March 2024. Official TI PDF endpoint: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official TI PDF extraction and TI-indexed TOC expose Chapter 16, **Analog-to-Digital Converter (ADC)**, starting at printed p.1849; §16.5 ADC Conversion Priority p.1861; §16.7 EOC and Interrupt Operation p.1866; §16.12 ADC Timings p.1875; §16.13.1 Ensuring Synchronous Operation p.1878; §16.13.2 Choosing an Acquisition Window Duration p.1881; §16.13.3 ADC Timing Calculations p.1883.
- TI's figure index confirms: Figure 16-12 early-interrupt 12-bit timing p.1876; Figure 16-13 late-interrupt 12-bit timing p.1877; Figure 16-14 basic synchronous operation p.1878; Figure 16-15 multiple trigger sources p.1879; Figures 16-16 and 16-17 uneven SOC-number cases p.1880; Figure 16-18 synchronous-equivalent non-overlapping conversions p.1881. Register field tables are indexed, including Table 16-44 ADCSOCPRICTL p.1930 and Table 16-51 ADCSOC0CTL p.1951.
- **Retrieval limitation (not a design conclusion):** the official TI PDF text extraction available in this session stops at Chapter 3 / printed p.200; direct official PDF download attempts failed, and direct page retrieval for the ADC body/artwork was inaccessible. The TOC and figure/table page locators are verified metadata only. They do not reveal the Chapter 16 prose, diagram waveforms, or register-field definitions. Thus the requested body, Figures 16-12–16-18 artwork and register semantics remain **NOT RETRIEVED / NOT REVIEWED**. TRM review stays **OPEN**.
- No nonofficial copy, other MCU family, or cross-family register/timing material was used to fill the gap. No guessed ADC semantics are added.
- Preserve separately verified TI SPRSP61C Rev.C facts and Figure 6-45 preconditions: per-module ADC clock; per-SOC trigger and ACQPS; differing module settings may cause asynchronous operation; Figure 6-45's SOC0-first example is conditional on no other SOC converting/pending and the round-robin pointer selecting SOC0. A common ePWM trigger alone does not establish aligned apertures.
- Keep candidate mappings only: **IA=A0, IB=B0, IC=C0, VBUS=A1**. Do not assign SYSCLK, PRESCALE, SOC numbers, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path, or PWM deadline. OPAx320 **SBOM437G Rev.G unavailable; transient BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — second official TI SPRUIW9C Rev.C retrieval checkpoint

- Additional TI-hosted indexing evidence was retrieved from the official SPRUIW9C PDF endpoint (TI-hosted indexed pages). The official TOC identifies Figures 16-12 through 16-18 by exact titles and printed pages: 16-12 early-interrupt 12-bit timing (1876); 16-13 late-interrupt 12-bit timing (1877); 16-14 basic synchronous operation (1878); 16-15 synchronous operation with multiple trigger sources (1879); 16-16 synchronous operation with uneven SOC numbers (1880); 16-17 asynchronous operation with uneven SOC numbers — trigger overflow (1880); 16-18 synchronous-equivalent operation with non-overlapping conversions (1881).
- The TI-hosted TOC also confirms ADC register field-description table locations: Table 16-35 ADCCTL1 (1916); 16-36 ADCCTL2 (1918); 16-37 ADCBURSTCTL (1919); 16-38 ADCINTFLG (1921); 16-39 ADCINTFLGCLR (1923); 16-40 ADCINTOVF (1924); 16-41 ADCINTOVFCLR (1925); 16-42 ADCINTSEL1N2 (1926); 16-43 ADCINTSEL3N4 (1928); 16-44 ADCSOCPRICTL (1930); 16-45/46 ADCINTSOCSEL1/2 (1932/1934); 16-47 ADCSOCFLG1 (1936); 16-48 ADCSOCFRC1 (1940); 16-49/50 ADCSOCOVF1/CLR1 (1945/1948); 16-51 through 16-66 ADCSOC0CTL through ADCSOC15CTL (1951–1981, each table's page individually indexed); 16-67 ADCEVTSTAT (1983); 16-68 ADCEVTCLR (1986); 16-69 ADCEVTSEL (1988).
- These are **TI-hosted table-of-contents/index facts only**. They do not constitute retrieval of the Chapter 16 body, figure artwork/waveforms, or any register field bit/encoding/reset/semantics. Direct opening of the TI PDF at printed pages 1876, 1881, 1930 and 1951 returned an access error. Exact searches for the register field contents and timing text did not return the requested Rev.C page bodies. Therefore no ADC register field definition or timing rule is newly approved; TRM review remains **OPEN**.
- Official TI C2000 F28003x DriverLib API guide was discoverable, but it is not a substitute for SPRUIW9C register tables or figure review; it is not used to fill unresolved TRM evidence. No other MCU family or nonofficial source was used.
- Preserve the existing SPRSP61C Rev.C / Figure 6-45 preconditions and all candidate-only channel mappings. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 SBOM437G Rev.G remains unavailable; transient BLOCKED / NOT RUN.
- CI snapshot at this session's single inspection: exact HEAD d60ba924f6659195855abf76ee37b432ecea40d9 Push run 47966017055 jobs all reported completed/success; exact-head PR run 47966023193 had eight jobs completed/success and resistive-zero-event-mna-compare still in_progress. Do not poll. PR #4 exact HEAD 0d6990b0b9e3a92f5b1094215d821e745b9f943b Push run 47965447343 and PR run 47965454111 jobs were completed/success. This snapshot does not claim the overall PR #3 PR run completed.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, physical or hardware work.


## 2026-12-08 — official TI ADC evidence boundary and exact-head CI refresh

- Refreshed repository state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 remains Open/Draft/Unmerged at the branch HEAD recorded for this checkpoint; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase performed.
- PR #3 exact HEAD before this documentation-only checkpoint: `e677a81957a2c952dc433398f67476bf73478c0b`. Exact-head Push run `47966583714` and PR run `47966591240` were both still in progress at the single jobs inspection. Push jobs completed successfully: KiCad, Lian regression, RK4 crosscheck, PWR model validation, Qrr runtime probe. Push jobs still running: post-Qrr test slice, resistive-zero-event probe, scaffold, resistive-zero-event MNA comparison. PR jobs completed successfully: PWR model validation, Lian regression, Qrr runtime probe, RK4 crosscheck, KiCad. PR jobs still running: resistive-zero-event probe, scaffold, post-Qrr test slice, MNA comparison. No failed job was present in the one-time inspection. Do not poll; this is not a completed overall CI result.
- PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push run `47965447343` and PR run `47965454111` completed successfully; scaffold and KiCad jobs successful.
- Official TI source reviewed: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (SPRUIW9C Rev.C, revised March 2024). Official TI-indexed PDF content again exposes only TOC pages in the retrievable search results. It confirms figure captions/pages 16-12 through 16-18 (pp.1876–1881) and field-description table index Table 16-35 through 16-69 (pp.1916–1988). These are index locators, not actual chapter body, figure artwork or field definitions.
- Official TI PDF direct open is inaccessible in the available retrieval channel; direct PDF download from the official TI URL failed. Searches restricted to ti.com did not yield the requested Rev.C chapter body, diagram artwork or field-definition table contents. No nonofficial copies, alternate MCU families, unrelated TI SDKs, or inferred register details were used to fill the gap. Therefore **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; ADC register field definitions NOT RETRIEVED; TRM review remains OPEN**.
- Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions exactly as previously recorded. Candidate-only signal map remains IA=A0, IB=B0, IC=C0, VBUS=A1. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable; transient **BLOCKED / NOT RUN**. No model approval implied.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — alternate official TI delivery-route attempt and exact-head CI result

- Session resumed from the actual GitHub branch HEAD `a1373fa80fa8379e7c2be11e284e0b3657a713c8`; refreshed main `3d9c08d701631d4adb2892d56fb4308d08659c0b`, PR #3 and PR #4, and all listed repository branches. PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase was performed.
- Exact-head PR #3 CI was rechecked once: Push run `47966850077` = completed/success; PR run `47966856601` = completed/success. Each jobs list was inspected once; all nine jobs in each run completed successfully: KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe and resistive-zero-event MNA comparison. No polling.
- TI official delivery-route attempts: canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI alternate regional PDF routes on `ti.com.cn` and `ti.com/jp`; TI short document route `https://www.ti.com/lit/pdf/SPRUIW9C`; attempted HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; and TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C`. PDF opens and alternate routes are not exposing the chapter body through the available retrieval interface; short-link, HTML and document-viewer opens are inaccessible. The regional official search-indexed results still expose TOC only.
- Official TI index confirms only locators: Figures 16-12–16-18 at printed pages 1876–1881; Table 16-35 through Table 16-69 at printed pages 1916–1988. No actual figure artwork, chapter paragraphs, register bit-field rows, field encodings, reset values or descriptions were obtained. **TOC metadata is not accepted as evidence of content.** TRM review remains **OPEN**; requested body/figures/field definitions remain **NOT RETRIEVED**.
- A search result from a nonofficial file-hosting/community source appeared during broad indexing; it was deliberately excluded. No nonofficial copy or other MCU family was used to fill gaps. TI C2000 DriverLib or other collateral is not substituted for the requested SPRUIW9C Rev.C source.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI regional PDF route verified; Chapter 16 extraction still blocked

- Refreshed actual GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `afde9455f890f0d03e945e29a0c9c8773a4221dc`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All listed branch refs were refreshed. No merge or rebase.
- Exact-head CI for PR #3 HEAD `afde9455f890f0d03e945e29a0c9c8773a4221dc`: Push run `47967823397` completed success; PR run `47967830883` completed success. Each run's jobs inspected once; all nine jobs passed in both (KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe, resistive-zero-event MNA comparison). No polling.
- **New official-route finding:** the TI Japan regional document delivery URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780` is an official TI-hosted SPRUIW9C Rev.C PDF and the PDF text service opened it successfully. The extracted PDF text is truncated at the early part of the manual (through printed page 177 / around lines 10,116); it does not expose the requested Chapter 16 pages. Attempted direct opening at page 1876 and screenshot extraction at zero-based page 1875 failed. This is a verified improvement in route discovery, not successful retrieval of Chapter 16 content.
- The official PDF extraction verifies title/revision (SPRUIW9C, October 2021–revised March 2024), and its TOC index locates Figures 16-12 through 16-18 at printed pp.1876–1881 and Tables 16-35 through 16-69 at pp.1916–1988. This remains locator metadata only. No Chapter 16 prose, actual figure artwork, register bit positions/field descriptions/reset values/access types/encodings have been retrieved. **TRM review remains OPEN; requested body/figures/field descriptions NOT RETRIEVED.**
- A broad index surfaced a Scribd-hosted copy and old/unrelated TI-family material; excluded. No unofficial document or other MCU family was used. Do not borrow their descriptions. Official TI DriverLib is not a substitute for this TRM request.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF route and page-range extraction investigation

- Refreshed GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All repository branch refs were enumerated/refreshed. No merge or rebase.
- Exact-head CI snapshot for PR #3 `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`: Push `47969630733` and PR `47969639312` were both In Progress at this turn's run lookup. Each jobs list was inspected once: Push completed-success jobs Qrr runtime, PWR model validation, RK4 crosscheck, KiCad and Lian regression; scaffold, resistive-zero-event MNA compare, post-Qrr slice and resistive-zero-event probe were still in progress. PR completed-success jobs Qrr runtime, RK4 crosscheck, PWR model validation, Lian regression and KiCad; resistive-zero-event probe, MNA compare, scaffold and post-Qrr slice were still in progress. No failures observed. No polling. PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push `47965447343` and PR `47965454111` completed successfully; scaffold and KiCad passed in both.
- Official TI delivery investigation used only TI-hosted SPRUIW9C Rev.C paths and official TI technical-document search/viewer routes: Japan regional PDF `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780`; canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI short literature URL `https://www.ti.com/lit/pdf/SPRUIW9C`; TI technical-doc search portal `https://www.ti.com/technical-documents/techdoc`; document-viewer URL `https://www.ti.com/document-viewer/SPRUIW9C`; and official regional China PDF path. Web-indexed official PDF opens yield extracted text only from early pages/TOC; page-fragment opens for pp.1876+ are inaccessible. Direct PDF downloads of both Japan and canonical US URLs failed in the available container downloader. TI short URL and document-viewer direct open also inaccessible. No official page-range endpoint or separately served Chapter 16 asset could be verified from these routes.
- Official TI search indexing confirms Figure captions: 16-12 early-interrupt 12-bit ADC timing (p.1876), 16-13 late-interrupt 12-bit ADC timing (p.1877), 16-14 basic synchronous operation (p.1878), 16-15 multiple trigger sources (p.1879), 16-16 uneven SOC numbers (p.1880), 16-17 asynchronous uneven SOC/trigger overflow (p.1880), 16-18 synchronous-equivalent non-overlapping conversions (p.1881). It also confirms TOC labels for Tables 16-35 through 16-69 and their page locations. These are **TOC captions/locators only**, not figure graphics or register field contents.
- Searches for the requested exact Chapter 16 body, figure captions plus context, and register field descriptions through TI-only domains returned only TOC/index fragments, not actual page bodies. A TI F28003x DriverLib API page was discoverable but deliberately not used as a substitute for the TRM. Non-TI indexed results and unrelated MCU-family manuals were excluded. **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field definitions NOT RETRIEVED; TRM review remains OPEN.**
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF extraction boundary and delivery-path checkpoint

- Refreshed refs at session start: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `1b7075481a95bd20253fd474ba277364ae202b2e`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. Enumerated all branch refs. No merge/rebase.
- Exact-head CI for PR #3 HEAD `1b7075481a95bd20253fd474ba277364ae202b2e`: Push run `47969948544`, PR run `47969958085`; both In Progress at run lookup. Jobs inspected once each, no polling. Push completed-success: kicad, rk4-crosscheck-probe, lian-regression, pwr-model-validation, qrr-runtime-probe; in progress: resistive-zero-event-probe, scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice. PR completed-success: kicad, lian-regression, pwr-model-validation, rk4-crosscheck-probe, scaffold, qrr-runtime-probe, resistive-zero-event-probe; in progress: post-qrr-test-slice, resistive-zero-event-mna-compare. No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` both completed successfully; scaffold and KiCad succeeded in both.
- Official TI PDF opened through `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=35` and alternate regional official Japan route `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf`. TI PDF metadata confirms SPRUIW9C, October 2021–Revised March 2024. The web PDF extractor now exposes 13,172 lines and reaches printed page 179 in the actual body (line 12009–12017); this is still before Chapter 16, which starts at printed page 1849. Earlier extraction ending around page 177 is consistent with this cutoff; neither reaches Chapter 16.
- TI PDF extraction confirms only TOC entries for Chapter 16: section 16.1–16.12 and figure/table titles/printed page locations. Official indexed TOC page 34/35 and page 70 results confirm figure captions and Table 16-35 through 16-69 titles/locations. These are navigation metadata, not ADC prose, diagram artwork or field descriptions.
- Delivery mechanisms tested: (1) official PDF URL with #page=1876 opened as inaccessible; (2) screenshot request for zero-based page 1875 failed; (3) official TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C` inaccessible in web retrieval; (4) TI technical-document portal `https://www.ti.com/technical-documents/techdoc` opens a search form but provides no verified Chapter 16 page-range or individual-page endpoint; (5) TI short literature URL had previously been inaccessible; (6) direct HTTP Range request `bytes=0-1023` to TI PDF could not be attempted to completion because runtime DNS resolution for www.ti.com failed. No guessed endpoint is treated as real.
- New official TI search attempts targeting ADC SOC text, Figure 16-12, ADCCTL1 field descriptions and ADCSOC0CTL returned only Chapter 16 TOC/figure-index material, not requested actual content. Non-TI sources and other MCU families were excluded.
- Status: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Do not change ADC design decisions based on TOC labels.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official viewer route check and exact-head CI completion

- Refreshed repository refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `27e132a0da6ff6cb8699578ae4eac6c43b236422`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 HEAD `27e132a0da6ff6cb8699578ae4eac6c43b236422`: Push run `47970477232` and PR run `47970483258` now both completed successfully. Each jobs list inspected once: all 9/9 jobs successful in each run (qrr-runtime-probe, resistive-zero-event-mna-compare, pwr-model-validation, post-qrr-test-slice, lian-regression, rk4-crosscheck-probe, kicad, resistive-zero-event-probe, scaffold). PR #4 exact-head Push `47965447343` and PR `47965454111` also completed successfully, 2/2 jobs each (scaffold, kicad). No polling.
- New official TI delivery-path test: TI's own search index surfaced an official HTML document-viewer URL pattern on another TI document, `https://www.ti.com/document-viewer/lit/html/SPRUIC8` (TI result `https://www.ti.com/document-viewer/lit/html/SPRUIC8E/GUID-752188AA-2D98-4F6E-8162-17738D0780F2`). Applying the same documented URL shape to the requested manual, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, returned inaccessible. This does not establish that SPRUIW9C has an HTML rendition or per-page GUID endpoints; do not invent GUIDs or assume an HTML edition exists.
- Official SPRUIW9C PDF search/index pages continue to expose TOC metadata only for Chapter 16. The official PDF opened as `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=10`; extractor reports 13,172 lines but extracted content ends around printed page 179, while Chapter 16 starts at printed page 1849. Search results for official TI URLs with #page=35/#page=70 expose only TOC captions and page numbers. Figure 16-12–16-18 actual artwork and Tables 16-35–16-69 field rows are still absent. No official page-range API, downloadable page image, Chapter 16 split asset or verified direct page link has been found.
- TI technical-doc search page remains a search form. The HTML viewer route pattern is now tested and rejected for SPRUIW9C; document-specific page delivery remains unverified. No non-TI source, unofficial mirror, or other MCU family used.
- Status unchanged: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review OPEN. TOC metadata is not evidence for register field definitions.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official page-delivery search and prior-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `70a8a89d207efe78c1889800a624f5e21a747a12`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI recheck for PR #3 `70a8a89d207efe78c1889800a624f5e21a747a12`: Push `47971072397` and PR `47971081034` remained In Progress at one-time inspection. Jobs were inspected once: Push had 6 successful and 3 in progress (scaffold, post-qrr-test-slice, resistive-zero-event-mna-compare); PR had 6 successful and 3 in progress (scaffold, resistive-zero-event-probe, resistive-zero-event-mna-compare). No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` completed successfully, 2/2 jobs each. No polling.
- Official TI-only searches targeted SPRUIW9C Chapter 16 ADC SOC prose, Figure 16-12, ADCSOC0CTL/ACQPS and ADCCTL1/ADCCTL2 fields. Results for the exact SPRUIW9C PDF continued to return only TOC metadata. Official TI result confirms Figure 16-12–16-18 captions and Table 16-35–16-69 titles/page positions, but no field rows or diagram artwork. The TI-hosted PDF direct open for page 1876 failed as inaccessible. No Chapter 16 page-range endpoint, split-page PDF, downloadable figure asset, or verified HTML page GUID was found.
- TI official HTML viewer pattern was previously tested with SPRUIW9C and remained inaccessible. Search result for a different TI document showed a TI-hosted HTML viewer example, but this is not evidence SPRUIW9C has an HTML rendition. Do not infer or fabricate GUIDs/endpoints. TI API portal documents product/store APIs; no public technical-reference-manual page API was identified there. Do not use unrelated TI APIs as an undocumented PDF delivery mechanism.
- Official PDF extractor still reports 13,172 lines ending around printed page 179; Chapter 16 begins at printed page 1849. TOC metadata remains insufficient. Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Non-TI sources and other MCU families excluded.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI Chapter 16 access retry and exact-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `9b03a393de50f53e92f395637f880e90f311fe34`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 `9b03a393de50f53e92f395637f880e90f311fe34` completed: Push run `47971432464` SUCCESS, 9/9 jobs; PR run `47971444104` SUCCESS, 9/9 jobs. Every job list inspected once; no failed jobs. PR #4 exact-head Push `47965447343` SUCCESS, 2/2; PR `47965454111` SUCCESS, 2/2. No polling.
- Official TI search results again exposed SPRUIW9C Rev.C TOC only for the requested material: Figures 16-12–16-18 titles/pages 1876–1881; Tables 16-35–16-69 titles/pages 1916–1988. These are navigation metadata, not figure artwork or register-field definitions. Exact TI-only searches for early/late interrupt timing and ADCCTL/ADCSOC field descriptions returned TOC matches only.
- Opened official TI PDF at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The current web extraction reports 13,092 lines and its last visible content is printed page 200 (Chapter 3); this differs from an earlier extraction count of 13,172/approximately page 179, but both stop far before Chapter 16, which begins printed page 1849. Direct open of printed page 1876 and screenshot page index 1875 failed as inaccessible. TI technical-document portal remains a search form; no verified official page-range endpoint, PDF split asset, image route, or HTML page GUID was found. Do not invent GUIDs/endpoints or infer access routes from other TI documents.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. No technical conclusions or ADC settings derived from TOC.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## ADC 표본화 기초 보충 자료

ADC의 표본화·양자화·S/H 정착·aliasing·채널 시간차·PWM 이벤트 시간축의 기초는 [보충 강의 15A](15A-adc-sampling-and-conversion-foundations.md)를 참조한다. 해당 자료는 일반 원리이며 F28003x의 특정 레지스터 설정을 확정하지 않는다.
