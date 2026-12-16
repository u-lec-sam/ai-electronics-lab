# 14장 — 전력 반도체와 게이트 드라이버 아키텍처

> **핵심 질문:** MCU의 작은 논리 신호로 어떻게 큰 모터 전류를 안전하게 스위칭할까? 전력 스위치, 게이트 드라이버, 전원, PCB 기생성분, 보호회로를 하나의 동적 시스템으로 이해한다.

이 장에서는 실리콘 MOSFET(silicon MOSFET), enhancement-mode GaN HEMT, IGBT의 일반적인 소자 특성과 게이트 구동 방식을 비교한다. SiC MOSFET은 비교가 필요한 범위에서만 다룬다. 특정 AEL-002 전력소자나 드라이버를 선정하지 않는다. 실제 DC 버스 전압, 상전류, 게이트 전압, 게이트 저항, 데드타임, 보호 임계값과 열 설계는 모두 TBD다.

## 1. 학습 목표와 안전 경계

학습 후 다음을 할 수 있어야 한다.

1. MOSFET, e-mode GaN, IGBT의 전도·스위칭 특성과 주요 손실 항목을 구분한다.
2. gate charge, Miller plateau, source/sink current와 switching time의 관계를 계산한다.
3. gate loop, power loop, common-source/emitter inductance, dv/dt·di/dt를 설명한다.
4. deadtime의 shoot-through 방지와 reverse-conduction 손실 trade-off를 계산한다.
5. bootstrap, isolated bias, low-side supply 구조의 장단점을 설명한다.
6. UVLO, Miller clamp, OCP, DESAT, soft turn-off, fault latch의 역할과 한계를 구분한다.
7. 가상 conduction/switching/gate-drive/bootstrap/fault-energy 계산을 수행한다.
8. double-pulse 및 gate waveform 검증 템플릿을 작성한다.
9. 핵심 주장을 여러 공식·전문 자료로 교차검증하고 적용 범위를 기록한다.

**NO STACK / NO POWER.** 이 장의 계산과 시험 계획은 보드를 쌓거나 전원을 인가하는 허가가 아니다. BOOSTXL/SENS007 실물 리비전·배선·점퍼·접지 상태는 확인되지 않았다. 어떤 gate waveform 측정이나 double-pulse test도 승인·수행하지 않는다.

## 2. 세 가지 전력 스위치의 차이

전력 스위치는 모터 전류의 흐름을 제어하는 전자식 밸브다. 게이트 드라이버(gate driver)는 스위치의 게이트(gate)에 필요한 전하를 빠르게 공급하고 회수한다. 따라서 게이트 핀의 논리 전압뿐 아니라 전하량, 구동 전류, 전압 한계, 기생 인덕턴스, 절연 구조와 고장 시 동작까지 함께 고려해야 한다.

| 특성 | Silicon MOSFET | e-mode GaN HEMT | IGBT |
|---|---|---|---|
| 제어 단자 | 절연 게이트(insulated gate) | 절연 게이트(insulated gate) | 절연 게이트(insulated gate) |
| 정상 도통 모델 | \(I^2R_{DS(on)}\) | \(I^2R_{DS(on)}\) | 대략 \(V_{CE(sat)}I\) |
| 역방향 전류 | 바디 다이오드(body diode)/채널 | 역방향 채널 도통(reverse channel conduction); 일반적인 Si 바디 다이오드와 구조가 다름 | 보통 역병렬 다이오드(antiparallel diode)와 함께 사용 |
| 스위칭 특성 | 게이트 전하와 다이오드 역회복 영향 | 매우 빠른 스위칭 에지가 가능하지만 게이트 전압 여유가 작을 수 있음 | 턴오프 꼬리 전류(tail current) 때문에 MOSFET보다 턴오프가 느릴 수 있음 |
| 구동 시 주의 | Qg, Miller, VGS 한계, 바디 다이오드 | 좁은 게이트 전압 범위, 낮은 문턱전압, 낮은 인덕턴스의 루프 | VGE, DESAT, 단락 내량, 완만한 턴오프 |
| 일반 적용 경향 | 저·중전압부터 고전압까지 폭넓음 | 고주파·고효율, layout/drive 민감 | 높은 전압·전류 영역에서 활용 |

표는 기술적 경향을 요약한 것이며 모든 소자에 적용되는 정격 비교표가 아니다. 실제 부품을 선택할 때는 정확한 부품 번호의 데이터시트에서 안전 동작 영역(SOA), 스위칭 에너지, 과도 열 임피던스, 애벌랜치/반복 정격과 단락 관련 데이터를 확인해야 한다.

### 2.1 Silicon MOSFET

MOSFET의 온 상태 도통은 대략 \(R_{DS(on)}\)으로 모델링한다.

\[
P_{cond}\approx I_{D,rms,on}^{2}R_{DS(on)}(T_J,V_{GS})
\]

RDS(on)은 접합 온도(junction temperature)와 게이트 전압에 따라 달라진다. 데이터시트의 25°C 대표값(typical)만으로 최악 조건의 손실을 계산해서는 안 된다. 바디 다이오드의 역회복(reverse recovery)과 출력 커패시턴스의 충·방전도 스위칭 손실에 영향을 준다.

### 2.2 Enhancement-mode GaN HEMT

Enhancement-mode GaN은 게이트 전하가 작고 빠른 스위칭이 가능하지만, 허용 게이트 전압 범위는 실리콘 MOSFET과 다를 수 있다. 일부 소자는 권장 턴온 전압이 약 5 V 수준이고 절대최대 게이트 전압 범위가 훨씬 좁다. 이 예시 수치를 다른 GaN 부품에 그대로 적용해서는 안 된다.

GaN의 문턱전압(threshold)이 낮으면 공통 소스 인덕턴스(common-source inductance), 접지 바운스(ground bounce), Miller 전류가 만드는 작은 게이트 교란만으로도 오동작 턴온(false turn-on)이 발생할 수 있다. 정확한 게이트 전압, 클램프 방식과 음전압 바이어스 허용 여부는 해당 부품 데이터시트를 따라야 한다.

GaN은 실리콘 MOSFET의 일반적인 바디 다이오드와 동일한 구조가 아니다. 역방향 채널 도통 전압이 커질 수 있으므로 데드타임 동안 역방향 도통이 길어지면 손실이 증가할 수 있다. 역회복 전하가 매우 작은 소자도 있지만, 그렇다고 출력 커패시턴스(COSS)의 충·방전 전하와 역방향 도통 손실까지 사라지는 것은 아니다.

### 2.3 IGBT

IGBT는 게이트로 제어하지만 양극성 소수 캐리어 도통 특성을 가지므로 온 상태 전압 강하를 \(V_{CE(sat)}\)로 표현하는 경우가 많다. 아래의 \(I_{C,avg,on}\)은 도통 구간 안에서의 평균 전류다. 전체 주기 평균 전류를 사용하는 경우에는 도통 듀티를 별도로 반영해야 한다.

