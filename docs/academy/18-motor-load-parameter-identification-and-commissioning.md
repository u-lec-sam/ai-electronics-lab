# 18장 — 모터·부하 파라미터 식별과 증거 기반 서보 커미셔닝

> **절대 안전 경계:** 이 장의 숫자와 시험 시퀀스는 문서 분석 또는 가상 모델이다. AEL-002 실물 모터, 부하, 엔코더, 전원, 계측기, 샘플 리비전 및 안전 설비는 확인되지 않았다. 실제 파라미터·정격·게인·전류 제한은 **TBD**다. 이 작업에서는 보드를 쌓거나 연결하지 않고 어떤 전원도 인가하지 않는다. **NO STACK / NO POWER.** 미래 커미셔닝 게이트는 별도 샘플별 승인 절차가 생기기 전까지 실행 권한이 아니다.

## 학습 목표
1. \(R_s,L_d,L_q,\psi_f,K_t,J,B,T_c,T_L\)의 물리적 의미, 단위, 기준 온도·전류 규약·좌표계를 정의한다.
2. 제조사 자료, 오프라인 식별, 온라인 추정의 차이와 관측 가능성 한계를 설명한다.
3. 전기/기계 파라미터를 분리·단계적으로 추정하고 식별 불가능한 조합을 알아본다.
4. 엔코더 PPR/CPR, x1/x2/x4, 감속비, 방향, 영점과 카운터 스케일을 검산한다.
5. 측정 불확도와 공분산을 계산 결과에 전파하고 재현 가능한 기록을 남긴다.
6. 증거 기반 커미셔닝 게이트, loop tuning 순서, stop 조건을 설계한다.
7. 버전·단위·CRC·원자적 저장·롤백을 갖춘 파라미터 데이터 계약을 정의한다.
8. 완전 풀이 가상 계산, host/SIL 테스트, fault injection, claim별 다중 출처 교차검증을 수행한다.

## 1. 쉬운 그림: 모터를 튜닝하기 전에 모터를 알아야 한다
권선 저항이 크면 같은 전압에서 전류가 달라지고, 인덕턴스가 크면 전류가 천천히 변한다. 자석 자속이 크면 같은 전류로 더 큰 토크를 낼 수 있다. 무거운 부하는 가속하기 어렵고 마찰과 외부 부하는 토크를 빼앗는다. 엔코더 배율을 틀리면 제어기는 실제보다 더 많이 또는 덜 움직였다고 착각한다.

따라서 자동 튜닝 버튼보다 중요한 것은 **무엇을 측정했는지 → 어떤 모델로 추정했는지 → 불확도가 얼마인지 → 어떤 조건에서 유효한지 → 누가 검토했는지**다.

### 1.1 파라미터 사전

| 기호 | 정의 | SI 단위 | 함께 기록할 기준 |
|---|---|---|---|
| \(R_s\) | 한 상 고정자 권선 저항(등가회로 기준) | \(\Omega\) | Y/Δ, 상/선간 환산, 권선 온도, DC/AC·주파수 |
| \(L_d,L_q\) | 회전자 d/q축 증분 또는 지정 운전점 인덕턴스 | H | Park scaling, 전류 기준, rotor angle, 주파수, 포화 |
| \(\psi_f\) | PM 기본파 자속 쇄교량 | Wb | 상전압 peak/RMS, 전기각속도, 극쌍수, 온도 |
| \(K_t\) | 토크/전류 비례 상수 | N·m/A | 상전류 peak/RMS, dq 정규화, 토크 정의, 운전점 |
| \(J\) | 모터 축 환산 전체 회전 관성 | kg·m² | 모터/부하 포함 범위, 감속비, 축 기준 |
| \(B\) | 점성 마찰 계수 | N·m·s/rad | 속도 범위, 온도, 방향, 기구 구성 |
| \(T_c\) | 쿨롱 마찰 토크 크기 | N·m | 속도 범위, 방향, 정지마찰과 구분 |
| \(T_L\) | 외부 부하/중력/공정 외란 토크 | N·m | 부호, 축 기준, 위치/속도/시간 의존성 |
| \(p\) | 극쌍수 | 무차원 | 제조사 극수와 극쌍수 혼동 금지 |
| \(N\) | 감속비 \(=\omega_m/\omega_L\) | 무차원 | 입력/출력 축 정의, 효율·백래시 |
| \(C_{enc}\) | 디코더 출력 counts/motor rev | count/rev | PPR/CPR 정의, x1/x2/x4, A/B/Z |
| \(s_{enc}\) | 기계각/count | rad/count | 엔코더 위치, 감속비, 부호, 영점 |

**주의:** 제조사 데이터시트의 line, pulse, PPR, CPR, count는 문서마다 다르게 쓰인다. 원시 A/B 파형의 한 주기와 카운터가 실제로 세는 에지를 기준으로 계약한다.

