# 16장 — PMSM FOC 전류 루프의 이산 설계와 튜닝

> **수식 읽는 법:** 문장 안 수식은 `$...$`, 독립 수식은 `$$...$$`로 표기한다. GitHub에서 수식으로 렌더링되며, 핵심 식에는 기호·단위·부호와 물리적 의미를 한국어 평문으로 바로 설명한다.

> **수식 읽는 법:** 이 문서의 수식은 GitHub에서 렌더링되는 (문장 안 수식)와 `$...$`(독립 수식)를 사용한다. 핵심 식 아래에는 기호 뜻·단위·부호의 물리적 의미를 한국어 문장으로 설명한다. 수식 원문이 보이는 경우에는 바로 뒤의 평문 설명을 기준으로 이해한다.

> **핵심 질문:** 측정된 $i_d,i_q$를 목표값으로 추종시키는 PI 전류 제어기를 어떻게 유도하고, 인버터의 전압 한계·계산 지연·모델 오차 안에서도 포화와 불안정에 빠지지 않게 만들까?

## 안전·범위·선수 지식

- 선수 지식: 06장 PMSM 전기 모델, 07장 2레벨 인버터/SVPWM, 08장 Clarke/Park 변환과 FOC, 10장 PWM/ADC/ISR 타이밍, 11장 견고한 C 펌웨어와 고장 래치, 13장 검증(Verification & Validation, V&V) 증거, 14장 게이트 드라이버 차단, 15장 전류 센싱과 샘플 유효성.
- 모든 숫자는 **가상 계산 예제**다. 실제 모터 데이터시트·식별값·DC 링크 전압 범위·전류 한계·PWM/ADC 타이밍·MCU/SDK 설정값이 아니다.
- AEL-002의 $R_s,L_d,L_q,\psi_f$, 극쌍 수, 전류 운전 범위, DC 링크 전압, 스위칭 주파수, 제어 주기, ADC 샘플 취득 시점, 연산 시간, PWM 갱신 방식, 전압 여유, 전류 루프 대역폭 및 PI 이득은 모두 **TBD(미확정)**다.
- 수학적 유도와 Host/SIL(Software-in-the-Loop) 검증 계획을 제공한다. 타깃 펌웨어 빌드, 시뮬레이션 실행, HIL(Hardware-in-the-Loop), 모터 시험, 물리적 측정 또는 안전 인증을 수행했다고 주장하지 않는다.
- **NO STACK / NO POWER(실물 결합 금지 / 전원 인가 금지).**

## 학습 목표

1. PMSM d/q 전압식을 기준으로 두 축의 결합 플랜트(plant)와 축간 결합 보상(decoupling) 항을 유도한다.
2. $G_d(s)=1/(L_ds+R_s)$, $G_q(s)=1/(L_qs+R_s)$에 대한 연속 PI와 delay-aware 초기 튜닝값을 계산한다.
3. 전진 오일러(Forward Euler), 후진 오일러(Backward Euler), Tustin 변환의 차분식을 직접 유도하고 차이를 설명한다.
4. 선행 보상(feed-forward)/축간 결합 보상의 부호를 검산하고 파라미터 불일치(parameter mismatch)의 영향을 정량화한다.
5. SVPWM의 d/q 전압 벡터 한계, DC 링크 전압 변화, 축 우선순위 및 벡터 크기 조정을 구현 가능한 규칙으로 정의한다.
6. 역계산/조건부 적분 안티 와인드업, 초기화(reset), 무효 샘플에서의 적분기 동결(freeze)을 설계한다.
7. 센서/필터/ADC/연산/PWM 갱신 지연을 분해·합산하고 위상 여유(phase margin) 및 대역폭 한계를 계산한다.
8. $R_s,L_d,L_q,\psi_f,V_{dc}$ 불확도에 대한 최악 조건 스윕과 Host/SIL 검증을 정의한다.

---

## 1. 좌표계·부호·PMSM 모델 계약

**먼저 말로 이해하기:** d축 전압은 저항 강하와 d축 전류 변화에 필요한 전압에서 q축 전류가 만드는 회전 결합 전압을 뺀다. q축 전압은 저항 강하·q축 전류 변화 전압에 d축 전류와 영구자석 자속이 만드는 회전 결합 전압을 더한다. 따라서 decoupling feed-forward는 d축에서 음수, q축에서 양수다.

이 장은 08장의 진폭 불변 Clarke/Park 규약을 따른다. $d$축은 PM 자속 방향, $q$축은 전기각 기준 $+90^\circ$ 방향이다. 양의 상전류 방향은 인버터에서 모터로 흐르는 방향이다. 다른 Park 부호·정규화 규약의 SDK를 사용하면 선행 보상과 토크 부호를 다시 유도해야 한다.

| 기호 | 정의 | 단위 |
|---|---|---|
| $i_d,i_q$ | 회전자 좌표계 고정자 전류 | A |
| $v_d,v_q$ | 회전자 좌표계 고정자 전압 | V |
| $R_s$ | 고정자 상 저항(이 장의 모델 정의) | $\Omega$ |
| $L_d,L_q$ | d/q 미분 인덕턴스 | H |
| $\psi_f$ | 영구자석 자속 쇄교량 | Wb = V·s |
| $\omega_e$ | 전기 각속도 | rad/s |
| $p$ | 극쌍 수 | 무차원 |
| $T_s$ | 전류 제어기 샘플 주기 | s |
| $T_d$ | 샘플 취득부터 작동 명령 적용까지의 등가 지연 | s |

PMSM 자속 쇄교량:

$$
\psi_d=L_di_d+\psi_f,\qquad \psi_q=L_qi_q
$$

고정자 전압 방정식:

$$
v_d=R_si_d+L_d\frac{di_d}{dt}-\omega_eL_qi_q
$$

$$
v_q=R_si_q+L_q\frac{di_q}{dt}+\omega_e(L_di_d+\psi_f)
$$

따라서 상태 방정식은

$$
\frac{di_d}{dt}=\frac{v_d-R_si_d+\omega_eL_qi_q}{L_d}
$$

$$
\frac{di_q}{dt}=\frac{v_q-R_si_q-\omega_eL_di_d-\omega_e\psi_f}{L_q}
$$

핵심 부호·모델 조건:
- $d$축 전류 변화에는 $+\omega_eL_qi_q$ 항이 들어간다.
- $q$축 전류 변화에는 $-\omega_eL_di_d-\omega_e\psi_f$ 항이 들어간다.
- $\omega_e=p\omega_m$이다. 기계각속도를 전기각속도로 잘못 넣으면 극쌍수 배수의 오차가 발생한다.
- 이 모델은 포화·교차 포화·철손·고주파 표피 효과(skin effect)·데드타임(deadtime)·PWM 비선형성·온도 변화·센서 지연을 생략한 제어 설계용 기본 모델이다.

전류 루프를 튜닝할 때 $\omega_e$가 제어 한 주기 동안 거의 일정하다고 보는 운전점 근사(operating-point approximation)을 쓴다. 고속/급가속에서 이 가정이 무너지면 선행 보상과 플랜트의 시간 변화 결합을 별도로 검증한다.

## 2. 축간 결합 보상(Decoupling)과 선행 보상(feed-forward) 유도

**평문 요약:** d축 명령에서 `ωe × Lq × iq`를 빼고, q축 명령에는 `ωe × (Ld × id + ψf)`를 더한다. 이 부호는 08장의 Park 좌표계와 전류 방향을 전제로 하므로 SDK의 좌표계가 다르면 다시 유도한다.

원하는 d/q 전류 동역학을 독립 RL plant로 만들기 위해 PI 출력 $u_d,u_q$를 다음과 같이 정의한다.

$$
v_d^*=u_d-\omega_eL_qi_q
$$

$$
v_q^*=u_q+\omega_eL_di_d+\omega_e\psi_f
$$

이를 PMSM 전압식에 대입하면

$$
L_d\frac{di_d}{dt}=u_d-R_si_d
$$

$$
L_q\frac{di_q}{dt}=u_q-R_si_q
$$

따라서 이상적인 축간 결합 제거(decoupled) 플랜트는

$$
G_d(s)=\frac{I_d(s)}{U_d(s)}=\frac{1}{L_ds+R_s}
$$

$$
G_q(s)=\frac{I_q(s)}{U_q(s)}=\frac{1}{L_qs+R_s}
$$

가 된다. PI 제어기가 보상할 대상은 각 축의 RL 플랜트이며, 교차 결합 항과 영구자석 역기전력은 선행 보상으로 먼저 상쇄한다.

**부호 타당성 검산:** $i_q>0,\omega_e>0$일 때 d축 플랜트에 나타나는 축간 결합 항은 $+\omega_eL_qi_q$이므로 이를 상쇄하려면 $v_d^*$에 $-\omega_eL_qi_q$를 더해야 한다. $i_d=0,\omega_e>0,\psi_f>0$이면 q축 역기전력은 $+\omega_e\psi_f$이므로 이를 선행 보상하려면 $v_q^*$에 $+\omega_e\psi_f$가 들어간다.

### 2.1 선행 보상만으로 축간 결합을 완전히 제거할 수 없는 이유

실제 제어기는 추정 파라미터 $\hat L_d,\hat L_q,\hat\psi_f$를 사용한다. d축 잔류 교차항 크기는

$$
|\Delta v_{d,cpl}|=|\omega_e(\hat L_q-L_q)i_q|
$$

q축 잔류항은

$$
\Delta v_{q,cpl}=\omega_e(\hat L_d-L_d)i_d+
\omega_e(\hat\psi_f-\psi_f)
$$

로 평가한다.

- $\hat\psi_f$ 오차는 속도에 비례하는 q축 voltage bias를 만든다.
- 인덕턴스 오차는 전류·속도에 비례하는 교차 결합 잔차(cross-coupling residual)를 만든다.
- $R_s$ 오차는 PI plant의 pole/zero cancellation과 저속 전압 강하 예측을 바꾼다.
- 선행 보상은 피드백 PI를 대체하지 않는다. 파라미터가 불확실하거나 속도 추정값이 무효이면 선행 보상을 제한하거나 보수적으로 줄여야 한다.
- 선행 보상을 잘못된 좌표계 각도·상순서·극성에 적용하면 오차를 상쇄하는 대신 증폭할 수 있다.

