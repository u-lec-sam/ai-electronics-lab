# 17장 — 서보 속도·위치 상위 루프와 모션 레퍼런스 아키텍처

> **안전·범위:** 이 장의 숫자는 모두 계산법을 설명하는 가상 예제다. AEL-002의 실제 모터·부하·전원·엔코더·열 한계·제어 주기는 확인되지 않았다. 실제 설정값이나 구동 절차로 복사하지 않는다. **NO STACK / NO POWER**.

## 학습 목표

이 장을 마치면 다음을 할 수 있어야 한다.

1. 모터와 부하의 회전 동역학을 관성·점성/쿨롱 마찰·외란 토크로 모델링한다.
2. 토크상수와 Chapter 16 전류 루프를 연결해 속도 PI의 입출력 단위와 설계식을 유도한다.
3. 위치 P/PI 루프가 속도 또는 토크 명령을 만드는 원리를 설명하고, 중첩 루프의 대역폭·샘플링·지연을 분리한다.
4. 속도/토크 포화와 anti-windup, 가속도·jerk 제한 궤적, feed-forward와 setpoint 연속성을 설계한다.
5. 전류·전압·속도·열·회생에너지 제약을 하나의 운전 가능 영역으로 연결한다.
6. 명령 출처·모드 전환·fault latch·재무장 규칙을 정의하고 host/SIL 검증 케이스를 작성한다.

## 1. 큰 그림 — 빠른 루프 위에 느린 루프를 얹는다

서보는 “전류를 맞추는 작은 제어기” 하나만으로 위치를 제어하지 않는다. 안쪽 전류 루프가 토크를 만들고, 그 바깥 속도 루프가 회전 속도를 맞추며, 가장 바깥 위치 루프가 목표 위치를 따라가도록 속도 목표를 만든다.

| 계층 | 입력 오차 | 출력 명령 | 주된 물리 목적 |
|---|---|---|---|
| 위치 | 위치 오차 \(\theta^*-\theta\) [rad] | 속도 명령 \(\omega^*\) [rad/s] | 목표 위치 접근 |
| 속도 | 속도 오차 \(\omega^*-\omega\) [rad/s] | 토크 명령 \(T^*\) [N·m] 또는 \(i_q^*\) [A] | 관성·마찰·부하 외란 극복 |
| 전류(Chapter 16) | \(i_{dq}^*-i_{dq}\) [A] | 전압 벡터 [V] | 토크 전류 추종 |
| 변조/전력단 | 전압 명령 | PWM 게이트 신호 | 모터에 전력 전달 |

이 구조를 **cascade control(종속/캐스케이드 제어)**이라고 한다. ABB AN00250 Rev A의 p.16–17은 위치→속도→전류 명령 흐름과 토크 모드에서 속도 루프를 우회하는 구성을 설명한다. TI TIDM-02007 설계 가이드의 §2.4.1도 current loop가 안쪽에 있고 외부 speed/position loop의 성능을 제한하므로 안쪽 루프가 충분히 빨라야 한다고 설명한다. 두 문서는 각자 다른 드라이브 구현의 설명이지 AEL의 설정값은 아니다.

**핵심:** 내부 루프가 느리거나 포화되어 있으면 외부 루프의 이득만 올려서는 해결되지 않는다. 오히려 외부 적분기가 토크를 계속 요구해 포화와 진동을 키울 수 있다.

## 2. 기계 플랜트 — 토크가 속도와 위치로 바뀐다

### 2.1 기호와 부호

- \(\theta_m\): 모터 기계각 [rad]
- \(\omega_m=\dot\theta_m\): 모터 기계 각속도 [rad/s]
- \(\alpha_m=\dot\omega_m\): 각가속도 [rad/s²]
- \(J_\Sigma\): 모터 축으로 환산한 전체 관성 [kg·m²]
- \(B\): 점성 마찰 계수 [N·m·s/rad]
- \(T_e\): 모터 전자기 토크 [N·m]
- \(T_L\): 부하/외란 토크 [N·m], 여기서는 모터 운동을 방해하는 방향을 양(+)으로 둔다.
- \(T_c\): 쿨롱 마찰 크기 [N·m]

운동 중 부호를 단순화하면,

\[
J_\Sigma\dot\omega_m =
T_e-T_L-B\omega_m-T_c\,\operatorname{sgn}(\omega_m)
\]

이며,

\[
\dot\theta_m=\omega_m
\]

이다. 정지점에서는 \(\operatorname{sgn}(0)\) 모델이 정지마찰을 표현하지 못한다. 실제 모델은 stick-slip, 속도 의존 마찰, 기어 효율·백래시·탄성, 중력 부하 등을 별도로 다룰 수 있다.

외란과 마찰을 잠시 선형화하거나 동작점 주변에서 무시하면,

\[
\frac{\Omega(s)}{T_e(s)}=\frac{1}{J_\Sigma s+B},
\qquad
\frac{\Theta(s)}{T_e(s)}=\frac{1}{s(J_\Sigma s+B)}
\]

이다. 첫 식은 토크에서 속도까지 1차 플랜트, 두 번째는 속도 적분을 추가한 위치 플랜트다. \(B=0\)이면 속도 플랜트는 적분기 \(1/(Js)\)가 된다.

MIT OCW 2.003, *Modeling Dynamics and Control I*, Problem 16.19 “Servo Position Control” (2005 archive, p.174)은 관성 \(J\), 베어링 점성 \(b\), 모터 토크 및 외란 토크를 가진 기본 위치 서보 모델을 제시한다. Chapter 06의 \(J\alpha=T\)와 부하 관성 환산식이 여기의 출발점이다.

### 2.2 감속기·볼스크루 부하 환산

감속비를 \(N=\omega_m/\omega_L\)로 정의하면 이상 기어에서,

\[
J_{L,\mathrm{ref}}=\frac{J_L}{N^2},\qquad
T_{L,\mathrm{ref}}=\frac{T_L}{N}
\]