### 1.2 AEL-002 현재 상태
- 범위는 1축, 외부 24–48 VDC 버스, 3상 PMSM/BLDC의 개념/예비 요구사항이다. 전원 인가 허가나 선택된 하드웨어 정격이 아니다.
- 모터 모델/권선 결선/온도, \(R_s,L_d,L_q,\psi_f,K_t,p\), 엔코더 형식·분해능, 감속기·부하·관성·마찰·공정 토크, 전원 sink/regen, 냉각, 계측기·교정 상태는 모두 **TBD**.
- BOOSTXL-3PHGANINV/SENS007 및 LAUNCHXL-F280039C 문서 검토는 실물 리비전·점퍼·핀 1·접지를 확인한 것이 아니다. **NO STACK / NO POWER** 유지.
- 가상 예제값은 AEL 설정, 전류 제한, 모터 정격, PI gain 또는 시험 명령으로 복사하지 않는다.

## 2. 전기 파라미터 모델과 식별

### 2.1 PMSM dq 전압 방정식
기호 정합: Chapter 06은 영구자석 자속쇄교수를 \(\\lambda_m\), Chapter 08은 \(\\psi_f\)로 표기한다. 이 장에서는 Chapter 08의 \(\\psi_f\)를 사용하며, 두 기호는 동일한 PM 자속쇄교수 물리량을 같은 진폭 불변/상전류 peak 규약으로 표현한다. Chapter 06의 일반 마찰 토크 \(T_f\)는 여러 마찰 효과를 포함할 수 있고, 이 장의 \(T_c\)는 그중 운동 중 쿨롱 마찰 항만 뜻한다.

고정된 Park 변환 규약에서 기본 모델은,

\[
v_d=R_s i_d+L_d\frac{di_d}{dt}-\omega_e L_q i_q
\]
\[
v_q=R_s i_q+L_q\frac{di_q}{dt}+\omega_e(L_d i_d+\psi_f)
\]

다. \(\omega_e=p\omega_m\). 실제 인버터에는 dead-time, device drop, PWM 비선형, 샘플링 오차가 있고, 모터에는 포화·교차포화·온도·주파수·철손·공간 고조파가 있다. \(L_d,L_q\)는 하나의 영구 상수가 아니라 지정 운전점의 미분/증분값일 수 있다.

### 2.2 \(R_s\): 권선 저항
오프라인 원리는 온도 안정 후 4선식 Kelvin 측정으로 권선 단자 간 저항을 얻는 것이다. 2선식은 리드·접촉 저항이 작은 권선 저항과 섞여 오차가 커진다. 측정 전류 자체가 권선을 가열할 수 있으므로 전류·시간·온도 상승을 기록한다.

균형 Y 결선에서 선간 측정이면 \(R_{LL}=2R_{phase}\). Δ 결선은 같은 환산이 아니다. 결선과 제조사 정의를 확인하지 않고 선간 측정값을 \(R_s\)로 저장하지 않는다.

구리 권선의 제한적 온도 보정 모델:

\[
R(T)=R(T_0)[1+\alpha_{Cu}(T-T_0)]
\]

\(\alpha_{Cu}\approx0.00393/^\circ C\)는 예제 근사값이다. 합금, 절연 시스템, 온도 구배, AC 저항 효과가 무시된 식이다.

### 2.3 \(L_d,L_q\): 인덕턴스
오프라인 방법은 회전자 고정 상태의 알려진 전압/전류 응답(step/decay), LCR/임피던스 측정, 주파수 응답, 소신호 주입 등이다. \(L=R\tau\)는 단순 직렬 RL 모델에서만 직접 적용된다. PWM 인버터 측정은 dead-time, 전압 오차, 전류 센서 지연, rotor angle error, 포화 및 주입 주파수 영향을 분리해야 한다.

- d축·q축 정렬 조건을 정의하고 각 축 응답을 따로 취득한다.
- 전류 크기와 주파수를 바꿔 \(L(i_d,i_q,f,T)\) 변화를 확인한다.
- 작은 신호 인덕턴스와 대전류 포화 인덕턴스를 구분한다.
- SPMSM에서 \(L_d\approx L_q\)일 수 있지만 모든 PMSM에 강제하지 않는다.
- IPMSM의 saliency와 cross-saturation을 단일 \(L\)로 축약하지 않는다.

### 2.4 \(\psi_f\)와 \(K_t\)
회전자 위치/극쌍수를 알고 무부하 기본파 역기전력의 상전압 peak \(E_{phase,pk}\)를 측정한 이상 모델에서는,

\[
\psi_f\approx\frac{E_{phase,pk}}{\omega_e}
=\frac{E_{phase,pk}}{p\omega_m}
\]

다. 선간 RMS 전압은 상전압 변환과 파형/기본파 정의를 먼저 적용한다. line-to-line RMS와 phase peak를 직접 나누지 않는다.

Chapter 08의 amplitude-invariant Park convention에서 상전류 peak를 쓰는 PMSM 토크식은,

\[
T_e=\frac{3}{2}p[\psi_f i_q+(L_d-L_q)i_di_q]
\]

이다. SPMSM, \(i_d\approx0\)의 제한된 조건에서 \(K_{t,pk}=\frac32p\psi_f\) N·m/A_peak. \(I_{q,rms}=I_{q,pk}/\sqrt2\)이면 \(K_{t,rms}=\sqrt2K_{t,pk}\). IPMSM은 reluctance torque가 남으므로 \(K_t\)가 전류/운전점에 따라 달라질 수 있다.