## 3. 연속시간 PI 제어기 유도

두 축의 decoupled plant를 일반형으로 쓴다.

$$
G(s)=\frac{1}{Ls+R}
$$

병렬형 PI 제어기:

$$
C(s)=K_p+\frac{K_i}{s}
=K_p\frac{s+K_i/K_p}{s}
$$

PI 영점(zero)을 플랜트 극점(pole)과 일치시키는 이상적인 상쇄 조건은

$$
\frac{K_i}{K_p}=\frac{R}{L}
$$

이다. 그러면

$$
C(s)G(s)=
K_p\frac{s+R/L}{s}\frac{1}{Ls+R}
=\frac{K_p}{Ls}
$$

가 되어 이상 모델에서 plant의 $R/L$ pole이 상쇄된다. 이 결과는 정확한 $R,L$, 무시할 수 있는 지연, 충분한 전압 여유, 선형 동작을 가정한다. 실제 시스템에서 완전한 pole-zero cancellation을 보장하는 공식은 아니다.

### 3.1 지연을 고려한 크기 최적법(magnitude optimum) 초기값

총 지연을 $T_d$로 근사하고, 이상적인 지연이 없는 개루프 전달함수가 $K_p/(Ls)$라면 지연을 포함한 개루프 전달함수는

$$
L_o(s)\approx\frac{K_p}{Ls}e^{-sT_d}
$$

이다. 이득 교차 각주파수는 $\omega_c=K_p/L$이고, 교차점 위상은 $-90^\circ-\omega_cT_d$다. 크기 최적법(magnitude optimum) 초기값

$$
K_p=\frac{L}{2T_d},\qquad
K_i=\frac{R}{2T_d}
$$

을 선택하면

$$
\omega_c=\frac{1}{2T_d},\qquad
f_c=\frac{1}{4\pi T_d}
$$

이고, 이상화한 위상 여유는

$$
PM\approx90^\circ-0.5\text{ rad}\times\frac{180^\circ}{\pi}
\approx61.35^\circ
$$

이다.

이 식은 **초기 튜닝 기준**이다. 실제 위상 여유는 ZOH(영차 유지), PWM 갱신 방식, 센서/필터 극점, 연산 지터, 이산시간 주파수 왜곡, 전류 루프 축간 결합, 포화, 데드타임 및 파라미터 변화를 포함한 루프 전달함수에서 다시 계산해야 한다.

d/q 축별 초기 이득:

$$
K_{p,d}=\frac{L_d}{2T_d},\quad
K_{i,d}=\frac{R_s}{2T_d}
$$

$$
K_{p,q}=\frac{L_q}{2T_d},\quad
K_{i,q}=\frac{R_s}{2T_d}
$$

단위 검산: $K_p=L/T_d$는 H/s = $\Omega$ = V/A, $K_i=R/T_d$는 $\Omega/s$ = V/(A·s)다.

### 3.2 대역폭 기준으로 설계할 때

지연이 충분히 작고 목표 전류 루프 각대역폭 $\omega_{ci}$를 설계 변수로 선택하는 경우, 극점 상쇄를 바탕으로

$$
K_p=L\omega_{ci},\qquad K_i=R\omega_{ci}
$$

를 얻는다. 단, $\omega_{ci}$를 무작정 높이지 않는다. $T_d$, 센서 대역폭, PWM 주파수, ADC 타이밍, 잡음, 전류 리플, 전압 포화 및 강인성 여유이 허용하는 범위 안에서 정한다. $f_{ci}$가 PWM frequency의 일정 비율 이하여야 한다는 단일 보편 규칙으로 안정성을 보장할 수는 없다.

## 4. PI 이산화: 전진 오일러(Forward Euler), 후진 오일러(Backward Euler), Tustin

$e[k]=i^*[k]-i[k]$, integral state $x[k]$, controller output $u[k]$라 둔다.

$$
u[k]=K_pe[k]+x[k]
$$

### 4.1 전진 오일러(Forward Euler, 명시적 방식)

$$
\frac{1}{s}\approx\frac{T_s}{z-1}
$$

이전 샘플의 오차를 적분:

$$
x[k]=x[k-1]+K_iT_se[k-1]
$$

증분형:

$$
u[k]=u[k-1]+K_p(e[k]-e[k-1])+K_iT_se[k-1]
$$

- 장점: 계산량과 구현이 단순하다.
- 단점: 명시적 적분기의 이산 안정성/위상 특성이 불리할 수 있으며, 인덱싱과 한 샘플 지연을 명확히 해야 한다.
- 포화가 발생하는 구동기에서는 안티 와인드업이 없으면 적분 오차가 계속 누적될 수 있다.

### 4.2 후진 오일러(Backward Euler, 암시적 방식)

$$
\frac{1}{s}\approx\frac{T_sz}{z-1}
=\frac{T_s}{1-z^{-1}}
$$

현재 샘플의 오차를 적분:

$$
x[k]=x[k-1]+K_iT_se[k]
$$

$$
u[k]=u[k-1]+K_p(e[k]-e[k-1])+K_iT_se[k]
$$

- 안정성 면에서 보수적이며 구현이 간단하다.
- 현재 샘플의 오차를 사용하므로 출력 계산 순서와 안티 와인드업 갱신 순서를 고정해야 한다.
- MathWorks PMSM Current Controller R2026b는 1차 구현의 단순성과 안정성을 이유로 후진 오일러 형식을 명시한다. 이는 특정 블록 구현의 설명이지 모든 드라이브에 대한 최선의 선택을 선언하는 것은 아니다.

### 4.3 Tustin 변환(쌍선형 변환, bilinear transform)

$$
\frac{1}{s}\approx\frac{T_s}{2}\frac{1+z^{-1}}{1-z^{-1}}
$$

$$
x[k]-x[k-1]=\frac{K_iT_s}{2}(e[k]+e[k-1])
$$

따라서

$$
u[k]=u[k-1]+
\left(K_p+\frac{K_iT_s}{2}\right)e[k]
+\left(-K_p+\frac{K_iT_s}{2}\right)e[k-1]
$$

- 연속시간 안정 영역을 이산시간 단위원 내부로 사상하는 쌍선형 변환이다.
- 주파수 왜곡(frequency warping)이 있으므로 정규화 주파수가 높은 영역에서는 사전 왜곡(prewarping)이나 직접 이산시간 설계를 고려한다.
- 계산 순서와 상태 갱신이 전진/후진 오일러와 다르므로 Host 기준 벡터(golden vector)를 별도로 만든다.

| 방법 | 적분 입력 | 장점 | 주의점 |
|---|---|---|---|
| Forward Euler | $e[k-1]$ | 최소 연산 | 명시적 방식, 샘플 인덱싱/안정성 |
| Backward Euler | $e[k]$ | 보수적·간단 | 현재 샘플 및 안티 와인드업 순서 |
| Tustin | $(e[k]+e[k-1])/2$ | 주파수 응답 근사가 우수 | 계수·연산 증가, 주파수 왜곡 |

**중요:** 서로 다른 이산화 방식의 계수와 상태 갱신 규칙을 혼합하지 않는다. 제어기 형식, 포화 지점, 안티 와인드업 보정 위치 및 초기화 의미를 코드·시험 벡터·파라미터 버전에 명시한다.

## 5. 전압 벡터 포화와 변조 한계

PI와 feed-forward를 합친 unsaturated voltage를

$$
\mathbf v_{dq,u}=
\begin{bmatrix}v_{d,u}\\v_{q,u}\end{bmatrix}
$$

라고 한다. 2레벨 전압형 인버터(VSI)의 선형 SVPWM에서 진폭 불변 Clarke/Park 규약을 적용한 이상적인 상-중성점 피크 전압 벡터 한계는

$$
V_{lim,ideal}=\frac{V_{dc}}{\sqrt3}
$$

이다. 실제 한계는 데드타임, 최소 펄스 폭, DC 링크 리플, 소자 전압 강하, 변조 구현, 과변조 정책 및 필요한 여유에 따라 더 낮아질 수 있다.

### 5.1 벡터 크기 조정(Vector scaling, d/q 비율 보존)

$$
V_u=\sqrt{v_{d,u}^2+v_{q,u}^2}
$$

$$
\gamma=\min\left(1,\frac{V_{lim}}{\max(V_u,\epsilon)}\right)
$$

$$
v_{d,sat}=\gamma v_{d,u},\qquad
v_{q,sat}=\gamma v_{q,u}
$$

이는 전압 벡터 방향을 유지한다. $\epsilon$은 0 나눗셈 방지용 수치 보호값이며 물리적 최소 전압이 아니다.

### 5.2 축 우선순위(Axis priority)

특정 운전 모드에서는 q축 토크 전압 또는 d축 자속/약계자(field-weakening) 전압에 우선권이 필요할 수 있다. 예를 들어 q축 우선 정책이면 먼저

$$
v_{q,sat}=\operatorname{clip}(v_{q,u},-V_{lim},V_{lim})
$$

$$
V_{d,avail}=\sqrt{\max(0,V_{lim}^2-v_{q,sat}^2)}
$$

$$
v_{d,sat}=\operatorname{clip}(v_{d,u},-V_{d,avail},V_{d,avail})
$$

로 제한한다. d축 우선 정책은 두 축의 역할을 바꾼다. 축 우선순위는 토크/자속 목표와 운전 영역에 맞춰 요구사항으로 결정해야 하며, 무조건 q축을 우선하는 것이 정답은 아니다.

### 5.3 DC 링크 전압 변화

$$
V_{lim}(k)=m\frac{V_{dc,meas}(k)}{\sqrt3}
$$

여기서 $0<m<1$은 설계 여유(design reserve)다. DC 링크 전압 측정값이 오래되었거나 무효이면 마지막 값을 무한정 신뢰하지 말고 정의된 보수적 대체값 또는 고장 정책를 사용한다. $m$, Vdc 범위 및 ADC 스케일은 AEL-002 TBD다.

### 5.4 PWM 후단에서만 포화를 처리하면 안 되는 이유