\[
P_{cond}\approx V_{CE(sat)} I_{C,avg,on}
\]

정확한 손실 계산에는 전류 파형과 스위칭 상태별 듀티를 사용한다. IGBT에서는 턴오프 꼬리 전류, 단락 내량 시간, DESAT 블랭킹 시간과 게이트 턴오프 전략이 중요하다. IGBT용 게이트 전압·UVLO·음전압 바이어스를 MOSFET이나 GaN에 그대로 적용해서는 안 된다.

### 2.4 전력 소자 선택 전에 비교할 데이터

- \(V_{DS}/V_{CE}\) 정격과 과도 오버슈트 여유
- 연속/펄스 전류 정격의 케이스·PCB·온도 조건
- 온도·전류에 따른 RDS(on) 또는 VCE(sat)
- Qg, Qgd, Qgs, Ciss/Coss/Crss 및 측정 조건
- Eon/Eoff, 역회복, Qrr, Qoss/Eoss
- SOA, 단락 내량, 애벌랜치 조건
- 열 저항/임피던스, 과도 열 임피던스 Zth, 패키지/레이아웃
- 게이트 절대최대 정격, 권장 턴온/턴오프 바이어스, 누설
- 드라이버 소스/싱크 능력, 전파 지연, CMTI, UVLO
- 제품 수명 주기, 품질 인증, 패키지와 공급망

## 3. 게이트 전하(gate charge)와 Miller plateau

### 3.1 게이트는 전하를 요구한다

MOSFET/IGBT의 게이트는 단순한 논리 입력이 아니라 커패시턴스와 비선형 전하 특성을 가진다. 데이터시트의 게이트 전하 곡선(gate charge curve)은 보통 특정 드레인/컬렉터 전압, 드레인/컬렉터 전류와 게이트 전압 조건에서 측정된다.

- \(Q_{GS}\): 게이트-소스 전하 구간
- \(Q_{GD}\): 게이트-드레인 Miller 전하 구간
- \(Q_G\): 전체 게이트 전하
- \(C_{ISS}, C_{OSS}, C_{RSS}\): 소신호 커패시턴스 표기다. 전압에 따라 달라지며 Qg와 같은 값이 아니다.

Miller plateau 구간에서는 게이트 전압이 비교적 일정하게 유지되는 동안 드레인-소스/컬렉터-이미터 전압이 변한다. 이 구간에 공급되는 드라이버 전류가 스위칭 전이 시간과 손실에 큰 영향을 준다.

### 3.2 게이트 전류의 1차 근사

전체 게이트 전하를 전이 시간 동안 이동시키는 평균 전류의 1차 근사는 다음과 같다.

\[
I_{G,avg}\approx \frac{Q_G}{t_{transition}}
\]

Miller 구간의 전류는 다음과 같이 단순 근사할 수 있다.

\[
I_{G,M}\approx
\frac{V_{DRV}-V_{PL}}
{R_{DRV}+R_{G,ext}+R_{G,int}}
\]

\[
t_M\approx\frac{Q_{GD}}{I_{G,M}}
\]

여기서 드라이버 출력 저항은 소스/싱크 방향, 출력 전류·전압·온도에 따라 달라진다. 위 식은 턴온 방향의 단순 근사이며, 턴오프 전류는 오프 바이어스 전압과 싱크 경로 임피던스를 사용해 별도로 계산해야 한다. 실제 게이트 파형은 비선형 Cgd, 게이트 루프 인덕턴스, 공통 소스 인덕턴스, 드라이버 전류 제한, Miller plateau와 기생 링잉의 영향을 받는다.

### 3.3 게이트 저항(gate resistor)의 절충 관계

- Rg를 낮추면 게이트 전류가 증가해 스위칭이 빨라질 수 있다. 스위칭 손실은 줄 수 있지만 dv/dt·di/dt, 오버슈트, 링잉, EMI, 오동작 턴온과 다이오드 역회복 스트레스가 커질 수 있다.
- Rg를 높이면 스위칭 에지가 느려져 링잉/EMI가 줄 수 있지만 스위칭 전이 시간과 스위칭 손실이 증가한다.
- 턴온과 턴오프 저항을 분리하면 각 방향의 구동 속도를 독립적으로 조정할 수 있다. 이를 위해 다이오드 또는 분리 출력형 드라이버 구조가 필요할 수 있다.
- 외부 게이트 저항은 가능한 한 게이트 핀 가까이에 배치하고 Kelvin source/emitter 귀환 경로를 검토한다.

Rg는 계산만으로 확정하지 않는다. 정확한 소자·드라이버·PCB, 버스 전압, 부하 전류, 온도, 스위칭 주파수와 EMI 목표를 반영해 검증해야 한다.

## 4. 게이트 루프·전력 루프와 Miller 오동작 턴온

### 4.1 서로 연결된 두 루프

**게이트 루프(gate loop):** 드라이버 전원 바이패스 → 드라이버 출력 → 게이트 저항 → 게이트 → Kelvin source/emitter 귀환 → 드라이버 접지.

**전력 루프(power loop):** DC 링크 커패시터 → 상측/하측 스위치 → 부하/전류 천이 경로 → DC 링크 커패시터.

두 루프는 게이트 커패시턴스와 공유 소스/이미터 인덕턴스를 통해 결합한다. 게이트 귀환 경로를 전력 전류 경로와 공유하면 공통 소스 인덕턴스가 게이트 기준 전위를 흔든다.

### 4.2 Miller 전류와 소스 인덕턴스

드레인 전압이 빠르게 변하면 게이트-드레인 커패시턴스를 통해 변위 전류가 흐른다. 이 근사식의 \(C_{GD,eff}\)는 해당 전압 구간의 유효 미분 커패시턴스다. 데이터시트의 단일 소신호 C RSS 값을 전압 범위 전체에 상수로 적용하지 말고, 가능하면 게이트 전하 곡선이나 비선형 커패시턴스 자료를 사용한다.

\[
I_{Miller}\approx C_{GD,eff}\frac{dV_{DS}}{dt}
\]

오프 상태 게이트 임피던스에 이 전류가 흐르면 게이트 전압이 상승해 오동작 턴온을 일으킬 수 있다.

공유 소스 인덕턴스는

\[
V_L=L_S\frac{di}{dt}
\]

전압을 만들어 게이트-소스 기준을 흔든다. 실제 극성은 전류 방향과 레이아웃 기준에 따라 달라진다.