토크 트랜스듀서가 있으면 \(T\) 대 \(i_q\) 기울기를 여러 점에서 회귀하고 영점/마찰/부하 토크의 절편을 따로 본다. 토크 계측기가 없으면 \(\psi_f,p\), Park convention에서 계산한 \(K_t\)는 모델 유래 추정값이지 직접 토크 측정이 아니다.

### 2.5 동시 추정의 rank deficiency
두 dq 전압식만으로 \(R_s,L_d,L_q,\psi_f\), 인버터 전압 오차를 같은 시점에 모두 추정하려 하면 미지수 수가 독립 방정식보다 많을 수 있다. 데이터가 많아 보여도 입력 자극이 부족하면 회귀 행렬 열들이 비슷해져 해가 불안정하다.

1. 교정된 독립 계측으로 일부 파라미터를 고정하고 나머지를 순차 추정한다.
2. 정지/다른 속도/다른 전류 벡터 등 독립 조건을 추가한다.
3. 설계된 신호 주입 또는 주파수 응답으로 민감도를 분리한다.
4. RLS/MRAS/EKF/observer는 모델과 persistent excitation이 충족될 때만 사용한다.
5. condition number, singular values, residual, covariance와 excitation coverage를 기록한다.

온라인 추정은 온도·포화·운전점 변화에 대응할 수 있지만 자동으로 정확하지 않다. estimator가 rank-deficient하거나 센서 오프셋/인버터 비선형을 파라미터로 오인하면 편향된 값을 추적한다. 온라인 파라미터는 신뢰 구간·valid flag·rate limit을 갖고 안전 제한값을 스스로 완화하지 못해야 한다.

## 3. 기계 파라미터 식별: \(J,B,T_c,T_L\)

### 3.1 운동 방정식
모터 축 기준, 양의 회전 방향에서,

\[
T_e=J\alpha+B\omega+T_c\,\operatorname{sgn}(\omega)+T_L
\]

다. \(T_L\)은 외부 부하/중력의 signed 항이다. 이 식은 정지 구간의 stick friction을 표현하지 못한다. 중력 부하가 위치에 따라 달라지거나 기구에 탄성이 있으면 더 큰 모델이 필요하다.

### 3.2 관성 \(J\)
알려진 순 토크와 가속도를 사용하면,

\[
J=\frac{T_e-B\omega-T_c\operatorname{sgn}(\omega)-T_L}{\alpha}
\]

다. 이 단일식은 \(B,T_c,T_L\)을 이미 알거나 무시할 수 있을 때만 쓴다. 여러 속도·가속도·양방향 데이터를 모아,

\[
\mathbf y=\mathbf X\boldsymbol\beta,\quad
\mathbf y=[T_e]_k,\quad
\boldsymbol\beta=[J,B,T_c,T_L]^T
\]
\[
\mathbf X_k=[\alpha_k,\omega_k,\operatorname{sgn}(\omega_k),1]
\]

의 최소제곱 회귀를 적용한다. \(\mathbf X\)가 full column rank가 아니면 해를 내지 않는다. 일정 속도만 쓰면 \(J\)를 식별할 수 없고, 한 방향의 일정 가속만 쓰면 마찰·부하 항과 상관이 커진다.

### 3.3 \(B,T_c,T_L\)
- \(B\): 속도에 비례하는 토크 성분. 여러 속도 구간의 가속/감속 데이터가 필요하다.
- \(T_c\): 방향이 바뀌면 부호가 바뀌는 운동 마찰 근사. 저속 stick-slip과 breakaway torque를 하나의 \(T_c\)로 표현하지 않는다.
- \(T_L\): 중력/공정/외부 토크. 상수라고 가정하면 위치 의존 부하나 방향 비대칭을 놓칠 수 있다.
- 정방향/역방향, 여러 속도, 양·음 가속도, 정지/역전 구간을 분리해 모델 잔차를 확인한다.

토크 추정이 \(K_t i_q\)에서 나오면 \(K_t\) 오차가 \(J,B,T_c,T_L\) 모두에 전달된다. 토크 계측/전류 보정/torque convention을 먼저 검증하고 회귀 파라미터 공분산을 보고한다.

### 3.4 부하 관성 환산
감속비 \(N=\omega_m/\omega_L\)인 이상 기어에서 부하 관성의 모터 축 환산값은 \(J_{L,ref}=J_L/N^2\). 모터가 보는 합성 관성은 모터 로터, 기어 입력, 환산 부하를 포함한다. 기어 효율은 토크 전달에 영향을 주지만 이상 관성 반사식과 혼동하지 않는다. 벨트/커플링 탄성, 백래시, 축 공진은 단순 \(J\) 하나로 대체하지 않는다.

## 4. 엔코더 스케일과 측정 계약

### 4.1 Incremental quadrature
제조사 문서의 A 채널 cycles/rev를 \(P\), 하드웨어 디코더 배율을 \(m\in\{1,2,4\}\)라 하면,

\[
C_{motor}=Pm\quad[count/motor\ rev]
\]
\[
\Delta\theta_m=2\pi/C_{motor}\quad[rad/count]
\]

다. x4는 A와 B의 상승/하강 에지를 모두 세는 방식이다. 일부 제조사는 PPR을 이미 x4 counts로 정의할 수 있으므로 원본 파형 정의를 확인한다. Z/index는 한 회전 기준점 또는 homing 보조 신호이지 자동으로 절대 위치를 보장하지 않는다.