- PI가 요청한 전압과 실제로 인가 가능한 전압이 달라진다.
- 적분 상태(integral state)는 포화되지 않은 명령과 실제 플랜트 입력의 차이를 누적해 와인드업(windup)을 일으킬 수 있다.
- SVPWM 듀티 제한, 최소 펄스 폭 및 데드타임 보상이 후단에서 적용되면 PI가 계산한 포화 잔차가 실제 구동기 잔차와 달라질 수 있다.
- 안티 와인드업은 가능하면 **실제로 적용 가능한 d/q 전압 추정값**을 기준으로 피드백한다. 역변조(inverse modulation)/전압 재구성의 정확도와 갱신 timestamp도 명시한다.


### 5.5 PWM 비이상 전압 오차와 데드타임 보상

실제 평균 상전압은 데드타임(deadtime), 상·하단 소자 전파 지연 차이, 스위칭 천이, 최소 펄스 폭 제거, 소자 도통 전압 강하 및 DC 링크 측정 오차의 영향을 받는다. 이 오차는 전류 극성·변조 구간·전류 크기에 따라 달라지며 저속에서 전류 왜곡과 토크 리플을 만들 수 있다.

단순한 2레벨 pole-voltage 근사에서 데드타임에 의한 평균 상전압 오차의 크기는 대략
$$
|\Delta v_{x,dt}|\approx V_{dc}\frac{t_{dt,eff}}{T_{PWM}},\qquad x\in\{a,b,c\}
$$
이다. $t_{dt,eff}$는 dead-band 설정값 하나가 아니라 상·하단 경로의 유효 비대칭 지연을 포함한다. 위 식은 크기 근사식이다. 부호는 전류 방향 정의, PWM 극성, 드라이버/소자 전파 지연 및 환류 경로에 따라 결정되므로 실제 스위칭 상태로 별도 유도한다. 부호를 확인하지 않은 채 sign(i_x) 보상식을 복사하지 않는다.

상별 오차 모델을 정의하고 공통 모드 성분을 제거한 뒤 동일한 Clarke/Park 규약으로 d/q에 변환한다. 보상 전압은 feed-forward 합산 후 최종 벡터 제한기와 실제 변조기 한계를 통과시킨다. 전류가 0 부근이거나 부호 신뢰도가 낮으면 히스테리시스/블렌딩/보상 동결을 적용한다. PWM minimum-pulse clipping, duty clamp, device drop 및 bus-voltage error를 포함한 실제 적용 전압 추정값을 anti-windup 잔차에 반영한다.

PWM/MCU 라이브러리가 같은 효과를 이미 보상한다면 중복 적용하지 않는다. BOOSTXL-3PHGANINV의 정확한 deadtime·driver propagation·minimum pulse·보상 구현은 TBD다. Host/SIL 검증 계획만 정의하며 물리 파형을 확인했다고 간주하지 않는다.

### 5.6 전류 지령의 크기·변화율·운전영역 제한

전류 PI 앞단에 독립적인 전류 지령 감독기(current-reference supervisor)를 둔다. 진폭 불변 Park 변환에서 균형 3상 정현파의 $i_d,i_q$는 상전류 피크와 같은 진폭 규약을 사용하므로 기본 원형 한계는
$$
\sqrt{i_d^{*2}+i_q^{*2}}\le I_{dq,pk,max}
$$
이다. 상전류 RMS 기준이면 $I_{phase,pk}=\sqrt2 I_{phase,rms}$ 변환을 명시한다. 센서 full-scale, ADC 범위, 인버터/션트/증폭기 선형 범위, 모터 연속·피크 전류, 열 시정수 및 전원 제한 중 가장 보수적인 한계를 적용한다. RMS·peak·phase·dq 값을 혼동하지 않는다.

IPMSM의 MTPA/약계자 운전에서는 허용 $i_d$, 자석 감자 한계, 전압 타원, 속도 및 온도 한계를 함께 적용한다. 전압 포화가 지속되면 지령 감독기가 $i_q^*$를 낮추거나 승인된 약계자 정책을 적용한다. 샘플마다 $|i_q^*[k]-i_q^*[k-1]|\le \dot I_{q,max}T_s$와 같은 slew 제한을 적용하되 상위 루프 제한과 중복되는지 확인한다. 실제 vector/phase peak/RMS, slew, continuous/peak duration 및 derating은 AEL-002 TBD다.

## 6. 안티 와인드업, 적분기 초기화 및 무효 데이터

### 6.1 역계산 방식(Back-calculation)

병렬형 PI의 적분 상태가 전압 단위인 경우:

$$
u_{PI,u}[k]=K_pe[k]+x[k],\qquad
v_{dq,u}[k]=u_{PI,u}[k]+v_{FF}[k]
$$

$$
v_{dq,s}[k]=\operatorname{VectorLimit}(v_{dq,u}[k])
$$

$$
x[k+1]=x[k]+K_iT_se[k]
+\frac{T_s}{T_t}(v_{dq,s}[k]-v_{dq,u}[k])
$$

$T_t$는 추종 시정수(tracking time constant)이며 $K_{aw}=1/T_t$다. 선행 보상을 포함한 전체 비포화 전압 벡터와 실제 적용 가능한 포화 전압 벡터의 차이를 잔차(residual)로 사용한다. 두 축의 적분 상태에는 각각 해당 d/q 잔차를 반영한다. 구현에 따라 안티 와인드업 잔차를 PI 단독 영역으로 환산한다면 그 변환식을 명시하고 검증한다.

### 6.2 조건부 적분(Conditional integration)

포화 중 오차가 포화를 더 심하게 만드는 방향이면 적분기 갱신을 막는다. 오차가 포화 상태에서 벗어나도록 돕는 방향이면 적분을 허용한다. 벡터 제한기에서 d/q 각 축을 독립적으로 잘라내면 전압 벡터 방향이 바뀔 수 있으므로, 벡터 포화 잔차 또는 제약을 반영한 적분기 갱신을 권장한다.

### 6.3 초기화/유지 정책(Reset/hold)

- 드라이브 비활성화, 기동, 정지 및 모드 전환 시 적분기 초기화 또는 무충격 전환(bumpless transfer)을 정의한다.
- 전류 샘플이 무효/오래됨/포화 상태이면 잘못된 값을 PI에 넣지 않는다. 정해진 정책에 따라 적분기 동결/초기화, 전압 명령의 안전 동작 및 고장 래치를 적용한다.
- PWM 갱신 누락 또는 마감시간 초과 시 이전 명령을 무기한 재사용하지 않는다. 시스템 고장 정책에 따라 출력 차단을 요청하고 기록한다.
- 전류 지령 계단 변화는 토크/전류 변화율 제한기(slew limiter)와 전류 제한 감독기가 PI 앞단에서 제한한다.
- 고장 해제 시 통신 명령만으로 적분기와 드라이브 고장을 해제/재무장(clear/re-arm)하지 않는다. 11~14장의 감독된 명시적 확인/재무장 계약을 유지한다.


### 6.4 전류 샘플 유효성과 전류 재구성 관측 가능성

각 샘플에는 ADC aperture timestamp, PWM 주기/섹터 식별자, 채널별 valid/saturated 상태, 변환 완료 및 DMA buffer sequence/ownership 정보가 연결되어야 한다. Aperture가 switching edge/blanking/amplifier settling과 겹치거나, ADC acquisition이 source impedance·S+H 정착보다 짧거나, DMA가 이전 buffer를 읽거나, channel timestamp skew/age가 한계를 넘거나, ADC overrun/clipping/amplifier recovery/calibration fault가 있으면 해당 tick을 무효 처리한다. PWM 섹터/듀티에서 재구성 방정식의 독립 전류 자유도를 구분할 rank가 부족한 경우도 무효다.

- **3상 인라인 션트:** 각 상 전류를 직접 관측할 수 있지만 세 채널의 동시성, 허용 시간차, PWM 공통모드 천이 후 증폭기 정착을 확인해야 한다. BOOSTXL-3PHGANINV 문서는 3개의 INA240 인라인 채널을 제시하지만 F280039C ADC SOC 동시 샘플·DMA·aperture는 확정하지 않는다.
- **2션트:** $i_a+i_b+i_c=0$으로 세 번째 전류를 재구성하려면 3선식 모터, 동일 시점의 두 상 샘플, 극성/offset 보정이 필요하다. Neutral/zero-sequence 경로를 무시할 수 없으면 식을 무조건 적용하지 않는다.
- **단일 DC 링크 션트:** switching state에 따라 DC link current가 특정 상전류 조합을 나타낸다. 보통 서로 구분되는 두 active-vector 구간의 유효 샘플로 두 독립 자유도를 재구성한다. 각 창은 sensor/amplifier settling, blanking, ADC acquisition aperture 및 여유를 만족해야 한다. 짧은 벡터·섹터 경계·최소 펄스 제거로 두 방정식이 퇴화하거나 창이 사라지면 관측 불가다. PWM duty/phase compensation은 전압 왜곡과 대역폭 영향을 함께 평가한다.

관측 불가 샘플을 이전 값, 0 A 또는 단일 측정값 복제로 정상 피드백처럼 대체하지 않는다. PI 적분 갱신과 PWM 요청은 정의된 hold/disable/fault 정책을 따르며 필요하면 상위 전류 지령을 0으로 천이시킨다. 허용 sample-age, channel skew, aperture, blanking 및 reconstruction rank 기준은 타깃 설정 확인 전까지 TBD다.

### 6.5 독립 하드웨어 차단·고장 래치·재무장 경로

소프트웨어 전류 루프는 ADC/DMA/CPU/PWM 갱신보다 빠른 단락·과전류 보호를 대체하지 않는다. (1) 비동기 comparator/driver protection → hardware inhibit/Trip Zone/driver shutdown, (2) MCU ePWM CBC/OST의 정확한 입력 라우팅·극성·output action·dead-band·flag clear, (3) software FAULT_LATCH, (4) 원인 제거·PWM safe-state·유효 feedback·enable 비활성 확인 뒤 명시적 supervised re-arm을 분리한다. Generic C2000 ePWM 문서는 특정 AEL app의 TZ wiring/configuration 증거가 아니다.