대응 방법:
- 전력 소스 경로와 Kelvin source/emitter 경로를 분리
- 게이트 루프의 길이와 면적 최소화
- 드라이버를 전력 스위치 가까이에 배치
- 턴오프 싱크 임피던스와 Rg,off 검토
- 필요하면 능동 Miller clamp 또는 음의 오프 바이어스 검토
- 드라이버 CMTI, 입력 필터, UVLO, 출력 클램프 확인
- 스위치 노드 dv/dt와 게이트 파형을 함께 측정

음의 게이트 바이어스가 모든 소자에 안전한 해결책은 아니다. 게이트 절대최대 정격과 드라이버 전원 범위를 모두 확인해야 한다.

### 4.3 가상 Miller 전류 계산

가정: \(C_{GD,eff}=40\ pF\), \(dV_{DS}/dt=20\ V/ns\).

\[
I_M=40\times10^{-12}\times20\times10^9=0.8\ A
\]

이 단순 계산에서는 순간적으로 약 0.8 A의 변위 전류가 흐를 수 있다. 실제 전류는 전압 의존 커패시턴스, 레이아웃, 드라이버 클램프와 게이트 임피던스에 좌우된다. 이 수치는 특정 AEL 소자의 값도 실제 측정값도 아니다.

오프 경로 임피던스를 가상으로 1.5 Ω라 단순화하면 \(V=IR=1.2 V\)가 된다. 문턱전압이 낮은 소자에서는 큰 교란일 수 있으므로 클램프와 레이아웃을 검토해야 한다. 이 단순 모델은 과도 파형 예측을 대신하지 않는다.

## 5. 데드타임(deadtime)과 직류단 단락(shoot-through)

### 5.1 데드타임이 필요한 이유

하프 브리지의 상측(high-side)과 하측(low-side) 스위치가 동시에 도통하면 DC 버스가 직접 단락되는 shoot-through가 발생할 수 있다. PWM 논리 신호의 두 에지가 겹치지 않더라도 실제 소자의 턴오프가 늦거나 전파 지연이 서로 다르면 교차 도통(cross-conduction)이 발생할 수 있다.

반대로 데드타임이 지나치게 길면 부하 전류가 바디 다이오드 또는 역방향 도통 경로로 흐르는 시간이 늘어난다. 다이오드 전압 강하와 역방향 도통 손실, 전류 왜곡 및 토크 리플이 커질 수 있다.

### 5.2 최악 조건 데드타임 예산

정의:
- \(t_{off,path,max}\): 턴오프 대상 소자의 입력 명령부터 실제 전류 도통이 충분히 끝날 때까지의 최악 시간
- \(t_{on,path,min}\): 턴온 대상 소자의 입력 명령부터 도통이 시작될 때까지의 최소 시간
- \(t_{skew}\): 위 경로 지연에 아직 포함되지 않은 드라이버 채널/소자 간 전파 지연 불일치
- \(t_{jitter}\): 타이머/논리 회로의 타이밍 불확실성
- \(t_{margin}\): 추가 설계 여유

\[
t_{dead,min}\ge
t_{off,path,max}-t_{on,path,min}
+t_{skew}+t_{jitter}+t_{margin}
\]

이 식은 개념적인 최악 조건 시간 예산이다. 데이터시트의 전파 지연과 상승/하강 시간 정의를 확인하고 동일한 기준점으로 환산해야 한다. 소자의 전류가 완전히 끊기는 시점은 게이트 전압 문턱값 하나만으로 정확히 정의되지 않을 수 있으므로 실제 파형과 부하 전류를 함께 고려한다. 각 항에 이미 포함된 지연을 \(t_{skew}\)에 다시 더하지 않도록 중복 계상을 피한다.

고정 데드타임은 구현이 단순하지만 모든 조건에서 충분한 안전 여유와 높은 효율을 동시에 확보하기 어렵다. 적응형 데드타임(adaptive deadtime)은 VGS 감지/핸드셰이크를 이용할 수 있지만, 감지 노이즈·블랭킹·고장 동작과 소자별 타이밍을 검증해야 한다.

### 5.3 가상 데드타임 계산

가정:
- 턴오프 대상 경로의 최악 시간: 120 ns
- 턴온 대상 경로의 최소 시간: 65 ns
- 채널 지연 불일치와 지터의 합: 25 ns
- 추가 설계 여유: 20 ns

\[
t_{dead,min}=120-65+25+20=100\ ns
\]

100 ns는 이 가상 조건에서의 계산 결과다. 실제 AEL-002 deadtime 설정값이 아니다. 실제 값은 exact switch/driver, temperature, current, voltage, gate resistance, PWM timing, propagation tolerance로 결정한다.

## 6. 게이트 드라이버 토폴로지와 바이어스 전원

### 6.1 로우사이드·하프 브리지 레벨 시프트·절연형 드라이버

| 구조 | 장점 | 주의점 |
|---|---|---|
| 접지 기준 로우사이드 | 구조가 단순하고 로우사이드 MOSFET 구동에 적합 | 하이사이드 부유 기준에는 직접 사용할 수 없음 |
| 하프 브리지 레벨 시프트 | 하이사이드/로우사이드 통합, 부트스트랩 사용 가능 | 듀티/온타임 갱신 제한, 하이사이드 과도/음의 VS 정격 확인 필요 |
| 단일/이중 채널 절연형 | 갈바닉 절연과 독립 부유 전원 제공 가능 | 절연 정격/수명, CMTI, 연면/공간 거리, 절연 전원 검토 필요 |
| 변압기/펄스 구동 | 절연 및 높은 dv/dt 환경에서 활용 가능 | 펄스 폭/듀티, 리셋, 자기 부품, 기동 조건 검토 필요 |

절연 전압 숫자 하나만으로 동작 전압이나 안전 절연 적합성을 판정하지 않는다. 강화/기본 절연, 연면 거리, 공간 거리, 오염 등급, 고도, 재료 그룹, 과도 전압, 수명, 인증 및 PCB 구현을 함께 확인해야 한다.

### 6.2 부트스트랩(bootstrap) 전원

전형적인 부트스트랩 회로는 다이오드와 커패시터로 하이사이드 드라이버의 부유 전원을 만든다. 로우사이드 스위치가 켜져 스위치 노드 전압이 낮아질 때 커패시터를 충전하고, 하이사이드가 켜져 스위치 노드가 상승하면 커패시터가 하이사이드 게이트 드라이버에 전원을 공급한다.

장점은 구조가 간단하고 비용이 낮을 수 있다는 점이다. 주요 제한은 다음과 같다.
- 커패시터 충전을 갱신할 로우사이드 도통 구간 필요
- 100% 듀티 또는 긴 하이사이드 온타임에 제약
- 드라이버 정지 전류, 게이트 전하, 레벨 시프트 전하와 누설로 인한 전압 강하
- 기동/저주파/버스트 조건에서 UVLO가 발생할 가능성
- 부트스트랩 다이오드/저항의 전압·전류·역회복 조건

최소 charge budget:

