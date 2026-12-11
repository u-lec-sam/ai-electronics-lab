# 엔지니어링 아카데미 — 서보 드라이브 설계·제작 통합 강의노트

> 목표: 전자·전기공학을 처음 접하는 학습자가 기초부터 출발해 AEL-002 저전압 서보드라이브의 요구사항 정의, 설계, 구현, 검증, 문서화까지 독립적으로 수행할 수 있도록 돕는 한국어 교재다.

**교육 방식:** 중학교 2학년도 따라올 수 있는 직관적 설명을 먼저 제공하되, 그 아래에 대학 학부·실무 설계 수준의 정확한 정의, 수식 유도, 데이터시트 해석, 계산 예제, 설계 절차, 시험 기준을 함께 둔다. 쉬운 설명은 정확성을 낮추는 이유가 될 수 없다.

**프로젝트 연결:** 이 교재는 별도 이론 과목이 아니다. 각 장의 학습 결과가 AEL-002의 실제 설계 산출물·검토 기록·시험으로 이어진다. 설계가 바뀌면 교재의 예제와 설계 문서도 함께 갱신한다.

## 언어 원칙

이 교재와 저장소의 기본 언어는 한국어다. 설명·제목·표·그림·연습문제는 한국어로 작성하고, 전문 용어는 처음 나올 때 영어 원어와 약어를 병기한다. 표준·데이터시트·API의 공식 명칭과 코드 식별자는 원문을 유지하되, 적용 의미와 설계 판단은 한국어로 해설한다. 기존 장의 언어 전환은 수식·단위·부호·출처·검증 계약을 함께 확인하며 순차적으로 수행한다. 세부 기준은 [언어 및 문서화 정책](../LANGUAGE_POLICY.md)을 따른다. 전체 파일별 진행 상태는 [저장소 한국어화 감사표](../LANGUAGE_AUDIT.md)에서 확인한다.

## AEL-002 설계 적용 추적표

각 장의 내용이 실제 제품의 어느 회로·펌웨어·검증 산출물로 연결되는지 [AEL-002 제품 기준선 및 Engineering Academy 추적성](../../projects/002-modular-servo-drive/design/AEL-002_PRODUCT_BASELINE_AND_ACADEMY_TRACEABILITY.md)에서 확인한다. 장별 절 끝에는 회로 위치, 설계 변수, 계산 예제, CAD/펌웨어 연결, 검증 방법과 잠정 가정을 기록한다.

## 1. 학습 결과와 한계

완료 시 학습자는 다음을 할 수 있어야 한다.

1. 전기·전자 회로와 전력 흐름을 설명하고 기본 계산을 검산한다.
2. 모터·부하·전원·운전 프로파일을 바탕으로 드라이브 요구사항을 정의한다.
3. 3상 PMSM/BLDC, 인버터, 게이트드라이버, 센서 및 보호회로의 역할과 핵심 정격을 데이터시트로 판단한다.
4. Clarke/Park 변환, FOC, PWM/SVPWM, 전류·속도·위치 제어의 수학과 구현 흐름을 설명한다.
5. MCU 주변장치, 실시간 스케줄링, 펌웨어 구조, 통신, 진단 및 파라미터 관리를 구현·검증한다.
6. 회로도·PCB·BOM·펌웨어·테스트 계획을 근거와 함께 관리한다.
7. 측정값과 시험 증거로 설계 가정을 검증하고, 미확인 사항을 미확인으로 남긴다.

이 강의노트만 읽었다고 고전압·고에너지 하드웨어를 안전하게 다룰 수 있다는 뜻은 아니다. 실제 전력회로 시험은 적절한 교육, 보호장비, 독립적인 차단수단, 감독, 계측기 및 검토된 절차가 필요하다. AEL-002는 LS Mecapion iX7 series를 벤치마크한 산업용 모듈형 서보 드라이브 개념이며, 제품 입력 요구는 **단상 220 VAC 변형**과 **삼상 380 VAC 변형**으로 분리해 추적한다. 한 SKU가 두 입력을 모두 지원한다고 가정하지 않는다. 프로젝트 정의 24–48 VDC는 저전압 제어·FOC·센싱 평가 후보 범위이고, BOOSTXL-3PHGANINV의 제조사 입력 범위 12–60 VDC와도 구분한다. 이 저전압 경로는 제품 AC 입력이나 고전압 DC 링크 검증을 대체하지 않는다. 현재 물리 보드 샘플의 점퍼·핀 방향 및 안전 조건이 모두 검증되지 않았으므로 **NO STACK / NO POWER**를 유지한다. 단상 220 VAC/삼상 380 VAC 전력단, 인증 STO 및 제품 인증은 별도의 전문 설계·검증 대상이다.