BOOSTXL/SENS007 문서상 OCP는 phase comparator → U16 OR → IComp → U12 OR(nEn_uC 결합) → internal nEnable → U4 active-low OE 경로다. nEn_uC의 문서상 LaunchPad Site-1 대응은 GPIO23(pin 11)이며 GPIO22는 인접 pin 12다. 실제 SDK 앱의 GPIO23 runtime ownership은 미확인이다. 이는 PWM buffer 출력의 **조합형 inhibit**이며 MCU-visible OCP latch/status나 자동 fault memory가 아니다. Comparator가 해제되고 host nEn_uC가 계속 enable이면 buffer가 다시 enable될 수 있으므로 의심 OCP 이후 host disable을 유지하고 감독된 재무장을 요구한다. 이 경로는 게이트 드라이버의 직접 shutdown, 모든 입력의 safe state 또는 인증 STO를 입증하지 않는다. R79 OCP link를 제거·우회하지 않는다.

TMP302 OT는 별도의 active-low 신호(GPIO48)이며 5°C/10°C sensor hysteresis는 MCU software fault latch가 아니다. 실제 F280039C GPIO ownership, ePWM TZ 연결, ISR/flag clear/re-arm은 미확인이다. **NO STACK / NO POWER** 유지.

## 7. ADC-to-PWM 지연과 위상 여유

총 지연은 CPU 실행 시간 하나만으로 결정되지 않는다.

정확한 표본-작동 지연(sample-to-actuation delay)은 ADC 표본 취득 구간(aperture)의 중심부터 해당 표본에 대응하는 전압 명령이 인버터에 유효하게 적용되는 시점까지의 이벤트 지연으로 정의한다. 센서와 아날로그 필터는 ADC 표본 이전에 신호에 위상 지연을 만들므로, 이를 이벤트 지연과 구분한다.

$$
T_{d,event}=T_{ADC,rem}+T_{transfer}+T_{compute}
+T_{write}+T_{PWM,event}+T_{switch}
$$

위 합은 실제 타이밍 도표(timing diagram)에서 직렬로 이어지는 구간만 포함한다. DMA 전송과 CPU 계산처럼 겹쳐 실행되는 구간은 중복 합산하지 않는다. 센서/AFE 필터를 순수 지연으로 근사하는 경우에만 교차 주파수에서 다음 등가 지연을 사용한다.

$$
T_{d,eq}(\omega_c)=T_{d,event}
+\tau_{g,sensor}(\omega_c)+\tau_{g,AFE}(\omega_c)
$$

필터를 전달함수로 직접 모델링하면 해당 군지연을 $T_{d,event}$에 다시 더하지 않는다. PI 크기 최적법의 $T_d$에는 이 등가 지연을 쓰거나, 센서/AFE 전달함수를 명시적으로 포함한 전체 개루프 모델로 설계한다.

- 센서/아날로그 프런트엔드 지연: 센서 대역폭, 아날로그 극점, 디지털 필터 및 주파수 의존 군지연. 대역폭 역수나 정착 시간을 고정 지연으로 대체하지 않는다.
- ADC: aperture 중심 이후의 변환 완료, 결과 레지스터 반영 시점 및 DMA 전송. acquisition 구간은 aperture 정의에 포함되므로 중복 계상하지 않는다.
- 계산: 인터럽트 지연, 제어 연산 및 최악 실행 시간. DMA와 병렬 실행되는 구간은 타임라인에서 분리한다.
- PWM: shadow register 기록 마감, shadow-load 이벤트, 반송파 갱신 시점의 의미 및 단일/이중 갱신 방식. $T_{PWM,event}$는 다음 유효 갱신까지의 실제 대기 시간이며 PWM 주기 전체를 자동으로 더하지 않는다.
- 전력단: 게이트 드라이버 전파 지연 및 스위칭 천이. deadtime은 평균 전압 오차/변조 비이상성 모델과 이벤트 지연 모델에서 같은 효과를 중복 표현하지 않도록 한다.

단일 갱신률 삼각파 PWM에서 샘플 위상과 연산 완료 시점에 따라 제어 지연이 $0.5T_s,T_s,1.5T_s$처럼 달라질 수 있다. Imperix PN142는 샘플링, 취득, 처리, 기록 및 변조기 지연을 구분한 예를 제공한다. 이 예시 값을 AEL-002의 타이밍 값으로 그대로 사용하지 않는다.

### 7.1 지연에 의한 위상 지연

순수 지연이 추가하는 위상:

$$
\phi_d(\omega)=-\omega T_d\quad[\mathrm{rad}]
$$

$$
\phi_d[{}^\circ]=-360^\circ fT_d
$$

예를 들어 $f_c=1.0\,\mathrm{kHz}$, $T_d=75\,\mu s$이면 지연 위상은 $-27.0^\circ$다. $T_d$가 125 µs이면 같은 crossover에서 $-45^\circ$다. 플랜트와 필터의 다른 위상 지연을 더해야 실제 위상 여유가 된다.

### 7.2 타이밍 지터(Timing jitter)

지연의 평균만으로 충분하지 않다. $T_d\in[T_{d,min},T_{d,max}]$이면 최악 위상 지연은 최대 지연에서 계산한다. 지터가 확률적이든 결정론적 상한을 갖든 샘플 취득부터 작동 적용까지의 timestamp 분포를 보존하고 WCET/마감시간을 별도로 검증한다.


### 7.3 PWM 영차 유지(ZOH)와 이산시간 주파수 응답

PWM 명령은 다음 갱신까지 유지된다. 이상적인 한 주기 ZOH 응답은
$$
H_{ZOH}(j\omega)=e^{-j\omega T_s/2}\frac{\sin(\omega T_s/2)}{\omega T_s/2}
$$
이며 Nyquist 아래에서 sinc가 양수인 범위의 위상 지연은 $-\omega T_s/2$다. 이 위상을 등가 $T_d$에 이미 포함했다면 다시 더하지 않는다. Center-aligned/single-double update/shadow-load event에 따라 hold와 sample-to-actuation delay를 분리한다. 안정성은 discrete controller, sampled plant, integer/fractional computation delay, ZOH, sensor/AFE filter 및 PWM update event를 포함한 개루프 응답으로 검토한다.

**지연 예산의 경계와 중복 계상 방지:**
- PI 초기 이득식의 $T_d$는 전류 표본의 aperture 중심에서 해당 표본에 대응하는 전압 명령이 인버터에 유효하게 적용되는 시점까지의 등가 지연이다. 각 지연 항목은 실제 이벤트 타임라인에서 직렬로 이어지는 구간만 합산한다. DMA 전송과 CPU 계산처럼 겹쳐 실행되는 구간은 단순 합산하지 않는다.
- 센서와 아날로그 프런트엔드(analog front end, AFE)의 필터는 일반적으로 순수 지연이 아니라 주파수 의존 전달함수다. 가능하면 $H_{sensor}(s)H_{AFE}(s)$를 개루프 모델에 직접 포함한다. 순수 지연으로 근사할 때는 교차 주파수에서 군지연 $\tau_g(\omega_c)=-\frac{d}{d\omega}\arg H(j\omega)|_{\omega_c}$을 사용하고, 대역폭 역수나 10–90% 정착 시간을 그대로 $T_{d,eq}$에 더하지 않는다.
- PWM shadow-load까지의 이벤트 대기 시간과 한 주기 동안 명령을 유지하는 ZOH 응답은 서로 다른 모델 요소다. 정확한 이산시간 모델에서는 ZOH를 명시하고 그 위상 효과를 다시 순수 지연에 넣지 않는다. 연속시간 근사에서 ZOH를 $T_s/2$의 등가 지연으로 치환했다면 $H_{ZOH}$를 동시에 중복 적용하지 않는다.
- $T_{PWM}$은 특정 갱신 이벤트까지의 실제 대기 구간을 뜻하며, PWM 주기 전체를 자동으로 더한다는 의미가 아니다. Center-aligned PWM, single/double update 및 shadow-load 시점에 따라 실제 대기 시간이 달라지므로 Chapter 10의 이벤트 정의와 일치시킨다.

### 7.4 전류 루프 대역폭과 외부 루프 분리

전류 루프 대역폭 $f_{ci}$는 PWM/ADC 표본화율, ZOH, 센서·AFE 대역폭, 총 지연, 전압 여유, 전류 리플 및 측정 잡음으로 제한된다. PWM 주파수의 단일 고정 비율만으로 안정성을 보장할 수 없다. 일반적인 캐스케이드 제어의 초기 출발점으로 전류 루프를 속도 루프보다 약 5~10배 빠르게 둘 수 있지만, 이는 17장의 예비 휴리스틱일 뿐 규격이나 안정성 증명이 아니다. 실제 분리 비율은 이산시간 개루프 응답과 위상 여유(phase margin, PM), 이득 여유(gain margin, GM), 민감도(sensitivity), 폐루프 피킹(closed-loop peaking), 오버슈트 및 추종 오차로 결정한다. $R_s,L_d,L_q,\psi_f,\omega_e,V_{dc},T_d$, ADC 표본 위상과 센서 대역폭의 최악 조건에서 검증하며, AEL-002 목표 대역폭·PM·GM은 TBD다.

## 8. 파라미터 불확도와 강인 튜닝

실제 모터 파라미터는 운전점에 따라 변한다.

- $R_s$: winding temperature에 따라 증가한다.
- $L_d,L_q$: 전류 크기, 회전자 위치, 포화 및 교차 포화에 따라 달라질 수 있다.
- $\psi_f$: 자석 온도와 운전 조건에 따라 달라질 수 있다.
- $V_{dc}$: 전원 임피던스, 리플, 회생 동작 및 공급 전압 범위에 따라 변한다.
- $T_d$: PWM 갱신 위상, 연산 부하, 필터링 및 ADC/DMA 경로에 따라 변한다.

### 8.1 최악 조건 조합(Corner set)

최소한 다음 운전 조건 조합을 평가한다.