이다. 모터 축에서 보는 관성은 모터·기어 입력 관성·환산 부하 관성의 합이다. 실제 감속기 손실, 방향별 효율, 백래시, 탄성, 벨트/커플링 공진을 추가해야 한다. 볼스크루 리드가 \(\ell\) [m/rev]이면 선형 질량 \(m\)의 이상 환산 관성은 \(J_\mathrm{lin}=m(\ell/2\pi)^2\)이다.

### 2.3 토크상수와 전류 루프 연결

Chapter 08의 PMSM 토크식은 Park/전류 정규화에 따라,

\[
T_e=\frac{3}{2}p\{\psi_f i_q+(L_d-L_q)i_di_q\}
\]

형태다. \(p\)는 극쌍수, \(\psi_f\)는 PM 자속 쇄교, \(L_d,L_q\)는 d/q 인덕턴스다. SPMSM에서 \(i_d\approx0\)이면,

\[
T_e\approx K_t i_q,\qquad K_t=\frac{3}{2}p\psi_f
\]

로 단순화할 수 있다. 단, 이 \(K_t\) 수치는 peak/phase current를 쓰는 해당 변환 규약에 종속된다. 제조사 데이터시트의 \(K_t\)가 Arms, peak current, line current, RMS 토크상수 중 무엇을 기준으로 했는지 확인하지 않고 숫자를 혼용하면 안 된다. IPMSM은 reluctance torque 항이 남으므로 \(T=K_t i_q\) 단일 상수 근사가 운전점 전체에서 정확하지 않을 수 있다.

이 장에서는 실제 모터의 토크상수를 이미 정의·검증된 \(K_t\,[N\,m/A]\)로 입력한다고 가정한다. 그 전류 기준은 데이터시트와 Chapter 08의 Park scaling에 맞춰 명시해야 한다.

## 3. 속도 루프 — 속도 오차를 토크로 바꾼다

### 3.1 PI 구조와 단위

속도 오차는 \(e_\omega=\omega^*-\omega\) [rad/s]다. 병렬 PI를,

\[
T_u=K_{p\omega}e_\omega+x_\omega+T_{ff}
\]
\[
\dot x_\omega=K_{i\omega}e_\omega
\]

로 정의한다. 여기서 \(T_u\)는 제한 전 토크 요청 [N·m], \(x_\omega\)는 적분기 상태 [N·m], \(T_{ff}\)는 feed-forward 토크 [N·m]다.

따라서,

\[
[K_{p\omega}]=\frac{N\,m}{rad/s}=N\,m\,s/rad,
\qquad
[K_{i\omega}]=\frac{N\,m}{rad}
\]

이다. 라디안은 차원상 무차원이지만 공학적 의미를 위해 단위 표기에는 남긴다. 토크 대신 \(i_q^*\)를 출력하면 두 이득을 \(K_t\)로 나눈다.

### 3.2 이상적인 속도 PI 설계식 유도

전류 루프가 충분히 빨라 토크 명령을 이상적으로 추종한다고 보고, 외란을 0으로 두면,

\[
J_\Sigma s\Omega+B\Omega=K_t I_q
\]

이다. \(I_q=(K_{p\omega}+K_{i\omega}/s)(\Omega^*-\Omega)\)를 대입하면 폐루프 특성식은,

\[
J_\Sigma s^2+(B+K_tK_{p\omega})s+K_tK_{i\omega}=0
\]

가 된다. 목표 2차 특성식 \(s^2+2\zeta\omega_n s+\omega_n^2\)와 계수를 맞추면,

\[
K_{p\omega}=\frac{2\zeta\omega_nJ_\Sigma-B}{K_t},
\qquad
K_{i\omega}=\frac{J_\Sigma\omega_n^2}{K_t}
\]

이다. 이 식은 **초기 분석값**이다. 전류 루프 지연/대역폭, 속도 추정 필터, 샘플·계산·출력 지연, 토크 포화, 공진, 마찰 비선형성을 포함한 실제 안정도 보증식은 아니다. \(2\zeta\omega_nJ-B\le0\)이면 이 단순한 양의 비례 이득 설계가 성립하지 않으므로 모델·목표 대역폭·구조를 다시 검토한다.

### 3.3 Feed-forward

기계 모델에서 요구 토크를 미리 계산하면,

\[
T_{ff}=\hat J_\Sigma\alpha^*+\hat B\omega^*
+\hat T_c\,\operatorname{sgn}(\omega^*)+\hat T_L
\]

이다. 가속도 feed-forward는 관성 토크를, 점성/쿨롱 보상은 알려진 마찰을, 부하 추정 항은 예측 가능한 외란을 보상한다. 추정 오차가 있으면 feedback PI가 잔차를 보정한다. \(\hat T_L\)을 실제 외부 토크 센서 없이 정확히 안다고 가정해서는 안 된다. 잘못된 feed-forward는 오히려 토크 충격을 만든다.

## 4. 위치 루프 — 위치 오차를 속도 목표로 바꾼다

### 4.1 가장 단순하고 흔한 구조: P 위치 제어기

\[
e_\theta=\theta^*-\theta
\]
\[
\omega^*_u=\omega_{ff}+K_{p\theta}e_\theta
\]

이다. \(K_{p\theta}\)의 단위는 \((rad/s)/rad=s^{-1}\)이다. 제한 후 속도 명령은,

\[
\omega^*=\operatorname{sat}(\omega^*_u,-\omega_{max},+\omega_{max})
\]

로 정의한다. 위치 P 자체는 위치 오차에 비례한 속도 명령만 만든다. 그러나 속도 PI의 적분 상태는 정지 상태에서도 외란 토크를 상쇄하는 일정 토크 바이어스를 유지할 수 있으므로, 정상적인 비포화 조건에서는 위치 오차를 반드시 남기는 구조가 아니다. 속도 적분기가 포화되거나 부하/마찰 모델·센서가 유효하지 않으면 이 설명은 성립하지 않는다.