## 2. 학습법: 매 장의 고정 구조

각 장은 다음 순서로 작성한다.

1. **한 문장 핵심:** 이번 장에서 이해할 질문.
2. **쉬운 설명:** 일상적 비유와 그림으로 직관을 만든다.
3. **정확한 정의:** 기호, 단위, 부호, 기준 방향을 명시한다.
4. **원리와 유도:** 물리 법칙·회로 법칙·수학적 가정을 단계별로 전개한다.
5. **계산 예제:** 단위 변환, 중간 단계, 결과의 물리적 의미와 타당성 검사.
6. **부품/데이터시트 읽기:** 절대최대정격과 권장동작조건, 전기적 특성, 열 조건, 공차, 시험 조건을 구분한다.
7. **설계 적용:** AEL-002에서 어떤 결정을 내리는 데 쓰이는지 연결한다.
8. **실습/시뮬레이션:** 위험한 실물 작업보다 계산·코드·저전압 검증을 우선한다.
9. **검증과 흔한 오해:** 무엇을 측정해야 하는지, 어떤 결론은 아직 내릴 수 없는지 기록한다.
10. **용어 사전·연습문제·정답 해설:** 암기보다 설명·계산·판단 능력을 평가한다.
11. **완료 기준:** 다음 장으로 넘어가기 위한 객관적 산출물.

모든 수식은 변수 정의와 SI 단위를 포함한다. 모든 부품 선택은 제조사, 정확한 부품번호, 데이터시트 개정, 근거 페이지/표, 동작조건을 기록한다. 출처가 없거나 실제 SDK 원본을 확인하지 못한 사항은 추정으로 채우지 않는다.

## 3. 교육과정 지도

### 단계 0 — 공학적 사고와 개발 프로세스
- 프로젝트란 무엇인가: 요구사항, 사양, 아키텍처, 설계, 구현, 검증, 릴리스
- 시스템 경계와 인터페이스, 요구사항 추적성, 설계 리뷰, 변경 관리
- 안전 분석 기초: 위험원, 위험도, 보호 계층, 단일 고장, 안전 상태
- Git/GitHub, 이슈·PR, 커밋, 문서화, CI, 실험 기록
- 계산 노트, 단위, 유효숫자, 오차·공차, 측정 불확도

**산출물:** 프로젝트 요구사항 템플릿, 설계 검토 체크리스트, 증거/가정/미확인 분류 규칙.

### 단계 1 — 수학·물리·전기 기초
- 산술·대수·비례식·삼각함수·벡터·복소수
- 함수와 그래프, 미분(변화율), 적분(누적량), 미분방정식의 직관
- SI 단위, 전하·전류·전압·저항·전력·에너지
- 옴의 법칙, 키르히호프 전압/전류 법칙, 직렬·병렬
- 커패시터·인덕터의 에너지 저장, 과도응답, 시정수
- 교류 파형, 주파수·위상·RMS·임피던스·역률의 기초
- 자기장·자속·패러데이 유도법칙·렌츠 법칙

**산출물:** 단위가 검증된 회로 계산서, RC/RL 과도응답 계산·시뮬레이션.

### 단계 2 — 전자부품과 아날로그/디지털 회로
- 저항, 커패시터, 인덕터, 다이오드, TVS, 퓨즈, 릴레이
- BJT, MOSFET, IGBT, GaN의 동작 원리와 선택 기준
- 연산증폭기, 비교기, 전류센스 앰프, 기준전압, 필터
- 로직 레벨, 풀업/풀다운, 오픈드레인, 절연기, 레벨시프터
- ADC/DAC, 샘플링, 양자화, 노이즈, 접지·리턴 전류
- 부품 데이터시트와 패키지·풋프린트 검증

