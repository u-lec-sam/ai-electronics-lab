# Chapter 07 companion — CTRL-01 PWM and independent protection

이 보충 강의는 Chapter 07의 DC 링크·3상 인버터 내용을 실제 AEL-002 CTRL-01 제어보드 및 펌웨어 경계와 연결한다.

## 1. PWM은 명령이고, 차단은 안전 기능이다

MCU가 만드는 PWM은 게이트 드라이버에 전달하는 “켜고 끄라는 명령”이다. 하지만 MCU가 멈추거나 센서가 고장 나거나 전력 스위치에 과전류가 흐를 때 MCU 소프트웨어만 기다려서는 안 된다.

- 명령 경로: C2000 ePWM1/2/3 A/B → 게이트 드라이버 입력
- 보호 경로: 전류 비교기/DESAT/드라이버 fault → 하드웨어 fault latch → 게이트 드라이버 disable
- 감시 경로: fault latch 상태 → MCU GPIO 입력 → 원인 기록·재기동 승인 판단

비유하면 PWM은 자동차의 가속 페달 명령이고, 독립 차단은 운전자가 반응하지 못해도 작동해야 하는 비상 브레이크다. 두 기능을 한 선이나 한 소프트웨어 루프에 의존시키면 안 된다.

## 2. CTRL-01 후보 핀을 실제 설계에 연결하기

| 기능 | C2000 후보 | 보드 역할 | 미확정 사항 |
|---|---|---|---|
| PWM U/V/W A/B | GPIO0–5 | 게이트 드라이버 명령 | polarity, deadtime, 주파수, 절연 |
| GATE_EN_MCU | GPIO10 / PZ93 | enable 요청 | active level, 외부 pull, reset default |
| GATE_FAULT_B_MCU | GPIO11 / PZ52 | fault return | 전압 레벨, polarity, wired-OR, 응답시간 |
| GATE_FAULT_A_MCU | GPIO12 / PZ51 | fault return | 전압 레벨, polarity, wired-OR, 응답시간 |
| TRIP_LATCH_CLEAR_MCU | GPIO13 / PZ50 | clear 요청 | 하드웨어 latch와 reset 조건 |

이 표는 run #7의 pinmux 할당 후보를 설명한다. 핀 배정이 통과했다고 해서 전기적 인터페이스나 보호 회로까지 승인된 것은 아니다.

## 3. ePWM Trip Zone이 필요한 이유

ePWM Trip Zone은 PWM 주변장치 자체가 fault를 받아 출력 상태를 바꾸는 기능이다. MCU가 매 PWM 주기마다 fault를 확인하는 소프트웨어 방식보다 독립된 하드웨어 경로를 구성할 수 있다.

TI F28003x DriverLib은 다음 API를 제공한다.

- `EPWM_setTripZoneAction`: Trip 발생 시 A/B 출력 동작을 지정
- `EPWM_enableTripZoneSignals`: 승인된 TZ 입력을 활성화
- `EPWM_forceTripZoneEvent`: 초기화 중 one-shot trip 상태를 강제로 설정
- `EPWM_clearTripZoneFlag`: 조건을 만족한 뒤 latched flag를 해제

Trip 상태의 A/B 출력은 “LOW가 무조건 안전”이라고 가정하면 안 된다. 실제 게이트 드라이버 입력 truth table에서 LOW 또는 high-impedance가 스위치 OFF를 보장하는지 확인한 후 정해야 한다. TI의 SPRAD12A 예제는 TZA/TZB LOW와 OSHT1을 보여주지만, 이것은 AEL-002의 게이트 드라이버 극성을 승인하는 자료가 아니다.

초기화의 기본 순서는 다음과 같다.

1. 하드웨어 기본 상태로 게이트 enable을 OFF로 유지한다.
2. ePWM1/2/3을 one-shot trip 상태로 고정한다.
3. 클록·GPIO·ADC·fault 입력 진단을 수행한다.
4. 모든 진단이 통과해도 상태는 `READY_DISABLED`로 둔다.
5. 명시적 arm 요청이 들어오고 안전 조건이 모두 유효할 때만 별도 절차로 enable을 허용한다.
6. fault가 한 번이라도 발생하면 `FAULT_LATCHED`로 가고 자동 재기동하지 않는다.

