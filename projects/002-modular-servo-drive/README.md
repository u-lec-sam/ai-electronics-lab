# AEL-002 — iX7 스타일 모듈형 산업용 서보 드라이브

**상태:** 개념·예비 요구사항 (출시 설계 아님)

이 문서는 AEL-002 단축 산업용 서보 드라이브의 제품 의도, 요구사항, 아키텍처, 후보 부품, 검증 게이트, 펌웨어 및 현재 증거 상태를 기록한다. 공식 부품명·표준·데이터시트 제목·코드 식별자는 원문을 유지하되, 설계 판단과 적용 조건은 한국어로 설명한다. **출시 설계나 인증 완료 제품이 아니다.**

- **벤치마크:** LS Mecapion iX7NH 및 iX7M
- **제품 입력 요구:** 3상 380 VAC 및 단상 220 VAC 입력을 지원하는 iX7 스타일 서보 드라이브 제품군. 입력 방식별 전력단 구성·정격·디레이팅은 설계 검증 후 확정한다.
- **AEL-002 저전압 평가 후보:** 프로젝트 정의 24–48 VDC 범위(후보이며 전원 인가 승인 아님). **BOOSTXL-3PHGANINV EVM 제조사 입력 범위:** TI 사용자 가이드 SLUUBP1A Rev. A 기준 12–60 VDC, 공칭 48 V. 두 범위를 같은 사양으로 취급하지 않으며, 이는 최종 제품의 AC 입력 사양이 아니다.
- **안전 경계:** 현재 **NO STACK / NO POWER**. 실물 보드 결합·전원 인가·모터 구동·물리적 플래시 기록·HIL 금지.



## Product baseline and lecture-to-design map

- [AEL-002 product baseline + Engineering Academy traceability](design/AEL-002_PRODUCT_BASELINE_AND_ACADEMY_TRACEABILITY.md): provisional 1P220/1-kW and 3P380/5-kW product targets, input-specific power modules, auxiliary supply assumption, interface targets, circuit-sheet plan, and Chapters 00–19 mapping to actual design blocks. Values marked `AEL_ASSUMPTION` are design-start assumptions, not LS specifications or released ratings.
- **새 기준선 해석:** 기존 문서의 `TBD`는 제조사 확인 전의 확정 사양에 관한 표현이다. AEL2-PB-001 Rev.A는 설계를 진행하기 위한 잠정값을 별도로 부여한다. 24 VDC/18–30 VDC는 제어보드 보조전원 입력의 AEL 가정이며, BOOSTXL의 12–60 VDC EVM 입력이나 LS iX7 입력 사양과는 전혀 다른 전원 경계다.
## 1. 제품 목표

특정 모터 하나에 종속된 컨트롤러가 아니라, 모션 제어 인터페이스·펌웨어 아키텍처·진단·모터/피드백 설정 모델을 공유하고 전력단은 독립적으로 용량을 정할 수 있는 서보 드라이브 제품군을 장기 목표로 한다.

제품 목표는 3상 380 VAC와 단상 220 VAC 입력을 다루는 산업용 모듈형 서보 드라이브다. 제품 입력 요구와 초기 제어 알고리즘 검증용 저전압 평가 플랫폼을 분리한다. AEL-002의 24–48 VDC는 프로젝트가 정한 평가 후보 범위이며, BOOSTXL-3PHGANINV EVM의 제조사 입력 범위는 SLUUBP1A Rev. A 기준 12–60 VDC(공칭 48 V)다. 두 값은 다르며 24–48 VDC를 보드 정격이나 안전 승인으로 해석하지 않는다. 이 저전압 경로는 FOC·센싱·펌웨어 평가에만 사용하며, 고전압 AC 입력 전력단의 검증이나 제품 정격을 대신하지 않는다.

## 2. 상용 제품 벤치마크

| 기준 제품 | 공개 자료에서 확인된 특징 | AEL 설계에 주는 시사점 |
|---|---|---|
| LS Mecapion iX7NH | EtherCAT 네트워크 서보 제품군. AC 100–120 V 및 200–240 V 모델, 0.1–15 kW 제품군. BiSS, quadrature, Tamagawa, Panasonic, EnDat 2.2, SSI, Nikon 및 선택형 sinusoidal 엔코더 지원. ETG 등록 항목은 위치 125 µs, 속도 62.5 µs, 전류 31.25 µs 제어 주기를 기재 | 인버터만이 아니라 모터/엔코더 설정, 결정론적 제어, 필드버스, 진단, 커미셔닝 및 보호를 포함한 전체 드라이브 경험을 비교 |
| LS Mecapion iX7M | AC 200–240 V EtherCAT 다축 제품군, 0.2–1 kW | 다축 확장은 후속 제품군 방향으로 유지. iX7M 다축 제품과 iX7NH 네트워크 단축 제품을 혼동하지 않음 |