엔코더가 모터축에 있고 감속비 \(N\)이면 부하 1회전당 count는 \(PmN\). 엔코더가 부하축이면 식이 달라진다. 방향은 A가 B보다 앞서는 순서와 제어 좌표 부호를 함께 검증한다.

### 4.2 Absolute encoder
\(n\)-bit single-turn absolute encoder의 이상 코드 수는 \(2^n\), 한 코드 각도는 \(2\pi/2^n\) rad다. 실제 정확도는 분해능과 다르며 INL, repeatability, interpolation, mounting eccentricity, protocol latency, multi-turn state가 영향을 준다. 17-bit라는 표기만으로 각도 정확도를 주장하지 않는다.

### 4.3 속도 추정
단순 차분은 \(\hat\omega[k]=(\theta[k]-\theta[k-1])/T_s\). 낮은 속도에서는 count quantization이 커지고 긴 창은 지연을 키운다. M/T 방식, capture timestamp, reciprocal-period, interpolation 및 filter는 Chapter 09의 관측기와 연결한다. 속도 루프의 phase budget에 timestamp age와 filter group delay를 포함한다.

## 5. 측정 불확도와 데이터 품질

### 5.1 불확도 예산
측정 결과는 값 하나가 아니라 측정량 정의, 추정값, 표준불확도, coverage factor/interval, 교정 소급성, 환경과 모델을 묶은 기록이다.

독립 입력 \(x_i\)의 함수 \(y=f(x_1,\ldots,x_n)\)에 대해 1차 근사 합성 표준불확도는,

\[
u_c^2(y)=\sum_i\left(\frac{\partial f}{\partial x_i}\right)^2u^2(x_i)
+2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}u(x_i,x_j)
\]

다. 상관이 없다고 정당화하지 못하면 공분산 항을 임의로 0으로 두지 않는다. Type A(반복 관측 통계)와 Type B(교정성적서, 분해능, 제조사 공차, 모델 한계)를 구분한다.

### 5.2 불확도와 오차
- 분해능: 기기가 표시할 수 있는 최소 변화량.
- 반복성: 동일 조건 반복 결과의 산포.
- 편향: 기준값과의 차이.
- 표준불확도: 결과에 부여된 표준편차형 불확도.
- 확장불확도 \(U=ku_c\): coverage factor \(k\)와 함께 보고하는 구간 표현.

교정성적서가 유효해도 배선, 온도, 프로브 접촉, 대역폭, common-mode, 샘플링 동기화까지 보장하지 않는다.

### 5.3 측정 레코드 필수 필드

| 그룹 | 필드 |
|---|---|
| 식별 | record UUID, UTC timestamp, operator/reviewer, project, sample ID, board/motor/encoder serial & revision |
| 조건 | ambient/winding temperature, mechanical configuration, direction, speed/current/load point, stabilization time |
| 장비 | instrument make/model/serial, range, bandwidth, probe/shunt, calibration ID/date/due date |
| 방법 | procedure revision, wiring/connection, measurand definition, raw data URI/hash, software/tool version |
| 결과 | estimate, unit, standard uncertainty, expanded uncertainty \(k\), repeat count, residual, covariance/fit quality |
| 판단 | evidence grade, pass/hold/reject, acceptance criterion revision, reviewer, deviations |
| 파라미터 | schema version, source record IDs, firmware/hardware revision, CRC algorithm/value, supersedes/rollback link |

실측 전에는 status를 NOT_MEASURED, value를 null로 기록한다. 빈칸을 0, 데이터시트 typical을 measured, 시뮬레이션 값을 measured로 바꾸지 않는다.

## 6. 식별 방식 비교: offline / online / model-based

| 방식 | 얻는 것 | 장점 | 한계/중지 조건 |
|---|---|---|---|
| 제조사 데이터시트 | nominal \(R,L,\psi_f,K_t,p\), inertia | 실험 위험이 낮고 초기 근거 제공 | 시험 온도/결선/전류 기준 불일치, typical/max/min 혼동, 부하 미포함 |
| 오프라인 저항/임피던스 | \(R_s,L_d,L_q\) | 통제 조건과 교정 장비 | winding heating, rotor alignment, inverter nonlinearity, saturation/frequency dependence |
| 역기전력/토크 계측 | \(\psi_f,K_t\) | 물리량과 직접 연결 | 속도/전압/토크 계측 오차, current convention, 온도 영향 |
| 기계 가속도 회귀 | \(J,B,T_c,T_L\) | 다수 운전점 모델 검증 | 토크 추정, encoder velocity noise, rank deficiency, 안전한 excitation 필요 |
| Online RLS/MRAS/EKF | 운전 중 parameter drift | 온도/부하 변화 추적 | persistent excitation, rank/conditioning, model bias, estimator divergence |
| FEM/FEA | 구조/포화 모델 | 실험 전 설계 통찰 | geometry/material/magnet data 필요, 모델 validation 필수 |

AEL evidence grade는 제조사 자료 DATASHEET_NOMINAL, 분석식 MODEL_DERIVED, 합성 데이터 SIMULATED, 교정 계측이 있는 실물 결과만 MEASURED로 구분한다. 서로 다른 등급을 하나의 숫자로 덮어쓰지 않는다.

