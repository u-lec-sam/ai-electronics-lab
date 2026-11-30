# Engineering Academy 00–19 수식 표기 현황 감사

- 감사 시각: 2026-11-30 19:38 KST
- 대상 브랜치: `agent/ael-002-48v-modular-servo-brief`
- 대상: `docs/academy/00-*.md`부터 `19-*.md`까지 20개 강의 파일
- 방법: GitHub에서 각 파일의 전체 UTF-8 본문을 해당 브랜치 ref로 다시 가져온 뒤 LaTeX 명령어/구분자 패턴을 기계적으로 탐색
- 판정: **전체 LaTeX 가독성 변환 완료 아님.**

## 장별 탐지 결과

아래 "명령어 패턴 수"는 정규식으로 탐지된 LaTeX 명령어 토큰의 개수이며, 수식 개수나 수정 완료율이 아니다. 파일별 수식 의미 검토 및 사람이 읽는 형태로의 변환 완료를 뜻하지 않는다.

| 장 | 파일 | LaTeX 명령어 패턴 수 | 구분자 메모 |
|---:|---|---:|---|
| 00 | 00-learning-and-safety.md | 0 | 명령어 패턴 미탐지 |
| 01 | 01-electricity-and-circuits.md | 0 (수정 후 재검사) | **변환 완료 — 9개 수식 독음·변수·단위·조건 포함, 잔존 LaTeX 패턴 0** |
| 02 | 02-mathematics-and-physics-for-engineers.md | 156 (원문 최초 감사) | **진행 중 — 2.1~2.4 SI 단위·차원·접두어 영역을 일반 텍스트/Unicode로 재작성, 6개 핵심 수식 독음·기호·단위·조건 포함; 해당 영역 LaTeX 0. 나머지 02장 미변환** |
| 03 | 03-rc-rl-transient-response.md | 101 | LaTeX 구분자 존재 |
| 04 | 04-ac-circuits-and-three-phase-power.md | 424 | LaTeX 구분자 존재 |
| 05 | 05-magnetism-induction-and-motor-fundamentals.md | 216 | LaTeX 구분자 존재 |
| 06 | 06-motor-electrical-mechanical-and-thermal-models.md | 316 | LaTeX 구분자 존재 |
| 07 | 07-dc-link-and-three-phase-inverter.md | 263 | LaTeX 구분자 존재 |
| 08 | 08-clarke-park-pmsm-foc.md | 365 | LaTeX 구분자 존재 |
| 09 | 09-rotor-position-sensors-and-feedback.md | 288 | LaTeX 구분자 존재 |
| 10 | 10-mcu-real-time-timing-and-scheduling.md | 313 | LaTeX 구분자 존재 |
| 11 | 11-embedded-c-architecture-and-robust-firmware.md | 10 | LaTeX 구분자 존재 |
| 12 | 12-embedded-communications-and-diagnostics.md | 16 | LaTeX 구분자 존재 |
| 13 | 13-system-integration-and-verification-architecture.md | 35 | LaTeX 구분자 존재 |
| 14 | 14-power-semiconductors-and-gate-driver-architecture.md | 44 | LaTeX 구분자 존재 |
| 15 | 15-current-sensing-and-analog-front-end.md | 95 | LaTeX 구분자 존재 |
| 16 | 16-pmsm-foc-current-loop-design-and-tuning.md | 317 | dollar-sign 수식 구분자 사용 |
| 17 | 17-servo-speed-position-loops-and-motion-reference.md | 218 | LaTeX 구분자 존재 |
| 18 | 18-motor-load-parameter-identification-and-commissioning.md | 128 | LaTeX 구분자 존재 |
| 19 | 19-parameter-store-schema-integrity-and-rollback-verification.md | 0 | 명령어 패턴 미탐지 |

## 장별 실제 작업 상태

| 장 | 상태 | 근거 |
|---:|---|---|
| 00 | 미착수 | 원문은 패턴 미탐지, 의미 검토 및 독음/조건 확인 전 |
| 01 | **완료(표기 변환 및 1차 의미 검토)** | 9개 표시 수식 변환, 각 수식 독음·변수·단위·조건 기록, 재조회 후 잔존 LaTeX 패턴 0 |
| 02–19 | 미착수 | 기존 감사 결과 기준 LaTeX 패턴 잔존 또는 별도 의미 검토 미실시 |