## 4. MCAN 기본값은 제품 사양이 아니다

run #7 생성 코드는 MCAN FD/BRS를 켜고 external loopback을 설정하며 기본 timing 숫자를 넣는다. 그러나 실제 CAN 속도는 MCAN 클록, 트랜시버, 배선 길이, 종단, 네트워크 노드와 sample point를 함께 알아야 결정할 수 있다.

따라서 제품 기본 프로파일은 아래 원칙을 사용한다.

- CAN FD/BRS는 승인된 통신 계약 전까지 OFF
- external loopback은 제품 프로파일에서 OFF
- timing 숫자는 클록과 목표 bit rate가 정해진 뒤 다시 계산
- RAM 초기화와 모드 전환 대기는 반드시 deadline을 둔다.
- timeout이면 오류를 반환하고 게이트 disable 및 ePWM trip을 유지한다.

무한 `while` 대기는 통신 초기화가 멈췄을 때 시스템 전체가 영원히 기다리게 할 수 있다. 제한시간은 임의의 편의값으로 정하지 말고 주변장치 명세와 클록 허용오차를 근거로 정한다.

## 5. 수식으로 보는 안전 상태

PWM 주파수를 (f_{PWM}), 주기를 (T_{PWM})이라 하면

\[
T_{PWM}=\frac{1}{f_{PWM}}
\]

이다. 하지만 주파수만 정한다고 안전한 PWM이 되는 것은 아니다. 상보 출력 사이의 deadtime (t_d), 드라이버 전파지연 차이, 스위치 turn-off tail, 온도·전류 조건을 함께 검토해야 한다. 아직 전력 스위치와 드라이버가 확정되지 않았으므로 (f_{PWM})과 (t_d)는 TBD로 유지한다.

하드웨어 차단의 목표는 MCU fault 처리 지연이 아니라 비교기/래치/드라이버 경로의 최악 응답시간이다.

\[
t_{shutdown}=t_{comparator}+t_{latch}+t_{driver}+t_{switch}
\]

각 항목은 선택 부품 데이터시트의 조건과 실제 회로 경로로 검증해야 한다. 수치를 모르면 임의의 숫자를 넣어 “보호 완료”라고 하지 않는다.

## 6. 확인 문제

1. MCU가 멈췄을 때도 게이트 드라이버를 끌 수 있어야 하는 이유는?
2. GPIO11/12가 pinmux에 할당된 것만으로 과전류 차단이 증명되지 않는 이유는?
3. Trip Zone을 초기화 때 강제로 걸어 두고, 진단이 끝나도 바로 해제하지 않는 이유는?
4. MCAN FD/BRS와 external loopback을 기본 OFF로 두는 이유는?
5. fault flag를 지우는 것과 모터 구동을 재개하는 것이 왜 서로 다른 동작이어야 하는가?

### 정답 핵심

1. MCU 클록 정지·ISR 지연·소프트웨어 결함과 무관한 차단 경로가 필요하다.
2. 실제 전기 레벨, polarity, 외부 latch, TZ 입력 연결, 응답시간이 확인되지 않았다.
3. 부팅 중 오동작을 막고, 안전 진단 실패 시 출력이 활성화되지 않게 하기 위해서다.
4. 트랜시버·클록·배선·속도 계약이 없으며 loopback은 물리 버스 동작을 검증하지 못한다.
5. clear는 고장 상태 해제 절차이고 arm은 별도의 명시적 운전 허가이므로 자동 재기동을 막아야 한다.

## 7. AEL-002 설계 추적성

- 회로: CTRL-01 MCU PWM 및 GPIO 후보 → CTRL-02 게이트 드라이버/Trip latch → CTRL-03 전류·전압 AFE
- 펌웨어: generated board layer → runtime safety state machine → PWM modulation / fault manager
- 검증: host fault-injection tests → exact toolchain compile-only → schematic/PCB/ERC/DRC review
- 현재 단계: 문서 설계. 실제 연결, polarity, 임계값, 타이밍 및 보드 전원 조건은 승인되지 않았다.

**안전 경계:** NO STACK / NO POWER. 이 강의는 조립·전원 인가·모터 구동을 허가하지 않는다.