\[
Q_{total}=Q_G+I_{QBS}t_{ON}+Q_{LS}+Q_{leak}+Q_{other}
\]

\[
C_{BOOT}\ge\frac{Q_{total}}{\Delta V_{BS,allow}}
\]

여기서 \(Q_{other}\)는 해당 회로에 존재하는 추가 출력 부하·기생 충전량 등을 뜻하며, 실제 설계에서는 이를 근거에 따라 산정한다. 커패시터 허용오차, DC 바이어스에 따른 용량 감소, 온도·노화, ESR, 최대 재충전 전류, 다이오드·저항 전압 강하, 드라이버 UVLO 및 최대 듀티/온타임도 포함해야 한다.

### 6.3 가상 부트스트랩 계산

가정:
- switch gate charge \(Q_G=60\ nC\)
- high-side driver quiescent current \(I_{QBS}=0.2\ mA\)
- high-side on-time \(t_{ON}=1\ ms\)
- level-shift/leakage allowance \(Q_{LS}+Q_{leak}=20\ nC\)
- 허용 droop \(\Delta V=1.0\ V\)

\[
Q_{total}=60nC+(0.2mA)(1ms)+20nC+0nC
=60+200+20=280nC
\]

\[
C_{BOOT,min}=280nC/1V=280nF
\]

교육용으로 tolerance/derating margin 2배를 가정하면 560 nF 이상의 nominal candidate를 검토할 수 있다. 이는 최종 부품 선택이 아니다. 실제 capacitor의 DC bias derating, ESR, peak current, recharge time, driver vendor equation을 적용해야 한다.

### 6.4 절연 바이어스 전원

절연 전원은 하이사이드 또는 각 스위치 게이트에 독립 바이어스를 공급해 100% 듀티나 긴 온타임의 제약을 완화할 수 있다. 대신 절연 장벽, 연면/공간 거리, 변압기 결합 커패시턴스, CMTI, 바이어스 UVLO, 기동 순서와 절연 전원 고장을 검증해야 한다.

## 7. UVLO·Miller 클램프·OCP·DESAT·완만한 턴오프

### 7.1 저전압 차단(UVLO, Undervoltage Lockout)

드라이버 전원이 부족하면 스위치를 충분히 켜지 못해 도통 손실과 발열이 급증할 수 있다. UVLO는 전원 전압이 임계값 아래일 때 출력을 차단한다. 상승/하강 임계값의 히스테리시스, 출력 상태, 고장 핀과 복구 동작을 데이터시트에서 확인해야 한다.

MCU 리셋, 드라이버 전원 상승 및 절연 바이어스 기동 중에는 게이트 출력이 기본적으로 꺼진 상태가 되도록 설계한다. 입력이 부동(floating)이거나 미정인 상태에서 active-high 활성화가 우발적으로 발생하지 않도록 하드웨어 풀업/풀다운 상태와 입력 논리를 검토한다.

### 7.2 능동 Miller 클램프(active Miller clamp)

게이트 전압이 오프 임계값 아래로 내려간 뒤 낮은 임피던스의 클램프 경로를 연결해 Miller 전류를 흡수한다. 효과는 스위치 게이트와 클램프 사이의 기생 저항·인덕턴스에 크게 좌우된다. 드라이버 내부 클램프가 게이트에서 멀리 떨어져 있으면 외부 클램프보다 효과가 작을 수 있다.

Miller 클램프는 레이아웃, 턴오프 싱크, 음의 바이어스, 소자 문턱전압과 dv/dt를 함께 고려해 평가한다. 모든 설계에 필수라고 단정하지 않는다.

### 7.3 과전류 보호(overcurrent protection)

대표적인 구현 방법은 다음과 같다.
- 션트 저항 + 전류 감지 증폭기 + 비교기
- 집적 전류 감지 또는 MOSFET RDS(on) 감지(소자/제어기별 구현 확인 필요)
- 디새추레이션 감지(DESAT, 주로 IGBT/SiC 드라이버 응용)
- 전력 모듈 내부 센서/진단 기능

보호 임계값을 정할 때는 센서 이득/오프셋, 비교기 오프셋, 블랭킹/필터 지연, 전파 지연, 온도 드리프트, 전류 상승률, 단락 에너지와 오동작 트립 내성을 포함한다. 소프트웨어 ADC 보호는 하드웨어 고속 보호 경로를 대체하지 않는다.

### 7.4 디새추레이션 감지(DESAT)

DESAT은 스위치가 온 상태일 때 VCE/VDS가 예상보다 높아지는 현상을 감지하는 보호 방식이다. IGBT의 단락/과전류 보호에 널리 쓰이며 일부 SiC 드라이버에도 제공된다. 임계값, 블랭킹, 필터, 고전압 다이오드, DESAT 커패시터, 전파 지연과 완만한 턴오프를 함께 설계해야 한다.

DESAT은 모든 저전압 MOSFET/GaN 전력단에 자동으로 적용되는 기능이 아니다. 저전압 MOSFET 구동에는 션트/비교기 기반 OCP가 더 적절할 수 있다. 정확한 드라이버 데이터시트와 소자의 단락 동작 특성을 확인해야 한다.

### 7.5 완만한 턴오프(soft turn-off)와 2단 턴오프(two-level turn-off)

고장이 발생했을 때 게이트를 지나치게 빠르게 끄면 큰 di/dt와 누설 인덕턴스로 인해 과전압이 커질 수 있다.

\[
V_L=L_{stray}\frac{di}{dt}
\]

완만한 턴오프는 게이트 방전 속도를 제어해 과전압을 줄이지만, 스위치가 고장 전류를 흘리는 시간이 늘어 단락 에너지가 커질 수 있다. 최악 조건에서 턴오프 속도와 전압 오버슈트의 절충 관계를 확인하고, 고장 에너지가 소자의 SOA/단락 한계를 넘지 않는다는 분석이 필요하다.

### 7.6 게이트 드라이버 고장의 안전 권한

- 게이트 드라이버 고장 출력은 하드웨어 안전 관리자 또는 MCU 트립 입력에 연결할 수 있다. 다만 실제 토폴로지와 극성은 회로도와 부품 데이터시트를 확인하기 전까지 TBD다.
- 고장 발생 시 PWM 입력 차단과 게이트 출력 억제의 독립 경로를 검토한다.
- 고장 상태와 최초 이벤트 정보를 기록하고 반복 이벤트 및 큐 오버플로를 처리한다.
- 리셋/해제는 고장 원인 소멸 확인과 감독된 재활성화 절차에 연결한다.
- 통신 인터페이스는 고장을 조회할 수 있지만 드라이버 래치나 시스템 안전 래치를 임의로 해제할 수 없다.
- 게이트 드라이버 내부 고장 래치와 시스템 수준 FAULT_LATCH는 서로 다른 상태다.

## 8. 손실과 열의 첫 계산

