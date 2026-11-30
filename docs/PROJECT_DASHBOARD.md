# AI Electronics Lab — 프로젝트 현황판

**갱신 기준:** 2026-12-01 (GitHub 재조회 기준)  
**목적:** 현재 브랜치·개발 진척·검증 근거·미해결 항목·다음 작업을 한눈에 확인한다.  
**상태 표기:** 완료 = 산출물과 해당 기준의 증거 확인 / 진행 중 = 산출물 존재하나 범위 미완성 / 대기 = 선행 정보 필요 / 미검증 = 해당 SHA 결과를 확인하지 못함.

## 1. 현재 작업 위치

| 항목 | 최신 확인값 |
|---|---|
| 저장소 | [u-lec-sam/ai-electronics-lab](https://github.com/u-lec-sam/ai-electronics-lab) |
| 기본 브랜치 | `main` |
| 기본 브랜치 HEAD | `7262e002473f1cc39924d5c803ba9ee557f6b819` |
| 활성 작업 브랜치 | `agent/ael-002-48v-modular-servo-brief` |
| 활성 브랜치 / PR #3 HEAD | `e7074e0bfa25b9b7120afd3858cf7f5d1b7688a4` |
| PR #3 | [AEL-002 iX7 servo drive](https://github.com/u-lec-sam/ai-electronics-lab/pull/3) — Open / Draft / Unmerged |
| PR #4 | [Session closeout / operating rules](https://github.com/u-lec-sam/ai-electronics-lab/pull/4) — Open / Draft / Unmerged |
| main 대비 | 657 commits ahead / 2 commits behind; merge base `6ca4716de7ae11e82e23ad2f61271dc9e4d1e899` |
| 안전 제한 | **NO STACK / NO POWER** — 실물 조립·전원 인가·모터 구동·HIL 금지 |

PR #3은 사용자 지시에 따라 병합하지 않는다. 자동 rebase/merge도 수행하지 않는다. PR #4 역시 Draft 상태로 둔다.

## 2. 정확한 HEAD의 검증 결과

| 항목 | 확인된 결과 |
|---|---|
| Push CI | [run #1103](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46514504704) — SHA `e7074e0bfa25b9b7120afd3858cf7f5d1b7688a4`, completed / success |
| CI jobs | `scaffold` success, `kicad` success |
| 회귀 테스트 | `python -m unittest discover -s evals -p 'test_*.py' -v` — 70 tests, OK |
| KiCad netlist | 43 pin-to-net assignments / 13 components; PCB의 43 connected assignments와 모두 일치 |
| ERC | 0 errors / 0 warnings |
| DRC | 0 geometry violations / 37 unconnected pads / 0 footprint errors |
| 보고서 artifact | [KiCad validation reports](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46514504704/artifacts/15424571029) |
| PR-triggered CI | 이번 확인에서 해당 SHA의 PR 이벤트 실행은 확인되지 않음. Push CI 성공과 혼동하지 않는다. |

**검증 범위:** 위 결과는 자동화된 소프트웨어·KiCad 파일 검사다. 37개 미배선 pad는 placement-only 설계 단계에서 의도적으로 남아 있다. 이 결과는 PCB 배선 완성, 전기적 안전성, 제조 적합성, 실물 동작 또는 인증을 의미하지 않는다. MCU 심벌의 전기 핀 타입 검증과 netlist 대조는 KiCad 검사 범위 안에서 확인한 것이며, 보드 전체 설계 승인과는 다르다.

## 3. 프로젝트 진행 현황

| 영역 | 상태 | 완료·확인된 산출물 | 남은 핵심 |
|---|---|---|---|
| 공통 운영 / 재귀 개선 | 진행 중 | GitHub 상태 재조회 규칙, 검증·closeout 기록, 안전 경계 | 상태판 자동 일관성 검사와 세션 종료 회귀 강화 |
| Engineering Academy | 진행 중 | 01·02·03장 수식 가독성 변환 및 장별 검토 완료 (3/20) | 00장 검토, 04~19장 수식·의미·출처 검토 |
| AEL-001 | 예비 설계 | STM32G0B1 센서·I/O 제어기 요구사항/설계 브리프 | 회로·PCB·펌웨어 상세 구현 및 검증 |
| AEL-002 제품 기준 | 진행 중 | LS Mecapion **iX7 series** 제품 참조; 3상 380 VAC 및 단상 220 VAC 입력 목표를 별도 변형으로 취급 | 정확한 모델/SKU별 공식 사양·입력 범위·제어전원 계약 대조 |
| AEL-002 AC/전력 아키텍처 | 예비 설계 | 입력 모듈 경계, 정류/PFC/DC link/회생/인버터의 문서 기반 아키텍처 | 모델별 전력·열·보호·절연 요구사항과 공식 자료 연결 |
| F280039C 제어 보드 | 진행 중 | native KiCad schematic/PCB, 사용자 정의 심벌, 핀·전기 특성 감사, 전원/리셋/부트/JTAG 일부 | 전체 회로·외부 인터페이스 회로·전원 계약·풋프린트 최종화 |
| PCB 연결 검증 | 자동 검사 통과 / 설계 미완성 | exact-head netlist-to-PCB 43개 연결 대조, ERC/DRC 결과 확인 | 배치·배선·stack-up·리턴 경로는 미착수 또는 미승인 |
| AEL-002 펌웨어 | 진행 중 | parameter store, canonical 62-byte payload v1, schema/provenance, host tests | 타깃 MCU 빌드·실리콘 리비전·실제 SDK/SysConfig 확인 |
| 보조전원 | 대기 | 전원 도메인 비교와 상위 공급원 결정 문서 | 실제 upstream source, 전압 범위, 전력, 절연 관계가 확인될 때까지 부품 선정 보류 |

## 4. Engineering Academy — 현재 상태와 품질 기준

- 전체 범위: 00~19장, 20개 파일.
- 수식 가독성 변환 완료: **01·02·03장, 3/20**.
- Chapter 03: 19개 핵심 RC/RL 수식에 일반 텍스트/Unicode 표기, 한국어 독음, 기호·단위, 적용 조건, 의미 검토, 학습 이유, AEL-002 적용을 기록했다. GitHub 재조회에서 LaTeX 잔존 패턴 0개를 확인했다.
- Chapter 03 회귀 검사는 exact-head run #1103의 70개 전체 테스트에 포함되어 통과했다.
- 00장 및 04~19장은 완료로 표시하지 않는다. 다음 Academy 작업은 **Chapter 04 — AC 회로와 3상 전력**이다.
- 출처는 제조사·표준·대학 교재 원문을 우선하며, 문서 번호/개정/페이지·표/조건·한계를 SOURCE_REVIEW_REGISTER에 기록한다. 1차 대조를 외부 전문가 승인이나 실물 검증으로 표현하지 않는다.

관련 문서:
- [Engineering Academy portal](academy/README.md)
- [Lesson review checklist](academy/LESSON_REVIEW_CHECKLIST.md)
- [Source review register](academy/SOURCE_REVIEW_REGISTER.md)
- [Equation readability audit](academy/EQUATION_READABILITY_AUDIT_2026-11-30.md)

## 5. AEL-002 — 미완료 / 차단 항목

1. 전체 F280039C 제어 보드 회로 및 외부 PWM/fault, ADC, eQEP, MCAN 인터페이스 회로.
2. 제어 보드 상위 보조전원의 실제 종류·전압 범위·가용 전력·절연 관계. 근거 없이 24 V 또는 48 V를 가정하지 않는다.
3. iX7 모델별 200/400 V 계열과 입력 변형, 제어전원, 단자·보호 사양의 공식 매뉴얼 교차 대조.
4. 공식 패키지/land pattern 근거에 따른 F280039C PZ 풋프린트 최종 승인.
5. PCB 배치·배선·stack-up·AGND/GND 결합 전략. 사용자 승인 및 선행 계약이 없으므로 copper routing은 하지 않는다.
6. 실제 하드웨어 제작·전원 인가·모터 구동·HIL·열/EMC/절연 시험·인증은 모두 금지/미수행.

**제품 정체성:** AEL-002는 LS Mecapion **iX7 series**를 참조하는 산업용 서보 드라이브 제품 설계다. 3상 380 VAC와 단상 220 VAC는 하나의 임의 입력 조건으로 합치지 않고 변형별로 검토한다. BOOSTXL-3PHGANINV의 24–48 VDC는 별도의 저전압 평가 플랫폼이며 iX7의 AC 입력 사양이 아니다.

## 6. 다음 실행 순서

1. Chapter 04의 AC 회로·3상 전력 수식과 원문 의미를 교차 검토하고, 일반 텍스트/Unicode 수식 + 한국어 독음 + 기호/단위/조건 + 학습 이유 + AEL-002 적용으로 작성한다.
2. Chapter 04 회귀 검사를 추가·실행하고 SOURCE_REVIEW_REGISTER와 LESSON_REVIEW_CHECKLIST를 갱신한다.
3. iX7 모델별 공식 매뉴얼에서 220 VAC/380 VAC 입력 변형과 제어전원 사양을 표·페이지 단위로 대조한다.
4. 보조전원 upstream source는 실제 요구사항 근거가 확보되기 전까지 미결정으로 둔다.
5. 변경 후 GitHub에서 수정 파일을 재조회하고, 새 HEAD의 Push CI와 PR 이벤트 CI를 각각 구분해 확인한다.

## 7. 모바일에서 직접 확인하기

1. [README 포털](../README.md)에서 프로젝트 현황판을 연다.
2. GitHub 파일 화면의 브랜치 선택에서 `agent/ael-002-48v-modular-servo-brief`를 선택한다.
3. [PR #3](https://github.com/u-lec-sam/ai-electronics-lab/pull/3)에서 최신 head SHA와 Draft 상태를 확인한다.
4. [Actions](https://github.com/u-lec-sam/ai-electronics-lab/actions) 실행 상세에서 실행의 head SHA가 확인하려는 브랜치 HEAD와 정확히 일치하는지 확인한다.

## 8. 수식 표시 규칙

LaTeX 소스 코드를 사용자에게 읽으라고 내놓지 않는다. 기본 표기는 일반 텍스트와 Unicode를 사용한다.

- 표시: `Vout = D × Vin`
- 한국어 독음: “출력 전압은 듀티비 곱하기 입력 전압이다.”
- 기호/단위/조건: `Vout` = 출력 전압 [V], `D` = 듀티비 [0~1], `Vin` = 입력 전압 [V].
- 분수는 `(a + b) / c`, 아래첨자는 `V_out`, 곱셈은 `×`, 미분은 `dω/dt`처럼 사람이 읽기 쉬운 형태를 우선한다.
- 복잡한 수식에 LaTeX 렌더링을 보조로 쓰더라도 같은 의미의 일반 텍스트 수식과 한국어 독음을 반드시 함께 둔다.
- 수식마다 기호·단위·적용 조건·부호·초기 조건을 보존한다. 기계적 일괄 치환으로 장 전체를 완료 처리하지 않는다.

---

**최종 상태 보고 원칙:** GitHub에 기록한 사실, GitHub에서 다시 읽어 확인한 사실, 자동 테스트 통과, KiCad 파일 검사, 실제 하드웨어 검증은 서로 다른 수준이다. 확인된 수준만 완료로 보고한다. GitHub 조회 지연/실패는 즉시 알리고, 빈 CI 응답을 성공으로 해석하지 않는다.