| 파라미터 | 예시 스윕 범위(교육용) | 주요 영향 |
|---|---|---|
| $R_s$ | 공칭값의 0.8, 1.0, 1.2배 | 전기적 극점, 저항성 전압 강하, PI 영점 불일치 |
| $L_d,L_q$ | 공칭값의 0.8, 1.0, 1.2배 | 전류 플랜트 이득/시정수, 축간 결합 잔차 |
| $\psi_f$ | 공칭값의 0.9, 1.0, 1.1배 | q축 역기전력 선행 보상 오차 |
| $V_{dc}$ | 최소, 공칭, 최대 | 사용 가능한 전압 벡터 크기 |
| $T_d$ | 측정 최소, 공칭, 최악값 | 위상 여유 및 교차 주파수 |
| $\omega_e$ | 최소, 공칭, 최대 운전점 | 축간 결합 및 역기전력 |
| 센서 이득/오프셋 | 교정 허용오차의 극단 조건 | 전류 피드백 오차/잡음 |

이 배율은 교육용 민감도 스윕의 예시일 뿐 AEL의 허용오차나 환경 한계가 아니다. 측정값 또는 모델 불확도가 비대칭이면 대칭 백분율을 임의로 적용하지 말고 근거가 있는 최소·최대값을 사용한다.

### 8.2 강인성 평가 결과 항목

각 운전 조건 조합(corner)마다 다음 결과를 저장한다:
- 개루프 이득·위상 및 교차 주파수
- 위상 여유·이득 여유 및 지연 위상
- 폐루프 전류 계단 응답의 오버슈트·정착 시간 및 추종 오차
- 잡음 이득 및 전류 리플
- 전압 벡터 포화 지속 시간 및 적분기 상태
- 전압 여유 및 변조 제한 발생 여부
- 선행 보상 잔차
- 최악 조건 CPU 실행 시간(WCET) 및 PWM 마감 여유
- 센서·전류 샘플 무효 시 반응 및 고장 응답 지연

명목 조건의 응답이 아무리 좋아도, 현실적으로 가능한 고온 저항·고속·저 DC 링크 전압 조합 중 하나에서 지속 포화나 음의 위상 여유가 발생한다면 강인한 설계가 아니다.

---

## 9. 완전 풀이 가상 설계 예제

**가정:** 아래 수치는 계산법 설명만을 위한 임의 예제다. 실제 AEL-002 모터·전원·전류 제한·PWM 주기·제어 이득과 무관하다.

$$
R_s=0.35\,\Omega,\quad L_d=0.80\,mH,\quad
L_q=1.00\,mH,\quad \psi_f=0.035\,Wb
$$

$$
T_s=50\,\mu s,\quad T_d=75\,\mu s,\quad
V_{dc}=48\,V,\quad m=0.90
$$

### 예제 1 — d/q PI 이득

$$
K_{p,d}=\frac{0.0008}{2(75\times10^{-6})}
=\frac{0.0008}{0.00015}=5.333\,V/A
$$

$$
K_{p,q}=\frac{0.0010}{0.00015}=6.667\,V/A
$$

$$
K_{i,d}=K_{i,q}=\frac{0.35}{0.00015}
=2333.3\,V/(A\cdot s)
$$

플랜트 시정수:

$$
\tau_d=\frac{L_d}{R_s}=\frac{0.0008}{0.35}=2.286\,ms
$$

$$
\tau_q=\frac{L_q}{R_s}=\frac{0.0010}{0.35}=2.857\,ms
$$

이상화한 교차 주파수:

$$
\omega_c=\frac{1}{2T_d}=6666.7\,rad/s
$$

$$
f_c=\frac{6666.7}{2\pi}=1061\,Hz
$$

순수 지연만 고려한 이상화 위상 여유:

$$
PM\approx90^\circ-0.5\frac{180^\circ}{\pi}=61.35^\circ
$$

**해석:** 이 값은 $e^{-sT_d}$만 추가한 pole-cancelled ideal model 결과다. 실제 loop PM이라고 부르면 안 된다.

### 예제 2 — Tustin 계수

$$
K_iT_s/2=2333.3(50\times10^{-6})/2=0.05833
$$

d축:

$$
b_{0,d}=K_{p,d}+K_iT_s/2=5.3917
$$

$$
b_{1,d}=-K_{p,d}+K_iT_s/2=-5.2750
$$

q축:

$$
b_{0,q}=6.7250,\qquad b_{1,q}=-6.6083
$$

따라서 $u[k]=u[k-1]+b_0e[k]+b_1e[k-1]$이며, 실제 구현에서는 saturation과 anti-windup state를 별도로 유지한다.

후진 오일러의 적분 증가량은 $K_iT_s=0.11667$이고, d축 증분 계수는 $b_0=5.4500,b_1=-5.3333$이다. Tustin 계수와 섞어 쓰지 않는다.

### 예제 3 — 축간 결합 보상 전압

가상의 운전점:

$$
\omega_e=600\,rad/s,\quad i_d=-1\,A,\quad i_q=4\,A
$$

$$
v_{d,FF}=-\omega_eL_qi_q
=-600(0.001)(4)=-2.40\,V
$$

$$
v_{q,FF}=\omega_eL_di_d+\omega_e\psi_f
=600(0.0008)(-1)+600(0.035)
=-0.48+21=20.52\,V
$$

**검산:** $L\cdot A\cdot rad/s$는 H·A/s = V이며 $\omega_e\psi_f$도 V다. $v_q$의 PM back-EMF가 q축 전압 여유 대부분을 차지할 수 있음을 보여주는 예다.

### 예제 4 — SVPWM 전압 한계 원

$$
V_{lim}=m\frac{V_{dc}}{\sqrt3}
=0.9\frac{48}{1.73205}=24.942\,V
$$

PI+feed-forward가 만든 가상 요청이

$$
v_{d,u}=18\,V,\quad v_{q,u}=20\,V
$$

라면

$$
V_u=\sqrt{18^2+20^2}=\sqrt{724}=26.907\,V
$$

$$
\gamma=24.942/26.907=0.9270
$$

$$
v_{d,sat}=16.686\,V,\qquad v_{q,sat}=18.540\,V
$$

벡터 크기는 $24.942\,V$로 제한되고 방향은 유지된다.

### 예제 5 — 역계산 방식 안티 와인드업

가상 tracking time constant $T_t=2\,ms$, $T_s=50\,\mu s$라면

$$
K_{aw}=1/T_t=500\,s^{-1}
$$

$$
\alpha_{aw}=T_s/T_t=0.025
$$

$$
\Delta x_d=0.025(16.686-18)=-0.0329\,V
$$

$$
\Delta x_q=0.025(18.540-20)=-0.0365\,V
$$

다음 적분기 갱신에 포화 잔차가 반영되어 비포화 지령 방향으로 계속 누적되는 와인드업을 줄인다. $T_t$는 튜닝 변수이며 이 예의 2 ms를 AEL-002에 복사하지 않는다.

### 예제 6 — 지연 위상

$$
\phi_d=-360^\circ fT_d
=-360^\circ(1000)(75\times10^{-6})
=-27^\circ
$$

$T_d=125\,\mu s$라면 $-45^\circ$다. 1 kHz 교차 주파수에서 지연이 50 µs 증가하면 위상 여유를 추가로 18° 소모한다.

### 예제 7 — 선행 보상 불확도

$\psi_f$ nominal $0.035\,Wb$, hypothetical error ±10%, $\omega_e=600\,rad/s$:

$$
|\Delta v_{q,\psi}|=\omega_e|\Delta\psi_f|
=600(0.0035)=2.10\,V
$$

$L_q$ error ±10%, $i_q=4A$라면 d축 축간 결합 잔차의 크기:

$$
|\Delta v_{d,Lq}|=600(0.0001)(4)=0.24\,V
$$

$L_d$ error ±10%, $|i_d|=1A$라면 q-axis inductive residual:

$$
|\Delta v_{q,Ld}|=600(0.00008)(1)=0.048\,V
$$

이는 한 번에 하나의 오차를 바꾼 민감도 계산이며 total worst-case는 부호·상관관계를 포함해 corner별로 합산한다.

### 예제 8 — DC 링크 전압 변화

같은 $m=0.9$에서:

| $V_{dc}$ | $V_{lim}=0.9V_{dc}/\sqrt3$ |
|---:|---:|
| 43.2 V | 22.448 V |
| 48.0 V | 24.942 V |
| 52.8 V | 27.436 V |

DC 링크 저전압 조건에서는 고속 역기전력 선행 보상이 전압 한계 원을 더 빨리 소진한다. 전류 지령이 정상이어도 전압 포화로 추종이 불가능해질 수 있다.

---

## 10. 연습문제와 전체 풀이

### 문제 1 — q축 PI gain

$L_q=0.75\,mH$, $R_s=0.42\,\Omega$, $T_d=60\,\mu s$인 가상 플랜트의 크기 최적법 초기 이득을 계산하라.

**풀이**

$$
K_{p,q}=0.00075/(120\times10^{-6})=6.25\,V/A
$$

$$
K_{i,q}=0.42/(120\times10^{-6})=3500\,V/(A\cdot s)
$$

### 문제 2 — 목표 대역폭에서 이득 계산

$L=1.2\,mH$, $R=0.3\,\Omega$, $f_{ci}=800\,Hz$를 가정한다. pole cancellation 기반 $K_p,K_i$를 구하라.

**풀이**

$$
\omega_{ci}=2\pi(800)=5026.55\,rad/s
$$

$$
K_p=L\omega_{ci}=0.0012(5026.55)=6.032\,V/A
$$

$$
K_i=R\omega_{ci}=0.3(5026.55)=1508.0\,V/(A\cdot s)
$$

이 값은 delay 검토 전 후보이며, $T_d$가 커서 목표 crossover에서 phase margin이 부족하면 bandwidth를 낮춘다.

### 문제 3 — Tustin 계수

$K_p=4.0$, $K_i=1200$, $T_s=100\,\mu s$일 때 incremental Tustin 계수를 구하라.

**풀이**

$$
K_iT_s/2=1200(0.0001)/2=0.06
$$

$$
b_0=4.06,\quad b_1=-3.94
$$

따라서 $u[k]=u[k-1]+4.06e[k]-3.94e[k-1]$다.

### 문제 4 — 축간 결합 보상 부호

$\omega_e=400\,rad/s$, $L_q=0.8\,mH$, $i_q=5A$에서 d축 feed-forward를 구하라.

**풀이**

$$
v_{d,FF}=-400(0.0008)(5)=-1.6\,V
$$