속도 루프가 이상적인 1차 추종기 \(G_v(s)=\omega_v/(s+\omega_v)\)라고 근사하면, 위치 P 루프의 특성은 \(s^2+\omega_v s+\omega_vK_{p\theta}\)에 비례한다. 따라서 위치 이득을 무작정 올리면 속도 루프의 유한 대역폭과 기계 공진을 자극한다.

### 4.2 위치 PI/PID는 언제 필요한가?

위치 PI는 반복되는 정적 오차를 제거할 수 있지만, 속도 루프의 적분기와 함께 두 개의 적분 상태가 생긴다. 포화·모드 전환·센서 이상에서 windup과 복구 지연이 커질 수 있다. 먼저 위치 P + 속도 PI + 가속도/속도 feed-forward로 시작해 요구사항을 확인한다. 위치 적분이 실제로 필요한 이유가 검증된 경우에만 추가하고 별도 anti-windup 및 상태 초기화 규칙을 둔다.

위치 D는 속도 피드백을 통해 구현할 수 있지만 엔코더 차분 노이즈를 증폭한다. 속도 추정 필터 지연과 함께 설계한다. “PID가 PI보다 항상 좋다”는 규칙은 없다.

### 4.3 명령 모드별 루프 경로

- **Torque mode:** \(T^*\) 또는 \(i_q^*\) → 전류 루프. 속도/위치 루프는 명령 경로에서 제외.
- **Velocity mode:** \(\omega^*\) → 속도 PI → 토크/전류 → 전류 루프. 위치 루프 제외.
- **Position mode:** \(\theta^*\) → 궤적 생성기 → 위치 루프 → 속도 루프 → 전류 루프.

ABB AN00250 Rev A p.16–17은 velocity 모드에서 위치 루프가 빠지고 torque 모드에서 속도 루프도 빠지는 구성을 명시한다. 이는 모드 전환 시 이전 모드의 적분기와 trajectory generator를 어떻게 처리할지 정의해야 한다는 뜻이다.

## 5. 캐스케이드 대역폭과 실시간 주기

### 5.1 대역폭 분리

내부 루프는 외부 루프보다 빨라야 한다. TI TIDM-02007 §2.4.1은 전류 루프가 외부 speed/position loop보다 일반적으로 3배를 넘는 대역폭을 갖도록 설명한다. ABB AN00250 Rev A p.25는 예시 드라이브의 speed/position 대역폭 계산과 관성 불일치·백래시·낮은 엔코더 분해능에서 대역폭을 낮추는 조건을 설명한다. 이 수치들은 특정 제품/구조의 참고이지 보편적 안전 규칙은 아니다.

AEL 초기 분석에서는 인접 루프 간 **최소 3–5배 정도의 분리**를 검토 시작점으로 둘 수 있으나, 실제 허용치는 전체 open-loop Bode/phase margin, 샘플링·지연, 기계 공진, 센서 잡음으로 결정한다. 전류 루프가 1 kHz라고 해서 속도 루프 333 Hz가 자동으로 안전한 것은 아니다. 엔코더 속도 추정, 필터와 부하 공진이 먼저 제한할 수 있다.

### 5.2 샘플 주기와 주파수의 구분

- \(T_i,T_v,T_p\): 전류·속도·위치 태스크 주기 [s]
- \(f_{s,x}=1/T_x\): 각 태스크 샘플링 주파수 [Hz]
- \(f_{bw,x}\): 폐루프/개루프에서 정의한 제어 대역폭 [Hz]

샘플링 주파수는 제어 대역폭과 같은 값이 아니다. 태스크 주기는 목표 crossover보다 충분히 빨라야 하고, ZOH·연산·통신·필터 지연이 위상 여유를 소모한다. 정확한 허용 비율은 이산 플랜트와 지연을 포함해 확인한다. Chapter 10/13/16의 timestamp, WCET, ADC-to-PWM 지연 예산을 이어서 사용한다.

### 5.3 속도 추정 지연

엔코더 위치 차분으로 속도를 계산하면,

\[
\hat\omega[k]=\frac{\theta[k]-\theta[k-1]}{T_v}
\]

이다. 저속에서는 카운트 양자화가 크게 보이고, 짧은 시간 창은 잡음이 커지며 긴 창은 지연이 커진다. M/T 방식, capture timestamp, interpolation 및 필터 선택은 Chapter 09의 추정 구조와 일치시킨다. 필터의 group delay를 속도 루프의 \(T_d\) 예산에 포함한다.

### 5.4 주기 예산 계약

각 태스크는 실행 시각, 입력 sample age, 계산 완료 deadline, 출력 적용 시각을 기록한다. 위치/속도 태스크가 deadline을 놓쳤을 때 오래된 명령을 여러 번 재생하지 않는다. 최신 유효 setpoint를 보존하거나 제한된 hold 정책을 쓰고, 반복 deadline miss는 별도 fault/derate 정책으로 전환한다. 실제 \(T_i,T_v,T_p\), priority, WCET, jitter는 MCU/SDK/빌드/부하 측정 전까지 **TBD**다.

## 6. 포화와 anti-windup — 명령이 불가능할 때 적분을 멈춘다

### 6.1 포화는 한 종류가 아니다

속도 루프의 토크 요청은 다음 제한의 교집합을 통과한다.

1. 모터·전력단 peak/continuous current와 허용 시간
2. 속도에 따른 voltage/back-EMF feasibility
3. 모터/드라이버/션트/커넥터/냉각의 열·duty envelope
4. DC bus over/undervoltage 및 회생 흡수 한계
5. 기계적 속도·토크·가속도·jerk·travel limit
6. 상위 안전·운영 정책의 torque/speed envelope

따라서 \(T_{lim}\)은 단순 상수일 필요가 없다. 운전점·온도·속도·DC bus·시간에 따라 바뀌는 함수/lookup/상태가 될 수 있다. 실제 envelope가 정의되지 않은 동안에는 모션 명령을 구동 허가로 바꾸지 않는다.

### 6.2 토크 제한과 back-calculation