### 8.1 도통 손실(conduction loss)

Silicon MOSFET 단순 모델:

\[
P_{cond}=I_{D,rms,on}^{2}R_{DS(on),hot}
\]

IGBT 단순 근사:

\[
P_{cond}\approx V_{CE(sat)}I_{C,avg,on}
\]

정확한 인버터 손실은 각 스위치의 도통 구간, 전류 파형, 변조 방식, 다이오드/역방향 전류와 온도를 반영한다. 위 MOSFET 식의 RMS 전류는 해당 스위치의 도통 구간을 기준으로 정의해야 하며, 전체 주기 RMS를 사용한다면 도통 듀티를 포함한 별도 적분이 필요하다.

### 8.2 스위칭 손실(switching loss)

데이터시트 또는 시험 장비에서 얻은 스위칭 에너지를 사용할 수 있는 경우:

\[
P_{sw}=(E_{on}+E_{off})f_{sw}
\]

Eon/Eoff는 버스 전압, 전류, 게이트 저항·전압, 온도, 전류 천이 다이오드와 시험 레이아웃에 따라 달라진다. 서로 다른 시험 조건의 Eon/Eoff 값을 그대로 대입해서는 안 된다.

### 8.3 게이트 구동 전력(gate-drive power)

스위치 한 개의 게이트 구동 전력은 다음과 같이 1차 근사할 수 있다.

\[
P_{gate}\approx Q_G V_{drive} f_{sw}
\]

여러 스위치를 사용하는 경우 채널별 Qg·Vdrive·fsw를 합산한다. 드라이버 정지 전력, 절연 전원 효율, 게이트 저항과 드라이버 출력단의 손실도 더해야 한다. 게이트 구동 전력이 작아 보여도 피크 소스/싱크 전류와 루프 인덕턴스가 스위칭 품질을 좌우한다.

### 8.4 가상 손실 계산

교육용 MOSFET 예:
- 도통 구간 기준 \(I_{D,rms,on}=8 A\)
- hot \(R_{DS(on)}=12 m\Omega\)
- \(E_{on}=0.20 mJ\)
- \(E_{off}=0.15 mJ\)
- \(f_{sw}=20 kHz\)

\[
P_{cond}=8^2\times0.012=0.768 W
\]
\[
P_{sw}=(0.20+0.15)mJ\times20,000=7.0 W
\]
\[
P_{device,approx}=7.768 W
\]

이 예제는 도통 구간과 스위칭 이벤트를 단순화한 가상 계산이다. 7.768 W는 예시한 한 소자의 도통 손실과 스위칭 손실만 합한 값이며, 다이오드/역방향 도통, 출력 커패시턴스, 역회복, 게이트 구동, 배선·버스 손실은 포함하지 않는다. 실제 3상 인버터의 모든 스위치가 같은 RMS 전류를 갖거나 매 주기 동일한 Eon/Eoff를 갖는다고 가정해서는 안 된다.

게이트 구동 전력 예제:
- \(Q_G=60 nC\)
- \(V_{drive}=10 V\)
- \(f_{sw}=20 kHz\)

\[
P_{gate}=60nC\times10V\times20kHz=12mW
\]

이 값은 채널 하나의 이상적인 게이트 충전 에너지 근사다. 6개 채널이면 72 mW이며 드라이버 정지 전력과 절연 전원 손실은 별도로 더해야 한다.

## 9. 고장 에너지(fault energy)와 보호 시간

인덕터에 저장된 에너지:

\[
E_L=\frac12 LI^2
\]

가정: \(L=100\ \mu H\), \(I=10 A\).

\[
E_L=0.5\times100\times10^{-6}\times10^2=5mJ
\]

고장 차단 시 이 에너지는 스위치, 다이오드, 클램프, 스너버, 버스 커패시터 또는 부하 경로로 이동한다. 에너지 크기만으로 어느 부품이 흡수할지 판단할 수 없으므로 실제 회로의 전류 천이 경로와 기생 인덕턴스를 분석해야 한다.

보호 동작의 연쇄 과정:
1. 고장을 나타내는 물리량이 상승한다
2. 센서/비교기/드라이버가 이를 감지한다
3. 필터/블랭킹 시간이 끝난다
4. 논리 회로/드라이버가 고장을 선언한다
5. 게이트 출력이 안전한 오프 상태에 도달한다
6. 전류가 정의된 경로로 천이한다
7. DC 버스와 다른 소자의 전압이 한계 안에 머문다
8. 감독된 해제가 이뤄질 때까지 고장 상태를 래치한다

감지 지연과 소자 턴오프 시간만 계산하고 전류 감쇠, 에너지 전달 경로와 버스 과전압을 생략하면 보호 검증은 불완전하다.

## 10. 연습문제와 전체 풀이

1. MOSFET conduction loss의 단순식을 쓰고 \(I=5 A, R=20m\Omega\)일 때 계산하라.
2. \(Q_G=80nC\), transition time=40ns일 때 평균 gate current 근사는?
3. \(Q_{GD}=24nC\), Miller current=0.8A일 때 Miller time은?
4. \(C_{GD,eff}=30pF\), \(dv/dt=10V/ns\)일 때 Miller current는?
5. \(L=2nH\), \(di/dt=1A/ns\)일 때 inductive voltage는?
6. \(t_{off,max}=150ns, t_{on,min}=70ns, skew+jitter=30ns, margin=20ns\)이면 deadtime budget은?
7. Deadtime을 너무 길게 하면 어떤 손실/왜곡이 증가할 수 있는가?
8. Bootstrap total charge=350nC, allowed droop=0.7V이면 최소 capacitance는?
9. \(Q_G=50nC, V_{drive}=12V, f=25kHz\)일 때 gate power 근사는?
10. \(E_{on}=0.1mJ, E_{off}=0.12mJ, f=30kHz\)일 때 switching loss는?
11. \(L=200\mu H, I=5A\)일 때 stored energy는?
12. DESAT blanking을 무한히 길게 하면 왜 안 되는가?
13. UVLO가 필요한 이유 두 가지는?
14. Miller clamp가 있어도 layout을 최적화해야 하는 이유는?
15. IGBT용 gate voltage를 GaN에 그대로 적용해도 되는가?
16. Driver FLT pin이 clear됐다고 system FAULT_LATCH도 자동 clear해도 되는가?
17. Gate resistor를 줄일 때 함께 확인해야 할 항목은?
18. Datasheet Eon/Eoff를 다른 Vbus/current/Rg 조건에 그대로 사용하면 안 되는 이유는?

**전체 풀이**