**산출물:** 부품 선정 근거표, 센서 신호 체인 설계 초안.

### 단계 3 — 전기기기와 모터
- 전자기 에너지 변환, 토크·속도·출력·효율
- DC 모터, 유도전동기, 동기전동기, PMSM, BLDC, 스테퍼, 릴럭턴스 모터
- 3상 권선, 극수·극쌍수, 전기각·기계각, 역기전력
- 모터 등가모델: 저항, 인덕턴스, 자속, 토크상수, 역기전력상수
- 부하 관성, 마찰, 점성, 부하 토크, 가감속, 4상한 운전
- 모터 명판·데이터시트, 엔코더와 홀 센서

**산출물:** 선정된 모터의 파라미터 시트와 부하 요구사항 모델. 실제 모터 정보 확보 전 정격은 TBD.

### 단계 4 — 전력전자와 전원
- 선형 전원과 스위칭 전원, AC/DC·DC/DC·DC/AC 변환기
- 단상·삼상 교류, 선간/상전압, Y/Δ 결선, 위상차
- 유효전력 P, 무효전력 Q, 피상전력 S, 역률 PF, 고조파와 전력품질
- 정류기, DC 링크, 리플, 커패시터 ESR/리플전류
- 3상 2레벨 전압원 인버터, 6개 스위치, 상전압/선간전압
- PWM, 데드타임, 스위칭 손실, 도통 손실, 열저항과 방열
- 회생제동, DC 버스 과전압, 브레이크 초퍼/저항, 에너지 흡수 가능한 전원
- 퓨즈, 프리차지, 역극성, 서지, 절연, 연면/공간거리, EMC/EMI

**중요한 구분:** 첫 AEL-002 시제품은 외부 DC 전원으로 구동한다. 그러므로 삼상 모터와 3상 인버터를 다루지만, 3상 AC 상용전원을 직접 정류하는 산업용 입력단은 첫 시제품 범위가 아니다. 삼상 교류와 역률은 모터·계통·전력품질을 이해하기 위해 배우되, 실제 설계 적용 여부를 구분한다.

**산출물:** DC 링크 에너지/리플 계산서, 인버터 손실·열 계산 템플릿, 회생 에너지 검토.

### 단계 5 — 모터 제어와 제어공학
- 개루프/폐루프, 피드백, 안정도, 전달함수, 극점·영점, 대역폭
- PI/PID, 포화, 적분 와인드업, 샘플링·지연
- 3상 전류의 공간벡터, Clarke 변환, Park 변환, 역변환
- d축/q축, PMSM 토크식, 표면형/매입형 PMSM
- 전류 FOC, 속도 루프, 위치 루프의 계층 구조와 대역폭 분리
- SVPWM, 변조지수, 전압 한계, 약계자 제어
- 엔코더 정렬, 전기각 추정, 홀 센서, 센서리스의 한계
- 모터 파라미터 식별과 제어기 튜닝

**산출물:** 수식 검증된 FOC 참조 모델, 제어 루프 설계서, SIL 테스트.

### 단계 6 — MCU·임베디드 펌웨어
- MCU 내부 구조, 클록, 메모리, 인터럽트, DMA, 타이머
- PWM/ADC 트리거 동기화, QEP/엔코더, 캡처, 비교기, Trip Zone
- C 언어, 정수/부동소수점, 고정소수점, volatile, 동시성
- HAL/드라이버/제어 알고리즘/응용 계층 분리
- 실시간 스케줄링, WCET, ISR 우선순위, watchdog
- 상태기계, 부팅 안전상태, 오류 래치, 명시적 재무장
- UART/CAN/CANopen, 추후 EtherCAT, 진단과 펌웨어 업데이트
- 파라미터 CRC·버전·기본값·복구, 로깅과 추적성
- TI C2000, STM32 등 MCU별 주변장치 차이를 플랫폼 프로파일로 분리

**산출물:** 빌드 가능한 펌웨어, 정적 분석, 단위·통합 테스트, 타이밍 측정. SDK 원본/버전이 확인되지 않은 설정은 미확인으로 표시한다.