## 8. 실제 run #7 생성 코드에서 발견한 위험 기본값

이번에는 설명만 한 것이 아니라 GitHub에 저장한 실제 TI SysConfig 산출물도 확인했다. 생성 파일은 수정하지 않고, 별도 runtime safety 계층에서 위험한 기본값을 통제한다.

| 확인 항목 | 생성 코드의 실제 상태 | 제품 펌웨어 설계 조치 |
|---|---|---|
| ePWM 주기 | TBPRD=0 | 제품 PWM 주파수/주기 확정 전에는 운전 설정 금지 |
| ePWM 카운터 | STOP_FREEZE | 초기화 때 출력 정지 유지 |
| Trip Zone | 설정 API 호출 없음 | ePWM1/2/3의 A/B에 one-shot trip 구성 필요 |
| MCAN FD/BRS | 둘 다 true | 제품 기본값은 둘 다 OFF |
| MCAN loopback | EXTERNAL loopback true | 제품 프로파일은 OFF |
| MCAN timing | nominal 7/4/3/3, data 3/4/3/3 | 클록·트랜시버·네트워크 계약이 정해진 뒤 재계산 |
| MCAN 대기 | 무한 대기 3곳 | 각 대기에 deadline과 실패 반환 추가 |

이 표의 숫자는 **생성 코드에서 읽은 값**이지, AEL-002의 승인된 동작 사양이 아니다.

## 9. 무엇이 검증되었고, 무엇이 아직 미정인가

- 검증됨: 생성 산출물의 원본 바이트가 저장소에 보존됨, 100개 패키지 핀 이름 일치, 15개 CTRL-01 할당의 mode/owner 일치, 생성 코드의 Trip Zone 설정 부재와 MCAN 위험 기본값 확인.
- 아직 검증 불가: 실제 게이트 드라이버의 입력 truth table, TZA/TZB에서 LOW 또는 high-impedance가 의미하는 안전 상태, 최종 TZ 입력 라우팅, 비교기·래치·드라이버의 최악 차단 시간.
- 이유: 드라이버 부품 번호와 회로 인터페이스가 아직 확정되지 않았다. 따라서 임의의 LOW/ HIGH 동작을 안전하다고 단정하지 않는다.

### 핵심 기억

**핀 배정 성공은 보호 회로 검증 성공이 아니다.** MCU가 PWM을 멈추는 것과 하드웨어가 독립적으로 게이트를 차단하는 것도 서로 다른 검증 항목이다. 실제 드라이버의 truth table과 회로가 확정되기 전까지 Trip Zone 출력 동작은 TBD로 남긴다.

**안전 경계:** NO STACK / NO POWER.


## 10. 소프트웨어 안전 정책을 실제 C 코드로 분리하기

설계 문서만으로는 충분하지 않으므로, CTRL-01에는 생성 코드와 분리된 C 정책 계층을 추가했다.

- 헤더: `firmware/include/ael_ctrl01_runtime_safety.h`
- 구현: `firmware/src/ael_ctrl01_runtime_safety.c`
- 호스트 시험: `evals/ctrl01_runtime_safety_host_test.c`

핵심 아이디어는 **안전 판단**과 **칩 레지스터 조작**을 분리하는 것이다. 정책 모듈은 “게이트를 먼저 끄고, PWM trip을 유지하고, 진단이 통과해야 READY가 되며, 명시적 clear와 arm을 따로 요구한다”는 규칙만 담당한다. 실제 F280039C 레지스터/API 호출은 나중에 검증된 하드웨어 어댑터가 콜백으로 연결한다. 그래서 호스트 PC에서도 정책을 시험할 수 있고, 생성된 `board.c/.h`는 수정하지 않는다.

### 상태 전이

`BOOT_SAFE → INIT_CHECK → READY_DISABLED → (명시적 CLEAR) READY_DISABLED → (명시적 ARM) ARMED`

어느 상태에서든 fault가 들어오면 `FAULT_LATCHED`로 이동한다. `READY_DISABLED`는 “정상 운전 중”이 아니라 “진단은 통과했지만 게이트는 꺼져 있고 PWM trip은 유지되는 상태”다.