d축 plant의 $+\omega_eL_qi_q$를 상쇄하므로 음수다.

### 문제 5 — 영구자석 역기전력

$\omega_e=500\,rad/s$, $\psi_f=0.04\,Wb$일 때 q축 영구자석 선행 보상 전압을 구하라.

**풀이**

$$
v_{q,PM}=\omega_e\psi_f=500(0.04)=20\,V
$$

단위는 rad/s·Wb = V다.

### 문제 6 — 전압 벡터 포화

$V_{lim}=20V$, $v_{d,u}=12V$, $v_{q,u}=16V$일 때 vector scaling 결과를 구하라.

**풀이**

$$
V_u=\sqrt{144+256}=20V
$$

이미 한계와 같으므로 $\gamma=1$, 출력은 $12V,16V$다.

### 문제 7 — 전압 축 우선순위

$V_{lim}=24V$, q축 우선 $v_{q,u}=20V$, $v_{d,u}=15V$일 때 제한된 d축 값을 구하라.

**풀이**

$$
V_{d,avail}=\sqrt{24^2-20^2}=\sqrt{176}=13.266V
$$

$$
v_{d,sat}=13.266V
$$

q축은 20 V로 유지하고 d축만 제한한다.

### 문제 8 — 지연 위상

$f=1.5kHz$, $T_d=80\,\mu s$일 때 delay phase를 계산하라.

**풀이**

$$
\phi=-360(1500)(80\times10^{-6})=-43.2^\circ
$$

이는 전체 플랜트의 위상 여유가 아니라 순수 지연이 소모하는 위상이다.

### 문제 9 — 자속 쇄교량 불일치

$\omega_e=800rad/s$, 자속 쇄교량 불확도가 ±5 mWb일 때 q축 전압 잔차의 크기를 구하라.

**풀이**

$$
|\Delta v_q|=\omega_e|\Delta\psi|=800(0.005)=4V
$$

속도가 높을수록 자속 추정 오차가 전압 여유에 크게 반영된다.

### 문제 10 — 권선 저항의 온도 최악 조건

가상 $R_s=0.4\Omega$가 hot corner에서 25% 증가한다. 실제 $R_s$와 기존 $K_i$ cancellation 가정의 영향을 설명하라.

**풀이**

$$
R_{hot}=0.4(1.25)=0.5\Omega
$$

기존 nominal $K_i/K_p=R_{nom}/L$는 hot plant의 pole $R_{hot}/L$와 일치하지 않는다. 따라서 pole-zero cancellation이 완전하지 않고, 저항성 voltage drop 및 loop response가 달라진다. 실제 튜닝은 hot/cold corner에서 재평가한다.

### 문제 11 — DC 링크 전압 최악 조건

$V_{dc}=36V$, $m=0.92$에서 ideal SVPWM circle에 reserve를 적용한 한계를 계산하라.

**풀이**

$$
V_{lim}=0.92(36)/\sqrt3=19.122V
$$

실제 구현에서는 DC 링크 측정 오차, 데드타임, 최소 펄스 폭 및 변조 정책을 추가로 반영한다.

### 문제 12 — 무효 샘플

전류 ADC 샘플이 오래되었거나 무효인데 이전 정상값을 PI에 반복 입력하면 어떤 문제가 생기는가?

**풀이**

이전 전류를 현재 전류로 오인하면 오차·Park 각도·선행 보상의 시간 기준이 서로 어긋난다. 실제 전류가 바뀌어도 제어기는 변화를 감지하지 못하고 잘못된 전압을 계속 요청할 수 있다. 샘플 유효성과 timestamp를 제어 인터페이스에 포함하고, 무효 시 적분기 갱신과 PWM 요청을 명시된 안전 정책으로 전환하며 고장을 기록한다. 무효 샘플을 0 전류로 대체해 정상 데이터처럼 위장하지 않는다.

---

## 11. 구현 가능한 제어 태스크 의사코드

다음은 구조 설명용 의사코드이며 특정 MCU/SDK용 컴파일 가능한 코드가 아니다. 실제 코드 검토에서는 11장의 고정소수점 범위, 오버플로, 원자성, DMA 소유권 및 ISR 실행 예산을 적용한다.

~~~text
on_current_control_tick:
    sample = acquire_current_sample()
    if !sample.valid || sample.stale || sample.saturated:
        freeze_or_reset_integrators(per_fault_policy)
        request_defined_safe_output()
        latch_measurement_fault()
        record_timestamp_and_status()
        return

    theta = validated_electrical_angle_at_sample_aperture()
    idq = park(clarke(sample.ia, sample.ib, sample.ic), theta)

    refs = current_reference_supervisor()  # vector, phase peak/RMS, slew and thermal limits
    error_d = refs.id - idq.id
    error_q = refs.iq - idq.iq

    vd_pi = pi_d.proportional_plus_integral(error_d)
    vq_pi = pi_q.proportional_plus_integral(error_q)

    vd_ff = -omega_e * Lq_hat * idq.iq
    vq_ff =  omega_e * (Ld_hat * idq.id + psi_hat)

    vd_unsat = vd_pi + vd_ff
    vq_unsat = vq_pi + vq_ff

    v_limit = validated_bus_voltage_limit(vdc, modulation_policy)
    vdq_sat = vector_or_priority_limit(vd_unsat, vq_unsat, v_limit)
    duty = inverse_park_and_svpwm(vdq_sat, theta)
    v_applied_est = reconstruct_applied_voltage_from_final_pwm(
        duty, vdc, deadtime_model, device_drop_model, min_pulse_policy
    )
    pi_d.apply_anti_windup(v_applied_est.d - vd_unsat)
    pi_q.apply_anti_windup(v_applied_est.q - vq_unsat)
    if !pwm_shadow_deadline_available():
        latch_control_deadline_fault()
        request_defined_safe_output()
        return

    publish_pwm_shadow(duty)
    record_sample_to_apply_timestamp()
~~~

설계 시 주의사항:
- 안티 와인드업은 실제 구동기에 적용되는 전압과 일치하는 포화 잔차를 사용해야 한다.
- 무효 전류/각도/DC 링크 데이터에 대해 각각 별도의 고장 정책을 정의한다.
- 마감시간 검사는 PWM 레지스터 기록 이후가 아니라 shadow-load 마감 전에 수행해야 한다.
- request_defined_safe_output()의 구체 동작은 독립 하드웨어 차단(inhibit)/게이트 드라이버 안전 아키텍처와 함께 검토한다. 이 의사코드는 하드웨어 안전 기능을 입증하지 않는다.
- 파라미터는 실행 중 갱신할 때 범위, 버전, CRC, 필드 간 일관성 검증을 거친 뒤 원자적 스냅샷으로 전달한다.

## 12. Host/SIL 검증 전략

### 12.1 Host 결정론적 단위 시험

- 연속시간 플랜트 미분 방정식의 부호 시험
- d/q 축간 결합 보상의 부호·단위 시험
- 전진 오일러/후진 오일러/Tustin 기준 벡터(golden vector) 시험
- PI 초기화·활성화·동결·포화·안티 와인드업 차분식 시험
- 벡터 크기 조정 불변조건: $\|\mathbf v_{sat}\|\le V_{lim}$.
- 축 우선순위 불변조건: 우선 축은 스칼라 한계 안에 있고 나머지 축은 잔여 전압 원 안에 들어간다.
- 유한값/NaN/Inf/범위 검사 및 0 나눗셈·제곱근 입력 보호
- 전류 샘플 유효성, timestamp 단조 증가 및 오래된 샘플 거부
- 계수 버전 관리 및 원자적 파라미터 스냅샷
- 타깃이 고정소수점을 사용한다면 오버플로·포화·반올림 시험

### 12.2 SIL 모델 시험

SIL 플랜트에는 다음 모델을 포함해야 한다:
- d/q PMSM 전기 방정식, 기계 속도 궤적 및 전기각
- PWM/ZOH 및 샘플 취득부터 작동 적용까지의 지연
- 센서 이득/오프셋/잡음, 아날로그 필터 및 양자화
- 전압 한계 원, DC 링크 리플, deadtime/전압 강하 근사
- 파라미터 스윕 및 운전점 변화
- 전류/전압 제한 감독기 및 센서 무효 고장 경로

SIL은 모델 수준의 결과다. 실제 보드 기생 성분, 게이트 드라이버, ADC 핀 멀티플렉싱, 센서 CMTI, 열 성능, 물리적 전류 한계 또는 STO를 검증하지 않는다.

### 12.3 합격 기준 템플릿

| ID | 요구사항 | 시험/측정 지표 | 필요한 증거 |
|---|---|---|---|
| FOC-IL-001 | 승인된 파라미터 최악 조건에서 d/q 전류 루프 안정성 유지 | 이득/위상 여유, 유계 응답 | 모델 해시, 파라미터 집합, Bode 데이터 |
| FOC-IL-002 | 전류 계단 입력이 승인된 응답 범위를 따름 | 오버슈트, 정착 시간, 정상 상태 오차 | 시험 벡터와 파형 |
| FOC-IL-003 | 전압 명령이 검증된 변조 한계를 초과하지 않음 | $\|\mathbf v_{dq}\|\le V_{lim}$ | 속성 시험 및 최악 조건 기록 |
| FOC-IL-004 | 포화 중 적분 상태가 유계로 유지됨 | 적분 상태 최대값 및 복구 | 안티 와인드업 회귀 시험 |
| FOC-IL-005 | 무효 전류/각도/DC 링크 샘플을 유효 피드백으로 사용하지 않음 | 거부 및 안전 상태 전이 | 고장 주입 추적 기록 |
| FOC-IL-006 | 제어 출력이 PWM 갱신 마감시간을 만족함 | 최악 샘플 취득부터 shadow 기록까지의 시간 | 타깃 타이밍 캡처(Host 추정값 불가) |
| FOC-IL-007 | 파라미터 불일치에도 정의된 안정성 여유를 유지함 | 최악 조건 위상/이득 여유(PM/GM) | 스윕 보고서 |
| FOC-IL-008 | 파라미터 갱신 중 d/q 계수가 찢어진 혼합 상태로 노출되지 않음 | 이전 또는 신규 파라미터 집합만 원자적으로 관측 | 동시성 시험 |
| FOC-IL-009 | PWM 섹터·듀티·센서 창에 따라 전류 재구성 관측 가능성을 판정함 | 유효 샘플 창, 측정 행렬 rank, sample age/skew | 섹터별 Host/SIL 속성 시험 |
| FOC-IL-010 | 전류 지령이 peak/RMS·센서·모터·열·전압 한계를 초과하지 않음 | 벡터 크기, 상전류 피크/RMS, slew 및 derating | 지령 감독기 경계 시험 |
| FOC-IL-011 | deadtime·소자 강하·최소 펄스 전압 보상이 부호·크기 제한을 만족함 | 상별 오차 부호, 공통모드 제거, 실제 적용 전압 잔차 | 모델/변조기 Host 시험 |
| FOC-IL-012 | 하드웨어 trip 이후 comparator deassert만으로 PWM이 자동 재활성화되지 않음 | host disable, fault latch, supervised re-arm 상태 전이 | 회로 기반 논리 검토 및 별도 승인 시험 계획 |