### 단계 7 — 회로도·PCB·기구·부품표
- 블록도 → 인터페이스 정의 → 회로도 → ERC → 풋프린트 → PCB 배치/배선 → DRC
- 전력 루프와 게이트 루프, Kelvin 연결, 센스 배선, 아날로그/디지털 리턴
- 열·기구·커넥터·체결·절연·제조성·수리성
- BOM, 대체부품, 공급망, 수명주기, 부품 승인
- KiCad 프로젝트 원본, 제조 출력물, 리뷰 기록

**산출물:** ERC/DRC를 통과한 실제 KiCad 원본과 검토된 제조 패키지. 문서상의 블록도는 PCB 완료로 간주하지 않는다.

### 단계 8 — 검증·시운전·고장 분석
- 요구사항별 검증 방법: 분석, 검사, 시뮬레이션, 시험
- 테스트 픽스처, 계측기 대역폭/정확도/절연/접지
- 전원 무인가 검사, 저전압 로직, 전류 제한, 단계별 구동
- 센서 보정, 전류 오프셋, PWM/ADC 타이밍, fault injection
- SIL/HIL, 온도·부하·회생·EMI 시험 계획
- 고장 트리, FMEA, 근본 원인 분석, 회귀시험
- 릴리스 체크리스트, 추적성, 사용자 매뉴얼

**산출물:** 재현 가능한 테스트 기록, 이슈/시정조치, 검증 보고서.

### 단계 9 — 산업용 확장과 제품화
- 단상 220 VAC / 삼상 380 VAC 입력 시스템, 정류·DC 링크·절연·감전/아크 위험
- 산업용 EMC, 접지, 서지, 환경·진동·열, 커넥터·케이블
- STO 및 기능안전 개념과 표준/인증 경로
- CANopen/CiA 402, EtherCAT/CoE, 멀티축 동기화
- 제품 수명주기, 제조시험, 현장 진단, 서비스·업데이트

**산출물:** 별도 안전·규격·제품 요구사항과 전문 시험기관 검토 계획. 저전압 시제품 결과를 고전압 인증으로 확대 해석하지 않는다.

## 4. 권장 학습 순서와 의존성

단계 0 → 1 → 2 → 3/4 → 5 → 6 → 7 → 8 순으로 진행한다. 단계 3과 4는 일부 병행할 수 있지만, 모터 파라미터와 전원·열 한계가 정해지기 전 정격 부품을 확정하지 않는다. 단계 9는 첫 프로토타입 검증 이후 별도 승인 게이트로 둔다.

각 단계에서 먼저 계산·모델·시뮬레이션·소프트웨어 테스트를 하고, 그 다음 무전원 검사와 안전 검토를 거쳐 제한된 실물 시험으로 이동한다.

## 5. 평가 방식

각 장의 통과 기준:
- 용어를 자기 말로 설명할 수 있다.
- 핵심 수식을 유도하거나 가정을 설명할 수 있다.
- 단위와 차원을 맞춰 계산하고 결과를 검산한다.
- 데이터시트의 조건과 제한을 읽어 설계 판단을 내린다.
- AEL-002의 관련 산출물에 적용한다.
- 확인된 사실, 설계 가정, 미확인 사항을 구분한다.
- 연습문제를 풀고 오답의 원인을 설명한다.

정답을 외우는 것보다 왜 그런지 설명하고, 틀렸을 때 원인을 찾아 고치는 능력을 평가한다.

## 6. 참고 자료 원칙

제조사 데이터시트·레퍼런스 매뉴얼·회로도·사용자 가이드·공식 SDK 문서를 부품별 1차 근거로 우선한다. 대학 교재와 강의는 이론의 체계화에 사용한다. 인터넷 글은 보조 자료로만 쓰며, 부품 정격·핀맵·안전 판단의 단독 근거로 삼지 않는다.