### 왜 CLEAR와 ARM을 나누는가?

CLEAR는 고장 원인이 사라졌는지 확인하고 래치된 차단 상태를 해제하는 절차다. ARM은 실제 구동을 허용하는 별도 권한 전이다. 둘을 합치면 고장 복구 버튼 하나가 곧바로 모터 구동 허가가 되는 위험이 생긴다.

- CLEAR 조건: 사용자의 명시적 확인, 외부 fault 비활성, 독립 하드웨어 래치 reset 확인, 진단 통과.
- ARM 조건: READY_DISABLED, fault 없음, 외부 fault 비활성, 진단 통과, 최신 버스/피드백 증거 유효, PWM 명령 0.
- CLEAR는 gate enable을 절대 해제하지 않는다.
- DISARM은 gate disable을 먼저 요청한 다음 ePWM one-shot trip을 건다.

### 호스트 시험이 증명하는 범위

CI의 호스트 시험은 fake callback으로 상태 전이, set-dominant fault bit, CLEAR와 ARM 분리, MCAN FD/BRS/loopback 기본 OFF, bounded wait 성공·timeout을 검사한다. 이는 C 정책 코드의 논리 시험이지, 실제 MCU 핀의 전압이나 MOSFET 차단을 증명하지 않는다.

특히 하드웨어 어댑터가 아직 없다. GPIO10의 실제 active level, 독립 latch의 회로, ePWM TZ 입력 라우팅, TZA/TZB 출력 상태는 선택된 게이트 드라이버의 truth table과 회로도 확인 전까지 TBD다. LOW가 OFF라고 가정하지 않는다. **NO STACK / NO POWER**.


## 11. 회로도와 생성 핀맵을 교차 검증한 실제 수정

run #7 SysConfig 결과만 통과했다고 회로도가 자동으로 맞는 것은 아니다. 실제 CTRL-01 MCU 핀에서 나가는 global label을 비교했더니 GPIO11과 GPIO13이 서로 바뀌어 있었다.

| MCU 핀 | 올바른 run #7 기능 | 수정된 KiCad net |
|---|---|---|
| GPIO10 / PZ93 | Gate enable 요청 | GATE_EN_MCU |
| GPIO11 / PZ52 | Fault B 입력 | GATE_FAULT_B_MCU |
| GPIO12 / PZ51 | Fault A 입력 | GATE_FAULT_A_MCU |
| GPIO13 / PZ50 | 래치 해제 요청 | TRIP_LATCH_CLEAR_MCU |

GPIO11/13의 라벨을 MCU 심볼의 실제 핀 끝점에서 교환했다. 이는 단순히 표를 바꾼 것이 아니라 회로도 연결을 수정한 것이다. 이제 호스트 회귀검사는 라벨 위치를 확인하고, KiCad CI의 strict netlist 검사는 U1.50/U1.51/U1.52의 실제 pin-to-net 결과를 검사한다.

여기서 중요한 점은 핀 번호 일치가 전기적 안전성 승인을 뜻하지 않는다는 것이다. GPIO10의 active level, fault 입력의 전압/극성, 외부 pull, 절연, 독립 래치 및 TZ 경로는 여전히 별도 설계 검토가 필요하다.


## 12. CTRL-02/03 회로와 런타임 안전 콜백 연결

이번 런타임 C 모듈은 하드웨어 콜백만 연결하면 자동으로 안전해지는 코드가 아니다. 각 콜백이 어떤 회로 경계를 검사하거나 제어해야 하는지 명시해야 한다.

- gate disable: CTRL-01 GATE_EN_MCU → CTRL-02 U203 절연 채널 → GATE_EN_ISO. R201 10 kΩ pull-down은 후보일 뿐이며, MCU 전원 차단/리셋 때도 출력측 OFF가 보장되는지 부품 truth table로 확인해야 한다.
- fault 입력: CTRL-02 U201/U202 fault return → GPIO12/GPIO11. 두 채널 모두 정상 비활성 상태인지 검사한다. 입력 극성·pull·절연·응답시간은 미정이다.
- latch clear: GPIO13 → U203 → 독립 하드웨어 래치. GPIO를 한 번 토글했다는 사실만으로 래치가 해제되었다고 판단하면 안 된다. 독립 래치 reset 확인 신호/절차가 필요하다.
- ADC/feedback 증거: CTRL-03 IA/IB/IC/VBUS/TEMP 측정과 CTRL-01 eQEP 피드백을 사용한다. arm 전에는 값의 범위뿐 아니라 최신성, 센서 단선/단락, AFE 전원·기준전압 이상을 검사해야 한다.
- PWM zero: 제어 명령이 0인지 확인하는 소프트웨어 조건이다. 독립 하드웨어 차단을 대신하지 않는다.