속도 PI의 제한 전 요청을,

\[
T_u=K_pe_\omega+x+T_{ff}
\]

로 놓고 실제 적용 가능한 토크를 \(T_a=\operatorname{sat}(T_u,T_{min},T_{max})\)라 하면,

\[
\dot x=K_ie_\omega+K_{aw}(T_a-T_u)
\]

를 사용할 수 있다. \(K_{aw}=1/T_t\)의 단위는 s\(^{-1}\)이고 \(T_t\)는 tracking time constant다. 반드시 **feed-forward를 포함한 전체 제한 전 요청**과 **최종 torque limiter 뒤의 적용 명령** 차이를 써야 한다. 제한기 여러 단계가 있으면 어느 단계의 잔차를 feedback할지 명확히 정한다. Chapter 16 전류 PI와 같은 신호 일관성 원칙이다.

Conditional integration은 적분이 포화 방향을 더 악화시킬 때 업데이트를 보류한다. back-calculation과 조건부 적분은 다른 구현법이며 무조건 함께 더하는 게 아니다. 적분기 reset/hold, enable edge, fault, invalid feedback, mode switch, torque sign reversal의 state semantics를 명시한다.

### 6.3 위치 루프의 포화

위치 P의 출력이 \(\omega_{max}\)에 걸리면 위치 오차는 커질 수 있지만 위치 P 자체에는 적분기가 없어 windup은 없다. 위치 PI를 사용한다면 \(\omega_a-\omega_u\) 잔차를 position integrator에 되먹임하거나 포화 방향에서 적분을 제한한다. 속도·가속도 제한으로 trajectory generator가 setpoint를 늦추는 것과 feedback controller의 saturation을 구분한다.

## 7. 모션 레퍼런스 — 목표값을 기계가 가능한 파형으로 만든다

### 7.1 step 명령의 문제

위치 목표를 0에서 1 rad로 순간 점프시키면 수학적으로 무한대에 가까운 속도/가속도 요구가 생긴다. 제어기 출력만 clamp하는 것으로는 구조물의 충격, 백래시, 전류 피크, DC bus 회생을 충분히 통제할 수 없다. 상위 motion planner에서 속도·가속도·jerk를 제한한 연속 궤적을 생성한다.

### 7.2 Trapezoidal velocity와 S-curve

- **Trapezoidal velocity:** 일정 가속도 → 일정 속도 → 일정 감속도. 가속도 경계에서 jerk가 이상적으로 순간 충격을 갖는다.
- **S-curve:** jerk를 제한해 가속도가 연속적으로 변한다. 기계 공진·진동·구동계 마모를 줄일 수 있지만 이동시간이 길어질 수 있다.

Chuang, Yeh & Yeh, *Actuators* 2021, 10(7), 141, §2는 실시간 S-curve를 7개 구간으로 나누고 각 구간 시간을 제어 주기의 정수배로 구현하는 방법을 설명한다. van der Kruk, *Vibration* 2026, 9(1), 1은 jerk가 구조 공진을 자극할 수 있는 이유와 trajectory/control에서 jerk 제한의 적용을 논의한다. 특정 기구에 필요한 jerk 값은 이 논문만으로 정할 수 없다.

### 7.3 연속 상태를 갖는 이산 적분기

가속도/jerk 제한 generator의 기본 상태를 \(q,v,a\)로 둔다.

\[
j[k]=\operatorname{sat}\left(\frac{a_{target}-a[k]}{T_s},-j_{max},j_{max}\right)
\]
\[
a[k+1]=\operatorname{sat}(a[k]+j[k]T_s,-a_{max},a_{max})
\]
\[
v[k+1]=\operatorname{sat}(v[k]+a[k]T_s,-v_{max},v_{max})
\]
\[
q[k+1]=q[k]+\frac{v[k]+v[k+1]}{2}T_s
\]

이 식은 설명용 discrete integrator다. 정확한 point-to-point S-curve는 목표 위치·최종 속도·초기 속도/가속도·제약을 함께 풀어야 하며, 위의 단순 clamp만으로 끝점 도달이나 정지 연속성이 보장되지는 않는다. 구현에서는 남은 거리에서 필요한 감속 프로파일을 미리 계획하고, 가속도·jerk·속도 경계를 동시에 만족시킨다.

### 7.4 Setpoint 연속성과 feed-forward

새 목표가 들어오면 현재 planner state \((q,v,a)\)를 읽고 새 궤적의 초기 상태로 사용한다. 위치만 갑자기 새 목표로 바꾸면 \(e_\theta\)가 점프해 torque kick이 생길 수 있다. 중간에 명령이 바뀌면 현재 위치/속도/가속도에서 새 목표까지 재계획하고, 목표 속도 연속성이 필요한 경우 blend 조건을 둔다.

궤적 generator는 \(q^*,v^*,a^*\)를 함께 제공한다. position loop에는 \(q^*\), velocity loop에는 \(v^*\), 속도 PI feed-forward에는 \(\hat J a^*+\hat Bv^*+\hat T_f\)를 사용할 수 있다. Feed-forward가 불확실할수록 feedback 여유와 torque clamp가 중요하다.

## 8. 전류·토크·전압·열 운전 envelope

### 8.1 토크와 전류

SPMSM 근사에서 \(T\approx K_t i_q\)이므로,

\[
|i_q^*|\le I_{q,max},\qquad |T^*|\le K_t I_{q,max}
\]

이다. 실제 d/q 전류 제한은 원형 또는 비대칭 envelope로 표현할 수 있다.

\[
i_d^2+i_q^2\le I_{max}^2
\]

전류 RMS/peak 정의, 센서 range, inverter rating, motor demagnetization/thermal limits가 같은 기준인지 확인해야 한다. IPMSM의 MTPA/field weakening에서는 \(i_d\)가 0이 아닐 수 있어 단순 \(T=K_ti_q\)만으로 토크를 계산하지 않는다.

### 8.2 속도에 따른 전압 제한