## 7. 완전 풀이 가상 계산
아래 값은 산술·단위 설명을 위한 가상 모터이며 실제 AEL 모터와 무관하다.

### 예제 A — Y 결선 저항과 온도 보정
가정: 균형 Y 결선, 20°C 선간 저항 \(R_{LL}=0.840\,\Omega\), \(\alpha=0.00393/°C\).
1. 상 저항 \(R_s=R_{LL}/2=0.420\,\Omega\).
2. 70°C에서 \(\Delta T=50°C\).
3. \(R_s(70)=0.420[1+0.00393(50)]=0.420(1.1965)\).
4. \(=0.50253\,\Omega\), 약 0.503 Ω.
Δ 결선이거나 권선 온도가 불균일하면 이 환산을 쓰지 않는다.

### 예제 B — RL time constant로 인덕턴스
가상 상저항 \(R_s=0.420\,\Omega\), fitted time constant가 d축 4.286 ms, q축 5.714 ms.
\[
L_d=R_s\tau_d=0.420(0.004286)=1.800\,mH
\]
\[
L_q=R_s\tau_q=0.420(0.005714)=2.400\,mH
\]
단일 RL 모델의 예시이며 실제 PMSM의 d/q 분리·포화·주파수 의존성을 검증한 실측값이 아니다.

### 예제 C — 역기전력으로 \(\psi_f,K_t\)
가상 4극쌍 모터(\(p=4\)), 1200 rpm에서 phase fundamental peak back-EMF \(E_{phase,pk}=50.265\,V\).
\[
\omega_m=1200(2\pi/60)=125.664\,rad/s
\]
\[
\omega_e=p\omega_m=502.655\,rad/s
\]
\[
\psi_f=50.265/502.655=0.1000\,Wb
\]
\[
K_{t,pk}=\frac32p\psi_f=1.5(4)(0.1)=0.600\,N\,m/A_{peak}
\]
\[
K_{t,rms}=\sqrt2K_{t,pk}=0.8485\,N\,m/A_{rms}
\]
전류 기준을 바꾸면 \(K_t\) 숫자도 바뀐다. 단위를 함께 저장하지 않으면 토크 추정이 \(\sqrt2\) 배 틀릴 수 있다.

### 예제 D — 관성·마찰·부하 토크
가상값: \(K_t=0.600\,N\,m/A_{peak}\), \(i_q=2.00\,A_{peak}\), \(\omega=10\,rad/s\), \(\alpha=20\,rad/s^2\), \(B=0.010\,N\,m\,s/rad\), \(T_c=0.050\,N\,m\), \(T_L=0.150\,N\,m\).
\[
T_e=K_ti_q=1.200\,N\,m
\]
\[
J=\frac{1.200-0.010(10)-0.050-0.150}{20}
=\frac{0.900}{20}=0.0450\,kg\,m^2
\]
검산: \(0.045(20)+0.010(10)+0.050+0.150=1.200\,N\,m\). 실제 식별에서는 이 한 점으로 네 파라미터를 분리할 수 없다.

### 예제 E — 감속비로 관성 반사
가상 부하 관성 \(J_L=0.90\,kg\,m^2\), 감속비 \(N=5\).
\[
J_{L,ref}=0.90/5^2=0.0360\,kg\,m^2
\]
모터 관성 \(0.0090\,kg\,m^2\)를 더하면 이상적인 모터 축 합성 관성은 \(0.0450\,kg\,m^2\). 탄성·손실·백래시는 별도 모델이다.

### 예제 F — x4 엔코더 스케일
가상 incremental encoder: A-channel 2500 cycles/rev, x4 decoder, motor-shaft mounting, 감속비 \(N=5\).
\[
C_{motor}=2500(4)=10000\,count/rev
\]
\[
\Delta\theta_m=2\pi/10000=0.000628319\,rad/count
\]
\[
C_{load}=10000(5)=50000\,count/load\ rev
\]
x4가 이미 포함된 10000 CPR 제품을 4배 더 곱하면 4배 scale error다.

### 예제 G — \(K_t\) 불확도 전파
가상 측정 \(T=1.200\pm0.010\,N\,m\), \(I=2.000\pm0.020\,A\). 두 ±값이 독립 표준불확도라고 가정.
\[
K_t=T/I=0.600\,N\,m/A
\]
\[
\frac{u(K_t)}{K_t}=
\sqrt{(0.010/1.200)^2+(0.020/2.000)^2}=0.01302
\]
\[
u(K_t)=0.00781\,N\,m/A
\]
따라서 \(K_t=0.600\pm0.0078\,N\,m/A\) (1σ, 독립성 가정). 상관, zero offset, alignment, torque ripple, current bandwidth가 있으면 추가한다.

### 예제 H — encoder quantization 위치 오차
예제 F의 10000 count/rev에서 1 count는 \(0.0006283\,rad=0.0360°\). 이상 양자화 오차 ±0.5 count의 균등분포 표준불확도는 \(0.5/\sqrt3=0.2887\) count, 즉 \(0.0001814\,rad\). encoder absolute accuracy, mounting error, interpolation error는 포함하지 않는다.