실제 합격 수치(최소 PM/GM, 최대 오버슈트, 정착 시간, 전류 추종 오차, 허용 포화 지속 시간, WCET 마감시간)는 시스템 요구사항과 증거가 확정되기 전까지 TBD다.

## 13. 고장 주입 행렬(Fault injection matrix)

| ID | 주입 조건 | 기대 감지/응답 | 증거 |
|---|---|---|---|
| FI16-01 | $R_s$ 저/고 불일치 | 이득/응답 편차 제한 여부; 진단 스윕 | 최악 조건 기록 |
| FI16-02 | $L_d$ ± 범위 변화 | d축 플랜트/결합 잔차가 제한되는지 확인 | Bode/계단 응답 스윕 |
| FI16-03 | $L_q$ ± 범위 변화 | q축 플랜트/결합 잔차가 제한되는지 확인 | Bode/계단 응답 스윕 |
| FI16-04 | $\psi_f$ 불일치 | q축 선행 보상 잔차가 제한되는지 확인 | 전압 잔차 추적 기록 |
| FI16-05 | DC 링크 전압 강하 | 동적 벡터 한계가 검증된 Vdc를 따르는지 확인 | 포화 속성 기록 |
| FI16-06 | DC 링크 전압 샘플 오래됨/무효 | 오래된 전압값을 거부하고 정의된 정책으로 진입 | 상태 추적 기록 |
| FI16-07 | $\omega_e$ 부호 반전 | 선행 보상 부호 타당성 검사로 불일치 감지 | 부호 시험 |
| FI16-08 | d/q 전류 극성 반전 | 부호/토크 타당성 고장 감지 | 좌표 변환 회귀 시험 |
| FI16-09 | 전류 ADC 오래된 샘플 | 샘플 거부; 잘못된 PI 갱신 방지 | timestamp 추적 기록 |
| FI16-10 | 전류 샘플 포화 | 무효로 표시; 정상 제어 갱신 금지 | 상태 추적 기록 |
| FI16-11 | 각도 timestamp 이동 | 위상 오차와 응답 영향이 제한되거나 감지됨 | 지연 스윕 |
| FI16-12 | 연산 지연 + PWM shadow-load 1회 누락 | 마감시간 고장 및 정의된 차단 요청 | 타이밍 추적 기록 |
| FI16-13 | PI 출력 지속 포화 | 안티 와인드업으로 적분 상태의 무한 증가 방지 | 적분 상태 그래프 |
| FI16-14 | 적분값이 0이 아닌 상태에서 모드 전환 | 무충격 전환/초기화 정책 적용 | 상태 전이 시험 |
| FI16-15 | 파라미터 또는 피드백의 NaN/Inf | 제어 연산 전에 거부 | Host 단위 시험 |
| FI16-16 | 제어 tick 중 계수 갱신 | 이전 또는 신규 파라미터 집합만 원자적으로 관측 | 동시성 시험 |
| FI16-17 | 양자화/고정소수점 계수 오버플로 | 범위 보호 및 포화 진단 | 정적/속성 시험 |
| FI16-18 | 루프 교차 주파수 부근 센서 잡음 | 잡음 이득/응답이 요구사항 범위 내 유지 | 스펙트럼/SIL 결과 |
| FI16-19 | 고온 $R_s$, 낮은 $L$, 최대 지연의 동시 조건 | 강인성 여유 유지 또는 성능 저감 | 최악 조건 보고서 |
| FI16-20 | 낮은 DC 링크 전압, 고속, 최대 토크 지령 | 전압 포화 감독기가 전류 지령 제한 | 포화 지속 시간 기록 |
| FI16-21 | PWM 섹터/듀티에서 유효 전류 샘플 창 소실 | 해당 tick의 재구성 거부, PI 정상 갱신 금지 | 섹터별 valid-mask/rank 기록 |
| FI16-22 | 단일 션트 두 측정 벡터의 rank 저하/중복 | 전류 벡터 관측 불가 처리 | 재구성 행렬 속성 시험 |
| FI16-23 | 영전류 부근 deadtime 보상 부호 chatter | 보상 블렌딩/동결 및 전압 제한 | 전류 부호 경계 sweep |
| FI16-24 | 전류 지령이 센서 full-scale 또는 열 derating 초과 | 감독기에서 제한/거부, PI에 비현실 지령 전달 금지 | 경계·slew 회귀 시험 |
| FI16-25 | OCP comparator deassert, host enable은 계속 asserted | 자동 PWM 재활성화 금지; host disable과 명시 재무장 필요 | SENS007 논리 상태 추적 |

Host/SIL 고장 주입만으로 실제 OCP, 게이트 차단, STO, EMC 내성 또는 인버터의 물리 동작이 입증되지는 않는다.

## 14. AEL-002 설계 입력 — 모든 항목 미확정

| 파라미터/결정 | 현재 상태 | 필요한 증거 |
|---|---|---|
| 모터 정확한 모델과 권선 결선 | TBD | 명판 및 제조사 데이터시트 |
| $R_s$와 측정 온도 | TBD | 정확한 데이터시트 또는 승인된 식별 보고서 |
| $L_d,L_q$와 포화 의존성 | TBD | 제조사 자료 또는 범위가 정의된 식별 결과 |
| $\psi_f$, 극쌍 수, 전기각 규약 | TBD | 모터 자료 및 검증된 피드백 정렬 |
| 연속/피크 상전류 운전 범위 | TBD | 모터 + 인버터 + 열/시스템 요구사항 |
| DC 링크 최소/공칭/최대 전압 및 회생 범위 | TBD | 전원 및 전력단 요구사항 |
| PWM 주파수, 반송파 및 shadow-load 이벤트 | TBD | 정확한 MCU/SDK/보드 구성 |
| ADC 샘플 취득 시점, 센서/필터 지연, DMA/ISR 타이밍 | TBD | 10/15장의 타깃 증거 |
| 샘플 취득부터 작동 적용까지의 지연 분포 | TBD | 최악 부하에서의 타이밍 캡처 |
| SVPWM 구현 및 전압 여유 | TBD | 정확한 변조 구현 |
| 전류 PI 이산화 방식과 이득 | TBD | 승인된 설계 계산 및 Host/SIL 증거 |
| 안티 와인드업/초기화/무효 샘플 정책 | TBD | 시스템 상태/고장 요구사항 |
| 고정/부동소수점 형식과 컴파일러 동작 | TBD | 정확한 타깃 컴파일러/ABI/빌드 |
| 최소 위상/이득 여유 및 응답 한계 | TBD | 시스템 요구사항/위험 분석 |
| 안전 기능 및 독립 차단 경로 | TBD | 별도 안전 아키텍처 및 해당 적합성 평가 |

## 15. 기술 주장과 출처의 적용 범위

- Imperix TN111/TN106/TN105/PN142는 전문 응용·기술 노트다. 일반적인 PMSM 방정식, RL 플랜트 근사, 축간 결합 보상, 크기 최적법 예제, 이산 PI 대안 및 타이밍 분해를 뒷받침한다. 규범 표준은 아니며 각 문서의 제어 하드웨어와 구현 가정을 사용하므로 AEL-002에 그대로 적용할 수 없다.
- MathWorks R2026b PMSM Current Controller 문서는 후진 오일러 PI, 선행 보상, 전압 포화 및 안티 와인드업의 독립 구현 참고 자료다. 수치 이득을 비교하기 전에 해당 블록의 가정과 신호 규약을 확인해야 한다.
- TI C2000 Software Guide는 MC SDK에 센서 기반 FOC, 여러 전류 센싱 기법 및 Fast Current Loop 예제가 포함되어 있다고 설명한다. BOOSTXL-3PHGANINV의 3개 INA240 인라인 션트 채널은 보드 문서상 구조이며 타깃 ADC 동시 샘플링/trigger route는 별도 확인 대상이다.
- TI SPRACT7은 단일 DC-link 션트의 두 active-vector 샘플, 최소 유효 벡터 폭 및 duty/phase-shift PWM compensation을 다룬다. 이는 single-shunt reconstruction에 한정되며 3-shunt inline ADC timing을 대신하지 않는다.
- TI TIDA-00778은 1/2/3-shunt FOC의 짧은 active-vector 구간 센서 정착과 과전류 응답을 다룬다. 성능 수치는 해당 보드/회로/시험 조건의 결과이며 AEL-002 목표가 아니다.
- TI SPRAD12A의 ePWM CBC/OST는 일반 trip mechanism 설명이다. SENS007 OCP는 comparator/OR/U12/U4 OE 조합형 PWM-buffer inhibit이며 MCU-visible latch/TZ route가 확인된 것은 아니다. 이 자료는 AEL-002의 F280039C 구성을 인증하지 않으며 이 프로젝트의 PI 이득을 지정하지도 않는다.
- 2025년 Energies 논문은 파라미터·지연 식별과 주파수 스윕 튜닝 방법 및 실험 결과를 보고한다. 명목 파라미터를 그대로 신뢰하지 말고 모델과 지연을 검증해야 한다는 근거로 활용할 수 있지만, 제안된 방법이 모든 시스템에 통하는 보편적 보장은 아니다.
- IEC 61800-5-1:2022(2025-12 정정본)는 전기·열·에너지 및 관련 드라이브 시스템 위험을 다룬다. IEC 61800-5-2:2016+AMD1:2026은 안전 관련 PDS의 기능 안전을 다룬다. 이 표준들은 이 장의 PI 이득 공식을 제공하지 않는다. 공개 카탈로그의 적용 범위 설명은 조항별 적합성 평가를 대신하지 않는다.
- 이 교육용 장만으로 AEL-002 설계 확정, 안전 적합성, STO 인증 또는 물리적 검증이 성립하는 것은 아니다.