현재 전류 션트 5 mΩ/2 W, ADC RC 100 Ω/1 nF, AFE composite는 모두 후보/가정 상태다. 실제 부품과 센서가 정해지기 전에는 ADC 스케일, 버스 안전 범위, 전류 제한, 온도 한계를 임의로 확정하지 않는다.


## 13. DriverLib API와 생성 초기화 순서를 읽는 법

회로도에서 핀을 찾는 것과 마찬가지로, 펌웨어 API도 함수 이름만 보고 호출하면 안 된다. 반환값이 있는지, 상태 전환이 비동기인지, 특정 모드에서만 호출할 수 있는지까지 확인해야 한다.

- ePWM의 `EPWM_forceTripZoneEvent(base, EPWM_TZ_FORCE_EVENT_OST)`는 반환값이 없는 요청이다. 실제 상태는 Trip Zone flag readback으로 확인해야 한다.
- `EPWM_setTripZoneAction()`은 TZA/TZB 출력 동작을 정한다. LOW/HIGH/HIGH_Z 중 무엇이 안전한지는 실제 게이트 드라이버 입력 truth table을 확인한 뒤에만 정한다.
- `MCAN_setOpMode()`는 `void`이므로 호출이 끝났다고 모드 변경이 완료된 것이 아니다. `MCAN_getOpMode()`를 bounded deadline으로 확인해야 한다.
- `MCAN_InitParams`에서 FD/BRS를 각각 끄고, SW_INIT 상태에서 loopback도 비활성화해야 한다. Loopback 함수는 SW_INIT에서만 호출할 수 있다.

더 중요한 발견은 `Board_init()`가 MCAN을 포함한다는 점이다. run #7의 `Board_init()`는 마지막에 `MCAN_SYSCFG_init()`를 호출하고, 이 함수는 FD/BRS와 external loopback을 켠 다음 NORMAL 모드로 진입한다. 따라서 `Board_init()` 전체를 호출한 뒤 MCAN을 고치는 순서는 안전하지 않다. 애플리케이션 시작 절차는 독립 gate-disable이 물리적으로 확인된 뒤 필요한 생성 초기화 함수만 선택적으로 호출하고, 생성 MCAN 초기화는 우회하는 구조여야 한다.

현재 TI 공개 API Guide와 vendor header에서 함수 원형을 확인했지만, run #7의 C2000Ware 26.02.00.00.LTS와 동일한 설치 헤더를 타깃 컴파일로 확인한 것은 아니다. 이 차이를 숨기지 않고 정확한 패키지 compile-only 검증을 남은 승인 단계로 기록한다.



 
## 11. CTRL-02/CTRL-03와 실제 부품 패키지의 차이

CTRL-01이 PWM과 fault 신호를 만든다고 해서 게이트 드라이버 입력까지 연결된 것은 아니다. 중간의 절연기(디지털 isolator)와 전류·전압 AFE(analog front end)는 실제 부품의 패키지 핀과 전원 도메인을 기준으로 다시 그려야 한다.

| 블록 | 조건부 부품 후보 | 실제 패키지 | 현재 회로도 상태 |
|---|---|---|---|
| CTRL-02 디지털 절연 | ISO7741FDWR | DW, 16핀 | 12핀 3F/1R 논리 심볼; EN1/EN2 누락 |
| CTRL-03 전류 절연 | AMC1300BDWV | DWV, 8핀 | OPA320과 합친 7핀 논리 심볼 |
| CTRL-03 ADC 변환 | OPA320AIDBVR | DBV, 5핀 | 물리 저항망/패키지 핀 미구현 |
| CTRL-03 버스 전압 절연 | AMC1311BDWV | DWV, 8핀 | SHTDN 및 OUTP/OUTN 미분리 논리 심볼 |