## 8. Evidence-based commissioning gates
이 절은 향후 승인 절차를 설계하기 위한 **상태/증거 정의**다. 현재 실행하지 않는다. 각 gate는 이전 gate 기록과 독립 reviewer sign-off가 있어야 다음 단계 후보가 된다. NO STACK / NO POWER는 현재 유지된다.

| Gate | 이름 | 필요한 증거 | Stop/hold 조건 |
|---|---|---|---|
| G0 | Requirements & document baseline | 모터/부하/전원/피드백 요구사항, revision, 공식 문서, hazard log, interface contract | 핵심 정격/모델 불명, 문서 revision 충돌, safety owner 없음 |
| G1 | No-power sample identity inspection | 샘플 ID/revision, 커넥터/극성/점퍼/절연 경계의 승인된 체크 기록 | 실물 revision/pin-1/점퍼/접지 미확인, 모호한 회로/배선 |
| G2 | Logic-only verification plan | firmware build provenance, pinmux/ADC/PWM mapping review, fault logic/watchdog/state tests, 별도 승인된 절차 | 이 장에서는 전원 공급 금지. 승인 전 실행 불가 |
| G3 | Feedback/current-measurement validation plan | encoder scaling/direction/index evidence, current sensor offset/gain/polarity calibration, uncertainty | encoder phase ambiguity, ADC clipping, invalid calibration, hardware trip unknown |
| G4 | Current-loop characterization plan | \(R_s,L_d,L_q,\psi_f\), sensor transfer/delay, PWM/ADC timing, voltage headroom, protection limits, independent stop path | 파라미터/evidence 누락, current/voltage/thermal/regen envelope 미정 |
| G5 | Speed-loop tuning plan | verified \(K_t,J,B,T_c,T_L\), load range, speed estimator delay, current-loop Bode/phase margin, saturation/anti-windup | mechanical resonance, poor excitation, torque convention mismatch, unstable inner loop |
| G6 | Position-loop & trajectory plan | encoder scale/accuracy, following-error limit, travel/stop, trajectory constraints, command ownership/fault transitions | encoder invalid, travel/end-stop/guard undefined, outer loop unstable |
| G7 | Load/duty/thermal/regen qualification plan | duty cycle, winding/inverter thermal evidence, bus energy path, supply sink/brake capability, worst-case load/fault response | regen path/thermal model/energy capacity unknown, unguarded motion |

**현재 상태:** G0의 문서 기반 개념 요구사항 일부만 존재한다. G1 이후의 실물 확인은 하지 않았다. 이 장에서는 어떤 gate도 실물 통과로 표시하지 않는다.

### 8.1 Tuning order and evidence
1. **Current loop:** current sensor polarity/offset/gain, ADC sample instant, PWM-to-ADC delay, \(R_s,L_d,L_q\), DC bus, modulation saturation, anti-windup을 검증한다. Chapter 16 PI 초기식은 모델값이다. 실제 loop gain/phase 또는 step response 없이 gain 확정 금지.
2. **Speed loop:** current loop 검증 뒤 \(K_t,J,B,T_c,T_L\), speed estimate latency, torque/current/voltage/thermal limits를 확인한다. 이상 PI pole placement는 초기 분석이다. 실측 frequency response, load variation, saturation 및 phase margin 없이 운전 gain으로 채택하지 않는다.
3. **Position loop:** encoder scaling/accuracy/direction/index, mechanical resonance/backlash, travel limit, trajectory/following-error limits를 확인한다. position P + speed PI 구조를 먼저 검토하고 nested integrator 추가 시 별도 anti-windup/bumpless transfer를 설계한다.
4. 각 loop 결과는 controller build ID, parameter set ID, test condition, raw trace hash, uncertainty, reviewer와 함께 저장한다. 한 번에 하나의 loop 또는 parameter group만 바꿔 원인 추적성을 유지한다.

### 8.2 Hard stop semantics
다음 중 하나면 출력을 계속하지 않는 상태로 전환하고 원인을 기록한다: parameter CRC/schema invalid, sensor stale/out-of-range, encoder illegal transition or direction mismatch, ADC clipping/offset drift, current/voltage/temperature limit, bus overvoltage/regen capacity uncertain, repeated deadline miss, watchdog reset, unexpected torque, following error, guard/estop unavailable, operator communication loss. 재무장은 원인 해소와 별도 권한자의 증거 검토 후에만 가능하다. CRC 정상은 파라미터가 안전하다는 뜻이 아니다.

## 9. Parameter record, version, CRC and rollback

### 9.1 Canonical record
최소 필드:
- magic, schema_version, record_length, sequence_number
- project_id, sample_id, motor_id, encoder_id
- firmware_build_id, hardware_revision, measurement_record_ids
- parameter_values와 각 값의 고정 단위/기준/상태/evidence grade
- created_utc, review_status, supersedes_record_id
- crc_algorithm, crc_value, 마지막에 기록하는 commit_marker

실수 값은 IEEE-754 format 또는 명시적 fixed-point로 직렬화하고 byte order, field order, padding, NaN/Inf 처리, unit conversion을 규정한다. JSON 텍스트를 CRC 입력으로 삼으면 key ordering, whitespace, number formatting, Unicode normalization을 canonicalize해야 한다. 고정 schema binary payload가 더 단순할 수 있다.

