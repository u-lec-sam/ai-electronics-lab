# AEL-002 제품 기준 설계안 및 Engineering Academy 추적성

**문서 ID:** AEL2-PB-001  
**개정:** A (잠정 설계 기준, 2026-12-02)  
**상태:** 설계 기준선 제안 — 계산·부품 후보·시뮬레이션으로 계속 구체화할 것  
**제품 참조:** LS메카피온 iX7 series의 모듈형 서보드라이브 제품 방향  
**안전:** **NO STACK / NO POWER** — 문서·CAD·모델 검토만 수행한다. 실물 조립, 고전압 인가, 모터 구동, HIL은 금지한다.

## 1. 이 문서의 결정

요구사항이 비어 있다는 이유로 설계를 멈추지 않는다. LS 매뉴얼·공식 제품자료에서 확인되는 값은 `SOURCE_CONFIRMED`, 제조사 자료로 확인하지 못한 값은 선진 산업용 서보드라이브에서 합리적인 출발값을 정해 `AEL_ASSUMPTION`으로 명시한다. 가정값도 회로도, 정격 계산, 보호 설계, BOM 후보, 시뮬레이션 입력으로 사용한다. 이후 근거가 확보되면 개정 이력과 함께 교체한다.

**AEL_ASSUMPTION은 임의의 숫자를 무검토로 연결해도 된다는 뜻이 아니다.** 모든 값에는 적용 변형, 계산 근거, 허용 범위, 검증 항목, 변경 조건을 붙인다. 제품 출시·인증·실제 제작 전에는 해당 가정을 공식 요구와 시험으로 닫아야 한다.

## 2. LS iX7 자료에서 확인한 제품 방향과 경계

공식 LS메카피온 드라이브 제품표는 다음과 같이 계열을 구분한다.

| 계열 | 공식 제품표 입력 범위 | 공식 제품표 용량/전류 | AEL에서 사용하는 의미 |
|---|---:|---:|---|
| iX700M | AC 380–480 V | 4.5–75 kW, 축당 16.1–168 A | 400-V급 모듈형 다축 제품의 구조·전력밀도 참고 |
| iX7M | AC 200–240 V | 0.2–1 kW, 1.7–6.75 A | 200-V급 다축 EtherCAT 제품의 구조 참고 |
| iX7NH | AC 100–120 V 및 200–240 V | 0.1–15 kW, 1.4–76 A | 200-V급 네트워크 서보 제품 및 단상 입력 사례 참고 |

출처: LS메카피온 공식 [드라이브 제품표](https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive).