따라서 논리 심볼의 핀 번호를 제조사 패키지 번호로 해석하면 안 된다. 예를 들어 ISO7741FDWR 후보는 16핀인데 현재 논리 심볼은 12핀이다. EN1/EN2가 빠져 있으므로, 이를 그대로 footprint에 연결하면 안 된다. 먼저 데이터시트의 실제 핀 번호로 심볼을 다시 만들고, EN 핀이 전원 상승·MCU 리셋·절연측 전원 상실 중 어떤 상태가 되는지 확인해야 한다.

전류 센싱은 shunt 전압 → 절연 증폭기 → 차동 출력 변환 → MCU ADC 순서다. 버스 전압은 고전압 분압기 → 절연 증폭기 → ADC 입력 순서다. 각 단계의 gain, offset, common-mode, ADC acquisition/settling, 필터 대역폭과 과전압 보호를 함께 검증해야 한다. 5 mΩ/2 W shunt, 100 Ω series resistor, 1 nF capacitor와 10 kΩ pull-down은 현재 교육·설계용 AEL_ASSUMPTION이며 승인된 부품값이 아니다.

**설계 경계:** 실제 버스 전압 범위, 피크·고장 전류, 절연 working voltage, creepage/clearance와 외부 전원 도메인이 확인되기 전까지 footprint와 BOM을 확정하지 않는다. HV bus negative와 MCU AGND를 임의로 연결하지 않는다. **NO STACK / NO POWER.**

## 14. 부품 패키지 핀과 회로 블록을 구분하기

회로도에 “절연기 3개” 또는 “전류 AFE 3개”라고 적는 것만으로는 실제 부품을 연결할 수 없다. 패키지 핀 번호, 신호 방향, 전원 도메인, enable/shutdown 동작을 각각 확인해야 한다.

- ISO7741F는 16핀 DW 패키지다. 3개 채널은 MCU 쪽에서 field 쪽으로 전달하고, 1개 채널은 반대 방향이다. EN1(7번)은 side-1 출력(OUTD), EN2(10번)은 side-2 출력(OUTA/B/C)을 각각 제어한다. EN이 LOW면 해당 side 출력은 high-impedance이고 HIGH 또는 OPEN이면 활성화된다.
- AMC1300B는 8핀 DWV이며, INP/INN 차동 입력과 OUTP/OUTN 차동 출력이 있다. OPA320은 별도의 5핀 DBV 연산증폭기다. 두 부품을 하나의 7핀 심볼로 표현하면 실제 패키지 핀 번호와 전원 핀이 사라진다.
- AMC1311B는 8핀 DWV이고 SHTDN(3번)은 HIGH가 shutdown이다. 내부 pull-up이 있으므로 이 핀을 단순히 미연결로 두는 것은 “항상 측정” 상태가 아니다.

절연기 EN을 LOW로 만들어 출력이 high-impedance가 되더라도 게이트 드라이버가 자동으로 안전해지는 것은 아니다. 실제 드라이버 입력의 외부 bias와 truth table을 함께 확인해야 한다. 마찬가지로 전류 절연증폭기의 GND1은 field-side 기준이며 MCU AGND와 임의로 연결하지 않는다.

## 15. 션트 저항의 전류와 발열을 함께 계산하기

전류는 션트 양단 전압으로 읽는다.

[
V_{SHUNT}=I R_{SHUNT}
]

5 mΩ 션트와 AMC1300B의 ±250 mV 입력 한계를 사용하면:

[
I_{PEAK}=rac{0.250}{0.005}=50 mathrm{A}
]

하지만 이것은 증폭기 입력 한계에서 계산한 순간 전류이지, 션트가 그 전류를 계속 견딘다는 뜻은 아니다. 저항 발열은 다음과 같다.

[
P=I_{RMS}^{2}R
]

5 mΩ에서 2 W를 소모하는 RMS 전류는:

[
I_{RMS}=sqrt{rac{2}{0.005}}=20 mathrm{A}
]