1. \(P=I^2R=25\times0.020=0.5W\).
2. \(I=Q/t=80nC/40ns=2A\).
3. \(t=Q/I=24nC/0.8A=30ns\).
4. \(I=C\,dv/dt=30pF\times10V/ns=0.3A\).
5. \(V=L\,di/dt=2nH\times1A/ns=2V\).
6. \(150-70+30+20=130ns\).
7. body diode/reverse conduction interval과 관련 손실, current distortion, torque ripple이 증가할 수 있다.
8. \(C=Q/\Delta V=350nC/0.7V=500nF\). 실제 nominal은 derating/tolerance/ESR/peak current를 더 고려한다.
9. \(P=50nC\times12V\times25kHz=15mW\).
10. \(P=(0.1+0.12)mJ\times30kHz=6.6W\).
11. \(E=0.5\times200\mu H\times25=2.5mJ\).
12. blanking이 길면 실제 short-circuit/overcurrent 감지가 늦어져 device withstand time과 energy limit을 초과할 수 있다.
13. supply 부족 시 switch가 충분히 on되지 않아 과도한 conduction loss/열이 생길 수 있고, startup/brownout에서 불완전한 gate state가 생길 수 있다.
14. clamp path의 parasitic R/L이 크면 Miller current를 충분히 빨리 sink하지 못한다.
15. 안 된다. 각 기술과 exact part의 recommended/absolute gate voltage, threshold, Qg, UVLO를 확인해야 한다.
16. 안 된다. driver-local fault clear와 system-level safety clear는 권한·원인·interlock이 다르다. supervised clear 후 DISARMED가 기본이다.
17. switching loss, dv/dt/di/dt, VDS/VCE overshoot, gate ringing, EMI, false turn-on, reverse recovery, driver peak current, thermal stress.
18. switching energy는 voltage/current, gate bias, Rg, temperature, diode/commutation path, layout에 종속되므로 operating point가 다르면 값이 달라진다.

## 11. AEL-002 게이트 구동 요구사항 서식

| 항목 | 기록 내용 | 현재 상태 |
|---|---|---|
| 전력 소자 | 제조사/주문 코드/패키지/리비전 | TBD |
| 소자 기술 | Si MOSFET / e-mode GaN / IGBT / 기타 | TBD |
| VDS/VCE 및 과도 조건 | 버스, 오버슈트, 반복 피크 | TBD |
| 전류/SOA | RMS/피크/펄스, 지속시간, 온도 | TBD |
| 게이트 전압 | 권장 턴온/턴오프 및 절대최대 한계 | TBD |
| Qg/Qgd | 시험 VDS/ID/VGS 및 온도 조건 | TBD |
| 드라이버 | 정확한 부품, 소스/싱크, 출력 저항 | TBD |
| 토폴로지 | 로우사이드/레벨 시프트/절연형 | TBD |
| 바이어스 전원 | 양/음 전원 레일, UVLO, 절연 | TBD |
| 게이트 저항 | 턴온/턴오프 값과 레이아웃 | TBD |
| 데드타임 | 최악 조건 경로 지연/불일치/지터 | TBD |
| 보호 | OCP/DESAT/UVLO/Miller 클램프/완만한 턴오프 | TBD |
| 고장 경로 | 감지부터 게이트 오프 및 전류 감쇠까지 | TBD |
| 레이아웃 | 게이트/전력 루프, Kelvin, 디커플링 | TBD |
| 열 설계 | Zth, Rth, 냉각, 접합 온도 여유 | TBD |
| 검증 | DPT, 파형, 온도, 고장 주입 | 승인되지 않음 |

## 12. 검증 행렬(verification matrix)

| ID | 시험/분석 | 필요한 증거 |
|---|---|---|
| GD-01 | 게이트 전압과 절대최대/권장 한계 비교 | 정확한 데이터시트 + (승인된 후속 시험에서 확보할) 측정 VGS |
| GD-02 | 게이트 전하/드라이버 전류 예산 | Qg 곡선 + 소스/싱크 계산 |
| GD-03 | 게이트 루프 링잉 | 프로브/레이아웃 조건을 포함한 (승인된 후속 시험의) VGS 파형 |
| GD-04 | 스위치 노드 dv/dt에 의한 오동작 턴온 | VGS(off), 상보 소자 전류 |
| GD-05 | 공통 소스 인덕턴스 | Kelvin 레이아웃 검토 + (승인된 후속 시험의) 측정 소스 바운스 |
| GD-06 | 최악 조건 데드타임 | 문서 기반 전파 지연 허용오차 계산 + (별도 승인 후) 이중 펄스 시험 |
| GD-07 | 역방향 도통/데드타임 손실 | 소자별 손실 모델 + 파형 |
| GD-08 | 부트스트랩 전압 강하/충전 갱신 | 문서 기반 전하 예산 + (별도 승인 후) 최대 온타임/최저 갱신 조건의 VBS 파형 |
| GD-09 | UVLO 기동/전원 저하 | 드라이버 출력 안전 상태와 복구 |
| GD-10 | OCP/DESAT 블랭킹과 지연 | 문서/모델 분석 + (별도 승인 후) 고장 주입 전류·전압 파형 |
| GD-11 | 완만한 턴오프 오버슈트/에너지 | 문서/모델 기반 에너지 분석 + (별도 승인 후) VDS/VCE 피크 |
| GD-12 | 게이트 드라이버 FLT 래치/리셋 | 고장 상태, 출력 억제, 리셋 순서 |
| GD-13 | MCU와 독립된 하드웨어 차단 | 회로도 검토 + 통제된 타깃 시험 |
| GD-14 | 열 손실 추정 | 소자 손실 모델 + (별도 승인 후) 측정 온도와의 상관관계 |
| GD-15 | 고장 기록과 재활성화 | Chapter 11/13 상태 추적 + 호스트 기반 원격 해제 거부 시험 |

물리적 이중 펄스 시험(double-pulse test)과 전력단 고장 주입은 높은 에너지를 다루는 공학 시험이다. 승인된 시험 계획, 전용 치구, 계측기, 위험성 평가, 독립 차단 장치, 전류 제한 전원, 방호 설비와 자격을 갖춘 인력이 필요하다. 이 장은 해당 시험을 승인하거나 수행하지 않는다.

## 13. 공식·전문 출처 교차검증