### 9.2 CRC and atomic update
AEL 후보 설계는 CRC-32C(Castagnoli)를 검토할 수 있다. polynomial/reflection/init/xorout/check vector를 명시한다. CRC-32C 표준 check vector "123456789"는 0xE3069283이다. CRC는 우발적 손상 탐지용이며 악의적 변경 방지/인증(authentication)을 제공하지 않는다.

이중 슬롯 A/B 업데이트 원칙:
1. 현재 active slot을 보존하고 inactive slot에 새 sequence header+payload를 쓴다.
2. write/readback 후 schema, length, unit/range, CRC를 재검증한다.
3. 검증된 경우에만 마지막 commit marker를 원자적으로 기록한다.
4. 부팅 시 두 slot을 독립 검증하고 유효한 것 중 최신 committed record를 선택한다.
5. 새 record가 잘못되었거나 write 중 전원이 사라졌으면 이전 유효 slot으로 복귀하고 fault/event를 남긴다.
6. flash erase/program granularity, endurance, wear-leveling, reset/power-failure behavior는 실제 MCU reference manual/errata와 검증된 NVM driver에 맞춘다.

ST AN4894는 지원 STM32 제품군에서 2개 이상 flash page, CRC, wear-leveling 및 power-failure recovery를 포함한 EEPROM emulation을 설명한다. 이는 후보 MCU 확정 전 일반 참고이지 AEL MCU/저장영역 구현 확정이 아니다.

### 9.3 Range validation and rollback
CRC가 맞아도 값은 잘못될 수 있다. 부팅 시 schema, unit, finite number, allowed engineering range, cross-field consistency, motor/encoder identity, firmware compatibility, evidence grade와 reviewer approval을 검증한다. 이전 승인 파라미터로 rollback하고 audit event를 남긴다. 파라미터가 바뀌면 tuning evidence는 새 parameter set ID에 귀속된다.

## 10. Host/SIL test plan and fault injection
**Host test**는 식별 수식·단위·record parser·CRC·회귀 rank 조건을 CPU 독립적으로 검증한다. **SIL**은 합성 PMSM/기계 플랜트에 controller와 estimator를 연결해 동역학/노이즈/지연/포화를 검증한다. 둘 다 실제 MCU timing, power stage, encoder electrical interface, thermal behavior 또는 물리 안전을 증명하지 않는다.

| ID | 시험 | 입력/주입 | 기대 결과 |
|---|---|---|---|
| H18-01 | Mechanical LS recovery | 알려진 \(J,B,T_c,T_L\), 양방향 excitation | 허용오차 내 recovery |
| H18-02 | Rank deficiency | \(\alpha,\omega\) 상수/선형 종속 | singular/ill-conditioned reject |
| H18-03 | Torque convention | peak↔RMS mismatch | schema/convention mismatch 경고/reject |
| H18-04 | Encoder x1/x2/x4 | PPR 동일, multiplier 변경 | count scale 1/2/4배 |
| H18-05 | Quantization | 저속 소수 count/window | speed uncertainty 증가 보고 |
| H18-06 | Sensor bias | current/torque offset step | residual/parameter drift alarm |
| H18-07 | CRC corruption | payload bit flip | invalid, 이전 slot rollback |
| H18-08 | Torn write | commit marker 전 reset | incomplete record 무시 |
| H18-09 | Schema incompatibility | unknown major schema | fail-safe load rejection |
| H18-10 | NaN/Inf/range abuse | 비유한 값/범위 초과 | reject, output inhibit |
| H18-11 | Thermal drift | \(R_s(T),\psi_f(T)\) synthetic drift | confidence/validity 갱신, limit 자동 완화 금지 |
| H18-12 | Saturation | current/voltage clamp | anti-windup, estimator runaway 방지 |
| H18-13 | Encoder direction | A/B swap | direction mismatch detect |
| H18-14 | Missing index | Z pulse absent | index-dependent mode not ready |
| H18-15 | Load step | \(T_L\) step | residual detect, bounded response |
| H18-16 | Friction reversal | Coulomb sign switch/stiction | simple model mismatch flagged |
| H18-17 | Stale sample | timestamp age 초과 | invalid feedback, controlled inhibit |
| H18-18 | Parameter rollback | newest slot CRC fail | previous committed set 선택 |
| H18-19 | Loop delay | extra sample/PWM delay | phase-margin/SIL regression detect |
| H18-20 | False confidence | low excitation + low residual | covariance/conditioning이 valid grade 차단 |

### 10.1 Host acceptance
- known synthetic data에서 \(J,B,T_c,T_L\)를 선언한 허용오차 내 회복.
- rank-deficient 데이터는 reject; false confidence를 만드는 정규화 금지.
- encoder count scale/rad-count는 정확한 rational 계산과 일치.
- CRC corruption/torn-write/schema/range fault는 invalid 후보를 로드하지 않음.
- deterministic, seeded/analytic, target hardware 독립 테스트.
- 기존 CI의 unittest discovery에서 실행.

### 10.2 SIL acceptance
SIL은 dq voltage/current dynamics, inverter saturation/dead-time approximation, current-loop delay, speed/position loops, encoder quantization/latency, friction/load disturbance, DC bus/regen energy, thermal state와 fault를 모델링한다. parameter corners와 sensor/actuator faults를 sweep한다. truth vs estimate, residual, covariance, saturation time, phase/gain margin, fault response를 비교한다. SIL 출력은 SIMULATED이며 MEASURED로 승격하지 않는다.