50 A peak 사인파라면 RMS는 약 35.36 A이고 평균 션트 손실은 6.25 W다. 따라서 “50 A 입력 범위”와 “2 W 션트 정격”은 별개의 제한이다. 실제 선택에는 펄스 에너지, 열저항, 구리 패턴, 주변 온도, 냉각과 overload duty가 필요하다.

근거 상태: ±250 mV와 nominal gain 8.2는 TI AMC1300B 데이터시트 기준, 5 mΩ와 2 W는 아직 AEL_ASSUMPTION이다. 계산 결과는 MODEL_DERIVED이며 MEASURED가 아니다.

## 16. 버스 전압 분압기와 ADC 범위

절연 전압 증폭기 입력에 들어가는 전압은 버스 전압보다 작아야 한다.

[
V_{IN}=V_{BUS}rac{R_{BOTTOM}}{R_{TOP}+R_{BOTTOM}}
]

AMC1311B의 입력 범위는 2 V이므로, 예시로 full-scale의 90%인 1.8 V를 목표로 잡으면:
- 가정한 380 V bus: 분압비 1.8/380=0.004737
- 가정한 650 V bus: 분압비 1.8/650=0.002769

두 버스 가정은 서로 다른 제품 입력 변형에 대한 계산 예다. 실제 divider는 저항 하나의 값만 정하면 끝나지 않는다. 직렬 저항의 전압 정격, 전력, surge, 공차, 온도계수, 단선 시 동작, 보호소자와 PCB 연면거리·공간거리를 함께 확인해야 한다.

**설계 추적성:** CTRL-03의 션트/AMC1300B/OPA320은 전류 측정 경로, AMC1311B/분압기는 DC-link 측정 경로다. CTRL-01 ADC 핀과 연결하기 전에 각 AFE의 공급 전압, 출력 common-mode, ADC acquisition time, 입력 범위와 필터 settling을 검증한다. 이 장은 부품을 통전하거나 보드 조립을 허가하지 않는다. **NO STACK / NO POWER**.

## 17. 차동 출력을 단일 ADC 입력으로 바꾸기

절연 증폭기의 OUTP와 OUTN은 서로 짝을 이루는 차동 신호다. 두 신호를 각각 ADC에 넣을 수 없다면 연산증폭기와 저항 네 개로 차동-단일종단 변환을 구성할 수 있다. 단, 저항 비율이 서로 맞아야 공통모드가 잘 억제된다.

이번 CTRL-03의 교육용 회로 가정은 다음과 같다.

- OUTP에서 OPA320의 +IN으로 10 kΩ
- 기준 전압 ADC_BIAS_1V65_TBD에서 +IN으로 6.98 kΩ
- OUTN에서 OPA320의 −IN으로 10 kΩ
- OPA320 출력에서 −IN으로 6.98 kΩ

저항 비율을 같게 만들면 이상적인 전달식은 다음과 같다.

V_OUT = V_REF + (R_FB / R_INN) × (V_OUTP − V_OUTN)

여기서 두 저항 비율은:

6.98 kΩ / 10 kΩ = 0.698

AMC1300B의 명목 차동 출력이 ±2.05 V라고 가정하면, 1.65 V 기준에서 이상적인 출력 범위 예시는 약 0.219 V~3.081 V다. 이는 3.3 V ADC라는 가정 아래의 계산 예일 뿐이다. 실제 OPA320 출력 스윙, 부하, 입력 공통모드, 저항 비율 오차, 오프셋, 잡음과 ADC 샘플/홀드 취득 시간은 아직 검증하지 않았다.

**중요한 구분:** ADC_BIAS_1V65_TBD는 현재 회로도의 네트 이름일 뿐이다. 기준전압 IC, 저항 분압기, 버퍼, 디커플링 및 전원 허용오차가 설계된 것은 아니다. 이름만 있는 네트를 완성된 전원으로 착각하지 않는다.

## 18. 절연 경계의 핀 번호를 따라가기

AMC1300B의 1~4번 핀은 field-side 공급/입력/접지 영역이고, 5~8번 핀은 MCU-side 접지/차동 출력/공급 영역이다. 두 영역은 전기적으로 분리되어야 한다. AMC1311B의 SHTDN(3번)은 HIGH가 shutdown이며 내부 pull-up이 있으므로, 이번 임시 회로는 측정을 유지하기 위해 3번 핀을 field-side GND1에 연결했다. 이 설정은 고장 차단 기능이 아니다.