### 13.1 실리콘 MOSFET 게이트 물리와 구동
- Texas Instruments, [*Fundamentals of MOSFET and IGBT Gate Driver Circuits (Replaces SLUP169)*, SLUA618A Rev. A](https://www.ti.com/lit/ml/slua618a/slua618a.pdf), March 2017, revised October 2018 — 게이트 전하 구간, Miller plateau, 출력 임피던스와 게이트 구동 손실을 다룬다. 보고서가 다루는 소자 유형과 시험 가정에만 적용하며 GaN 전용 설계 지침은 아니다.
- Infineon, [*Gate drive for power MOSFETs in switching applications*](https://www.infineon.com/assets/row/public/documents/24/42/infineon-gate-drive-for-power-mosfets-in-switchtin-applications-applicationnotes-en.pdf), AN_2203_PL18_2204_004502, V1.0, 2022-04-20 — 게이트 한계, 게이트 전하, 구동 전류와 하이사이드/절연형 드라이버를 다룬다. 적용 범위는 실리콘 MOSFET이며 IGBT/WBG 소자에 대한 직접 근거로 사용하지 않는다.
- Infineon, [Gate Driver Requirements for MOSFETs, IGBTs, SiC MOSFETs and GaN HEMTs](https://www.infineon.com/product-information/gate-driver-requirements-mosfet-igbt-sic-gan) — 소자별 게이트 전압, UVLO, 소스/싱크 전류, CMTI와 보호 기능 선정 개요.
- onsemi, [AND9987/D](https://www.onsemi.com/pub/collateral/and9987-d.pdf) — Miller 커패시턴스에 의한 오동작 턴온과 IGBT 능동 Miller 클램프 사례를 설명한다. 예시 수치는 보편값이 아니다.

### 13.2 GaN 구동과 레이아웃
- TI, [SLUAAM3, *GaN Driver Schematic and Layout Recommendations*](https://www.ti.com/document-viewer/lit/html/SLUAAM3), 2022년 8월 — GaN 하프 브리지 게이트 드라이버 회로, 바이패스, 부트스트랩과 기생 성분을 줄이는 레이아웃을 다룬다.
- TI, [SLLA456, *Optimizing Gate Driver Layout for LiDAR Applications*](https://www.ti.com/lit/an/slla456/slla456.pdf), 2020년 2월 — 게이트/전력 루프 결합과 기생 인덕턴스를 설명한다. 레이아웃 물리의 참고 자료이며 모터 드라이브 설계 처방으로 직접 사용하지 않는다.
- EPC, [AN003, *Accurately Measuring High Speed GaN Transistors*](https://epc-co.com/epc/Portals/0/epc/documents/product-training/Using_GaN_r4.pdf) 및 [*Driving eGaN Transistors for Maximum Performance*](https://epc-co.com/epc/Portals/0/epc/documents/articles/EPC_Driving_eGaN_Transistors_fro_Maximum_Performance.pdf) — GaN 전용 게이트 구동, 측정과 역방향 도통을 다룬다. 소자 계열별 세부 사항을 일반화해서는 안 된다.
- Infineon, [*Optimizing PCB layout for CoolGaN power transistors*](https://www.infineon.com/row/public/documents/24/42/infineon-coolgan-high-voltage-power-transistors-for-pcb-layout-optimization-applicationnotes-en.pdf) — 낮은 게이트 문턱전압, Miller 전류와 기생 성분에 의한 오동작 턴온을 설명하는 제조사 기술별 지침.

### 13.3 Miller 클램프·DESAT·OCP와 드라이버 고장
- TI, [SLYA091, *Does My Design Need a Miller Clamp?*](https://www.ti.com/document-viewer/lit/html/SLYA091), 2024년 12월 — Miller 클램프 선정과 기생 전류 경로의 고려사항을 설명한다.
- ST, [STGAP4S 데이터시트 DS13833 Rev. 6](https://www.st.com/resource/en/datasheet/stgap4s.pdf), 2024년 12월 — 프로그래밍 가능한 DESAT/OCP, UVLO/OVLO, 완만한 턴오프, Miller 클램프와 진단 출력을 제공하는 절연형 드라이버 사례다. AEL-002 선정 부품이 아닌 기능 비교용 참고 사례다.
- onsemi, AND9987/D — IGBT의 기생 턴온/Miller 클램프.

### 13.4 부트스트랩 전원
- Infineon, [AN-1123, *Bootstrap Network Analysis*](https://www.infineon.com/dgdl/Infineon-Bootstrap_Network_Analysis-ApplicationNotes-v01_00-EN.pdf?fileId=5546d462533600a40153559692661096), Rev. 1.01, 2024-11-20 — 부트스트랩 전하, 충전 갱신 제한과 집적 부트스트랩 동작을 다룬다.
- ST, [AN5789 Rev. 1](https://www.st.com/resource/en/application_note/an5789-considerations-on-bootstrap-circuitry-for-gate-drivers-stmicroelectronics.pdf), 2022년 3월 — 게이트 드라이버용 부트스트랩 커패시터/다이오드 선정을 다룬다.
- Infineon, [*Using monolithic high-voltage gate drivers*](https://www.infineon.com/assets/row/public/documents/24/42/infineon-using-monolithic-high-voltage-gate-drivers-applicationnotes-en.pdf) — 부트스트랩 커패시터와 하이사이드 바이어스의 제약을 설명한다.

### 13.5 드라이브 안전 표준
- [IEC 61800-5-1:2022](https://webstore.iec.ch/en/publication/62103), 2025년 12월까지의 정오표가 반영된 판 — 가변속 전력 구동 시스템(PDS)의 전기·열·화재·기계 및 에너지 위험 요구사항을 다룬다. 공개된 규격 범위/목록만 확인했으며 규범 본문을 조항별로 검토하지 않았다.
- [IEC 61800-5-2:2016+AMD1:2026](https://webstore.iec.ch/en/publication/117563) — 안전 관련 전력 구동 시스템의 기능 안전을 다룬다. 공개된 범위/목록만 확인했으며 STO 구현, 인증 또는 적합성을 주장하지 않는다.

출처 적용 원칙:
1. Infineon silicon MOSFET note를 GaN/IGBT의 세부 정격 근거로 사용하지 않는다.
2. GaN voltage, deadtime, reverse conduction은 exact GaN part datasheet와 matching driver manual에서 확인한다.
3. STGAP4S/ISO5851 등의 기능을 AEL-002에 존재한다고 추정하지 않는다.
4. IEC catalogue scope는 규격의 존재·범위를 알려줄 뿐 조항별 적합성 판단을 대신하지 않는다.
5. 제조사 application note는 informative design guidance이며 exact part datasheet와 표준을 대체하지 않는다.
6. 핵심 claim의 source role, revision, clause/page, conditions, cross-check, AEL applicability를 SOURCE_REVIEW_REGISTER에 기록한다.

## 14. 현재 AEL-002 판정

AEL-002 제품 방향은 **단상 220 VAC 입력 변형과 삼상 380 VAC 입력 변형을 지원하는 모듈형 산업용 서보 드라이브**다. 두 입력은 전력 모듈과 DC-link 조건을 분리해 설계하고, 제어 플랫폼과 소프트웨어 구조는 공통화한다. BOOSTXL-3PHGANINV의 24–48 VDC는 저전압 FOC·센싱·펌웨어 평가 플랫폼의 입력일 뿐 AEL-002 제품 AC 입력을 대체하지 않는다. 정확한 제품 전력 스위치, 게이트 드라이버, 모터, 부하, 전류, 냉각, 스위칭 주파수와 보호 아키텍처는 여전히 승인되지 않았다. 특정 스위치·드라이버 또는 게이트 구동 회로가 AEL-002 제품에 포함된다고 가정하지 않는다.

미확정 설계 입력과 실측 상태:
- MOSFET/GaN/IGBT 주문 코드: TBD / NOT MEASURED
- 게이트 드라이버 부품과 바이어스 전원: TBD / NOT MEASURED
- VGS/VGE 턴온·턴오프 값: TBD / NOT MEASURED
- 게이트 저항과 분리 출력 구성: TBD
- 데드타임: TBD / NOT MEASURED
- OCP/DESAT/UVLO 임계값과 블랭킹: TBD
- 하드웨어 차단 경로와 래치: TBD
- 열 경로와 접합 한계: TBD / NOT MEASURED
- 이중 펄스/물리 시험 승인: NOT AUTHORIZED

**안전 상태: NO STACK / NO POWER.**


## 2026-12-07 — 절연기 default LOW와 gate-driver safe-off는 다르다

ISO7741F의 F suffix는 입력 신호가 열리거나 VCCI가 상실될 때 enabled receiver output을 LOW로 만드는 부품 기능이다. 그러나 EN1/EN2가 LOW이면 출력은 LOW가 아니라 High-Z이며, VCCO가 상실되면 output state는 undetermined다. 따라서 “F suffix이므로 gate가 무조건 꺼진다”는 주장은 성립하지 않는다.

현재 CTRL-02 후보의 EN1/EN2는 LOW에 묶여 있어 출력은 Hi-Z다. 실제 gate-driver input이 Hi-Z에서 어떤 상태가 되는지, 독립 disable이 있는지, isolated supply가 brownout될 때 어떻게 동작하는지 확인해야 한다. 정확한 gate-driver MPN 및 입력 회로가 정해지기 전에는 pull-down 값이나 전원/신호 연결을 추가하지 않는다. 검증 계약은 AEL-002_CTRL02_FAILSAFE_CONTRACT.md에 정리한다.


## 2026-12-07 — native ISO7741F enable-pin audit

The exact-head KiCad netlist for U201–U203 shows EN1 (DW-16 pin 7) tied to MCU-side GND, and EN2 (pin 10) tied to GND_GATE_ISO_TBD; pins 9/15 are on that same gate-side reference and pin 16 is labelled +3V3_GATE_ISO_TBD. These are net labels, not proof that the isolated supply/return has been implemented. EN LOW means Hi-Z, not LOW. A Hi-Z isolator output is not a gate-driver safe state unless the exact driver input/default behavior and independent disable are documented. VCC2 unpowered/undetermined behavior remains a separate case. See AEL-002_CTRL02_FAILSAFE_CONTRACT.md and the exact-head experiment record. **NO STACK / NO POWER**.


## 2026-12-07 — direction-aware ISO7741F enable interpretation

For ISO7741 (3 forward + 1 reverse), TI SLLSEP4K Rev.K Table 4-1 assigns EN1 to side-1 outputs (the reverse OUTD channel) and EN2 to side-2 outputs (the three forward OUTA/B/C channels). The current exact-head netlist ties EN1 and EN2 LOW on U201–U203. Thus both output banks are Hi-Z when their respective supplies are valid; this also disables the reverse fault-return channel, not only the PWM outputs. F-suffix default LOW applies to the enabled output state under the specified input/power-loss conditions and does not replace the EN-low Hi-Z behavior. If VCCO is unpowered, output is undetermined. Do not treat this as safe-off or a functioning fault-reporting path. See AEL-002_CTRL02_FAILSAFE_CONTRACT.md.


## 2026-12-15 — UCC21520 candidate family and safe-off evidence boundary

The project source register now identifies TI UCC21520/UCC21520A as a genuine isolated dual-channel gate-driver candidate family, distinct from the ISO7741F digital isolator. TI datasheet SLUSCJ9F Rev.F identifies active DW-16 orderables UCC21520DWR (8-V output UVLO version) and UCC21520ADWR (5-V output UVLO version); non-reel DW/ADW orderables are obsolete. The family specifies 4-A source / 6-A sink peak output, 3–18-V VCCI, up to 25-V output bias, minimum CMTI >125 V/ns and 5.7-kVrms isolation withstand. These are component-level datasheet facts, not proof of suitability for the AEL 380/650-V bus or a complete safe-off path.

Do not infer a final gate-driver selection or phase allocation. The exact power-switch technology and MPN, Qg at the selected gate voltage, gate resistance, switching frequency, thermal loss, isolated supply source/sequencing, insulation working voltage and coordination, creepage/clearance, bus transient, fault output/latch, independent inhibit, SCWT and verified default-off state remain open. DISABLE-high and the datasheet's primary-side-failure behavior must be evaluated in the complete supply/fault architecture; neither replaces system-level validation. No schematic, footprint, BOM or firmware update is authorized by this candidate review.

Primary source: https://www.ti.com/lit/ds/symlink/ucc21520.pdf (SLUSCJ9F Rev.F, revised 2024-11); TI package option addendum dated 2026-02-06.


## 2026-12-15 — UCC21520 UVLO operating minimum and DISABLE boundary

TI SLUSCJ9F Rev.F §§6.3, 6.8, 8.3.1 and 8.4.1 require two separate notions to remain distinct: the family label “5-V/8-V UVLO” and the minimum recommended output-bias supply. The UCC21520A 5-V-UVLO variant requires VDDA/VDDB ≥6.5 V; its typical rising/falling thresholds are 6.0/5.7 V. The UCC21520 8-V-UVLO variant requires ≥9.2 V; its typical rising/falling thresholds are 8.5/7.9 V. Use min/max limits from the datasheet tables for worst-case design, not typical values.

DISABLE high shuts down both outputs, but TI states the DISABLE function is effective only while VCCI remains above its UVLO threshold. DISABLE left open or grounded permits normal operation. VCCI and output-side VDD UVLO conditions each have their own logic behavior; output-side UVLO includes an active clamp. These component behaviors must not be conflated with an independent system inhibit or proof that the selected external MOSFET/IGBT/SiC gate stays below its guaranteed OFF threshold through supply sequencing, Miller injection, fault events and layout parasitics.

The active 2026-02-06 DW-16 reel orderables are UCC21520DWR (8-V UVLO) and UCC21520ADWR (5-V UVLO); non-reel DW/ADW orderables are obsolete. They remain candidates only. Exact switch MPN/Qg, gate drive voltage/resistance, bias rails, fault/latch, independent inhibit, SCWT, insulation coordination and verified system safe-off remain open.

Primary source: TI UCC21520/UCC21520A datasheet SLUSCJ9F Rev.F, revised November 2024, https://www.ti.com/lit/ds/symlink/ucc21520.pdf; package option addendum dated 2026-02-06.