## 11. Claim-level source cross-check and limitations
- **PMSM electrical identification:** IEEE Access 2026 review, IEEE Transactions on Power Electronics 2021 impedance method, IEEE 2021 online-estimation overview가 offline/online 방법과 identifiability/rank-deficiency 문제를 각각 다룬다. staged estimation과 excitation 요구를 뒷받침하지만 보편적으로 최선인 단일 estimator를 제시하지 않는다.
- **Mechanical identification:** IEEE Access 2026 review는 inertia/friction 추정과 torque/speed measurement 의존성을 다룬다. ABB AN00300은 자사 서보의 load-inertia identification 절차를, Mitsubishi servo training 자료는 가속/감속 중 current/speed 기반 inertia-ratio estimation을 설명한다. 실제 AEL setting으로 전용할 수 없다.
- **Encoder scaling:** NI quadrature guide는 x1/x2/x4 edge counting을 구분하고 US Digital은 encoder cycles와 multiplied counts의 차이를 설명한다. native resolution과 decoder multiplier를 별도 저장해야 한다.
- **Uncertainty:** NIST TN 1297과 GUM이 propagation framework를 제공한다. RSS는 독립성 가정이 정당할 때만 적용하며 상관/체계 효과를 고려한다.
- **Persistence:** ST AN4894는 지원 STM32 제품의 CRC, 다중 flash page, wear leveling, power-failure recovery를 설명한다. RFC 3385는 CRC error detection과 residual undetected errors를 논한다. CRC는 cryptographic integrity가 아니다.
- **Source limitations:** review는 이질적 방법을 요약하며, vendor manual은 특정 제품에 한정된다. 제조사 데이터시트는 서로 다른 convention을 쓸 수 있다. 어떤 출처도 AEL-002 실물 파라미터/안전 한계/검증된 커미셔닝 절차를 제공하지 않는다.

## 12. Review questions with answers
1. **왜 \(R_s\) 숫자 하나만으로 부족한가?** 온도, 권선 결선, 상/선간 환산, AC 주파수, 측정 배선이 측정량을 정의하기 때문이다.
2. **왜 \(L_d,L_q\)가 다른가?** rotor saliency와 saturation/cross-saturation 때문이며 SPMSM의 등가는 근사다.
3. **왜 online estimation이 자동으로 우수하지 않은가?** excitation, 모델, 센서, identifiability에 의존하고 편향/발산할 수 있다.
4. **왜 일정 속도 시험으로 \(J\)를 못 찾는가?** \(\alpha=0\)이면 회귀에서 inertia 계수 정보가 없다.
5. **왜 양방향 회전이 필요한가?** Coulomb friction의 부호와 constant load/offset을 분리하기 위해서다.
6. **왜 \(K_t\)는 숫자만 저장하면 안 되는가?** phase current peak/RMS와 Park normalization에 의존하고 IPMSM reluctance torque도 변한다.
7. **왜 x4가 틀릴 수 있는가?** 데이터시트가 이미 multiplied counts로 정의하면 중복 배율이 된다.
8. **왜 CRC만으로 충분하지 않은가?** accidental corruption 일부를 검출하지만 인증이나 engineering validity를 증명하지 않는다.
9. **왜 이전 parameter slot을 보존하는가?** torn write나 invalid update가 last-known-good을 파괴하지 않게 한다.
10. **재현 가능한 측정이란?** raw data, 조건, 계측기/교정, 절차 revision, 불확도, software revision, reviewer가 묶여 있는 것이다.
11. **왜 current loop를 먼저 튜닝하는가?** outer loops는 예측 가능한 torque actuator를 전제로 하므로 inner loop 미검증은 상위 튜닝을 무효화한다.
12. **green host/SIL test가 증명하는 것은?** 테스트한 software/model case 통과뿐이며 MCU timing, power-stage, thermal, safety를 증명하지 않는다.

## 13. Acceptance checklist
- [x] Parameter definitions, units, coordinate/current conventions and ambiguities documented.
- [x] Offline/online identification and rank-deficiency limitations documented.
- [x] \(R_s,L_d,L_q,\psi_f,K_t,J,B,T_c,T_L\), encoder scale and uncertainty included.
- [x] Fully solved virtual examples include units and intermediate arithmetic.
- [x] Evidence-based gates, tuning order, stop conditions and rollback documented.
- [x] Host/SIL plan and 20 fault-injection cases documented.
- [x] Claim-level multi-source cross-check and source limitations documented.
- [x] AEL-002 actual motor/load/encoder/power/instrument data remain TBD.
- [x] NO STACK / NO POWER preserved; no physical action performed.
- [ ] Host tests pass on exact candidate SHA (pending CI).
- [ ] Independent engineering review of source register/equations (pending review).

## 14. Chapter boundary
This chapter defines how to identify and manage parameters; it does not identify the actual AEL-002 motor. No current/speed/position gains, hardware limits, parameter values, test permissions, certification or product readiness are approved. Next safe work: machine-readable host tests and parameter-record schema, then keep the project queue gated on real requirements and review.