ISO7741F도 EN1(7번)과 EN2(10번)이 서로 다른 출력 도메인을 제어한다. 이번 회로에서 두 핀을 각 도메인의 GND에 묶어 출력을 high-impedance로 두었지만, high-impedance 출력이 게이트 드라이버를 자동으로 OFF 시킨다고 결론 내리면 안 된다. 실제 입력 bias와 드라이버 truth table이 확인되어야 한다.

**추적성:** 물리 핀 번호 → 네트 라벨 → 계층 netlist → MCU ADC/PWM 계약 순으로 검증한다. 좌표 기반 Python 테스트는 KiCad가 실제 생성한 netlist/ERC 결과를 대체하지 않는다. 이 장은 조립·통전·모터 구동을 허가하지 않는다. **NO STACK / NO POWER**.


## 19. 차동 증폭기 계산을 실제 ADC 숫자로 읽기

저항비가 맞는 이상적인 경우 RFB/RINN=6.98k/10k=0.698이다. VREF=1.65 V, OUTP−OUTN=+0.50 V라고 가정하면 차동 성분은 0.349 V이고 VOUT=1.999 V다. 차동 입력이 −0.50 V이면 VOUT=1.301 V다. 기준 전압은 차동 신호를 ADC 입력 중간 부근으로 옮기지만, ADC_BIAS_1V65_TBD는 네트 이름일 뿐 실제 기준전압 회로가 아니다.

RREF/RINP와 RFB/RINN의 비율이 다르면 공통모드 신호가 출력에 섞인다. 저항 공차·온도계수·매칭이 확인되지 않았으므로 CMRR 숫자는 제시할 수 없다. 실제 검증 순서는 OPA320 입력/출력 한계 → 네 저항 비율 오차 → 기준전압 source impedance/startup → ADC acquisition settling → KiCad export netlist 핀 연결 순이다. 10k/6.98k, 1.65 V, 3.3 V ADC는 모두 AEL_ASSUMPTION/MODEL_DERIVED 예시이며 승인값이나 실측이 아니다. **NO STACK / NO POWER**.


## 20. 사용하지 않는 절연기 입력도 떠 있게 두지 않는다

ISO7741F의 출력 enable(EN1/EN2)을 LOW로 두면 각 출력 도메인은 high-impedance가 된다. 하지만 이것은 입력 핀을 방치해도 된다는 뜻이 아니다. 미사용 디지털 입력은 잡음과 EMC 내성에 영향을 받을 수 있으므로 해당 채널의 default logic state에 고정해야 한다.

TI 기술 문서 SSZT546의 “Can You Leave Unused Channel Pins on a Digital Isolator Floating?” 절은 미사용 입력을 floating으로 두지 말고 해당 장치의 기본 논리 상태로 묶도록 권고한다. F suffix 장치의 예로 ISO7721FDWR 입력을 GND에 연결하는 방법을 든다. 이를 ISO7741F 후보의 미사용 채널에 적용해 U203 INC(pin 5)는 MCU-side GND_MCU, IND(pin 11)는 isolated-side GND_GATE_ISO_TBD에 연결했다. 이는 미사용 입력 바이어스 처리이며, gate-driver 안전 상태 증명이나 최종 EMC 검증은 아니다.

반면 U201/U202의 IND(pin 11)는 실제 gate-fault 입력 후보이므로 외부 gate-driver fault source와 MPN/polarity 계약이 정해질 때까지 미연결 상태를 명시적으로 추적한다. U203의 출력 핀은 기존 spare net에 남겨 두되, EN1/EN2 LOW 상태가 gate-driver OFF를 보장한다고 해석하지 않는다.

**검증:** physical-sheet 테스트는 U203 pin 5/11의 각 도메인 ground 라벨을 확인하고, strict netlist validator는 세 Kelvin shunt의 4개 핀을 포함한 실제 pin-to-net 계약을 검사한다. KiCad 9.0.8 exact-head rerun이 끝나기 전에는 ERC/netlist 수정 통과를 주장하지 않는다. **NO STACK / NO POWER**.