고속에서는 역기전력과 \(L\omega i\) 항이 DC bus 전압 여유를 소모한다. Chapter 16의 전압 벡터 제한을 그대로 연결한다.

\[
\sqrt{v_d^{*2}+v_q^{*2}}\le V_{available}(V_{dc},m,\text{reserve})
\]

따라서 저속에서 가능한 torque-current 명령이 고속에서 항상 가능한 것은 아니다. voltage saturation이 지속되면 전류 추종이 실패할 수 있으므로 trajectory/torque envelope에서 speed-dependent derating을 적용한다. 실제 변조 방식·DC bus 측정·deadtime·최소 pulse·reserve는 AEL의 검증 전까지 TBD다.

### 8.3 열과 duty

동손은 대략 \(P_{Cu}=3I_{phase,rms}^2R_{phase}\) 형태지만 권선 결선·전류 정의에 따라 식의 계수가 달라진다. 스위칭/도통손실, 션트·커넥터 손실, 모터 철손·기계손을 포함한다. 연속 토크와 peak torque는 허용시간·초기 온도·냉각·반복 duty에 따라 달라진다. 짧은 peak current가 허용된다는 사실만으로 반복 운전 가능한 것은 아니다.

## 9. 회생과 DC bus 에너지

감속 시 모터/부하의 회전 에너지는,

\[
E_k=\frac12J_\Sigma\omega^2
\]

이다. \(\omega_1\)에서 \(\omega_2\)로 감속할 때 이상적으로 회수 가능한 상한은,

\[
\Delta E_k=\frac12J_\Sigma(\omega_1^2-\omega_2^2)
\]

이다. 실제 회수 에너지는 기계/전기 손실, 외부 부하, 회생 효율에 따라 작아질 수 있다. DC bus 커패시터의 전압 \(V_0\)에서 \(V_1\)까지 저장 가능한 에너지 증가는,

\[
\Delta E_C=\frac12C(V_1^2-V_0^2)
\]

뿐이다. 전원이 역전류를 sink할 수 있는지, 다른 축이 에너지를 소비할 수 있는지, 브레이크 초퍼/저항이 있는지 확인해야 한다. 전원 공급기가 전류를 공급만 하고 흡수하지 못하면 회생으로 bus가 상승할 수 있다.

Kollmorgen KC1 User Guide Rev B, §12.11 (2013)은 감속 에너지가 우선 bus capacitor 전압을 올리고, 회생 회로가 resistor로 에너지를 넘기며, resistor가 없거나 처리능력이 부족하면 bus overvoltage가 발생할 수 있다고 설명한다. 이는 해당 제품의 동작 설명이며 AEL 회로의 임계값/저항 선정 근거가 아니다.

**금지:** bus absorption/regen capability가 확인되지 않은 상태에서 고관성 부하의 급감속·왕복 반복·powered stop을 계획하지 않는다. 제어기에서 감속 토크를 줄이는 것만으로 에너지 경로가 안전해지는 것은 아니다.

## 10. 완전 풀이 가상 계산

> 아래 수치는 교육용으로 임의 설정했다. AEL-002의 모터·부하·전류·속도·DC bus·냉각 사양이 아니다.

### 예제 A — 가속에 필요한 토크와 전류

가정:

\[
J_\Sigma=0.0025\,kg\,m^2,\quad
B=0.004\,N\,m\,s/rad
\]
\[
\alpha^*=200\,rad/s^2,\quad
\omega=100\,rad/s,\quad
T_L=0.25\,N\,m
\]
\[
K_t=0.08\,N\,m/A,\quad T_c=0
\]

필요 토크:

\[
T_e=J\alpha+B\omega+T_L
\]
\[
=0.0025(200)+0.004(100)+0.25
=0.50+0.40+0.25=1.15\,N\,m
\]

필요 q축 전류 근사:

\[
i_q^*=T_e/K_t=1.15/0.08=14.375\,A
\]

가상의 전류 제한이 10 A라면 최대 토크는 \(0.08(10)=0.80\,N\,m\)다. 이때 가능한 가속도는,

\[
\alpha_{max}=\frac{0.80-0.40-0.25}{0.0025}
=60\,rad/s^2
\]

이다. 즉 요청한 200 rad/s²는 불가능하며 trajectory가 가속도를 낮추거나 명령을 거부해야 한다. 제한을 무시하고 PI 이득만 높이면 안 된다.

### 예제 B — 속도 PI 이득

가정:

\[
J=0.0015\,kg\,m^2,\ B=0.003\,N\,m\,s/rad,\ 
K_t=0.06\,N\,m/A
\]
\[
f_n=20\,Hz,\quad \omega_n=2\pi f_n=125.664\,rad/s,\quad \zeta=0.8
\]

\[
K_p=\frac{2\zeta\omega_nJ-B}{K_t}
=\frac{2(0.8)(125.664)(0.0015)-0.003}{0.06}
=4.977\,N\,m/(rad/s)
\]

\[
K_i=\frac{J\omega_n^2}{K_t}
=\frac{0.0015(125.664)^2}{0.06}
=394.78\,N\,m/rad
\]

전류 명령으로 출력한다면,

\[
K_{p,i}=K_p/K_t=82.94\,A/(rad/s)
\]
\[
K_{i,i}=K_i/K_t=6579.74\,A/rad
\]

다. 이 설계는 이상적인 inner torque/current actuator, 정확한 J/B/Kt, 무지연 모델이다. 실제 값은 Chapter 16 current-loop 주파수응답, encoder velocity estimator delay, torque limit 및 inertia corner sweep으로 다시 검증해야 한다.

### 예제 C — 위치 루프와 대역폭 분리

속도 폐루프 대역폭을 가상으로 20 Hz, 위치 루프 목표를 3 Hz로 둔다.

\[
K_{p\theta}=2\pi(3)=18.85\,s^{-1}
\]

속도 루프/위치 루프 대역폭 비는 \(20/3=6.67\)이다. 0.2 rad 위치 오차가 순간 생기면 제한 전 속도 요청은,