### 이 장에서 사용한 참고 자료
1. imperix, TN111, *Field oriented control (FOC) of permanent magnet synchronous machine (PMSM)*, 게시일 2021-03-23; 온라인 방정식 (1)~(7), “Plant model” 및 “Field oriented control implementation” 절: https://imperix.com/doc/implementation/field-oriented-control-of-pmsm
2. imperix, TN106, *Vector current control*, 게시일 2021-03-23, 갱신일 2023-01-19; 방정식 (1)~(5), “System-level modeling” 및 “Tuning and performance evaluation” 절: https://imperix.com/doc/implementation/vector-current-control
3. imperix, TN105, *Discrete PI controller implementation*, 게시일 2023-05-04, 갱신일 2025-06-15; 방정식 (1)~(12), “Digital implementation”, “PI controller tuning strategies” 및 “Integrator wind-up and anti-windup methods” 절: https://imperix.com/doc/implementation/pi-controller
4. imperix, PN142, *Discrete control delay identification*, 게시일 2021-03-29, 갱신일 2026-05-01; 지연 정의 및 단일/이중 갱신률 예제: https://imperix.com/doc/help/discrete-control-delay
5. MathWorks, *PMSM Current Controller*, Simscape Electrical R2026b; 방정식 및 “Voltage Saturation”, “Integral Anti-Windup”, “Assumptions and Limitations” 절: https://www.mathworks.com/help/simscape-electrical/ref/pmsmcurrentcontroller.html
6. Texas Instruments, *C2000 Motor Control Software Guide*, 온라인 버전 1.5; “Sensored FOC solutions” 및 표 3: https://software-dl.ti.com/C2000/docs/software_guide/mcsdk.html
7. Lan, Yang and Shang, “Design of a High-Performance Current Controller for Permanent Magnet Synchronous Motors via Multi-Frequency Sweep Adjustment”, Energies 2025, 18(16), 4306, DOI 10.3390/en18164306; §§1, 2.3, 3.1~3.2 및 방정식 (6)~(12): https://www.mdpi.com/1996-1073/18/16/4306
8. IEC 61800-5-1:2022, Edition 3.0, 2025-12 정정본, 공식 발행 범위: https://webstore.iec.ch/en/publication/62103
9. IEC 61800-5-2:2016+AMD1:2026 CSV, Edition 2.1, 발행일 2026-10-30, 공식 발행 범위: https://webstore.iec.ch/en/publication/117563
10. Texas Instruments, *Sensorless-FOC for PMSM With Single DC-Link Shunt*, SPRACT7 (2020-08): https://www.ti.com/lit/an/spract7/spract7.pdf
11. Texas Instruments, *Current Sensing With <1-µs Settling for 1-, 2- & 3-Shunt FOC in 3-Phase Inverter Reference Design*, TIDA-00778: https://www.ti.com/tool/TIDA-00778
12. Texas Instruments, *Cost Optimized, <1% Accurate Current Sensing and Protection for 3-Phase Inverter*, TIDA-010023: https://www.ti.com/tool/TIDA-010023
13. Texas Instruments, *BOOSTXL-3PhGaNInv Evaluation Module User Guide*, SLUUBP1A Rev. A: https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf
14. Texas Instruments, *BOOSTXL-3PhGaNInv Schematic*, SENS007 Rev. A: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
15. Texas Instruments, *ePWM Developer's Guide*, SPRAD12A Rev. A: https://www.ti.com/lit/an/sprad12a/sprad12a.pdf


## 16. 장 완료 기준

- [ ] PMSM d/q 방정식과 부호 규약을 처음부터 다시 유도할 수 있다.
- [ ] 플랜트 방정식으로 축간 결합 선행 보상 항의 부호를 검산할 수 있다.
- [ ] 연속시간 PI 이득과 단위를 유도할 수 있다.
- [ ] 전진 오일러·후진 오일러·Tustin 차분식을 서로 다른 상태 갱신 규칙으로 구분해 구현할 수 있다.
- [ ] 검증된 DC 링크 전압으로 전압 벡터 한계와 축 우선순위를 계산할 수 있다.
- [ ] 안티 와인드업과 적분기 초기화/동결의 동작 의미가 명시되어 있다.
- [ ] 센서/ADC/연산/PWM 지연을 중복 합산 없이 분해할 수 있다.
- [ ] 순수 지연의 위상 기여와 실제 루프 여유를 구분할 수 있다.
- [ ] $R_s,L_d,L_q,\psi_f,V_{dc},T_d$ 최악 조건 스윕을 정의할 수 있다.
- [ ] Host/SIL/고장 주입 시험의 증거 범위와 한계를 설명할 수 있다.
- [ ] AEL-002 미확정 값은 TBD로 유지하고 **NO STACK / NO POWER** 제한을 준수한다.
- [ ] 3-shunt/2-shunt/single-DC-link current reconstruction의 관측 조건과 무효 샘플 정책을 구분한다.
- [ ] PWM deadtime·device-drop·minimum-pulse 전압 오차의 부호/크기와 중복 보상 방지를 검증한다.
- [ ] 전류 지령의 phase peak/RMS, dq 벡터, slew, thermal 및 voltage feasibility 한계를 분리한다.
- [ ] 하드웨어 comparator/inhibit, MCU Trip Zone, software FAULT_LATCH 및 supervised re-arm을 서로 다른 경로로 설명한다.

**현재 판정:** 16장은 이론·가상 계산·검증 설계 자료다. 실제 AEL-002 모터 파라미터, 전류 한계, PWM/ADC 타이밍, 타깃 PI 계수, 제어기 안정성 여유, 펌웨어 빌드, SIL/HIL, 모터 시험 또는 하드웨어 안전 검증을 수행했다고 주장하지 않는다.

**다음 장 연결:** 17장은 속도/위치 외부 루프, 궤적·지령 형상화, 토크/전류 제한 및 명령 중재를 다루며, 이 장의 전류 루프 계약 위에 캐스케이드 제어를 구축한다. 실제 관성, 토크/전류 범위, 엔코더 한계와 각 루프 주기는 계속 TBD로 둔다.

**안전 상태: NO STACK / NO POWER.**



## 2026-12-07 — CTRL-03 implementation traceability boundary

The current native CTRL-03 sheet contains package-mapped candidate channels: three shunt + AMC1300B DWV-8 + OPA320 DBV-5 phase-current chains and one AMC1311B DWV-8 + OPA320 DBV-5 VBUS channel. This is a schematic pin-map capture, not a verified ADC transfer function. The 5-mΩ shunt placeholders, matched difference-amplifier resistor values, 1.65-V bias net, ADC acquisition/filter values, current range, amplifier settling under PWM common-mode transients and DC-link divider remain assumptions/TBD. Chapter 16 equations and loop-tuning exercises are therefore theoretical/model-derived; no physical phase-current signal, ADC calibration, motor parameter or current-loop stability measurement exists. **NO STACK / NO POWER**.

## 2026-12-07 — CTRL-03 AFE pole and acquisition timing dependency

The current CTRL-03 sheet's 100 Ω / 1 nF ADC placeholders imply an ideal single-pole estimate of 1.592 MHz (ignoring OPA output impedance and the ADC sampled-data network). The separate initial 100–200 kHz anti-alias assumption corresponds to an RC product 8–16 times larger. This mismatch is recorded, not silently corrected.

At the design note's 16-kHz PWM assumption, the ideal single-pole phase at 16 kHz would be about −0.576° for 1.592 MHz, versus −9.09° at 100 kHz and −4.57° at 200 kHz. The corresponding low-frequency group-delay estimates are approximately 0.100 µs, 1.592 µs and 0.796 µs respectively. These are first-order illustrations, not measured AFE delay and not the complete FOC sample-to-actuation delay.

F28003x SPRSP61C Rev.C specifies a 75-ns minimum acquisition window only for source impedance ≤50 Ω; the present 100-Ω series placeholder does not meet that stated condition. The actual acquisition window must include the full OPA output impedance/bandwidth, external R/C, ADC R_ON/C_H/C_P, channel-to-channel step, ACQPS/ADCCLK and PWM quiet-window constraints. Do not claim 75-ns acquisition or close the phase-delay budget until that model is complete. See projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md.

No ADC or PWM configuration is released; channel mapping, bias, RC, reference mode and timing remain TBD. **NO STACK / NO POWER**.


## 2026-12-07 — 센서 ratio mismatch가 FOC 전류 오차로 들어오는 경로

FOC 전류 루프의 PI gain을 정교하게 계산해도 ADC 앞단에서 공통모드 전압이 차동 오차로 변환되면 실제 id/iq feedback에는 offset과 scale error가 들어간다. 네 저항 차동 증폭기의 ratio mismatch는 AMC1300B 출력 공통모드를 출력 오차로 변환할 수 있다. 이 오차는 Clarke/Park 변환 뒤에도 사라지지 않으며, 전류 offset과 토크 추정 오차에 영향을 줄 수 있다.

현재 10 kΩ/6.98 kΩ 네트워크의 독립 ±1% resistor tolerance를 가정한 worst-corner 예시는 약 0.863 A shunt-equivalent offset(5 mΩ assumed)이다. 이 숫자는 부품 선택 결과가 아니고, 실제 shunt MPN, resistor ratio tracking, temperature, AMC gain/offset, ADC calibration을 포함하지 않는다. 따라서 실제 전류 센서 체인에서 확보한 오차 예산 없이 PI current-loop stability나 torque accuracy를 검증했다고 주장하지 않는다.

ADC S+H settling, sample timestamp, PWM quiet-window, channel skew 및 analog filter phase delay를 함께 모델링해야 한다. 자세한 식과 corner table은 AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md를 기준으로 한다.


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
