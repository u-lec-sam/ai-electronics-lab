# AI Electronics Lab — 프로젝트 현황판

**갱신 기준:** 2026-12-01  
**목적:** 처음 방문해도 현재 브랜치, 프로젝트 진척, 검증 근거, 다음 작업을 한 페이지에서 확인한다.  
**상태 표기:** 완료 = 산출물과 기준 충족 증거 확인 / 진행 중 = 작업 산출물 존재 / 대기 = 선행 정보·검토 필요 / 미검증 = 결과를 확인하지 못함.

## 1. 지금 어디에서 작업 중인가?

| 항목 | 현재 확인값 |
|---|---|
| 저장소 | [u-lec-sam/ai-electronics-lab](https://github.com/u-lec-sam/ai-electronics-lab) |
| 기본 브랜치 | `main` |
| 기본 브랜치 HEAD | `7262e002473f1cc39924d5c803ba9ee557f6b819` |
| AEL-002 작업 브랜치 | `agent/ael-002-48v-modular-servo-brief` |
| 이번 작업 시작 시 작업 브랜치 HEAD | `3f96d90704cdcc9e320b9ed9f1c61af14748ce88` |
| 이번 작업 시작 시 PR #3 HEAD 일치 | 확인됨 — PR 메타데이터와 branch ref가 동일 SHA |
| 관련 PR | [PR #3 — AEL-002 iX7 서보 드라이브](https://github.com/u-lec-sam/ai-electronics-lab/pull/3) |
| 운영 규칙 PR | [PR #4 — 세션 종료·기록 규칙](https://github.com/u-lec-sam/ai-electronics-lab/pull/4) |
| 안전 제한 | **NO STACK / NO POWER** — 실물 조립·전원 인가·모터 구동·HIL 금지 |

**브랜치 관계(2026-12-01 작업 시작 시 조회):** PR #3 작업 브랜치는 main보다 645개 커밋 앞서고 2개 뒤처져 있다. 공통 조상은 `6ca4716de7ae11e82e23ad2f61271dc9e4d1e899`이다. main은 PR #3 base보다 2개 커밋 앞서고 뒤처진 커밋은 없다. 이번 작업에서는 rebase/merge하지 않았다.

**문서 수정 커밋:** 현황판 생성 및 README/운영 규칙/기억 갱신은 이 작업 브랜치에 추가 커밋으로 기록되었다. 아래 기준선 SHA는 문서 수정 전 엔지니어링 산출물 기준점이며, 현재 브랜치의 최신 HEAD를 뜻하지 않는다. 최신 SHA는 [PR #3 커밋 목록](https://github.com/u-lec-sam/ai-electronics-lab/pull/3/commits)에서 확인하고, CI는 그 SHA와 정확히 일치하는지 확인해야 한다.

**PR #3 상태(2026-12-01 작업 시작 시 조회):** Open / Draft / Unmerged. PR metadata의 head SHA와 실제 branch ref는 `3f96d90704cdcc9e320b9ed9f1c61af14748ce88`로 일치했다. PR #3은 사용자 지시에 따라 병합하지 않는다.

## 2. 전체 프로젝트 요약

| 영역 | 상태 | 지금까지 확인된 것 | 남은 핵심 |
|---|---|---|---|
| 연구소 공통 운영 | 진행 중 | 한국어 정책, 반복 개선 프로토콜, 운영 큐, GitHub 기반 기록 | 상태판 자동 갱신, PR #4 통합·회귀 검증 |
| Engineering Academy | 진행 중 | 00~19장 문서 존재; 01·02장 변환 완료; 03장 RC/RL 19개 수식 변환 및 원문 1차 대조 | 00장 및 04~19장 장별 검토·변환; Chapter 03 exact-head 회귀 결과 확인 |
| AEL-001 | 예비 설계 | STM32G0B1 센서·I/O 제어기 요구사항/설계 브리프 | 회로도·PCB·펌웨어 실물 산출물과 검증 |
| AEL-002 시스템/전력 | 예비 설계 | LS Mecapion iX7 제품군 참조, 3상 380 VAC / 단상 220 VAC 목표, AC 입력/전력단 아키텍처 문서 | 입력별 SKU/모듈 경계, 전력·열·보호 요구사항 근거 확정 |
| AEL-002 MCU 제어 보드 | 진행 중 / 미완성 | F280039C native KiCad schematic·PCB, 심벌·핀맵 감사, 전원/리셋/JTAG 회로 일부 | 전체 인터페이스 회로·전원 계약·풋프린트 최종화·실제 제작 검토 |
| AEL-002 PCB 연결 검증 | 미검증 | schematic export netlist와 PCB pad-net을 양방향 비교하도록 validator/CI 경로 개선 | 최신 후보 HEAD에서 CI 실행 및 결과/아티팩트 확인 |
| AEL-002 펌웨어 | 진행 중 | 파라미터 저장 구조와 62-byte canonical payload v1 코드·스키마·호스트 테스트 파일 | 최신 HEAD의 정확한 테스트 결과와 타깃 빌드 환경 확인 |
| iX7 공식 자료 조사 | 진행 중 | iX7 제품군/일부 iX7NH 매뉴얼의 전원 도메인 차이 확인 | iX700M 400V, iX7M 200V, iX7NH 변형별 매뉴얼 표·페이지 대조 |

## 3. AEL-002 — 무엇이 되어 있고 무엇이 안 됐나?

### 존재하는 산출물
- 제품 요구·시스템/AC 프런트엔드 아키텍처 및 입력 모듈 경계 검토 문서
- F280039C PZ 100-pin 핀맵/전기 특성 감사 자료
- native KiCad schematic 및 PCB 파일
- 사용자 정의 MCU 심벌과 잠정 풋프린트
- 전원·리셋·부트·JTAG/cJTAG 회로 일부
- 외부 PWM/fault, ADC 센싱, 엔코더/eQEP, MCAN/CAN-FD 인터페이스 경계 문서
- 보조전원 아키텍처 비교 및 상위 전원 공급원 결정 문서
- 펌웨어 파라미터 저장·62-byte payload v1 구현/스키마/호스트 테스트

### 아직 완료로 표시하면 안 되는 항목
- 전체 제어 보드 회로도 및 외부 인터페이스 회로 완성
- PCB 배치·배선·제조용 stack-up/footprint 최종 승인
- 상위 보조전원의 실제 종류·전압 범위·가용 전력·절연 관계
- iX7 변형별 제어전원 계약의 완전한 비교
- 최신 후보 HEAD의 schematic-to-PCB netlist 검증
- 최신 후보 HEAD의 Push CI와 PR CI 전체 통과
- 실물 제작, 전원 인가, 모터 구동, HIL 및 안전/EMC 인증

**중요:** 과거 커밋에서 통과한 ERC/DRC/CI는 새 HEAD의 통과를 의미하지 않는다. 이전에 보고된 43개 연결 매핑, ERC 0/0, DRC 37개 미배선 pad 결과는 해당 과거 실행 SHA의 증거이며, 최신 후보의 결과로 재사용하지 않는다.

## 4. 최신 검증 상태

| 검사 | 마지막으로 확인한 정보 | 현재 판정 |
|---|---|---|
| 작업 시작 SHA `3f96d907...` Push CI | run #1091 (`46426185220`) success; scaffold + KiCad jobs success | 작업 시작 SHA에서 통과; 이번 문서 변경 이후 SHA의 결과는 별도 확인 필요 |
| PR #3 시작 시 SHA와 branch ref | `3f96d907...` 일치, PR Open/Draft/Unmerged | 확인됨 |
| 작업 시작 SHA의 KiCad workflow job | run #1091에서 netlist export/verification, ERC, DRC 단계 success | 자동화 job success; 결과 수치와 실제 하드웨어 검증은 별도 구분 |
| 작업 시작 SHA의 unittest | run #1091 scaffold job success; Chapter 03 변경 전 실행 | run #1102 on exact SHA `fff23401...`에서 unittest 70개 통과(Chapter 03 검사 4개 포함) |
| PR #4 후보 `dce36180...` PR CI | run `46380708639` 성공 | 해당 PR의 문서/운영 변경만 검증; AEL-002 ERC/DRC 검증 아님 |

빈 workflow/status 응답은 “통과”가 아니다. 실행 기록을 찾지 못했거나 연결 도구가 해당 실행을 반환하지 않은 것이므로 미확인으로 남긴다.

## 5. 다음 우선 작업

1. Engineering Academy 04장 AC 회로·3상 전력의 원문과 수식을 장별로 대조하고 한국어/Unicode로 변환한다.
2. 각 장의 회귀 테스트·출처 등록·GitHub 재조회·exact-head CI를 확인한다.
3. AEL-002 보조전원 상위 공급원 계약과 iX7 변형별 공식 매뉴얼 근거 조사는 Academy 진행 후 이어간다.

## 6. GitHub에서 직접 확인하는 방법 (스마트폰 포함)

1. 저장소 [README](../README.md)를 연다. 이 페이지의 **프로젝트 현황판** 링크를 누른다.
2. 현재 작업 브랜치 파일을 보려면 GitHub 파일 화면 상단의 브랜치 선택 메뉴에서 `agent/ael-002-48v-modular-servo-brief`를 선택한다.
3. [Pull requests](https://github.com/u-lec-sam/ai-electronics-lab/pulls)에서 PR #3/#4의 열림·Draft·리뷰 상태를 본다.
4. [Actions](https://github.com/u-lec-sam/ai-electronics-lab/actions)에서 워크플로를 열고, 실행 상세 화면에서 **커밋 SHA**가 확인하려는 브랜치 HEAD와 같은지 확인한다.
5. 파일 내용은 브랜치 선택 메뉴를 먼저 맞춘 다음 읽는다. `main`과 작업 브랜치는 내용이 다를 수 있다.

## 7. 수식 표시·읽기 규칙

기본 원칙은 **LaTeX 소스 코드를 사용자에게 읽으라고 내놓지 않는 것**이다.

- 기본 표시: 일반 텍스트와 Unicode 기호를 사용한다. 예: **Vout = D × Vin**
- 바로 아래에 한국어 읽기를 쓴다. 예: “출력 전압은 듀티비 곱하기 입력 전압이다.”
- 기호표를 붙인다. 예: Vout = 출력 전압, D = 듀티비(0~1), Vin = 입력 전압.
- 단위와 조건을 같은 줄 또는 바로 아래에 쓴다. 예: Vin = 24 V, D = 0.5이면 Vout = 12 V (이상적인 buck 조건).
- 분수는 `(a + b) / c`, 아래첨자는 `V_out`, 곱셈은 `×`, 미분은 `dω/dt`처럼 사람이 읽기 쉬운 형태를 우선한다.
- 복잡한 수식이 꼭 필요할 때만 LaTeX 렌더링을 보조로 사용하고, 반드시 같은 의미의 일반 텍스트 수식과 한국어 읽기를 함께 제공한다.
- LaTeX 명령어(`\\frac`, `\\sqrt`, `\\sum` 등)만 덩그러니 남기지 않는다.
- 코드·데이터시트·논문 원문 수식의 정확한 재현이 필요한 경우 원문 표기와 쉬운 풀이를 나란히 둔다.

### 표기 예시

| 목적 | 읽기 쉬운 표기 | 한국어로 읽기 |
|---|---|---|
| 옴의 법칙 | V = I × R | 전압은 전류 곱하기 저항 |
| 커패시터 전류 | i_C = C × (dv_C/dt) | 커패시터 전류는 정전용량 곱하기 커패시터 전압의 시간에 따른 변화율 |
| 회전 각속도 | ω = 2π × f | 각속도는 2 곱하기 원주율 곱하기 주파수 |
| 삼상 유효전력(평형·정현파) | P = √3 × V_LL × I_L × PF | 유효전력은 루트 3 곱하기 선간전압 곱하기 선전류 곱하기 역률 |

이 규칙은 새 문서에 즉시 적용한다. 기존 00~19장 전체를 한 번에 기계적으로 치환하지 말고, 장별 의미·첨자·단위·조건을 보존하며 순차 감사한다.


## 8. Engineering Academy 수식 가독성 실제 감사 결과 — 2026-11-30

- 00~19장 전체 20개 파일을 작업 브랜치에서 다시 읽어 1차 LaTeX 패턴 검사를 수행했다.
- 18/20개 파일에서 LaTeX 명령어 패턴이 남아 있으며, 탐지 토큰은 총 3,324개다.
- 00장과 19장은 해당 패턴이 탐지되지 않았지만, 이것은 수식이 없거나 변환 완료라는 뜻이 아니다.
- **00~19장 전체 수식 변환은 완료되지 않았고, 장별 의미·단위·조건 검증도 미완료다.**
- 장별 탐지 수와 한계: [EQUATION_READABILITY_AUDIT_2026-11-30.md](academy/EQUATION_READABILITY_AUDIT_2026-11-30.md)
- 다음 작업: 장별 수식 목록 추출 → 읽기 쉬운 표기·한국어 독음·기호 정의·단위/조건 작성 → 원문 의미 대조 → 장별 완료 판정.


## Engineering Academy 수식 가독성 변환 진행 현황 — 2026-11-30

- 전체 범위: 00~19장, 20개 파일
- 실제 변환 완료: **01·02장 2/20**. 00장 및 03~19장은 미완료다.
- 01장: 표시 수식 9개를 일반 텍스트/Unicode로 변경하고 각 수식에 한국어 독음, 변수·단위, 적용 조건을 붙였다. GitHub 재조회 기준 잔존 LaTeX 명령어/구분자 패턴 0개다.
- 회귀 검사: `evals/test_academy_equation_readability.py`가 01장과 02장 전체을 검사하도록 확장됐다. GitHub에서 테스트 소스는 재조회했으나 실행 결과는 아직 미확인이다.
- 상세 장별 상태와 최초/수정 후 탐지 결과: [수식 가독성 감사 보고서](academy/EQUATION_READABILITY_AUDIT_2026-11-30.md)
- 전체 변환 완료로 표시하지 않는다. 다음은 00장 및 03장부터 순차적으로 수식 의미·단위·조건을 검토하며 변환한다.


## 문서 가독성과 운영 확인 기준 — 2026-11-30

- [GitHub 문서 가독성 표준](GITHUB_DOCUMENTATION_STANDARD.md): 한국어 우선, 모바일 읽기성, 일반 텍스트/Unicode 수식, 수식 독음·기호·단위·조건·의미 검토, 이론을 배워야 하는 이유와 실제 설계 적용을 규정한다.
- [운영 확인 매트릭스](OPERATING_CHECK_MATRIX.md): 매 작업마다 확인할 기본 브랜치/작업 HEAD/PR #3/exact-head CI/운영 문서/안전 제한과 작업 종류별 추가 확인 자료를 분리한다.
- 01장은 중복 기호 정의를 정리하고 주요 개념별 학습 이유를 보강했다. 기존 9개 수식의 가독성 변환은 1/20장 상태를 유지한다.
- 02장은 원문 최초 감사에서 156개 LaTeX 명령어 패턴이 확인됐다. 현재 2.1~13절 전체 변환과 재조회 검증을 마쳤다. 02장 전체의 수식 표기 52개, 읽기 주석 53개, 학습 이유 13개를 확인했다.


## 중간 작업 기록 정리

- 02장 2.1~2.4 부분 변환 기록은 이후 2.1~13절 전체 변환 기록으로 대체했다. 현재 장별 최종 상태는 아래 전체 변환 기록과 수식 감사표를 기준으로 한다.


## Engineering Academy Chapter 02 전체 변환 — 2026-11-30

- 02장 3~13절을 개별 수식 의미를 대조해 일반 텍스트/Unicode 표기로 재작성했다. 앞서 변환한 2.1~2.4를 포함해 장 전체 52개 수식 표기와 53개 한국어 읽기 주석을 확인했다.
- 장 전체 13개 주요 개념 설명에 학습 이유를 넣고, 기호·단위·적용 조건 및 회로/모터 제어 적용을 연결했다.
- GitHub에서 02장 전체를 다시 읽어 역슬래시/LaTeX 패턴 0개를 확인했다.
- 장별 수식 감사표에서 02장을 완료로 갱신했다. 현재 완전 변환 완료는 01·02장 2/20이다. 00장 및 03~19장은 미완료다.
- `evals/test_academy_equation_readability.py`를 02장 전체 기준으로 확장했다. 테스트 소스 재조회는 했으나 실행하지 않았으므로 통과로 표시하지 않는다.


## Chapter 02 회귀 테스트 결과 — 2026-11-30

- GitHub Actions run #1089: [electronics-lab-ci](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46425971174), 실행 HEAD `13ccb554dd2a74bd7efb47a21dd592b056b2ca4f`.
- `scaffold` job의 unittest 단계에서 **66 tests, OK** 확인. Chapter 02의 LaTeX 부재, 수식/독음 개수, 학습 이유, 3~13절 존재 검사가 모두 통과했다.
- `kicad` job은 조회 시점에 진행 중이었다. 따라서 이 기록은 unittest/scaffold 성공만 뜻하며 workflow 전체 성공으로 해석하지 않는다.


## 2026-12-01 Chapter 03 closeout

- Chapter 03 원문 전체 대조 후 19개 핵심 수식을 일반 텍스트/Unicode로 표시하고 각 식에 독음·기호·단위·적용 조건·의미 검토·학습 이유·AEL-002 적용을 추가했다.
- GitHub 재조회 기준 Chapter 03 잔존 역슬래시/LaTeX 0개; 19개 수식 표기와 주석 항목별 19개.
- 장별 회귀 테스트를 추가했다. 이번 문서 변경으로 이동한 최종 HEAD의 CI는 완료 후 확인해야 하며, 작업 시작 SHA 3f96d907...의 run #1091 성공을 새 SHA의 통과로 간주하지 않는다.
- 전체 Academy 변환 완료는 3/20장(01~03)이며 00장 및 04~19장은 미완료다.
- 다음 Academy 작업: Chapter 04 AC 회로와 3상 전력. NO STACK / NO POWER 유지.


## Chapter 03 exact-head CI evidence — 2026-12-01

- GitHub Actions [run #1102](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46514155225), exact SHA `fff23401f2e904facbc44992a2f49ebc9b493854`: workflow success; scaffold + KiCad jobs success.
- `python -m unittest discover -s evals -p 'test_*.py' -v`: **70 tests, OK**. Chapter 03 readability checks: no LaTeX, 19 complete annotation groups, original RC/RL topic coverage and key equation families — all passed.
- KiCad netlist: 43 pin-to-net assignments across 13 components; exported schematic mapping matched 43 connected assignments across 13 PCB footprints. ERC: 0 errors / 0 warnings. DRC: 0 geometry violations, 37 unconnected pads intentionally expected at placement-only NO STACK / NO POWER checkpoint, 0 footprint errors. Artifact: [15424316245](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46514155225/artifacts/15424316245).
- This is software/CAD validation only; it does not certify electrical correctness, completed routing, hardware safety or physical operation. PR-triggered CI was not observed for this SHA.