\[
\omega^*_u=18.85(0.2)=3.77\,rad/s
\]

이다. 하지만 이 값은 궤적 속도/가속도/jerk 제한과 기계·전기 운전 envelope를 통과해야 한다. 속도 루프가 20 Hz라는 가정도 실제 시스템의 측정값이 아니다.

### 예제 D — jerk 제한 가속도 프로파일

가상 한 구간에서 \(j_{max}=1000\,rad/s^3\), \(a_{max}=100\,rad/s^2\)라 둔다. 가속도 ramp-up 시간은,

\[
t_j=a_{max}/j_{max}=100/1000=0.1\,s
\]

이다. ramp-up 0.1 s, 일정 가속도 0.2 s, ramp-down 0.1 s로 구성하면 총 가속 구간은 0.4 s다. 가속도 곡선 면적은,

\[
\Delta\omega=\frac12(0.1)(100)+(0.2)(100)+\frac12(0.1)(100)
=5+20+5=30\,rad/s
\]

이다. 대칭 가속도 프로파일의 시간 중심은 0.2 s이므로 초기 속도가 0일 때,

\[
\Delta\theta=\int_0^{0.4}v(t)dt=30(0.2)=6\,rad
\]

이다. 이는 가속 구간만 계산한 값이며 목표 위치까지의 감속 구간은 별도로 계획해야 한다. 목표 거리 6 rad보다 짧으면 최대 가속도 구간에 도달하지 않는 짧은 S-curve로 다시 계산해야 한다.

### 예제 E — 회생 에너지와 bus capacitor headroom

가상 \(J_\Sigma=0.002\,kg\,m^2\), 초기 속도 3000 rpm, 최종 속도 0이라고 둔다.

\[
\omega=3000(2\pi/60)=314.159\,rad/s
\]
\[
E_k=\frac12(0.002)(314.159)^2=98.70\,J
\]

가상의 bus capacitor \(C=2200\,\mu F\), \(V_0=48\,V\), 허용 상한 가정 \(V_1=54\,V\)이면,

\[
\Delta E_C=\frac12(0.0022)(54^2-48^2)
=0.0011(612)=0.6732\,J
\]

이다. 이상 계산상 커패시터 headroom은 회전 에너지의 약 \(0.682\%\)뿐이다. 나머지 에너지를 전원이 sink하거나 다른 부하/회생 저항이 처리해야 한다. 이 예제의 48/54 V, capacitance, inertia는 실물 AEL 사양이 아니다.

### 예제 F — 속도 PI 포화 시 anti-windup

가상 속도 PI가 \(T_u=1.20\,N\,m\)를 요청했으나 현재 제한기가 \(T_a=0.80\,N\,m\)만 허용한다고 하자. \(T_t=20\,ms\)이면 \(K_{aw}=50\,s^{-1}\)다. \(e_\omega=0\)인 순간에도 back-calculation 항은,

\[
\dot x=50(0.80-1.20)=-20\,N\,m/s
\]

이다. 1 ms 동안 오일러 업데이트하면 적분 상태는 약 \(-0.020\,N\,m\) 변화한다. 포화 상태가 풀렸을 때 적분기가 과도하게 큰 토크를 계속 요구하는 현상을 줄인다. 실제 이산 구현은 샘플 주기, limiter 순서, feed-forward 합산 지점에 맞춰 유도해야 한다.

## 11. host/SIL 검증 계획

### 11.1 host 단위 시험

- 기계 플랜트: \(J,B,T_L,T_c\) 부호, \(T=J\alpha+\cdots\) 단위/차원.
- 기어/볼스크루 관성 반사: \(N=1\)이면 원래 관성, N 증가 시 \(1/N^2\) 감소.
- PI 이득 계산: \(K_p,K_i\) 단위, 양/음의 외란 방향, \(B=0\) 경계.
- saturation: positive/negative torque, speed, acceleration, voltage, thermal envelope.
- anti-windup: 포화 진입/해제, feed-forward 포함 residual, enable/fault/mode reset.
- trajectory: jerk/acceleration/speed bound, endpoint, initial/final velocity, reversal, zero-distance, very short move.
- energy: kinetic energy, capacitor headroom, regeneration sign, repeated-cycle average.
- mode manager: command source priority, stale sequence, timeout, conflicting command, invalid mode transition.

### 11.2 SIL 폐루프 시나리오

1. 무부하 speed step/ramp, 저속/고속 tracking.
2. 양·음 회전 reversal 및 zero-crossing friction.
3. load torque step, inertia ratio sweep, friction uncertainty.
4. position step을 제한된 trajectory로 변환한 후 tracking/settling 평가.
5. acceleration/jerk 제한이 torque/current envelope에 닿는 경우의 trajectory derating.
6. 저 DC bus/high speed에서 voltage saturation과 torque derating.
7. bus voltage가 regen warning threshold에 접근할 때 controlled decel 제한.
8. encoder quantization, timestamp jitter, delayed/stale speed sample.
9. current-loop bandwidth/phase margin을 Chapter 16 모델로 바꾸며 cascade stability 확인.
10. parameter reset, brownout, command timeout, fault latch와 explicit re-arm.

**측정 지표:** position/speed tracking error, overshoot, settling time, peak/RMS current, torque saturation duration, integrator state, velocity estimate noise/phase delay, voltage saturation duration, DC bus peak, thermal model peak, deadline miss/WCET, fault reaction latency. 모든 지표에는 가상 모델인지 실제 측정인지 evidence class를 붙인다.

### 11.3 파라미터 corner sweep

- \(J_\Sigma\): 모터 단독, nominal load, 최대 예상 load, 비대칭 uncertainty.
- \(B,T_c,T_L\): 저/고 마찰, 부하 토크 방향 전환, disturbance step.
- \(K_t\): 제조사 tolerance/온도/측정 불확도.
- current/torque limit: continuous/peak/time envelope.
- \(V_{dc}\): min/nominal/max 및 regen 상승.
- current-loop bandwidth/delay: Chapter 16의 measured/estimated bounds.
- encoder: CPR, max edge frequency, quantization, sample age, filter delay.
- thermal: initial temperature, cooling derating, repeated motion duty.
- trajectory: short move, long move, blend, reversal, emergency deceleration request.