출처: [LS Mecapion 드라이브 제품군](https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive), [LS 매뉴얼](https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo), [EtherCAT Technology Group — iX7NH](https://www.ethercat.org/en/products/EF21463130D54BA8BC68CC8DC7935633.htm), [LS ELECTRIC iX7NH 제품 페이지](https://nahpdev-web.ls-electric.com/product/1715/ix7nh-servo-drives).

위 내용은 벤치마크 자료다. AEL-002가 상용 제품의 성능·안전 인증·모터 호환성을 이미 달성했다는 뜻이 아니다.

## 3. 첫 시제품 요구사항

### 3.1 제품 입력 범위와 제약

- 모터 측은 문서화된 전기 파라미터를 가진 3상 PMSM/IPMSM 또는 BLDC 단일 축을 기준으로 한다.
- **필수 입력 구성 A:** 3상 380 VAC (선간 RMS 공칭값). 정류 후 DC 링크는 입력 허용차·정류 방식·부하·리플·PFC 구성에 따라 결정하며 확정값은 TBD다.
- **필수 입력 구성 B:** 단상 220 VAC (RMS 공칭값). 단상 입력의 입력 전류, DC 링크 리플, 출력 연속 전력 및 열 디레이팅을 별도 검토한다.
- 두 입력 구성은 제품 요구사항으로 모두 추적한다. 동일 SKU가 두 입력을 모두 자동/수동 수용하는지, 또는 전력 모듈/SKU를 분리할지는 정류·PFC·DC 링크·보호·열 설계 비교 후 결정한다. 두 구성을 단순히 같은 정류기/정격으로 취급하지 않는다.
- 단상 220 VAC 정류 후 커패시터 입력의 이상적인 무부하 피크는 약 311 VDC, 3상 380 VAC 선간 입력의 선간 피크는 약 537 V다. 이는 토폴로지 설명용 계산일 뿐 실제 DC 링크 정격·최대값·절연 설계값이 아니다. 허용차, 과도, 리플, 회생, PFC 및 부하 조건을 포함해 별도 산정한다.
- AEL-002의 24–48 VDC는 저전압 제어 평가 후보 범위다. BOOSTXL-3PHGANINV EVM의 TI 사용자 가이드 입력 범위는 12–60 VDC(공칭 48 V)다. 두 범위를 구분하며, 실물 전원 인가나 안전 운전 승인을 뜻하지 않는다. 이를 최종 AC 입력 제품의 전력단으로 간주하지 않는다.
- AC 입력 전력단에는 입력 차단/퓨즈, 돌입전류 제한·프리차지, 정류/PFC 선택, DC 링크 방전/잔류전압 확인, 회생 에너지 처리, 과전압/저전압 보호, 절연·연면/공간 거리, PE/접지, 누설전류, EMC, 열·화재 및 안전 인터록 검토가 필요하다.
- 모터·전원 허용차·출력 요구·냉각·시험 범위가 선택되기 전까지 전류·전력·토크·속도·열 정격을 부여하지 않는다.
- 고전압 전력단은 문서·계산·독립 설계 검토 단계에 한정한다. 현재 **NO STACK / NO POWER**이며 실물 결합·전원 인가·모터 구동·HIL은 금지한다.


## 3.2 모션과 피드백

- 제어 기반: 3상 동기 모터의 필드 지향 전류 제어(Field-Oriented Control, FOC).
- 명령 모드는 성숙도 순서대로 전류/토크 → 속도 → 위치로 확장한다.
- 초기 피드백 후보는 차동 증분형 엔코더 A/B/Z다. Hall 센서는 적절한 경우 초기 기동·거친 정류에 사용할 수 있다.
- 피드백 추상화는 전기 인터페이스, 프로토콜 디코더, 보정, 정류 정렬 및 모터 파라미터를 분리한다.
- 절대형 엔코더는 확장 지점이지 보편적 호환성 약속이 아니다. BiSS-C, EnDat, SSI, Tamagawa 등은 각각 전기 인터페이스·타이밍·라이선스/구현·모터별 검증이 필요하다.
- 센서리스는 미래 선택지다. 첫 폐루프 위치 제어 단계에서 검증된 위치 피드백을 대체하지 않는다.

### 3.3 전기 및 보호 요구사항

- 선택한 DC 버스와 스위치 정격에 적합한 게이트 드라이버를 갖춘 3상 MOSFET 인버터.
- 첫 계측 구조는 관측 가능성과 초기 검증을 위해 3-shunt 상전류 센싱을 우선한다. ADC 샘플링은 PWM과 동기화하고 사용 가능한 변조 범위 전체에서 검증해야 한다.
- DC 버스 전압과 최소 전력단 온도를 측정한다. 모터에 센서가 있으면 모터 온도 입력을 추가한다.
- 펌웨어와 독립된 하드웨어 게이트 차단 경로를 둔다. 선택한 게이트 드라이버/비교기가 지원하면 cycle-by-cycle 과전류·고장 응답을 사용한다.
- 펌웨어 보호: 버스 과전압/저전압, 과전류, 과온, 과속, 엔코더 오류, 추종 오차, watchdog 및 전력단 고장.
- 고장 래치, 리셋 조건, 안전 출력 상태, 고장 이력 및 이벤트 타임스탬프를 정의한다.
- 회생은 DC 버스 전압을 높일 수 있다. 감속 시험 전에 검증된 에너지 경로(외부 제동 저항/초퍼 또는 에너지 흡수가 명시된 전원)와 독립 버스 과전압 차단이 필요하다.
- 입력 퓨즈/전류 제한, 역극성 대책, 버스 방전 확인, 커넥터 키잉, 실제 전압 범주에 맞는 연면/공간 거리 및 열 센싱을 설계한다.
- 프로토타입 하드웨어 inhibit는 인증된 STO가 아니다. 기능 안전 적합성을 주장하지 않는다.

### 3.4 제어·설정·통신

- PWM/ADC/FOC의 결정론적 스케줄링, 측정된 최악 실행 시간(WCET) 및 명시적인 고장 지연시간.
- 빠른 전류 루프와 느린 속도/위치 루프, 감독 통신을 분리한다.
- 커미셔닝 데이터 모델: 모터 명판/전기 파라미터, 엔코더 종류·분해능·방향, 극쌍, 상 순서, 전류 제한, 버스 제한, 루프 이득, 관성/부하 정보, 펌웨어·하드웨어 개정.
- 비휘발성 파라미터 저장에는 버전, CRC, 기본값, 롤백 및 내보내기/가져오기를 포함한다.
- 첫 서비스 인터페이스는 절연 USB/UART 또는 동등한 안전 벤치 인터페이스로 한다. CAN 물리 인터페이스는 제어 보드에 예약할 수 있다.
- 기본 제어가 안정된 뒤 CANopen/CiA 402를 첫 산업 모션 프로파일 후보로 검토한다. EtherCAT/CoE/CiA 402는 후속 네트워크 모듈 작업이다. 첫 보드에서 동작하는 EtherCAT 스택을 약속하지 않는다.
- 텔레메트리, 알람 추적, 명령/피드백 모니터, 파라미터 백업 및 중단 업데이트 복구 전략을 제공한다.

## 3.5 AC 입력 전력단 아키텍처 — 제품 요구사항 추적

| 요구 ID | 입력 | 제품 측 의미 | 반드시 별도 검토할 항목 |
|---|---|---|---|
| AEL2-IN-3P380 | 3상 380 VAC, 선간 RMS | 산업용 3상 입력 구성 | 6-pulse rectifier/PFC 선택, DC-link ripple, phase loss/unbalance, line surge, inrush/precharge, regen path, input current/EMC |
| AEL2-IN-1P220 | 단상 220 VAC, RMS | 단상 입력 구성 | 입력 RMS current/crest factor, twice-line-frequency bus ripple, output power derating, rectifier/PFC thermal stress, inrush/precharge |

단상 220 VAC를 이상적인 브리지 정류기와 커패시터로 평활하면 무부하 피크는 약 311 VDC다. 3상 380 VAC 선간 입력의 선간 피크는 약 537 V다. 실제 DC 링크는 정류 토폴로지, 입력 허용차, 부하, 리플, PFC, 회생 및 과도에 따라 달라진다. 두 계산값을 DC-link 정격이나 절연 설계값으로 사용하지 않는다.

두 입력은 모두 제품 요구사항으로 유지한다. 단일 SKU 제품이 두 입력을 모두 수용할지, 입력별 전력 모듈/SKU를 둘지는 아직 결정하지 않는다. 입력 전압 감지/선택, 접촉기·프리차지 인터록, 잘못된 입력 연결 방지, 단상 입력 출력 디레이팅, 3상 결상 감지 및 회생 에너지 경로를 아키텍처 후보 비교에서 빠뜨리지 않는다. 24–48 VDC BOOSTXL은 저전압 제어·센싱 검증에만 쓰며 AC 입력 정류부/고전압 DC 링크를 검증하지 않는다.

**안전 경계:** 220/380 VAC는 치명적인 감전·아크·화재 위험을 갖는 주전원이다. 이 저장소 작업은 문서/계산/설계 검토에 한정한다. 절연·보호·프리차지·방전 확인·PE·연면/공간 거리·EMC·열 설계가 독립 검토되기 전에는 실물 제작·결합·전원 인가를 하지 않는다. **NO STACK / NO POWER**.

## 3.6 실제 제품 설계 산출물 — 2026-11-29

강의 중심 작업에서 제품 설계 중심으로 우선순위를 전환했다. 이번 변경에서 실제로 추가한 산출물은 다음 예비 설계 문서다.

- [시스템·AC 입력 전력단 아키텍처](design/AEL-002_SYSTEM_AND_AC_FRONT_END_ARCHITECTURE.md): 3상 380 VAC / 단상 220 VAC 입력 경로, 토폴로지 비교, DC 링크 후보, 프리차지·회생·방전, 인버터·게이트 드라이버·센싱 블록.
- [저전압 제어 보드 예비 설계](design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md): F280039C PZ 후보, 전원·리셋·디커플링, PWM/ADC/엔코더/CAN FD/JTAG 인터페이스와 예비 pin assignment. [100-pin package map CSV](design/TMS320F280039C_PZ_100PIN_PINMAP.csv).
- [ADR-002-001 입력 모듈 경계](design/ADR-002-001-INPUT-MODULE-BOUNDARY.md): 입력별 전력 모듈 + 공통 DC 링크/인버터/제어 플랫폼을 우선 제안하되 승인 전 상태로 유지.

**현재 설계 증거 상태:** 시스템 토폴로지와 제어 보드 예비 설계를 문서화했고, 이후 네이티브 KiCad schematic/PCB에 MCU 전원·접지·리셋·JTAG 및 C1–C11/R1/R2 연결을 캡처했다. 정확한 netlist export와 PCB pad-net 매핑은 PR #3의 2026-11-30 CI에서 검증했다. 다만 외부 PWM/ADC/eQEP/MCAN 회로, 공급원·AGND/GND 결합 방식, 최종 랜드패턴, SysConfig 생성물과 타깃 빌드는 미완료다. 이는 예비 제어 보드 캡처이며 출시 회로나 전기적 sign-off가 아니다.

## 4. 제안 아키텍처

### 4.1 기능 분할

1. **제어 보드:** 실시간 MCU, 클록/리셋, 절연 서비스 인터페이스, CAN 인터페이스 풋프린트, 비휘발성 메모리, 엔코더 입력 프런트엔드, 디지털/아날로그 I/O, 하드웨어 고장 집계 및 정의된 보드 간 커넥터.
2. **전력단:** DC 입력 보호와 버스 커패시터, 3상 MOSFET 브리지, 게이트 드라이버, 전류 션트/증폭기, 버스 전압 측정, 온도 센싱, 제동 에너지 인터페이스 및 모터 커넥터.
3. **피드백 인터페이스:** 우선 차동 증분형 엔코더 수신부. 프로토콜별 검증 이후 절연 직렬 절대형 엔코더 옵션을 추가한다.
4. **펌웨어 계층:** 하드웨어 추상화 → PWM/ADC·고장 드라이버 → 모터/엔코더 추상화 → FOC/전류 루프 → 속도/위치 루프 → 명령/상태 머신 → 파라미터·진단·통신.
5. **도구·검증:** 호스트 단위 테스트와 모터 제어 수학 테스트, 정적 분석, 고정 도구체인 펌웨어 빌드, 가능한 경우 HIL/시뮬레이션, 이후 보호된 벤치 시험 기록.

제어/전력 분리는 제품군 방향일 뿐 검증되지 않은 범용 커넥터 사용을 허가하지 않는다. 회로도 작성 전 커넥터 핀 배열, 절연 도메인, 고장 극성, 공통 모드 한계, 시퀀싱, 연면 거리 및 EMC를 정의해야 한다.

### 4.2 제어 MCU 후보

**우선 평가 후보: TI C2000 F280039C / F28003x 제품군.** TI Motor Control SDK는 센서/센서리스 FOC, 증분형 엔코더와 Hall 피드백, 여러 전류 센싱 구조, F28003x용 센서 기반 FOC 서보 드라이브+CAN 예제를 문서화한다. 서보 지향 첫 시제품의 불확실성을 줄일 수 있다.

**대안: STM32G4(예: STM32G474 제품군).** ST의 X-CUBE-MCSDK는 PMSM/BLDC FOC, 모터 프로파일링 및 모니터링을 제공한다. ST는 STM32G431RB 기반 저전압 3상 FOC 평가도 문서화한다. 생태계·수급·비용이 유리하면 두 번째 플랫폼으로 유지한다.

MCU는 확정되지 않았다. 정확한 주문 코드/패키지, PWM·ADC 타이밍, 엔코더 주변장치, CAN/Ethernet 요구, 메모리, 도구체인/라이선스, 개발 보드 수급 및 수명주기를 비교한 뒤 선정한다.

출처: [TI C2000 Motor Control SDK](https://software-dl.ti.com/C2000/docs/software_guide/mcsdk.html), [TI C2000Ware MotorControl SDK 릴리스 노트](https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware_sdk/motorcontrolsdk/5_04_00_00/release_notes.html), [ST STM32 Motor Control 생태계](https://www.st.com/content/st_com/en/ecosystems/stm32-motor-control-ecosystem.html), [ST UM2538](https://www.st.com/resource/en/user_manual/um2538-stm32-motorcontrol-pack-using-the-foc-algorithm-for-threephase-lowvoltage-and-lowcurrent-motor-evaluation-stmicroelectronics.pdf).

## 5. 개발 게이트

1. **G0 — 요구사항 확정:** 실제 모터/엔코더, 전원 전류 제한, 기계 부하, 냉각, 허용 버스 범위 및 시험 환경을 선정한다.
2. **G1 — 제어 플랫폼 입증:** 평가 하드웨어에서 제조사 FOC 예제를 실행하고, 커스텀 전력 하드웨어 없이 엔코더 방향/정렬, 전류 측정, 고장 차단과 로깅을 확인한다.
3. **G2 — 전력단 설계:** MOSFET/게이트 드라이버 정격, 션트/증폭기 범위, 버스 커패시턴스, 스위칭 손실, 열 경로, 과도/회생 클램프 및 PCB 레이아웃을 계산하고 독립 검토한다.
4. **G3 — 회로도/PCB:** 네이티브 KiCad 파일을 작성하고 ERC/DRC를 실행한다. 절연·간격·전류 루프·열·기구 조건과 BOM 수명주기를 검토한다.
5. **G4 — 보호된 초기 구동:** 전류 제한 전원과 모터 없는 상태에서 전원을 처음 인가하고 전원 레일·게이트 차단·고장 응답을 확인한 뒤, 기계 구속과 독립 차단이 있는 저에너지 모터 시험으로 진행한다. 현재는 금지 상태다.
6. **G5 — 서보 동작:** 전류·속도·위치 루프, 피드백 상실, 고장 복구, 열 한계, 반복성 및 통신 타이밍을 특성화한다.
7. **G6 — 제품화:** 근거가 확보된 뒤 네트워크 모듈, 엔코더 인터페이스, 다축 변형, EMC/환경 시험 및 적용 가능한 안전·규격 평가를 추가한다.

## 6. 명시적으로 미해결인 입력

- 모터 제조사/모델, 상 저항·인덕턴스, 극쌍, 정격/피크 전류, 정격 속도, 토크 상수, 역기전력 상수, 온도 센서 및 엔코더 전기/프로토콜 세부 사항.
- 전원 전압 허용차, 전류 제한, 회생 에너지 흡수 가능 여부, 케이블 길이와 접지.
- 기계 부하/관성, 요구 속도·토크·위치 정확도, 듀티 및 냉각.
- 통신과 상위 호스트/컨트롤러 요구.
- 외함, 커넥터, 환경, EMC 및 인증 요구사항.
- 예산과 부품 수급 제약.

이 미확인 항목은 부품 정격과 최종 전력단 설계를 의도적으로 차단한다. 값을 만들어내지 않는다.

## 7. 예비 요구사항 문서의 승인 기준

- iX7NH와 iX7M을 올바르게 구분하고 벤치마크 주장에 출처 링크가 있다.
- 제품 요구사항은 3상 380 VAC 및 단상 220 VAC 입력을 모두 추적한다. 프로젝트 정의 24–48 VDC 저전압 평가 후보 범위와 BOOSTXL EVM의 제조사 12–60 VDC 입력 범위를 별도로 관리한다.
- FOC, 피드백 추상화, 제어 모드, 진단, 통신과 보호를 포함한다.
- MCU는 근거 기반 후보이며 확정 부품이 아니다.
- 모터·전원·부하 미확인 요구사항을 명시한다.
- 회로도·PCB·펌웨어 빌드·안전 인증·하드웨어 검증을 완료했다고 주장하지 않는다.

## 8. 평가 보드 비교 — 제조사 공식 자료

이 비교는 고전압 AC 입력 제품 목표와 저전압 제어 평가 플랫폼을 구분한다. 두 평가 옵션은 전기적으로 동등하지 않으며 어느 쪽도 완성된 산업용 서보 드라이브가 아니다.

| 항목 | TI C2000 경로 | ST STM32G4 경로 |
|---|---|---|
| 컨트롤러 보드 | LAUNCHXL-F280039C (TMS320F280039C) | P-NUCLEO-IHM03의 NUCLEO-G431RB. NUCLEO-G474RE는 별도의 고자원 컨트롤러 평가 선택지 |
| 모터 전력 보드 | BOOSTXL-3PHGANINV, TI가 48 V 3상 인버터 BoosterPack으로 안내하는 별도 보드 | P-NUCLEO-IHM03에 포함된 X-NUCLEO-IHM16M1, STSPIN830 3상 드라이버 보드 |
| 제어 관련 MCU 기능 | 120-MHz C28x + 120-MHz CLA, 12비트 ADC 3개, PWM 16채널, eQEP 2개, CAN/CAN-FD, CLB | G431RB: 170-MHz Cortex-M4. G474RE: 170-MHz Cortex-M4, HRTIM(12 PWM 출력), 고속 ADC, 비교기·연산증폭기 |
| 피드백/평가 | LAUNCHXL-F280039C에 eQEP 커넥터 2개. MotorControl SDK와 엔코더/Hall 실습 제공 | P-NUCLEO-IHM03은 Hall 또는 엔코더 입력, 1-shunt/3-shunt 전류 센싱 지원. 저전압·저전류 키트 |
| 전력 범위 근거 | BOOSTXL-3PHGANINV는 48 V 인버터로 설명됨. 실제 사용 전 자체 사용자 가이드에서 한계·전류/열 디레이팅·보드 호환성을 확인해야 함 | X-NUCLEO-IHM16M1 명시 공칭 범위 7–45 VDC, 최대 1.5 A RMS. 48 V 정격 보드가 아님 |
| 프로젝트에서의 장점 | 프로젝트 정의 24–48 VDC 저전압 제어 평가 후보. 모듈형 제어기/인버터 분리가 목표 구조와 유사 | 저에너지 FOC·엔코더 학습과 초기 검증. G474RE는 커스텀 제어기로 평가 가능하지만 G431RB 키트와 동일 구성은 아님 |
| 주요 한계 | LaunchPad 단독으로 모터 전력단이 없음. BoosterPack 조합도 산업용 서보 정격을 보장하지 않음 | P-NUCLEO-IHM03의 전압·전류 한계는 제안된 48 V 상한보다 낮음. G431RB 키트 결과가 G474RE 핀 매핑·성능을 자동 검증하지 않음 |

**저전압 제어 검증 플랫폼 권고:** 산업용 AC 입력 제품의 전력단과 별도로, 프로젝트 정의 24–48 VDC 제어 알고리즘 평가 후보 경로의 우선 후보로 LAUNCHXL-F280039C를 유지한다. 단, BOOSTXL-3PHGANINV 사용자 가이드, 펌웨어 호환성, 커넥터 매핑 및 열/전류 한계를 확인해야 한다. ST P-NUCLEO-IHM03은 별도의 저전압 학습/참조 플랫폼으로 유지하고 공개된 7–45 V 및 1.5 A RMS 한계 안에서만 평가한다. MCU 자체를 비교하려면 NUCLEO-G474RE와 별도 설계·전류 제한 저전압 인버터를 평가한다. 이를 P-NUCLEO-IHM03 컨트롤러와 혼동하지 않는다.

제조사 자료(2026-11-27 확인): [TI LAUNCHXL-F280039C](https://www.ti.com/tool/LAUNCHXL-F280039C), [TI TMS320F280039C](https://www.ti.com/product/TMS320F280039C), [ST P-NUCLEO-IHM03](https://www.st.com/en/evaluation-tools/p-nucleo-ihm03.html), [ST P-NUCLEO-IHM03 데이터 브리프](https://www.st.com/resource/en/data_brief/p-nucleo-ihm03.pdf), [ST NUCLEO-G474RE](https://www.st.com/en/evaluation-tools/nucleo-g474re), [ST STM32G474RE](https://www.st.com/en/microcontrollers-microprocessors/stm32g474re.html).

## 9. 요구사항 입력표 — 값은 의도적으로 미정

모터 명판/데이터시트, 엔코더 데이터시트, 전원 사양 및 기계 부하에서 값을 가져온다. 추측값으로 대체하지 않는다. TBD는 설계 차단 요인이지 편리한 숫자를 선택하라는 뜻이 아니다.

| 영역 | 필요한 입력 | 단위/근거 | 상태 |
|---|---|---|---|
| 모터 식별 | 제조사, 정확한 모델, PMSM/BLDC, 권선 결선 | 데이터시트/명판 | TBD |
| 모터 전기 | 정격 전압, 상전류 RMS, 피크 전류·허용 시간 | V, A RMS, A peak, s | TBD |
| 모터 성능 | 정격/피크 토크, 정격/최대 속도, 토크 상수, 역기전력 상수 | N·m, rpm, N·m/A, V/krpm | TBD |
| 모터 모델 | 극쌍, 상 저항, Ld/Lq 또는 상 인덕턴스, 관성, 온도 센서 | 데이터시트 또는 측정 방법 | TBD |
| 열 | 권선 절연 등급, 권선/케이스 최대 온도, 냉각 | °C, 냉각 방식 | TBD |
| 엔코더 | 증분/절대, 전기 인터페이스, 전원, 분해능, 최대 주파수, 인덱스, 방향, 프로토콜/개정 | PPR/CPR/bit, V, kHz/MHz | TBD |
| 엔코더 기구 | 정렬, 장착, 케이블 길이, 실드, 커넥터 핀 배열 | 도면/케이블 사양 | TBD |
| DC 전원 | 공칭/최소/최대 전압, 전류 제한, 과도 응답, 절연/접지 | VDC, A, 데이터시트 | TBD |
| 회생 | 전원이 전류를 흡수할 수 있는지, 아니면 외부 제동 경로/저항/초퍼 한계 | W, J, Ω, 듀티 | TBD |
| 기계 부하 | 부하 종류, 환산 관성, 마찰, 탄성, 백래시, 외란 | kg·m², N·m | TBD |
| 모션 프로파일 | 토크/속도 범위, 가감속, 위치 정확도, 정착 시간, 과속 제한 | N·m, rpm, rad/s², count/µm, ms | TBD |
| 듀티 | 연속/간헐, 주기, 피크 지속시간, 시간당 기동/정지 | %, s, 회/h | TBD |
| 환경 | 주변 온도, 외함/IP, 고도, 진동, 오염 | °C, IP, m | TBD |
| 냉각 | 자연대류/팬/방열판/콜드플레이트, 허용 표면 온도 | °C, W/K 또는 제조사 자료 | TBD |
| 인터페이스 | 커미셔닝, CAN/CAN-FD/RS-485/EtherCAT, I/O 수와 절연 | 프로토콜·비트율·개수 | TBD |
| 안전 | 가드, 비상 정지, STO 요구, 위험성 평가 책임자 | 규격/시스템 요구 | TBD |
| 사업 제약 | 시제품 예산, 선호 공급사, 납기, 수량 | 통화·날짜·수량 | TBD |

## 10. 회로도/부품 선정 전 전력단 설계 검토 게이트

1. **근거 기반 전기 범위 확정:** 전원 허용차와 회생 상승을 포함한 DC 버스 최소/공칭/최대, 모터 상전류 RMS/피크와 지속시간, PWM 주파수, 변조 범위, 최대 속도와 역기전력을 도출한다. 가정은 측정값과 별도로 기록한다.
2. **에너지와 버스 관리:** 벤치 전원이 회생 에너지를 흡수할 수 있는지 확인한다. 환산 관성과 속도에서 운동 에너지 (E=\frac12J\omega^2), 반복 주기의 평균 전력, 버스 커패시터 에너지 여유, 제동 저항 펄스/평균 정격 및 초퍼 열 듀티를 계산한다. 상한을 정할 수 없으면 전원 인가 감속 시험을 금지한다.
3. **반도체·게이트 드라이브 여유:** 버스 과도, 스위칭 오버슈트, SOA, avalanche/반복 펄스 한계와 온도 디레이팅으로 MOSFET 정격을 선정한다. 게이트 드라이버 UVLO, shoot-through interlock, dead-time, Miller 내성, 고장 보고 및 하드웨어 차단을 확인한다. 이 예비 문서에서는 정격을 선정하지 않는다.
4. **전류·전압 계측:** 첫 초기 검증에는 3상 션트를 우선한다. 증폭기 이득/오프셋/대역폭, ADC 범위, 공통 모드·과도 내성, PWM 동기 샘플 시점과 전류 재구성 가능 구간을 정의한다.
5. **열·PCB:** 도통/스위칭 손실, 션트 손실, 게이트 드라이버 손실, 커패시터 리플 전류, 방열 경로, 구리 두께/폭, 비아, 전류 루프와 센싱 리턴을 계산한다. 실제 PCB 없이 열·전류 성능을 확정하지 않는다.
6. **고장 경로 독립성:** 펌웨어와 별개인 게이트 차단, 과전류 비교기/드라이버 보호, DC 버스 과전압, 온도 고장, watchdog 및 리셋 상태를 분석한다. 단일 MCU 소프트웨어 고장으로 스위치가 계속 켜질 수 없어야 한다.
7. **회생·방전:** 전원 흡수 능력과 제동 경로가 입증되기 전 회생 감속을 금지한다. 버스 방전 시간과 잔류 전압 확인 방법을 정의한다.
8. **검토 증거:** 정확한 부품 데이터시트, 계산서, 회로도, PCB, BOM, ERC/DRC, 열/전류 분석과 독립 검토를 연결한다. 미검증 항목을 통과로 표시하지 않는다.

## 11. BOOSTXL-3PHGANINV 호환성 정정 및 인터페이스 계약

초기에는 제품 페이지의 호환 보드 목록만 보고 LAUNCHXL-F280039C 지원이 불명확하다고 판단했으나, 2024년 4월 MotorControl SDK 가이드의 구체적 표를 확인해 그 판단을 정정했다. 자세한 핀·전원·시험 계약은 [BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md](BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md)를 기준으로 한다.

TI Motor Control SDK Universal Project and Lab guide SPRUJ26A Rev A(2024년 4월) §3.2.12 및 표 3-1은 BOOSTXL-3PHGANINV 조합으로 LAUNCHXL-F280039C, LAUNCHXL-F280025C, LAUNCHXL-F2800137을 명시한다. 따라서 F280039C는 문서화된 SDK 평가 조합이며 우선 후보로 유지한다. TI 제품 페이지는 F280049C, F28379D, F280025C를 기재한다. 두 목록의 차이는 숨기지 않고 별도 기록한다.

BOOSTXL-3PHGANINV EVM 가이드 SLUUBP1A Rev A의 주요 정보:

- 입력 12–60 V
- 5 mΩ inline shunt, INA240 이득 20 V/V, 중간 기준 1.65 V
- PWM 6개, 전류 측정 3개, 상전압 3개, VDC, active-low enable, active-low thermal alert
- OCP 임계 12 A, 히스테리시스 1 A
- J6의 LaunchPad 3.3 V 공급 최대 300 mA
- TI 제품 페이지는 7 A RMS/상, SDK 표 3-1은 EVM 3.5 A로 기재한다. 열·시험 조건을 대조하기 전 어느 값도 연속 설계 정격으로 취급하지 않는다.

F280039C GPIO/ADC/ePWM 정확한 매핑, 전류 피드백 보정·극성, OCP/열 경보 동특성, 접지/USB 구성 및 하드웨어 리비전 일치 여부는 미검증이다. V0–V5 문서/리비전/핀/접지/보호 게이트와 별도 승인된 전류 제한·가드 시험 계획 전에는 전원을 인가하지 않는다.

## 12. 서보 상위 루프와 모션 레퍼런스 계약 — 아카데미 17장

개념적 캐스케이드 구조는 다음과 같다.

- 위치 명령/궤적 생성기 → 위치 제어기 → 속도 기준
- 속도 PI와 모델 기반 가속도/마찰/부하 feed-forward → 토크/전류 기준
- 16장 PMSM FOC 전류 루프 → 전압 벡터 제한/SVPWM → 인버터
- 감독 한계 계층에서 토크/전류, 속도, 전압 가능성, 열 듀티, DC 버스 회생 및 기계 이동 범위를 제한

일반 기계 플랜트는 (J_\Sigma\dot\omega=T_e-T_L-B\omega-T_c\operatorname{sgn}(\omega)), (dot\theta=\omega)로 둔다. 환산 부하 관성, 토크 상수 및 PI 이득은 실제 모터·전달계·부하 정의가 있어야 한다. 강의의 이상 속도 PI 초기값 식은 실제 지연·포화·비선형을 포함하지 않는다는 한계가 있다.

모션 명령은 속도·가속도 및 필요한 경우 jerk 제한을 갖는 연속 위치/속도/가속도 기준으로 성형한다. 이동 중 목표가 바뀌면 현재 궤적 상태에서 재계획해 기준 불연속을 만들지 않는다. 기본 교육 구조는 위치 P + 속도 PI다. 위치 적분/미분을 추가하려면 별도 근거와 anti-windup·노이즈 분석이 필요하다.

한 시점에 명령 소유자는 하나만 활성화한다. 하드웨어 고장/inhibit 및 enable 권한이 로컬 서비스와 원격 모션 명령보다 우선한다. 원격 명령은 유효성, 시퀀스/타임스탬프, lease 및 timeout을 확인한다. 모드 변경은 모션 취소/유지/블렌딩 의미와 bumpless 상태 전달을 명시한다. 고장 해제와 재활성화는 분리된 감독 동작이다.

**미해결 AEL 입력:** 모터/부하 관성, 마찰, 외란 토크, 토크 상수 전류 규약, 피크/연속 전류·토크 범위, 엔코더 분해능/속도와 이동 한계, 전류/속도/위치 루프 주기·대역폭, 태스크 WCET/jitter, DC 버스·전원 흡수 능력, 회생 경로, 열/듀티 범위 및 승인된 모션 프로파일. 모두 TBD다. 속도/위치 이득, 가속도/jerk, 토크 한계, 제동 저항 및 루프 주기를 선정하지 않았다.

17장은 호스트/SIL 시험 사양과 20개 고장 주입 사례를 추가했으나, 해당 작업 당시 실행 가능한 호스트 테스트나 SIL 시뮬레이션을 수행하지 않았다. 타깃 빌드, HIL, 타이밍 캡처, 모터 식별, 물리 시험 및 커미셔닝은 수행하지 않았다. **NO STACK / NO POWER** 유지.

## 13. 파라미터 식별·커미셔닝 계약 — 아카데미 18장

18장은 모터·부하 식별 데이터와 증거 모델을 정의한다. 아래 값은 일반 예제 숫자로 채우면 안 된다.

| 파라미터 그룹 | 필요한 값/근거 | 상태 |
|---|---|---|
| 전기 | (R_s,L_d,L_q,\psi_f,p), 권선 결선, 온도, 포화/주파수 범위 | TBD |
| 토크 | (K_t), 토크/전류 규약, peak/RMS와 phase/dq 매핑 | TBD |
| 기계 | (J_m,J_L,N,J_{ref},B,T_c,T_L), 축 방향과 부하 프로파일 | TBD |
| 피드백 | 엔코더 종류, native PPR/CPR 또는 bit, x1/x2/x4, A/B/Z, 방향, 인덱스, 장착, 감속기 | TBD |
| 전력/열 | DC 버스 최소/최대/과도, 전원 흡수 능력, 회생 경로, 냉각, 듀티·열 한계 | TBD |
| 측정 | 토크/전류/전압/속도/온도 계측기, 일련번호, 범위, 교정·불확도 | TBD |
| 제어 | 전류/속도/위치 주기, 지연, 대역폭, WCET/jitter, 이득, 모션 범위 | TBD |

증거 등급은 `DATASHEET_NOMINAL`, `MODEL_DERIVED`, `SIMULATED`, `MEASURED`다. 추적 가능하고 교정된 실제 물리 측정만 MEASURED로 표시할 수 있다. 합성 호스트/SIL 값은 측정값으로 승격되지 않는다. 측정 기록에는 원시 데이터 해시, 방법 개정, 시료·계측기 식별, 환경 조건, 교정, 불확도, 소프트웨어/빌드, 검토자와 승인 처분이 포함되어야 한다.

커미셔닝은 18장의 G0–G7 게이트를 따른다. 현재 프로젝트는 문서 작업 단계이며 문서 수준 G0를 넘어선 게이트를 통과했다고 주장하지 않는다. 파라미터·피드백 스케일·내부 루프 응답·보호·회생/열 범위의 독립 검토 전에는 전류/속도/위치 튜닝을 금지한다.

파라미터 영속 저장에는 스키마 버전, 정규 직렬화, 단위/규약, 시퀀스, CRC, 범위/필드 간 검증, 듀얼 슬롯 원자적 갱신 및 이전 커밋 복구가 필요하다. CRC는 인증이나 데이터의 정확성을 증명하지 않는다.

## 14. 파라미터 저장소 구현 상태 — 2026-11-29

플랫폼 독립 C 파라미터 스냅샷 저장소가 `firmware/` 아래에 있다.

- `include/parameter_store.h`
- `src/parameter_store.c`
- `tests/test_parameter_store.c`
- `schema/parameter_payload_v1.json`

저장 봉투는 독립 소거 가능한 두 슬롯, 리틀엔디안 메타데이터, 페이로드/헤더 CRC-32C, readback 검증 및 마지막에 기록하는 8바이트 커밋 마커를 사용한다. 비활성 슬롯을 소거/프로그램하는 동안 활성 last-known-good 슬롯은 보존한다. 필수 애플리케이션 검증기가 없으면 fail-closed이며, 이전 유효 슬롯으로 복구하면 명시적인 롤백 경고를 반환한다.

이는 호스트 이식 가능한 저장 알고리즘이지 MCU 플래시 어댑터나 타깃 펌웨어 빌드가 아니다. 네이티브 플래시 프로그램 단위, ECC, 소거 섹터, read-while-write, watchdog 타이밍, 수명/보존, 링커 예약 및 정오표는 정확한 MCU 선택 전까지 미해결이다. 물리 플래시 기록은 하지 않았다.

## 15. 정규 파라미터 페이로드 v1과 출처 — 2026-11-29

AEL-002에는 호스트 이식 가능한 정확히 62바이트 파라미터 페이로드 v1 코덱이 있다.

- `firmware/include/parameter_payload_v1.h`
- `firmware/src/parameter_payload_v1.c`
- `firmware/tests/test_parameter_payload_v1.c`

인코더/디코더는 고정 폭 정수와 명시적 리틀엔디안 필드 연산을 사용한다. C 구조체나 컴파일러 패딩을 직렬화하지 않는다. 62바이트 레이아웃은 유지하며 스키마 버전 1은 외부 저장 레코드 헤더에 둔다.

검증기는 valid_mask 비트 0–13, 미설정 필드 0, 0이 의미 없는 필드의 비영(非零) 조건, Rs/권선 기준 온도 의존성, psi_f/Kt의 극쌍 문맥, 부호 있는 토크 보존 및 절대 영도 하한을 확인한다. 임의의 모터 전류·속도·열 운전 범위를 만들지 않는다. 선택적 SPM 자석 토크 보조 함수는 검사된 64비트 연산을 사용하며 범용 IPMSM Kt 추정기가 아니다.

별도 출처 스키마/템플릿과 `scripts/validate_parameter_provenance.py`는 각 유효 필드를 정확한 스케일 정수값, 유효성 비트, 단위, 증거 기록 및 정규 페이로드 바이트의 SHA-256에 연결한다.

- `DATASHEET_NOMINAL`: 정확한 제조사/부품/문서/개정/조건
- `MODEL_DERIVED`: 방정식, 입력 기록 ID와 가정
- `SIMULATED`: 모델/개정/솔버/시험 사례와 입력
- `MEASURED`: 측정 기록, 계측기, 교정 및 불확도

저장소 템플릿은 의도적으로 valid_mask=0이며 14개 필드 모두 UNPOPULATED다. 실제 AEL-002 모터·엔코더·부하·전류·속도·권선 온도 값은 주장하지 않는다. SHA-256은 콘텐츠 결합이지 디지털 서명이나 인증이 아니다. 서명/키 수명주기/롤백 방지는 별도 설계 과제다.

CI는 기존 저장소 테스트와 Python 출처/계약 테스트에 더해 엄격한 C11 경고 옵션으로 코덱 및 듀얼 슬롯 통합 호스트 테스트를 빌드·실행한다. 이는 호스트 모델 결과일 뿐 MCU 플래시 어댑터·타깃 빌드·물리 플래시 기록·하드웨어 시험을 의미하지 않는다. **NO STACK / NO POWER** 유지.

---

## 16. 관련 자료 바로가기

- [아카데미 16장 — PMSM FOC 전류 루프 설계·튜닝](../../docs/academy/16-pmsm-foc-current-loop-design-and-tuning.md)
- [BOOSTXL-3PHGANINV 인터페이스·시험 계획](BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md)
- [SENS007 Enable·전원 점퍼 감사](SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md)
- [아카데미 17장 — 속도·위치 루프](../../docs/academy/17-servo-speed-position-loops-and-motion-reference.md)
- [아카데미 18장 — 파라미터 식별·커미셔닝](../../docs/academy/18-motor-load-parameter-identification-and-commissioning.md)
- [아카데미 19장 — 파라미터 저장·무결성·롤백](../../docs/academy/19-parameter-store-schema-integrity-and-rollback-verification.md)
- [전체 언어 감사표](../../docs/LANGUAGE_AUDIT.md)


## 17. PMSM FOC 전류 루프 교차 검토 — 아카데미 16장

16장은 Chapter 08 좌표계, Chapter 10 PWM/ADC 실시간 경로, Chapter 15 전류 센싱 및 BOOSTXL/SENS007 인터페이스를 연결한다. 전류 지령 감독기, deadtime/전압 오차 보상, PWM ZOH, sample-to-actuation delay, 전류 재구성 관측 가능성, ADC validity, anti-windup 및 독립 trip/re-arm 요구사항을 다룬다.

BOOSTXL-3PHGANINV는 문서상 3개의 INA240 인라인 상전류 센싱 채널을 갖지만, F280039C의 실제 ADC SOC 동시 샘플링·DMA route·aperture·calibration은 미확정이다. SENS007 OCP는 comparator/OR/U12/U4 OE의 조합형 PWM-buffer inhibit이며 MCU-visible latch나 직접 gate-driver shutdown으로 입증되지 않는다. R79를 유지하고 의심 OCP 이후 host disable 및 감독 재무장을 요구한다.

실제 Rs/Ld/Lq/psi_f/p/Iphase/Vdc/Ts/Td/tdead/fPWM/ADC route/PI gains/PM/GM 및 보호 한계는 모두 TBD / NOT MEASURED다. 16장의 FOC-IL-001~012와 FI16-01~25는 설계/Host/SIL 시험 사양이며 물리 시험 완료를 뜻하지 않는다. **NO STACK / NO POWER**.


## 18. Native KiCad controller-board capture — 2026-11-30

- [Native schematic](hardware/AEL-002_CONTROL_BOARD.kicad_sch)
- [Native PCB placement checkpoint](hardware/AEL-002_CONTROL_BOARD.kicad_pcb)
- [Custom F280039C PZ symbol](hardware/AEL_F28003x.pretty/TMS320F280039C_PZ.kicad_sym)
- [Provisional PZ LQFP100 footprint](hardware/AEL_F28003x.pretty/TMS320F280039C_PZ_LQFP100_PROVISIONAL.kicad_mod)
- [100-pin electrical type audit](hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv)
- [Power/reset/boot/debug design basis](hardware/F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md)

The schematic now contains U1 plus C1–C11, R1/R2 and four ERC-only PWR_FLAG markers. U1 supply/ground/reset/JTAG nets and all passive pad nets are captured. The PCB contains 14 footprints (U1, C1–C11, R1, R2) with corresponding net assignments. The custom 100-pin symbol electrical types are checked against the 100-row audit CSV by `scripts/validate_ael002_symbol_pin_types.py`.

The footprint is still provisional: its 1.50 × 0.30 mm pad geometry is not a TI-recommended land pattern. External PWM/ADC/eQEP/MCAN interface circuits and connector contracts remain TBD. The PCB is placement-only with **no copper segments or zones**. Do not fabricate or energize. **NO STACK / NO POWER**.

## 19. KiCad CLI netlist and placement validation — 2026-11-30

Exact PR #3 HEAD: `1ba0771332ce6810efce295c2c03c4203e3bbece`.

- Push CI [46341926130](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46341926130) and PR CI [46341931762](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46341931762): success on the exact HEAD.
- KiCad CLI exported the native schematic as XML netlist. `scripts/validate_ael002_netlist.py`: **43 pin-to-net assignments verified across 14 components**.
- `scripts/validate_ael002_pcb_netlist.py`: CI step passed; direct inspection of the committed PCB confirms the same 43 pad-to-net assignments across 13 footprints, with no extra copper.
- Schematic ERC: **0 errors, 0 warnings**.
- PCB DRC: **0 geometry/clearance/silkscreen violations, 37 unconnected pads, 0 footprint errors**. The 37 unconnected pads are expected at this placement-only, no-copper checkpoint; they are not a routed-board pass.
- [Netlist and ERC/DRC artifact](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46341931762/artifacts/15342745449).

The ERC result does not prove electrical completeness: connector circuits and external supply contracts remain absent/TBD. The DRC result does not prove routed connectivity, manufacturing readiness or electrical safety. The provisional 1.50 × 0.30 mm PZ pads are not a TI-recommended land pattern. **NO STACK / NO POWER**.

## 20. F280039C electrical design basis and symbol-type correction — 2026-11-30

- [100-pin electrical type audit](hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv)
- [Power/reset/boot/JTAG/cJTAG design basis](hardware/F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md)
- [PWM/ADC/eQEP/MCAN connector contracts](hardware/F280039C_CONNECTOR_CONTRACTS.md)
- [CAD audit](hardware/F280039C_PZ_CAD_AUDIT.md)

The corrected mux allocation remains eQEP1 GPIO6/7/9 at PZ97/84/90 (mux 5) and MCAN GPIO60/61 at PZ44/91 (mux 3). GPIO50/51 at PZ9/10 are an alternate MCAN choice but conflict with eQEP1 A/B and are not allocated simultaneously.

The 100-pin symbol audit found nine symbol-type corrections: B3/VDAC pin 16 and analog-only pins 35–42 are inputs, not bidirectional. Pins 22/23 support ADC input and DAC output alternatives and are represented as bidirectional; pins 61/63 remain bidirectional in the generic symbol because their GPIO defaults are I/O, while the TDO/TDI mux alternatives have output/input direction respectively. The audit CSV now records these distinctions. A new CI validator compares all 100 KiCad symbol pin types with the audit CSV.

TI SPRSP61C Rev. C Table 5-1 identifies the selected signal pin types; §6.13 documents the analog/DAC multiplexing. The audit is a generic pin-symbol contract, not a final selected peripheral mux assignment. C2000Ware/SysConfig output and target firmware build remain unavailable/unperformed. Connector electrical levels, isolation, external supply and AGND/GND strategy remain TBD. **NO STACK / NO POWER**.


### MCU-side connector electrical boundaries

TI SPRSP61C Rev. C §6.4/§6.6/§6.13.3.2.3 now constrains the interface architecture: digital VIH ≥2.0 V, VIL ≤0.8 V; 4-mA output-level test conditions; rail-relative digital/analog input limits; and ADC acquisition behavior dependent on source impedance, reference mode and channel capacitance. These are MCU-side limits only. They do not approve direct 5-V, RS-422, 24-V, CAN-bus, sensor or gate-driver connections. See [connector contracts](hardware/F280039C_CONNECTOR_CONTRACTS.md) and [source review register](../../docs/academy/SOURCE_REVIEW_REGISTER.md).


### External interface architecture

- [AEL-002 external interface block architecture](design/AEL-002_EXTERNAL_INTERFACE_BLOCK_ARCHITECTURE.md): PWM/fault, ADC sensing, encoder/eQEP, MCAN/CAN-FD and debug interface boundaries, candidate blocks and requirement gaps. Architecture only; external specifications and exact component selections remain TBD.


### Interface IC candidate research

- [AEL-002 interface IC candidate shortlist](design/AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md): conditional candidates for non-isolated/isolated CAN-FD, differential encoder reception, PWM logic buffering and shunt current sensing. No part is selected; external signal, power and isolation requirements remain TBD.


### Interface power domains

- [AEL-002 interface power-domain plan](design/AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md): separates existing MCU rails from unimplemented 3.3-V source, conditional 5-V interface rail and optional isolated 5-V bus domain. No supply source, regulator or ground tie is selected.


### Low-voltage power topology options

- [AEL-002 low-voltage power topology options](design/AEL-002_LOW_VOLTAGE_POWER_TOPOLOGY_OPTIONS.md): compares externally regulated 3.3-V, 5-V input, higher-voltage auxiliary and isolated-domain architectures. No upstream source or regulator is assumed or selected.


### Upstream auxiliary power decision

- [AEL-002 upstream control-board auxiliary power source decision](design/AEL-002_UPSTREAM_AUX_POWER_SOURCE_DECISION.md): compares externally regulated 3.3/5-V, low-voltage DC auxiliary, isolated auxiliary and mains/DC-link-derived isolated supply options. This is a product-level input required before regulator selection.


## 21. Native control-board capture baseline — 2026-12-02

The F280039C PZ low-voltage controller now has native KiCad schematic and placement-only PCB artifacts. The current capture includes U1 supply/reference/reset/JTAG, C1–C11 and R1/R2 (14 components). The C11 addition raises the exported schematic/PCB pad assignment target from 43 to 47 and the expected unrouted placement pads from 37 to 40. Exact-head KiCad CI must confirm these new counts, ERC and DRC; do not reuse the 13-component baseline result as validation of C11. See [AEL-002_CONTROL_BOARD_CAPTURE_BASELINE.md](hardware/AEL-002_CONTROL_BOARD_CAPTURE_BASELINE.md). This is not a routed/released board. U1 footprint remains provisional; C11 effective-capacitance approval and MPN finalization (provisional TDK 4.7 µF 10 V X7R 0805 candidate), AGND/GND tie, external PWM/fault/ADC/eQEP/MCAN contracts, exact SysConfig generation and target build remain open. **NO STACK / NO POWER**.


## 22. F280039C PZ package footprint evidence audit — 2026-12-02

The exact package family is confirmed as PZ / LQFP / 100 pins, with nominal 16 mm × 16 mm package envelope (including leads) and 14 mm × 14 mm body. These values are not a PCB land pattern. TI package-material A0/B0/K0 dimensions are carrier-pocket dimensions, not pad geometry. A generic TI PJM / R-PQFP-G100 mechanical drawing was found, but no manufacturer mapping to the current PZ package was established; it is not used as a footprint source. See [F280039C_PZ_PACKAGE_FOOTPRINT_AUDIT.md](hardware/F280039C_PZ_PACKAGE_FOOTPRINT_AUDIT.md). The current U1 footprint remains provisional until the exact PZ mechanical drawing/approved CAD and recommended land pattern are obtained and audited.

### F280039C ADC reference capture update

C11 is now captured between `ADC_VREFHI_TBD` and `AGND` to meet TI's 2.2 µF minimum VREFHI–VREFLO bypass requirement; both PZ VREFHI pins are tied to the TBD net. TDK C2012X7R1A475K125AC (4.7 µF, 10 V, X7R, 0805) is a provisional candidate; approval-sheet effective-capacitance verification and final MPN release remain open. See [VREF reference design gate](hardware/F280039C_VREF_REFERENCE_DESIGN_GATE.md). Exact-head KiCad validation of this new capture is pending; do not infer an ERC/DRC pass from earlier 13-component results.


### C11 배치 개선

C11을 MCU VREF 핀 가까이 PCB 좌표 (91,108)에 재배치하고 180° 회전해 VREFHI pad가 U1을 향하도록 했다. 앞선 47/47 net 및 ERC/DRC 검증은 이전 배치에 대한 결과이며, 새 exact-head KiCad DRC에서 새 위치를 다시 확인해야 한다. 동박 배선은 추가하지 않았다.


### C11 provisional component candidate

TDK C2012X7R1A475K125AC is a 4.7 µF ±10%, 10 V X7R 0805 candidate (2.00×1.25×1.25 mm). The TDK reference DC-bias curve indicates about -8% at 3.2 V, but this is typical reference data rather than a guaranteed combined worst-case. C11 now uses the custom AEL_Passives:C_0805_2012Metric footprint at (91,108), rotated 180° so VREFHI pad 1 faces U1. MPN and footprint remain provisional pending approval-sheet and new exact-head KiCad validation.


C11 candidate limitation: TDK lists C2012X7R1A475K125AC as Commercial Grade and AEC-Q200 = NO. The custom 0805 footprint uses the midpoint of TDK's reflow PA/PB/PC ranges (gap 1.05 mm, pad width 0.80 mm, pad length 1.05 mm); exact KiCad DRC and assembly review remain required. It remains a provisional industrial candidate, not an automotive-qualified BOM selection.

## 2026-12-02 — current design tranche

- [CTRL-02 PWM/Trip and CTRL-03 Current/Voltage AFE design contract](design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md) — native hierarchical physical-package sheets are captured and included in the 3-sheet netlist. Eight ERC undriven-input/power-pin errors and 131 warnings remain for pin-level review after tying ISO7741F MCU-side GND1 to MCU GND and AMC1300B/AMC1311B low-side GND2 to MCU AGND/VSSA; the AGND-to-digital-GND tie remains TBD. No blanket waivers. Footprints/BOM and isolation approvals remain open.
- [PWR-01 1P220 bridge + boost PFC study](design/AEL-002_PWR-01_1P220_BOOST_PFC_STUDY.md) and [ideal model](../../scripts/simulate_pwr01_boost_pfc.py).
- [PWR-02 3P380 AFE study](design/AEL-002_PWR-02_3P380_AFE_STUDY.md) and [averaged dq/RK4 model](../../scripts/simulate_pwr02_afe_averaged.py).
- Academy mapping: [00–07](../../docs/academy/AEL-002_TRACEABILITY_CH00_07.md), [08–19](../../docs/academy/AEL-002_TRACEABILITY_CH08_19.md).
- LS product-family table differentiates iX700M 380–480VAC, iX7M 200–240VAC and iX7NH 100/200–240VAC. Exact manual PDF bodies remain inaccessible through official download endpoints; see SOURCE_REVIEW_REGISTER. Never transfer specifications between families.
- NO STACK / NO POWER. PWR studies are not construction instructions or released ratings.