공식 매뉴얼 게시물:
- [iX700M DRIVE 400 V 매뉴얼 Ver.1.4](https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo)
- [iX7M DRIVE 매뉴얼 Ver.1.3](https://lsmecapion.com/bbs/board.php?bo_table=manual&page=1&sca=Servo&spt=-12645&wr_id=12633)
- [iX7NH DRIVE 200 V 매뉴얼 Ver.1.7](https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12433)

공식 자료에서 확인한 중요한 구조:
- iX7NH 내부 블록도에는 AC 입력 정류, DC 링크, 회생제동, IGBT 인버터, 전류 검출, 제어전원 SMPS, DC 전압 검출, 온도 검출, EtherCAT, 엔코더, USB/서비스, STO 및 I/O 블록이 구분되어 있다. 참고: [iX7NH 매뉴얼 PDF 검색/열람본](https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf#page=67).
- LS ELECTRIC의 iX7 단상 230-V 배선 기술자료는 iX7M/iX7NH의 단상 입력 배선 예시를 보여준다. 이 자료는 230-V 단상 계열 참고이며 380-V iX700M 사양으로 전용하지 않는다. [단상 230-V iX7 기술자료](https://sol.ls-electric.com/uploads/document/17416883819620/Technical%2BData%2Bfor%2BiX7%2BSeries%2Bwith%2B230VAC%2Bsingle%2BPhase%2B2025.03.11.pdf).
- iX7NH 영어 매뉴얼 검색 결과의 내부 블록도는 L1/L2/L3 3상 입력, C1/C2 제어전원, PO/PI DC reactor, B+/B/BI 회생저항, U/V/W 모터, 엔코더, EtherCAT 및 STO 연결을 구분한다. 모델별 단자 기능과 조건은 해당 모델의 최신 매뉴얼 표/페이지로 재확인한다. [iX7NH User Manual](https://cdn.automationdirect.com/static/manuals/lselectric/ix7nhusermanual.pdf).

**모델 구분 규칙:** iX700M의 380–480-V 사양, iX7M의 200–240-V 사양, iX7NH의 100/200-V 사양을 하나의 LS 모델 사양으로 합치지 않는다. AEL-002는 구조와 성능 수준을 참고해 독자 설계한다. 단자 배열, 회로도, 펌웨어, 외형을 복제하지 않는다.

## 3. AEL-002 제품 기준선 — 잠정값을 포함한 실행 가능한 시작점

입력 전압 변형은 별도 전력 모듈로 만든다. 제어 플랫폼과 소프트웨어 구조는 공유하되 DC 링크 전압과 전력 스위치 정격은 입력 변형별로 구분한다.

| 요구 ID | 항목 | AEL 기준값 | 분류 | 설계/검증 메모 |
|---|---|---:|---|---|
| AEL2-IN-1P220 | 단상 입력 | 220 VAC, 50/60 Hz, ±10% | 사용자 요구 + AEL_ASSUMPTION(허용차/주파수) | L/N/PE, 별도 200-V급 전력 모듈 |
| AEL2-OUT-1P220 | 단상 변형 출력 | 1.0 kW, 3상 200–230 VAC 모터 | AEL_ASSUMPTION | 연속 3.5 Arms, 150% 3 s / 200% 1 s 과부하 목표 |
| AEL2-DC-1P220 | 단상 변형 DC 링크 | 380 VDC nominal, 360–400 V 정상제어범위, 420 V 잠정 OV trip | AEL_ASSUMPTION | 브리지 + 부스트 PFC, 450-V 커패시터 후보; 최대 과도는 별도 제한 |
| AEL2-IN-3P380 | 3상 입력 | 380 VAC 선간 RMS, 50/60 Hz, ±10% | 사용자 요구 + AEL_ASSUMPTION(허용차/주파수) | L1/L2/L3/PE, 별도 400-V급 전력 모듈 |
| AEL2-OUT-3P380 | 3상 변형 출력 | 5.0 kW, 3상 380 VAC 모터 | AEL_ASSUMPTION | 연속 9 Arms, 150% 3 s / 200% 1 s 과부하 목표 |
| AEL2-DC-3P380 | 3상 변형 DC 링크 | 650 VDC nominal, 620–680 V 정상제어범위, 700 V 잠정 OV trip | AEL_ASSUMPTION | 3상 AFE 기준안; 1200-V 스위치 클래스 |
| AEL2-AUX-24 | 제어보드 보조전원 입력 | 24 VDC nominal, 18–30 VDC | AEL_ASSUMPTION | 이전 TBD를 진행 가능한 기준값으로 채택; 입력 보호/절연 DC/DC 설계 필요 |
| AEL2-CTRL | MCU | TI TMS320F280039C, PZ 100-pin 후보 | SOURCE_CONFIRMED device capability / AEL candidate | 주문 코드·패키지·실리콘 REVID·SysConfig 확인은 별도 게이트 |
| AEL2-PWM | PWM | 16 kHz center-aligned 기본, 8–20 kHz 설정범위 | AEL_ASSUMPTION | ADC sampling aperture 및 dead-time을 포함해 손실/소음/제어 검토 |
| AEL2-CURRENT | 상전류 측정 | 3-shunt + 절연 증폭기 후보, 5 mΩ / 2 W shunt 초기값 | AEL_ASSUMPTION | 9 Arms에서 45 mV RMS, 12.7-A peak에서 63.5 mV; AMC1300B급 ±250 mV 입력 범위 후보와 비교 |
| AEL2-VBUS | DC 링크 측정 | 절연 증폭기 + HV 저항 분압 | AEL_ASSUMPTION | 380-V/650-V 두 범위를 모두 ADC 안전범위로 스케일; 단일 저항 하나에 고전압을 집중하지 않음 |
| AEL2-ENC | 초기 엔코더 | 차동 A/B/Z RS-422 수신, 120 Ω 종단 후보 | AEL_ASSUMPTION | 2.5 MHz 수신 설계 목표; 모터/케이블 확정 후 주파수·공통모드·ESD 검증 |
| AEL2-NET | 실시간 네트워크 | EtherCAT 100 Mbit/s, 2-port daisy-chain | AEL_ASSUMPTION / iX7 제품방향 참고 | 외부 EtherCAT Slave Controller 및 PHY/자기소자 후보; C2000 내장 MCAN은 CAN-FD 서비스/보조 포트 후보 |
| AEL2-STO | 안전 토크 차단 | 이중 채널 STO 하드웨어 경로 설계 목표 | AEL_ASSUMPTION | 인증/PL/SIL 적합성 주장 금지; 외부 게이트 차단 경로·진단·고장 분석 필요 |
| AEL2-ENV | 환경 | 0–50 °C, 고도 ≤1000 m, IP20 제어반 설치, 오염도 2를 출발점 | AEL_ASSUMPTION | 디레이팅·냉각·EMC·절연 협조 후 확정 |
| AEL2-EMC | EMC | IEC 61800-3 산업 환경 C3를 설계 목표로 검토 | AEL_ASSUMPTION | 적용 판/환경/케이블 길이/필터를 확정한 뒤 시험 계획 수립 |

### 3.1 입력별 전력 토폴로지 결정

**단상 220-V 변형 (1 kW 기준)**

L/N/PE → 입력 퓨즈/차단 → MOV/서지 협조 → 공통모드 초크 + X/Y 안전 커패시터 → 돌입 제한/프리차지 → 단상 브리지 → 부스트 PFC → 380-V DC 링크 → 3상 650-V 소자급 인버터 → U/V/W.

- 220 VAC × √2 = 311 V peak이므로 380-V DC 링크를 만들려면 boost PFC가 필요하다.
- 1 kW, 효율 93%, PF 0.98 가정 시 입력 RMS 전류는 1,000/(220×0.93×0.98) = **5.0 A**다. 입력 배선/정류기/PFC는 6.3-A급 연속 설계 출발점으로 검토한다.
- 단상 50-Hz 입력의 100-Hz 에너지 맥동을 고려한다. 1 kW, 380 V, 5% peak-to-peak 버스 리플의 이상 에너지 근사로 필요한 C는 약 **440 µF**다. 첫 부품 후보는 560 µF nominal로 두되, 리플전류·수명·저온 ESR·최대 입력/부하·PFC 제어 대역을 검증한다. 560 µF는 BOM 승인값이 아니다.
- 450-V 전해 커패시터는 400-V 정상 상한/420-V OV trip과의 실제 derating/수명 조건을 확인한 뒤 사용한다. 420-V trip은 부품이 견뎌야 하는 반복 운전점이 아니라 fault threshold 후보다.

**3상 380-V 변형 (5 kW 기준)**

L1/L2/L3/PE → 입력 퓨즈/차단 → 서지/EMI 필터 → 프리차지/메인 접촉기 → 3상 AFE(양방향 PWM 정류기) → 650-V DC 링크 → 1200-V 클래스 3상 인버터 → U/V/W.

- 380 VAC 선간 × √2 = 537 V peak. +10% 입력에서는 약 591 V peak다. 650-V AFE DC 버스는 이 입력에서 제어 여유를 확보하기 위한 출발점이며, 변조 한계·전류제어 여유·입력 불평형·과도 응답을 시뮬레이션으로 확인한다.
- 5 kW, 효율 94%, PF 0.95 가정 시 입력 RMS 전류는 5,000/(√3×380×0.94×0.95) = **8.55 A**다. 입력단은 10-A 연속 이상을 기준으로 열·차단·EMI를 검토한다.
- AFE를 선택한 이유는 DC 버스 조정과 계통 회생 가능성을 설계에 포함하기 위해서다. 회생이 불필요하거나 비용이 우선이면 6-pulse diode bridge + brake chopper 변형을 별도 cost-down 옵션으로 비교한다. 다이오드 브리지 단독으로 계통 회생이 된다고 가정하지 않는다.
- DC 링크 커패시터는 800/900-V급 뱅크 후보, 리플전류·수명·버스바 ESL·프리차지·방전·회생 에너지로 선정한다. 정확한 직렬/병렬 개수와 밸런싱 회로는 계산 전 임의 확정하지 않는다.

### 3.2 공통 제어보드·전력 인터페이스

- 보조 입력: 24 VDC, 18–30 VDC 잠정. 입력 역극성/서지/과전류 보호 후 절연 DC/DC를 통해 필요한 제어전원을 만든다.
- `+3V3_MCU`는 F280039C VDDIO/VDDA의 주 레일, `+1V2_CORE`는 MCU 내부 VREG 출력으로 유지한다. `+5V_IF`와 `+5V_BUS_ISO`는 실제 인터페이스 부하/절연 경계가 정해질 때 분기한다.
- 제어보드와 고전압 전력보드 사이 PWM, gate-enable, fault, current/voltage feedback은 절연 경계·CMTI·전파지연·리턴 경로를 명시한 보드 간 계약으로 정의한다.
- 기본 PWM은 6개 상보 출력, 하드웨어 Trip Zone, 외부 게이트 차단 입력을 갖는다. MCU GPIO의 reset/boot 상태만 믿고 인버터를 비활성화하지 않는다.
- 상전류는 3-shunt + 절연 증폭기 후보를 기준으로 설계한다. 5 mΩ shunt에서 12.7-A peak일 때 약 63.5 mV가 발생한다. 실제 증폭기 입력 범위·대역폭·offset·절연·ADC acquisition을 확인한다.
- DC 링크 전압은 절연 증폭기(AMC1311급 후보) + 직렬 분압저항 체인으로 측정한다. 380-V/650-V 변형별 분압비와 고장 시 MCU 핀 보호를 따로 계산한다.
- 엔코더 초기 구현은 차동 A/B/Z 수신과 eQEP를 기준으로 하며, BiSS-C/EnDat/Tamagawa 계열은 별도 옵션 모듈로 확장한다. 특정 LS 모터 프로토콜과 호환된다고 가정하지 않는다.
- EtherCAT은 외부 ESC/PHY를 사용하는 100-Mbit/s 2-port 네트워크를 기준으로 설계한다. C2000 MCAN/CAN-FD는 서비스·보조 통신에 활용한다.
- STO는 기능 블록 요구사항으로 포함하지만, 설계·진단·고장률 계산·인증이 완료되기 전에는 안전기능 적합성을 주장하지 않는다.

## 4. 실제 회로 설계 순서와 산출물

| 순서 | 회로 시트/보드 | 실제로 그릴 내용 | 주요 검증 |
|---:|---|---|---|
| 1 | CTRL-01 MCU Power/Reset/JTAG | 24-V aux input protection, isolated low-voltage conversion, 3V3 rail, F280039C power/reference/reset/JTAG | 전원 budget, pin-to-net, ERC, TI decoupling |
| 2 | CTRL-02 PWM/Trip | 6 PWM, buffer/isolator, gate enable, hardware fault, latch/re-arm | polarity, propagation delay, reset inhibit, CMTI |
| 3 | CTRL-03 Current/Voltage AFE | 3-phase shunt isolation amplifiers, DC bus isolation amplifier/dividers, ADC RC/clamp | gain/error/noise/bandwidth, ADC timing, fault bounds |
| 4 | CTRL-04 Encoder/Network | RS-422 A/B/Z receiver, EtherCAT ESC/PHY, CAN-FD, debug/service | signal integrity, termination, ESD, isolation |
| 5 | PWR-01 1P220 input | fuse/surge/EMI, bridge, interleaved boost PFC, precharge, 380-V DC link | input RMS/peak, PF/THD, inrush, thermal, bus ripple |
| 6 | PWR-02 3P380 input | 3-phase EMI, contactor/precharge, AFE bridge, 650-V DC link | phase loss/unbalance, current control, regen, bus OV |
| 7 | PWR-03 Inverter | 3-phase 6-switch bridge, isolated gate drivers, phase current, temperature, motor output | switching loss, short-circuit protection, dead-time, thermal |
| 8 | PWR-04 Brake/Discharge | brake chopper/resistor option, bus discharge, residual voltage monitor | energy/peak power/duty, resistor thermal, discharge time |
| 9 | SYS-01 Safety/Interconnect | STO dual channel, PE/bonding, inter-board connectors, interlocks | fault tree, isolation coordination, EMC, safety review |

현재 KiCad root 회로도는 **CTRL-01의 일부(MCU 전원·리셋·디커플링·JTAG)**와 **CTRL-02 PWM/Trip 및 CTRL-03 Current/VBUS AFE의 기능 후보 계층 시트**를 포함한다. KiCad 9.0.8 netlist에서 3개 sheet, 59개 component, 141개 net이 확인됐다. 다만 CTRL-02/03의 외부 fault source, 절연 전원/리턴, phase reference, VBUS divider, connector, exact footprint/BOM은 미확정이다. 전체 전력단 회로가 이미 구현됐다고 표시하지 않는다.

## 5. Engineering Academy 각 장 → 실제 제품 설계 매핑

강의는 각 장을 읽고 끝내는 방식이 아니다. 아래 산출물 ID와 연결해 강의의 식·예제·연습문제가 실제 회로의 계산서, CAD 시트, 펌웨어 모듈, 검증 절차에 반영되도록 한다.

| 장 | 핵심 학습 | AEL-002에 들어가는 위치 | 반드시 남길 설계 산출물 |
|---:|---|---|---|
| 00 | 안전·공학적 증거·단위 | 전체 시스템, HV/LV 경계, NO STACK/NO POWER | 요구사항/위험/증거 분류표 |
| 01 | 전압·전류·저항·전력·KCL/KVL | 모든 전원·센싱·보호·게이트 회로 | 전류경로도, 전력 budget, KCL 검산 |
| 02 | 공학 수학·물리·복소수·미분/적분 | AC 입력, 필터, 모터, 제어기 | 계산 노트와 단위/차원 검산 |
| 03 | RC/RL 과도응답 | EMI 필터, reset, gate, ADC anti-alias, precharge | 시간상수·settling·startup 계산 |
| 04 | AC/삼상 전력·역률·고조파 | 1P220 PFC, 3P380 AFE/정류기, 입력 보호 | 입력전류·PF·THD·정류 파형 모델 |
| 05 | 자계·유도·모터 기초 | PMSM/IPMSM, 전류·토크·역기전력 | 모터 등가모델 및 Ke/Kt 근거 |
| 06 | 모터 전기·기계·열 모델 | 모터 선정, 인버터 전류·과부하·냉각 | 모터/부하/열 파라미터 테이블 |
| 07 | DC 링크·2레벨 3상 인버터 | PWR-01~04, DC capacitor, AFE, inverter, brake | DC-link energy/ripple model, switch-state 검증 |
| 08 | Clarke/Park·PMSM FOC | C2000 control firmware, current feedback | 변환·전류 지령·FOC model tests |
| 09 | 엔코더·위치 피드백 | CTRL-04 encoder input, eQEP/serial encoder | encoder electrical contract, resolution/speed budget |
| 10 | MCU 실시간·스케줄링 | F280039C PWM/ADC/CLA/CPU scheduling | 16-kHz loop timing/WCET budget |
| 11 | Embedded C 아키텍처 | drivers, HAL, state machine, fault manager | firmware module/API, static/host tests |
| 12 | 통신·진단 | EtherCAT, CAN-FD, service, alarm/telemetry | object dictionary/diagnostic protocol |
| 13 | 시스템 통합·검증 | all boards, connectors, startup/shutdown/fault | integration matrix, interface control document |
| 14 | 전력반도체·게이트 드라이버 | PWR-03 switch bridge, gate driver, protection | device loss/thermal/gate resistor/dead-time worksheet |
| 15 | 전류센싱·AFE | CTRL-03 isolated shunt and VBUS/temperature channels | shunt/gain/offset/noise/ADC range worksheet |
| 16 | PMSM FOC 전류루프 | firmware current loop + PWM/ADC hardware | bandwidth/phase margin/sampling delay verification |
| 17 | 속도·위치루프·모션 지령 | servo trajectory, speed/position loops | motion profile, loop hierarchy, saturation/anti-windup |
| 18 | 모터·부하 식별·커미셔닝 | motor database, inertia/friction/encoder calibration | identification procedure and provenance records |
| 19 | 파라미터 저장·무결성·롤백 | firmware NVM, motor profile, service tools | canonical payload, CRC/version/range/provenance tests |

### 5.1 강의 편집 규칙

각 장의 각 절 끝에 아래 항목을 추가한다.
1. **회로 위치:** 보드/시트/블록 ID (예: PWR-01, CTRL-03).
2. **실제 설계 변수:** 저항, 커패시터, 전압, 전류, 주파수, gain, delay 등.
3. **계산 예제:** AEL_ASSUMPTION 값을 넣어 수치 계산하되 출처/가정 라벨 표시.
4. **CAD/펌웨어 연결:** 어느 회로 시트, 부품, net, 코드 모듈에 반영되는지.
5. **검증 방법:** 계산·단위테스트·시뮬레이션·ERC/DRC·문서 리뷰 중 가능한 항목.
6. **미해결 사항:** 값이 남아 있으면 단순 TBD로 두지 말고 잠정값, 범위, 위험, 교체 조건, 다음 검증을 쓴다.

## 6. 상태 라벨과 변경관리

- `SOURCE_CONFIRMED`: 정확한 제조사 문서/모델/개정/페이지·표로 확인.
- `AEL_ASSUMPTION`: 프로젝트가 설계를 진행하기 위해 채택한 잠정값. 근거·계산·범위·검증·교체 조건을 함께 기록.
- `MODEL_DERIVED`: 명시한 가정과 모델에서 계산한 결과.
- `SIMULATED`: 재현 가능한 시뮬레이션 결과.
- `MEASURED`: 실물 계측 결과. 현재 NO POWER 상태에서는 생성하지 않는다.

가정값을 source-confirmed로 승격하지 않는다. 하나의 제품 변형에서 얻은 값은 다른 입력/출력 변형에 자동 전용하지 않는다. 입력 허용차, 전력, 전류, bus voltage, switching frequency 또는 모터 사양이 바뀌면 관련 계산서·회로도·BOM·펌웨어 제한·강의 예제를 함께 갱신한다.

## 7. 우선 실행 작업

1. CTRL-01 회로도와 PCB의 최신 netlist/footprint/DRC 상태를 exact-head CI에서 확인한다.
2. 24-V aux 입력을 AEL_ASSUMPTION으로 채택한 전원 트리와 절연 DC/DC 후보 계산서를 작성한다.
3. 캡처된 CTRL-02/03 후보 회로의 외부 source/supply/reference/connector contracts를 source-backed로 닫고 ERC/DRC를 검증한다.
4. PWR-01 단상 220-V / 1-kW PFC 전력단의 평균·스위칭 모델과 부품 정격 계산서를 만든다.
5. PWR-02 삼상 380-V / 5-kW AFE 전력단의 입력 필터·전류루프·DC 링크·회생 모델을 만든다.
6. Chapter 07 본문 예제를 이 잠정 제품 기준값에 연결하고, 다른 장에도 해당 설계 블록 매핑을 절 단위로 추가한다.

**릴리스 상태:** 제품 기준선 A 개정은 설계를 진행하기 위한 잠정값이다. 회로/PCB 전체 완성, 부품 BOM 승인, 절연/EMC/열/안전 검증, 인증, 제작 적합성 또는 실물 동작을 뜻하지 않는다. **NO STACK / NO POWER.**


## 2026-12-07 — native CTRL-02/CTRL-03 capture and exact KiCad artifact review

The root KiCad project now contains three hierarchical sheets: root CTRL-01, `CTRL-02_PWM_TRIP`, and `CTRL-03_CURRENT_VOLTAGE_AFE`. The exact-head KiCad 9.0.8 job for candidate `0868e6c6925c75f64c3e145b5d6628b937a6c92a` exported a native hierarchical netlist with **59 components and 141 nets**. This confirms actual schematic capture and hierarchy integration, not merely design-document placeholders. CTRL-02 contains U201/U202/U203 ISO7741F-class candidate symbols; CTRL-03 contains three phase-current shunt/AMC1300B/OPA320 candidate channels and an AMC1311B/OPA320 VBUS channel. Candidate values and interfaces remain assumptions; exact gate-driver source, isolated supplies, phase reference, VBUS divider, connectors, footprints and package approval remain open.

The same exact-head KiCad job completed netlist export, hierarchical ERC, DRC, C11 disposable library refresh, pcbnew parity diagnosis and the new C11 pad-orientation normalization step successfully. Its artifact is a **pre-tracked-board-change baseline**:
- ERC: **8 errors / 130 warnings**. Errors: U1 pin 17 external ADC temperature input; U201 VCC2 and GND2 supply/return; U201 IND and U202 IND fault-source inputs; U3U VDD1 and GND1 floating high-side source/return; U3VBUS IN divider input. These require real source contracts; no arbitrary PWR_FLAG, pull-up, divider, or ground tie is added.
- ERC warnings: 103 endpoint_off_grid, 24 global_label_dangling, 3 same_local_global_label.
- Baseline DRC: 1 C11 `lib_footprint_mismatch`, 40 unconnected pads, 0 footprint errors. The disposable orientation-normalized copy clears the C11 mismatch, with 40 unconnected pads unchanged; this is not yet the post-change tracked-board DRC result.

The C11 tracked-board correction is recorded in commit `31a45d3907836300810eb137c2a07a231febe8ac`; only the two serialized pad angles changed. Exact final-head KiCad/Scaffold confirmation is pending on Push `47719280711` and PR `47719283163`. Do not transfer the pre-change artifact's DRC count to the updated board.



## 2026-12-07 — exact native capture and post-C11 KiCad evidence

The native root project links CTRL-01, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE. KiCad 9.0.8 hierarchical netlist evidence: **3 sheets, 59 components, 141 nets**. CTRL-02/03 are functional candidate captures only. Gate-driver fault sources, isolated supplies/returns, phase reference, HV divider, connector contracts, exact orderable suffixes and land patterns remain unresolved; no arbitrary drivers, pull-ups, PWR_FLAGs, divider values or ground ties are to be added.

On exact SHA `5990230b6925f4bf32b029b8278b3170f4d97453`, the KiCad artifact reports DRC **0 violations / 40 unconnected pads / 0 footprint errors**, C11 mismatch **0**, and pcbnew `FootprintNeedsUpdate=false`. Hierarchical ERC remains **8 errors / 130 warnings**; this is staged/incomplete electrical capture, not a clean ERC. The same report confirms the tracked C11 correction; the disposable experiment's baseline and candidate are both clean, with pad-local geometry and all 11 graphics equal and original PCB/library hashes unchanged. Push/PR workflows for this SHA failed in scaffold and in the experiment guard because the regression code still assumed the pre-correction mismatch; a two-file helper/test correction is committed at `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`, with exact-head CI pending at last inspection. This is not yet a validated fix.

The 40 unconnected pads are the intentional placement-only checkpoint. No copper, routing, board stack-up, BOM approval, physical assembly, energization, motor drive, HIL or hardware testing is authorized. **NO STACK / NO POWER**.



## 2026-12-07 — current native CTRL symbol capture status

The current native root schematic links CTRL-01, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE. KiCad 9.0.8 netlist evidence: 3 sheets / 59 components / 141 nets. CTRL-02 contains three ISO7741F DW-16 package-mapped symbols (48/48 physical pins documented); CTRL-03 contains three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 package-mapped symbols (52/52 pins documented). This supersedes earlier logical-symbol-only pin-map statements, not the footprint/BOM approval gates.

The exact artifact reports ERC 8 errors / 130 warnings and DRC 0 violations / 40 unrouted pads / 0 footprint errors; C11 mismatch 0 / `FootprintNeedsUpdate=false`. The board remains placement-only. All external supply/return, gate-driver fault, phase reference, ADC bias, HV divider, connector, exact footprint and isolation geometry contracts remain TBD. No clean ERC, fabrication, or hardware validation is claimed. **NO STACK / NO POWER**.


## 2026-12-07 — exact-head circuit/academy traceability update

The current native candidate hierarchy at PR #3 HEAD 79537a6cdec6a148a1f7e6bb89f12ad37603d3d4 is CTRL-01 + CTRL-02 + CTRL-03. KiCad 9.0.8 exact-head CI validates 260 full-hierarchy pin-to-net assignments across 59 components and 70 schematic-to-PCB pad-net mappings across 14 footprints. This is the implementation evidence level for the captured control/AFE candidate, not a released board.

| Academy chapter | Actual AEL-002 implementation target | Current evidence and remaining gate |
|---|---|---|
| 07 — DC link / inverter | PWR-01 rectifier/DC-link model and PWR-02 averaged dq/AFE model | Analytical invariants and 8 host regressions pass; models remain ideal/averaged, not physical switched power stage |
| 10 — MCU timing | CTRL-01 F280039C ADC/PWM/Trip scheduling | Pin candidate exists; exact SysConfig, ADC SOC/ACQPS, silicon workaround integration and target build unverified |
| 14 — power semiconductors / gate driver | CTRL-02 isolated PWM/Trip interface | ISO7741F candidates captured; external gate-driver and field-side power/fault contracts TBD |
| 15 — current sensing / AFE | CTRL-03 three AMC1300B phase channels + OPA320; AMC1311B + OPA320 VBUS channel | Netlist/hierarchy verified; shunt, isolated supplies, bias, resistor matching, ADC acquisition and divider remain TBD |
| 16 — current-loop tuning | FOC current loop using synchronized phase-current samples | Averaged model only; actual sensor transfer, ADC delay, PWM aperture and plant parameters unverified |
| 19 — parameter codec | firmware parameter store/payload | Host tests pass; physical calibration/provenance inputs not measured |

Current exact-head KiCad evidence: ERC 8 errors / 130 warnings; placement DRC 0 violations / 40 unconnected pads. C11 refresh remains inconclusive; original CAD hashes unchanged. Do not count these as electrical sign-off or fabrication readiness. The corresponding teaching detail is in docs/academy/15-current-sensing-and-analog-front-end.md §15.1.9. **NO STACK / NO POWER**.