모든 sweep 경계는 실제 데이터가 생기면 교체한다. 임의 ±20% sweep을 실제 부품 공차라고 부르지 않는다.

## 12. Fault-injection / acceptance matrix

| ID | 주입 조건 | 기대 동작 / 관찰 증거 |
|---|---|---|
| F17-01 | 속도 feedback stale/timeout | torque demand를 지정된 safe policy로 전환, fault 기록 |
| F17-02 | encoder count jump/reversal | plausibility fault, position loop inhibit |
| F17-03 | velocity estimator overflow/wrap 오류 | invalid sample reject, stale speed 사용 금지 |
| F17-04 | load torque step | 제한 내 disturbance rejection, saturation/settling 기록 |
| F17-05 | \(J\) model mismatch | overshoot/settling corner 결과 기록, robust limit 유지 |
| F17-06 | \(K_t\) scale mismatch | torque/current error 진단 또는 보수적 derating |
| F17-07 | torque limit 진입·해제 반복 | anti-windup bounded state, release kick 없음 |
| F17-08 | voltage limit at high speed | torque/current request derate, integrator windup 방지 |
| F17-09 | thermal derating step | torque envelope 감소, command continuity |
| F17-10 | bus overvoltage/regen sink unavailable | controlled decel 제한 또는 fault path; bus 안전성 추정 금지 |
| F17-11 | regen resistor/energy sink unavailable | powered decel 허가 금지, fault/stop policy |
| F17-12 | acceleration/jerk request over limit | planner output bound 유지, trajectory 재계획 |
| F17-13 | 목표 위치 중간 변경 | 현재 \(q,v,a\)에서 연속 재계획 |
| F17-14 | remote command timeout | command lease 만료, 지정된 stop/hold 정책 |
| F17-15 | local/remote 동시 명령 | deterministic arbitration, 한 출처만 active |
| F17-16 | mode switch while moving | 불허 또는 검증된 bumpless transition, integrator tracking |
| F17-17 | disable/fault 중 arm 요청 | 거부, 명시적 fault clear/re-arm 필요 |
| F17-18 | outer-loop deadline miss | 오래된 command 반복 금지, overrun 기록 |
| F17-19 | position integrator saturation (PI 사용 시) | back-calculation/conditional integration 정상 |
| F17-20 | repeated accel/decel duty | thermal/regen energy budget 초과 전 derate/stop |

각 시험은 요구사항 ID, SW commit, 모델 파라미터, seed, sample time, input trace, expected/actual, pass/fail, evidence class와 재현 방법을 기록한다. Host/SIL 통과는 target firmware·HIL·실물 안전을 입증하지 않는다.

## 13. 명령 권한·모드 전환·상태기계

### 13.1 명령 출처와 우선순위

명령 경로는 적어도 다음을 구분한다.

1. **독립 하드웨어 보호/fault:** 모든 일반 명령보다 우선. fault latch와 출력 inhibit.
2. **안전/운영 enable chain:** arm/enable 허가 조건. 일반 통신 명령이 이를 우회하지 못한다.
3. **현장 commissioning/local service:** 물리적으로 통제된 서비스 세션과 제한된 권한.
4. **상위 controller/remote fieldbus:** 명시된 lease, sequence, timestamp, timeout, CRC/version 검증 후 수락.
5. **내부 trajectory planner:** 승인된 setpoint만 연속 궤적으로 변환.

우선순위는 실제 AEL 시스템 안전 분석에서 확정해야 한다. 위 순서는 설계 제안이다. local/remote가 동시에 active일 때 “마지막으로 온 명령”을 무조건 채택하지 않는다. owner token/lease를 하나만 부여하고, 권한 이전은 controlled handover로 수행한다.

### 13.2 모드 전환

모드 변경은 단순 enum 변경이 아니다.

- 새 모드가 지원되는지, 센서·cyclic data·feedback이 valid인지 확인한다.
- 진행 중인 motion block/trajectory를 완료·취소·hold 중 무엇으로 처리할지 정의한다.
- 새 모드의 reference를 실제 현재 \((\theta,\omega,T)\)에 맞춰 초기화한다.
- PI integrator를 현재 applied output과 일치시키는 tracking/bumpless transfer를 수행한다.
- torque/velocity/position command의 단위와 limit을 새 모드에 맞게 재검증한다.
- fault/disable/stop 중에는 일반 모드 전환을 거부한다.

IEC 61131-3 PLCopen 계열 MC_SetControllerMode 구현 가이드(참고 구현)는 mode switch 전 상태 제한과 진행 중 motion FB abort를 요구하는 구현 사례를 제공한다. 이는 AEL의 필수 규격 조항을 대체하지 않는다. ABB AN00250의 torque/velocity/position 경로 전환 설명과 함께, 모드 전환 시 활성 제어 경로와 상태를 명시해야 함을 뒷받침한다.

### 13.3 제안 상태

- BOOT_SAFE: 출력 비활성, 입력/설정 무결성 확인
- DISABLED: enable 조건 불충족, 모든 일반 명령 거부
- READY: 센서·bus·fault chain 유효, 아직 torque 허가 전
- ARMED_IDLE: 명시적 arm 완료, zero/hold reference
- TORQUE_MODE, VELOCITY_MODE, POSITION_MODE: 단일 owner가 선택한 제어 경로
- STOPPING: 검증된 감속/정지 정책 수행
- FAULT_LATCHED: 독립 inhibit, 원인 기록, 자동 재시작 금지

FAULT_LATCHED에서 일반 명령이나 통신 복구만으로 ARMED_IDLE로 돌아가지 않는다. 원인 해제, 진단, 명시적 승인/acknowledge, 재무장 조건을 각각 분리한다. fault 발생 시 기계가 coast할지 controlled stop할지는 에너지/안전 분석으로 결정하며 이 장에서 단일 답으로 가정하지 않는다.