## 요약

- 최초 잔존 패턴 감사: 강의 파일 **20/20**
- 실제 가독성 변환 및 재검증 완료: **1/20장 (01장)**
- 완전 변환 미완료: **19/20장**. 이 중 02장은 2.1~2.4 부분 변환 중이며, 나머지 00장 및 02장 3~13절·03~19장은 미완료.
- LaTeX 명령어 패턴이 남아 있는 파일: **17/20** (01장 변환 후, 02장 부분 변환 전의 감사 스냅샷; 현재 전체 재집계 값이 아님)
- 탐지된 LaTeX 명령어 토큰: **3,305** (01장 변환 후, 02장 부분 변환 전의 감사 스냅샷; 최초 감사는 3,324. 현재 전체 재집계 값이 아님)
- 장별 수식의 의미·단위·조건을 보존한 변환: **01장 1차 검토 완료 / 02장 2.1~2.4 부분 검토 / 나머지 구간 미실시**
- 따라서 전체 강의 변환 완료율은 1/20장으로만 표시한다. 수식의 의미·단위·조건 검토는 01장에 한해 1차 완료했으며, 전체 완료로 표시하지 않는다.

## 한계와 다음 단계

이 패턴 검사는 잔존 LaTeX를 찾는 1차 정적 감사다. 일반 텍스트 수식, HTML/Markdown 수식, 표 안의 수식, escape 처리 등을 모두 의미적으로 분류하지 않는다. 반대로 00장과 19장에서 명령어 패턴이 0이라는 사실도 수식이 없거나 변환이 완료됐다는 증거가 아니다.

다음 단계는 02장 3~13절과 00장 및 03~19장을 대상으로 수식 목록을 추출하고, 각 수식마다 (1) 일반 텍스트/Unicode 표기, (2) 한국어 읽기, (3) 기호 정의, (4) 단위·적용 조건, (5) 원문과의 의미 동등성 검토를 기록하는 것이다. 한 장씩 수정·검증하고 장별 검사표를 갱신한다. 자동 치환으로 첨자, 벡터, 미분, 적분, 단위 또는 부호를 손상시키지 않는다.


## 추가 품질 기준 — 2026-11-30

- [GitHub 문서 가독성 표준](../GITHUB_DOCUMENTATION_STANDARD.md)을 적용한다. 수식마다 읽기 쉬운 표기·독음·기호·단위·조건 외에도 실제 설계 사용 예와 원문 의미 동등성 근거를 기록한다.
- 각 주요 이론·법칙·수학 도구에는 **왜 배워야 하는가**, 어디에 적용하는가, 어떻게 검증하는가를 추가한다.
- [운영 확인 매트릭스](../OPERATING_CHECK_MATRIX.md)에 따라 매 작업 상시 확인과 장별 상황 확인을 분리한다.
- 02장 원문 재조회 결과: LaTeX 명령어 패턴 156개. 변환 및 의미 검토는 미착수다.


## 02장 부분 변환 기록 — 2026-11-30

- 변환 범위: 2.1 SI 단위, 2.2 차원 분석, 2.3 전기 단위 관계, 2.4 접두어와 과학적 표기.
- 해당 범위의 LaTeX 표기를 일반 텍스트/Unicode로 다시 작성했다. 6개 핵심 수식 블록에 한국어 읽기, 기호·단위, 적용 조건을 붙였다.
- 의미 검토: A=C/s, V=J/C, Ω=V/A, F=C/V=s/Ω, H=V·s/A=Ω·s의 단위 동등성과 전력 차원 [P]=[V][I]를 정의에 대조했다. 지수 차수와 접두어 대소문자(G/M/k/m/μ/n/p)를 보존했다.
- 해당 변환 범위의 잔존 LaTeX 명령/구분자: 0 (GitHub 재조회 후 재검사 필요). 02장 나머지 3~13절은 미변환이며 전체 02장 완료가 아니다.