초기 참고:
- [IIST — Control of Electric Drives 강의 개요](https://www.iist.ac.in/academic-course/control-electric-drives-0): 전기기기 모델, PMSM/BLDC, 벡터제어 및 드라이브 제어 과목 범위.
- [NPTEL — Fundamentals of Electric Drives](https://nptel.ac.in/courses/108/104/108101410/): 전기 구동 시스템 기초 학습 경로.
- [Elsevier — Power Electronics and Motor Drive Systems](https://www.sciencedirect.com/book/monograph/9780128117989/power-electronics-and-motor-drive-systems): 전력변환, 스위칭 손실, 방열, 모터 제어의 교재 범위.
- [TI C2000 Motor Control SDK](https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK): MCU/SDK 적용 시 해당 버전의 공식 문서와 실제 소스를 별도 확인.
- [TI C2000 ePWM Developer's Guide](https://www.ti.com/lit/an/sprad12a/sprad12a.pdf): PWM 및 Trip Zone 개념 참고.

교재의 저작권을 존중해 유료 교재의 본문을 복제하지 않고, 독자적인 설명·유도·예제·요약을 작성한다. 공식 문서는 링크·정확한 개정·근거 위치를 남긴다.

## 7. 현재 집필 상태

- [00장 — 학습·개발 원칙과 안전 경계](00-learning-and-safety.md)
- [01장 — 전기와 회로의 첫 원리](01-electricity-and-circuits.md)
- [02장 — 공학을 위한 수학과 물리의 기초](02-mathematics-and-physics-for-engineers.md)
- [03장 — RC/RL 회로와 과도응답](03-rc-rl-transient-response.md)
- [04장 — 교류 회로, 페이저, 삼상 전력과 고조파](04-ac-circuits-and-three-phase-power.md)
- [05장 — 자기장, 전자기 유도와 전동기의 작동 원리](05-magnetism-induction-and-motor-fundamentals.md)
- [06장 — 모터의 전기·기계·열 모델과 정격 해석](06-motor-electrical-mechanical-and-thermal-models.md)
- [07장 — DC 링크와 2레벨 3상 전압형 인버터](07-dc-link-and-three-phase-inverter.md)
- [08장 — 3상 전류 벡터, Clarke/Park 변환과 PMSM FOC](08-clarke-park-pmsm-foc.md)
- [09장 — 엔코더·Hall·Resolver와 회전자 위치 피드백](09-rotor-position-sensors-and-feedback.md)
- [10장 — MCU 시간 기반 주변장치와 실시간 FOC 실행 구조](10-mcu-real-time-timing-and-scheduling.md)
- [11장 — 임베디드 C 아키텍처와 견고한 펌웨어 기반](11-embedded-c-architecture-and-robust-firmware.md)
- [12장 — 임베디드 통신과 진단 서비스](12-embedded-communications-and-diagnostics.md)
- [13장 — 시스템 통합과 검증 아키텍처](13-system-integration-and-verification-architecture.md)
- [14장 — 전력 반도체와 게이트 드라이버 아키텍처](14-power-semiconductors-and-gate-driver-architecture.md)
- [15장 — 모터 제어 전류 센싱과 아날로그 프런트엔드](15-current-sensing-and-analog-front-end.md)
- [16장 — PMSM FOC 전류 루프의 이산 설계와 튜닝](16-pmsm-foc-current-loop-design-and-tuning.md)
- [17장 — 서보 속도·위치 상위 루프와 모션 레퍼런스 아키텍처](17-servo-speed-position-loops-and-motion-reference.md)
- [18장 — 모터·부하 파라미터 식별과 증거 기반 서보 커미셔닝](18-motor-load-parameter-identification-and-commissioning.md)
- [19장 — 파라미터 저장 스키마·무결성·롤백 검증](19-parameter-store-schema-integrity-and-rollback-verification.md)
- [출처 교차검증 기록부](SOURCE_REVIEW_REGISTER.md)
- [강의노트 품질 검토 체크리스트](LESSON_REVIEW_CHECKLIST.md)

**진행 상태:** 00~19장과 품질 체크리스트가 작성된 초기판이다. 09장은 증분형 A/B/Z, x1/x2/x4, 단회전·다회전 절대 엔코더, Hall 6섹터, Resolver SIN/COS 동기 복조, 기계각·전기각·오프셋, 속도 추정·타임스탬프·보간·양자화, CRC·timeout·센서 진단·이중화와 펌웨어 상태흐름을 다룬다. 실제 AEL-002 센서 모델·분해능·인터페이스·핀 매핑·방향·전기각 오프셋·속도 범위·타이밍·진단 임계값은 TBD다. 10장은 clock tree, timer/capture/compare/QEP, interrupt/atomicity, DMA ownership, PWM/ADC aperture, FOC 지연 보상, WCET/watchdog를 다룬다. MCU별 설정·라우팅·주파수·실행시간은 TBD다. 11장은 integer range/signedness/overflow, fixed/floating point, memory model·stack/heap·linker/startup, const/volatile/atomic, HAL/driver/control/application 계층, 상태기계·fault latch, parameter CRC/versioning, host unit-test seam, static analysis와 code review를 다룬다. 실제 compiler·ABI·SDK·memory map·Q format·build flags는 TBD다. 전체 교재 완성이나 실물 검증으로 간주하지 않는다. 각 장은 실제 프로젝트 의존성과 다음 안전한 개발 작업에 맞춰 순차적으로 확장한다.


**12장 범위:** UART/RS-485 물리계층과 half-duplex 방향 제어, CAN/CAN-FD frame·arbitration·bit timing·bus load·error confinement, framing/serialization/endian/version/length/CRC, sequence/timestamp/timeout, service separation, explicit arm/fault latch/re-arm, DMA/FOC deadline integration, worked calculations and verification templates. 실제 AEL-002 interface와 SDK는 TBD이며 NO STACK / NO POWER를 유지한다.


**13장 범위:** 요구사항 품질과 양방향 추적성, verification/validation, E0–E6 내부 증거 단계, Chapters 08–12 end-to-end timing/interface contracts, fault-to-safe-state trace, host/SIL/HIL/target/physical test boundaries, deterministic fault injection, configuration baseline, release gates, claim-by-claim source triangulation. 실제 AEL-002 target·하드웨어·안전 설정은 TBD이며 NO STACK / NO POWER를 유지한다.


**14장 범위:** silicon MOSFET/e-mode GaN/IGBT 비교, gate charge/Miller plateau, gate/power loop parasitics, deadtime/shoot-through, bootstrap/isolated bias, UVLO/Miller clamp/OCP/DESAT/soft turn-off, conduction/switching/gate loss, fault-energy, verification matrix. 실제 AEL-002 power device/driver/BOM/threshold는 TBD이며 NO STACK / NO POWER를 유지한다.


**15장 범위:** low-side single/dual/three-shunt, inline phase/DC-link sensing, Kelvin routing, shunt TCR/tolerance/pulse power/parasitics, current-sense/differential/isolated amplifier와 Hall sensor, common-mode/transient recovery, anti-alias filter, ADC S+H settling/kickback, PWM 동기 sampling, offset/gain/polarity/phase calibration, uncertainty, comparator fast OCP, 16 fault-injection cases 및 완전 풀이 계산. TI EVM 예시는 AEL-002 설계값과 분리하고, 실제 shunt/amplifier/ADC route/gain/bandwidth/current limits/calibration은 TBD로 유지한다. **NO STACK / NO POWER**.


**16장 범위:** PMSM d/q current plant와 decoupling/feed-forward 유도, delay-aware continuous PI, Forward/Backward Euler 및 Tustin, SVPWM voltage-vector saturation/axis priority, back-calculation/conditional-integration anti-windup, ADC-to-PWM delay와 phase margin, Rs/Ld/Lq/flux/DC bus uncertainty, 완전 풀이 가상 계산, host/SIL 테스트 및 20개 fault-injection. 실제 motor/current/bus/timing/gain/MCU 값은 TBD. **NO STACK / NO POWER**.


**17장 범위:** 기계 \(J/B/T_L\) 플랜트, 감속기 관성 반사, PMSM \(K_t\)와 current loop interface, speed PI 유도/단위, position P/PI/PID 선택, cascade bandwidth/sample-rate/latency, outer-loop anti-windup, jerk-limited S-curve와 setpoint continuity, torque/current/voltage/thermal/regen envelope, command arbitration/mode transition, host/SIL·20 fault-injection cases 및 완전 풀이 가상 계산. 실제 inertia/friction/Kt/current-torque envelope/encoder limit/loop periods/thermal/regen/motion profile은 TBD. **NO STACK / NO POWER**.


**18장 범위:** 모터/부하 파라미터 (R_s,L_d,L_q,\psi_f,K_t,J,B,T_c,T_L) 정의와 offline/online 식별, rank deficiency/persistent excitation, encoder PPR/CPR/x4 scaling, uncertainty propagation, evidence grade, current/speed/position tuning gates, reproducible measurement records, schema/version/CRC/rollback, 완전 풀이 가상 계산, host test 및 SIL 계획과 20 fault-injection cases. 모든 AEL-002 실물 파라미터는 TBD이며 **NO STACK / NO POWER**.

## AEL-002 section-to-design traceability

- [Chapters 00–07 traceability](AEL-002_TRACEABILITY_CH00_07.md)
- [Chapters 08–19 traceability](AEL-002_TRACEABILITY_CH08_19.md)

These are draft mapping documents. Verify exact section headings against each chapter file; planned sheet IDs do not imply every planned sheet has been captured. As of 2026-12-07, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE are linked native hierarchical candidate sheets (3-sheet netlist, 59 components, 141 nets); their external contracts and exact BOM/footprints remain unresolved.


## 2026-12-07 implementation checkpoint

The native KiCad root project now links CTRL-01, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE. Exact KiCad 9.0.8 netlist evidence lists 59 components and 141 nets. These are functional candidate captures, not approved BOMs or finished interfaces; external fault sources, isolated supplies/returns, VBUS divider, connectors and exact footprints remain TBD. Current artifact reports ERC 8 errors / 130 warnings; pre-C11-correction DRC baseline 1 library mismatch / 40 unconnected pads / 0 footprint errors. Final post-C11 tracked-board exact-head CI is pending. See the CTRL-02/03 design contract and SOURCE_REVIEW_REGISTER for pin-level unresolved contracts. **NO STACK / NO POWER**.



## 2026-12-07 — updated native capture and exact validation evidence

The current hierarchical native KiCad capture includes CTRL-01, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE: 3 sheets, 59 components and 141 nets (KiCad 9.0.8 netlist evidence). These sheets are functional candidate captures, not approved BOM/footprints or complete external interfaces. External gate-driver fault sources, isolated supplies/returns, phase reference, VBUS divider and connector contracts remain TBD.

The exact KiCad artifact on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports DRC 0 violations / 40 unconnected pads / 0 footprint errors, C11 mismatch 0, and `FootprintNeedsUpdate=false`; hierarchical ERC remains 8 errors / 130 warnings. The 40 unrouted pads are a placement-only checkpoint. The exact-head Push/PR pair failed in scaffold and a stale C11 experiment precondition; helper/test corrections are at `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`, whose exact-head CI was pending at last inspection. No pass is claimed for that correction. **NO STACK / NO POWER**.


## 보충 강의 — ADC 표본화·변환 기초

- [ADC 표본화·변환의 기초와 설계 검토법](15A-adc-sampling-and-conversion-foundations.md): Chapter 10의 실시간 시간축과 Chapter 15의 전류센싱·AFE를 연결한다. 표본화·양자화·S/H 정착·RC 모델·aliasing·순차/동시 표본화·PWM/ADC 시간축을 다룬다.
- 이 보충 강의의 수치 예제는 모두 교육용 가정이다. F28003x의 레지스터 필드나 ADC 설정값으로 사용하지 않는다. 실제 AEL-002 ADC 설정은 공식 SPRUIW9C Rev.C 근거 확보 전까지 TBD다.


## ADC 보충 학습 — aperture와 aliasing

- [ADC 학습 노트 02 — Aperture, aliasing, and measurement-time boundaries](ADC_LESSON_02_APERTURE_ALIASING_AND_SPECTRAL_BOUNDARIES.md): trigger time, aperture/sample time, result-ready time, 채널 간 skew, Nyquist 경계와 아날로그 anti-alias filtering을 구분하는 한국어 장치 독립 학습 노트.
- 가상 예제는 교육용이며 F28003x ADC 레지스터나 AEL-002 설정을 승인하지 않는다. IA=A0, IB=B0, IC=C0, VBUS=A1 후보 매핑만 유지하고 나머지는 TBD.