## 14. AEL-002 설계 계약 — 현재 TBD

| 항목 | 필요한 입력/결정 | 상태 |
|---|---|---|
| 모터/부하 | 정확한 모터 모델, \(J_m,J_L\), 감속비, 탄성/백래시 | TBD |
| 기계 모델 | \(B,T_c,T_L\), 중력/외력, load profile, disturbance bound | TBD |
| 토크상수 | \(K_t\) 정의·단위·전류 기준·온도/공차 | TBD |
| 전류/토크 envelope | RMS/peak, duration, direction, derating | TBD |
| 속도/위치 | max speed, travel, accuracy, settling, overspeed policy | TBD |
| 엔코더 | type, CPR/bits, max edge/frame rate, direction, sample age, diagnostics | TBD |
| 제어 주기 | current/speed/position \(T_s\), task priority, WCET, jitter | TBD |
| 대역폭 | current/speed/position crossover, phase/gain margin target | TBD |
| 전압 | DC bus min/nom/max, modulation, voltage reserve, high-speed feasibility | TBD |
| 열 | motor/drive limits, cooling, ambient, duty, thermal derating model | TBD |
| 회생 | supply sink capability, bus capacitance/headroom, brake path/resistor | TBD |
| 명령 | local/remote interface, ownership, lease, timeout, mode list | TBD |
| 정지 정책 | disable coast/controlled stop, fault-specific stop, independent inhibit | TBD |
| 검증 | host/SIL model, target timing, HIL availability, guarded test plan | TBD |

이 값이 확인되기 전에는 속도/위치 PI gain, trajectory limit, torque limit, braking resistor, regen threshold, encoder max rate, loop period를 선택하지 않는다.

## 15. 연습문제와 정답 핵심

1. \(J\)가 2배가 되면 같은 가속도에 필요한 토크는? **정답:** 다른 항이 같으면 \(J\alpha\) 항이 2배.
2. 감속비 4:1에서 부하 관성은 모터 축에서 몇 배로 보이는가? **정답:** \(1/4^2=1/16\).
3. 속도 PI의 \(K_i\) 단위는? **정답:** 토크 출력형이면 N·m/rad.
4. 속도 PI 적분기가 필요한 이유는? **정답:** 일정 외란/마찰에서 지속 속도 오차를 제거하기 위해서. 포화 시 anti-windup 필요.
5. 위치 P gain을 올릴 때 위험은? **정답:** 속도 명령 과도, 내부 루프와 공진 상호작용, noise/limit 접근.
6. 내부 루프가 외부 루프보다 빨라야 하는 이유는? **정답:** 외부 루프가 내부 actuator를 거의 즉시 추종하는 것으로 근사하려면 충분한 시간/위상 여유가 필요.
7. S-curve가 trapezoid보다 항상 빠른가? **정답:** 아니다. jerk 제한은 충격/공진을 줄일 수 있지만 이동시간과 peak acceleration trade-off가 있다.
8. bus capacitor가 회생에너지를 모두 흡수할 수 있는가? **정답:** \(\frac12C(V_{max}^2-V_0^2)\)로 headroom을 계산해 운동 에너지와 비교해야 한다.
9. torque saturation 때 anti-windup residual은? **정답:** feed-forward 포함 \(T_a-T_u\).
10. remote timeout 후 마지막 속도 명령을 무기한 유지해도 되는가? **정답:** 안 된다. lease/timeout과 정의된 stop/hold policy가 필요하다.
11. mode switch 시 integrator를 무조건 0으로 초기화해도 되는가? **정답:** 아니다. applied output과 reference를 맞춘 bumpless transfer를 검토한다.
12. host/SIL 통과가 입증하는 것은? **정답:** 해당 모델/소프트웨어 조건의 논리적 거동뿐이며 target timing·HIL·물리 안전을 입증하지 않는다.

## 16. 완료 기준

- 기계 모델의 부호·단위·관성 환산을 설명하고 가상 계산을 재현한다.
- 속도 PI의 characteristic equation과 이득 단위를 유도한다.
- 위치/속도/전류 루프의 signal contract, saturation, anti-windup, sample-age를 설명한다.
- jerk-limited reference의 \(q,v,a,j\) 상태와 연속 재계획을 구현 가능한 수준으로 기술한다.
- current/torque/voltage/thermal/regen 제한을 일관된 envelope로 연결한다.
- command owner, mode transition, disable, fault latch/re-arm 규칙을 정의한다.
- host/SIL acceptance와 physical evidence의 경계를 구분한다.
- 실제 AEL-002 파라미터는 증거가 생길 때까지 TBD, **NO STACK / NO POWER**를 유지한다.

## 용어 사전

- **Cascade control:** 내부 루프 출력을 외부 루프가 명령하는 중첩 제어 구조.
- **Reflected inertia:** 기어/변환계를 통해 기준축으로 환산한 관성.
- **Torque constant \(K_t\):** 전류당 토크. 전류 정의와 변환 규약을 함께 명시해야 한다.
- **Feed-forward:** 모델/궤적에서 예상되는 요구량을 미리 출력에 더하는 보상.
- **Anti-windup:** actuator 포화 중 적분 상태가 과도하게 누적되는 것을 막는 기법.
- **Jerk:** 가속도의 시간 미분, \(j=d\alpha/dt\) [rad/s³].
- **S-curve:** jerk를 제한해 가속도를 부드럽게 바꾸는 궤적.
- **Bumpless transfer:** 제어 모드 전환 때 출력이 불연속적으로 튀지 않게 상태를 맞추는 방법.
- **Regeneration:** 감속/외력 구동 중 기계 에너지가 전기 에너지로 되돌아오는 현상.

## 참고 문헌

이 장의 claim-level 출처 역할·판본·위치·한계는 SOURCE_REVIEW_REGISTER.md의 Chapter 17 항목을 참조한다.
