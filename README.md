# AI Electronics Lab — 한국어 우선 전자·제어 시스템 설계 연구소

전자회로, 전력변환, 모터 제어, 임베디드 펌웨어를 **학습 → 요구사항 정의 → 설계 → 구현 → 검증 → 기록 → 개선**의 한 흐름으로 연결하는 공개 엔지니어링 연구소입니다.

> **언어 원칙:** 한국어가 기본 언어입니다. 전문 용어·약어는 처음 나올 때 영어를 병기합니다. 표준·데이터시트·API의 공식 명칭, 코드·파일·스키마 식별자와 원문 인용은 정확한 추적성을 위해 영어 원문을 유지합니다. 모든 설명과 설계 판단은 한국어로 제공합니다. [언어 및 문서화 정책](docs/LANGUAGE_POLICY.md)

---

## 1. 처음 방문했다면 — 여기서 시작하세요

**가장 먼저 볼 곳:** [프로젝트 현황판](docs/PROJECT_DASHBOARD.md) — 현재 브랜치/커밋, 프로젝트별 진척, CI 검증, 미해결 항목, 다음 작업을 한눈에 확인합니다.


| 하고 싶은 일 | 바로가기 | 무엇을 얻을 수 있나 |
|---|---|---|
| 연구소 전체 구조와 역할 이해 | [시스템 아키텍처](docs/ARCHITECTURE.md) | ChatGPT·GitHub·CI·설계 도구의 역할과 경계 |
| 현재 작업과 다음 작업 확인 | [원버튼 운영 루프](docs/ONE_BUTTON_OPERATOR_LOOP.md) | 활성 작업, 선정 이유, 완료 기준, 안전 제한 |
| 처음부터 전자·모터 제어 학습 | [아카데미 목차](docs/academy/README.md) | 00~19장 학습 순서와 프로젝트 연결 |
| AEL-002 서보 드라이브 이해 | [AEL-002 프로젝트](projects/002-modular-servo-drive/README.md) | 목표, 시스템 구성, 요구사항, 설계·검증 상태 |
| AEL-001 MCU 제어기 이해 | [AEL-001 프로젝트](projects/001-stm32g0b1-sensor-io/README.md) | STM32G0B1 기반 센서·입출력 제어기 예비 설계 |
| 설계 규칙·안전 경계 확인 | [공학 설계 규칙](docs/ENGINEERING_RULES.md) | 부품·전원·핀맵·검증·증거의 필수 규칙 |
| GitHub 문서·수식 읽기 기준 | [문서 가독성 표준](docs/GITHUB_DOCUMENTATION_STANDARD.md) | 모바일 가독성, 일반 텍스트 수식, 이론을 배워야 하는 이유 |
| 매 작업 운영 확인 기준 | [운영 확인 매트릭스](docs/OPERATING_CHECK_MATRIX.md) | 상시 확인과 작업별 추가 확인 항목 |
| 출처와 기술 주장 검토 | [출처 교차검증 기록부](docs/academy/SOURCE_REVIEW_REGISTER.md) | 표준·제조사 1차 자료·학술 근거 및 적용 한계 |
| 프로젝트 결정·기억 확인 | [프로젝트 기억 안내](memory/README.md) · [현재 상태](memory/PROJECT_STATE.md) | 결정, 실험, 실패, 현재 검증된 상태 |
| 자동 검사와 회귀 테스트 확인 | [평가·테스트 안내](evals/README.md) | 저장소 계약, C/호스트 테스트, 회귀 평가 |
| 연구소의 반복 개선 방식 이해 | [반복 개선 프로토콜](docs/RECURSIVE_IMPROVEMENT.md) | 읽기부터 구현·검증·메타 검토까지의 절차 |

## 2. 저장소 지도 — 어떤 자료가 어디에 있나?

| 경로 | 역할 | 주요 링크 |
|---|---|---|
| `README.md` | 연구소 통합 시작 페이지 | 현재 문서 |
| `docs/` | 공통 아키텍처, 규칙, 운영, 연구, 의사결정, 실험 | [docs 전체](docs/) |
| `docs/academy/` | 전자·전력·모터·펌웨어 통합 강의 00~19장 | [강의 목차](docs/academy/README.md) |
| `docs/decisions/` | 설계 선택과 변경의 근거·결정 기록 | [결정 기록 폴더](docs/decisions/) |
| `docs/experiments/` | 실행한 실험, 테스트 결과, 실패와 재현 절차 | [실험 기록 폴더](docs/experiments/) |
| `memory/` | 검토된 프로젝트 상태와 누적 지식 | [기억 안내](memory/README.md) |
| `projects/001-stm32g0b1-sensor-io/` | AEL-001 MCU 센서·입출력 제어기 | [AEL-001](projects/001-stm32g0b1-sensor-io/README.md) |
| `projects/002-modular-servo-drive/` | AEL-002 모듈형 서보 드라이브 | [AEL-002](projects/002-modular-servo-drive/README.md) |
| `projects/002-modular-servo-drive/firmware/include/` | 펌웨어 공개 인터페이스와 타입 | [헤더 폴더](projects/002-modular-servo-drive/firmware/include/) |
| `projects/002-modular-servo-drive/firmware/src/` | 이식 가능한 C 구현 | [소스 폴더](projects/002-modular-servo-drive/firmware/src/) |
| `projects/002-modular-servo-drive/firmware/tests/` | C 호스트 단위·통합 테스트 | [펌웨어 테스트](projects/002-modular-servo-drive/firmware/tests/) |
| `projects/002-modular-servo-drive/firmware/schema/` | 기계 판독 파라미터·출처 스키마 | [스키마 폴더](projects/002-modular-servo-drive/firmware/schema/) |
| `evals/` | 저장소 규약과 회귀 테스트 | [평가 안내](evals/README.md) |
| `scripts/` | 검증·자동화 스크립트 | [스크립트 폴더](scripts/) |
| `platforms/` | MCU 계열별 도구체인·플랫폼 프로파일 | [플랫폼 폴더](platforms/) |
| `.github/workflows/` | GitHub Actions 자동 검증 | [워크플로 폴더](.github/workflows/) |

폴더 링크는 GitHub에서 해당 디렉터리의 실제 파일 목록을 엽니다. 세부 산출물은 프로젝트 README의 링크와 각 폴더를 기준으로 탐색하세요.

## 3. 엔지니어링 아카데미 — 00~19장 학습 경로

| 순서 | 주제 | 강의 |
|---:|---|---|
| 00 | 학습 방법·안전·검증의 경계 | [00장](docs/academy/00-learning-and-safety.md) |
| 01 | 전기와 회로의 기초 | [01장](docs/academy/01-electricity-and-circuits.md) |
| 02 | 공학 수학·물리·SI 단위 | [02장](docs/academy/02-mathematics-and-physics-for-engineers.md) |
| 03 | RC/RL 회로와 과도응답 | [03장](docs/academy/03-rc-rl-transient-response.md) |
| 04 | 교류·삼상 전력·고조파 | [04장](docs/academy/04-ac-circuits-and-three-phase-power.md) |
| 05 | 자기장·전자기 유도·모터 원리 | [05장](docs/academy/05-magnetism-induction-and-motor-fundamentals.md) |
| 06 | 모터 전기·기계·열 모델 | [06장](docs/academy/06-motor-electrical-mechanical-and-thermal-models.md) |
| 07 | DC 링크·삼상 인버터 | [07장](docs/academy/07-dc-link-and-three-phase-inverter.md) |
| 08 | Clarke/Park 변환·PMSM FOC | [08장](docs/academy/08-clarke-park-pmsm-foc.md) |
| 09 | 엔코더·Hall·Resolver 피드백 | [09장](docs/academy/09-rotor-position-sensors-and-feedback.md) |
| 10 | MCU 타이밍·실시간 스케줄링 | [10장](docs/academy/10-mcu-real-time-timing-and-scheduling.md) |
| 11 | 임베디드 C·견고한 펌웨어 | [11장](docs/academy/11-embedded-c-architecture-and-robust-firmware.md) |
| 12 | 임베디드 통신·진단 | [12장](docs/academy/12-embedded-communications-and-diagnostics.md) |
| 13 | 시스템 통합·검증 아키텍처 | [13장](docs/academy/13-system-integration-and-verification-architecture.md) |
| 14 | 전력 반도체·게이트 드라이버 | [14장](docs/academy/14-power-semiconductors-and-gate-driver-architecture.md) |
| 15 | 전류 센싱·아날로그 프런트엔드 | [15장](docs/academy/15-current-sensing-and-analog-front-end.md) |
| 16 | PMSM FOC 전류 루프 설계·튜닝 | [16장](docs/academy/16-pmsm-foc-current-loop-design-and-tuning.md) |
| 17 | 속도·위치 루프·모션 레퍼런스 | [17장](docs/academy/17-servo-speed-position-loops-and-motion-reference.md) |
| 18 | 모터·부하 파라미터 식별·커미셔닝 | [18장](docs/academy/18-motor-load-parameter-identification-and-commissioning.md) |
| 19 | 파라미터 저장·무결성·롤백 검증 | [19장](docs/academy/19-parameter-store-schema-integrity-and-rollback-verification.md) |

강의의 기술 품질은 [강의 검토 체크리스트](docs/academy/LESSON_REVIEW_CHECKLIST.md)로 확인하고, 외부 근거는 [출처 기록부](docs/academy/SOURCE_REVIEW_REGISTER.md)에서 추적합니다. 전체 한국어화 진행 상태는 [언어 감사표](docs/LANGUAGE_AUDIT.md)에서 확인합니다. ADC 보충 학습은 [aperture·aliasing·측정 시각 경계 노트](docs/academy/ADC_LESSON_02_APERTURE_ALIASING_AND_SPECTRAL_BOUNDARIES.md)에서 이어집니다.

## 4. 프로젝트 현황과 설계 산출물

### AEL-001 — STM32G0B1 센서·입출력 제어기
- 목표: 센서, 직렬 통신, GPIO 실험을 위한 범용 저전압 제어기.
- MCU 후보: STM32G0B1CET6, LQFP48. 핀맵·전원·보호 설계는 근거 확인이 필요한 예비 상태.
- [프로젝트 설명과 예정 산출물](projects/001-stm32g0b1-sensor-io/README.md)

### AEL-002 — iX7 스타일 모듈형 산업용 서보 드라이브
- 제품 입력 요구: **3상 380 VAC 및 단상 220 VAC**. 입력별 전력 모듈과 공통 DC 링크/인버터/제어 플랫폼을 우선 검토합니다.
- 24–48 VDC BOOSTXL은 저전압 FOC·센싱·펌웨어 평가 플랫폼일 뿐 제품 AC 입력이 아닙니다.
- 현재 산출물에는 CTRL-01 MCU 전원·리셋·디커플링/JTAG, CTRL-02 PWM/Trip, CTRL-03 Current/Voltage AFE의 **네이티브 KiCad 3개 계층형 시트**가 포함됩니다. KiCad 9.0.8 netlist는 3개 시트·59개 부품·141개 net을 확인했습니다. 현재 exact-head Push artifact(2026-12-07, SHA 2b550f8a…, run 47725056031)는 KiCad 9.0.8 DRC 위반 0건, 미연결 패드 40개, footprint 오류 0건입니다. ERC는 오류 8개/경고 130개입니다. C11 disposable-copy에서 원본 board/library SHA-256은 보존됐고 FootprintNeedsUpdate=false가 확인됐습니다. Push run은 MNA compare job이 마지막 조회 시 진행 중이었고, exact-head PR run 47725061618은 성공했습니다. PCB는 배치 전용이며 구리 배선·스택업·제작 승인이 아닙니다. PWR-01/02는 문서·모델 기반 설계 단계입니다.
- CTRL-03 ADC 모델: [ADC settling / resistor-ratio corner 분석](projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md) · CTRL-02 안전 차단: [ISO7741F fail-safe 계약](projects/002-modular-servo-drive/design/AEL-002_CTRL02_FAILSAFE_CONTRACT.md).
- 설계 문서: [시스템·AC 입력 전력단 아키텍처](projects/002-modular-servo-drive/design/AEL-002_SYSTEM_AND_AC_FRONT_END_ARCHITECTURE.md), [저전압 제어 보드 예비 설계](projects/002-modular-servo-drive/design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md), [입력 모듈 경계 ADR](projects/002-modular-servo-drive/design/ADR-002-001-INPUT-MODULE-BOUNDARY.md).
- 기존 펌웨어에는 듀얼 슬롯 파라미터 저장과 62바이트 canonical payload v1 코덱·호스트 테스트가 있습니다. 이것은 하드웨어 설계 완료를 뜻하지 않습니다.
- EVB 분석: [BOOSTXL 인터페이스·시험 계획](projects/002-modular-servo-drive/BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md), [SENS007 회로 감사](projects/002-modular-servo-drive/SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md).
- [AEL-002 상세 README](projects/002-modular-servo-drive/README.md)
- 추가 설계 기준: [CTRL-02/03](projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md), [PWR-01](projects/002-modular-servo-drive/design/AEL-002_PWR-01_1P220_BOOST_PFC_STUDY.md), [PWR-02](projects/002-modular-servo-drive/design/AEL-002_PWR-02_3P380_AFE_STUDY.md).
- Academy 절별 추적성: [00–07](docs/academy/AEL-002_TRACEABILITY_CH00_07.md), [08–19](docs/academy/AEL-002_TRACEABILITY_CH08_19.md).

## 5. 설계 근거와 검증 자료

- [시스템 아키텍처](docs/ARCHITECTURE.md) — 구성 요소와 책임 분리
- [공학 설계 규칙](docs/ENGINEERING_RULES.md) — 설계·검토·검증 기본 규칙
- [반복 개선 프로토콜](docs/RECURSIVE_IMPROVEMENT.md) — 근거 기반 작업 사이클
- [연구 노트](docs/RESEARCH_NOTES.md) — 에이전트·도구·평가 방식 조사
- [출처 교차검증 기록부](docs/academy/SOURCE_REVIEW_REGISTER.md) — 표준과 제조사 자료
- [강의 품질 체크리스트](docs/academy/LESSON_REVIEW_CHECKLIST.md) — 교육·수식·단위·출처·한국어 품질
- [프로젝트 상태](memory/PROJECT_STATE.md) — 최신으로 확인된 상태와 미해결 사항
- [실험 기록](docs/experiments/) · [설계 결정 기록](docs/decisions/)

## 6. 자동 검증과 현재 상태 확인

GitHub의 **Actions** 탭에서 Push/PR 워크플로 결과를 확인할 수 있습니다. 각 CI 결과는 실행된 정확한 커밋 SHA에 대해서만 유효합니다. 새 커밋이 만들어지면 이전 SHA의 성공 결과를 새 버전의 성공으로 간주하지 않습니다.

- [최근 워크플로 실행](https://github.com/u-lec-sam/ai-electronics-lab/actions)
- [열린 Pull Request](https://github.com/u-lec-sam/ai-electronics-lab/pulls)
- [저장소 이슈](https://github.com/u-lec-sam/ai-electronics-lab/issues)

CI 통과는 실행된 자동 검사만 통과했다는 뜻입니다. KiCad 네이티브 회로도·PCB가 없거나 도구 실행이 건너뛰어진 경우 ERC/DRC 통과를 주장하지 않습니다.

## 7. 안전·증거·공개 저장소 원칙

- **NO STACK / NO POWER:** 현재 AEL-002 지침에 따라 실물 보드 결합, 전원 인가, 모터 구동, 물리적 플래시 기록 및 HIL을 수행하지 않습니다.
- 문서·회로·PCB 설계, 펌웨어, 정적 분석, 호스트 테스트, SIL/시뮬레이션은 안전한 범위에서 계속합니다.
- 증거 등급은 `DATASHEET_NOMINAL`(제조사 명목값), `MODEL_DERIVED`(모델 계산값), `SIMULATED`(시뮬레이션), `MEASURED`(추적 가능한 실제 측정값)로 엄격히 구분합니다.
- 사용자의 로컬 장치에 접근했다고 주장하지 않습니다. 실제 측정이 필요한 값은 임의로 채우지 않습니다.
- 공개 저장소이므로 비밀키·토큰·개인정보·재배포 권한이 없는 자료를 커밋하지 않습니다.

## 8. 연구소 운영과 참여 방법

1. [원버튼 운영 루프](docs/ONE_BUTTON_OPERATOR_LOOP.md)에서 활성 작업과 완료 기준을 확인합니다.
2. 기술 질문은 해당 강의·프로젝트 문서와 출처 기록부를 함께 확인합니다.
3. 설계 변경은 근거·영향·시험을 기록하고 CI를 실행합니다.
4. 실질적인 작업 보고에는 현재 검증 결과와 다음 작업 실행 경로를 제공합니다.

**현재 기본 언어는 한국어입니다.** 영문 자료가 필요한 경우에도 한국어 해설과 설계 적용 범위를 함께 제공합니다.


## AEL-002 native KiCad checkpoint

The low-voltage controller board now has an initial native KiCad symbol, schematic placement and PCB placement checkpoint. See [CAD audit and connector contracts](projects/002-modular-servo-drive/hardware/F280039C_PZ_CAD_AUDIT.md). This is preliminary and explicitly not a complete wired design or fabrication release; no nets or routing are claimed. **NO STACK / NO POWER**.


## AEL-002 KiCad checkpoint — ERC/DRC baseline 2026-11-29

Historical checkpoint only — KiCad 9 CLI on CAD baseline SHA 28bc565f45d69e7be2af149170f0a874a03244c4: schematic ERC **0 errors / 0 warnings**; PCB DRC **0 violations / 0 unconnected pads / 0 footprint errors**. That early snapshot covered only MCU symbol/placement and is superseded by the later hierarchical CTRL-01/02/03 native capture and its nonzero staged ERC. The ERC-neutral symbol uses passive pin types; its zero findings do not prove electrical correctness. See the [CAD audit](projects/002-modular-servo-drive/hardware/F280039C_PZ_CAD_AUDIT.md) and [CI report artifact](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46270289018/artifacts/15313813228). **NO STACK / NO POWER**.


## AEL-002 electrical pin and connector design update — 2026-11-30

The F280039C PZ 100-pin electrical-type audit and revised peripheral mux allocation are documented in projects/002-modular-servo-drive/hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv. Current candidate: eQEP1 GPIO6/7/9 (PZ97/84/90), MCAN GPIO60/61 (PZ44/91); GPIO50/51 are a conflicting alternate MCAN/eQEP mux pair. Power/reset/boot/JTAG/cJTAG design basis and TBD external connector contracts are documented in the AEL-002 hardware directory. At the 2026-11-30 snapshot, these were not yet wired in the native schematic. The later root project now links CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE; see the 2026-12-07 native capture status below. PCB remains placement-only with no copper. NO STACK / NO POWER.


## AEL-002 exact-head CI correction checkpoint — 2026-12-07

- The tracked C11 pad-angle correction is confirmed by the exact KiCad artifact on SHA `5990230b6925f4bf32b029b8278b3170f4d97453`: DRC 0 violations / 40 unconnected pads / 0 footprint errors; C11 mismatch 0; `FootprintNeedsUpdate=false`; ERC 8 errors / 130 warnings.
- That SHA's Push run `47719914837` and PR run `47719919303` both failed due two C11 regression-test defects and an experiment guard that still required the historical mismatch. PWR model and independent simulation jobs passed.
- Test/helper fixes are committed at `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`; its exact-head Push `47720810756` and PR `47720817876` were pending at the one-time lookup. No result transfers to the new SHA. **NO STACK / NO POWER**.


## AEL-002 current native capture status — 2026-12-07

- Root native schematic links CTRL-01 plus `CTRL-02_PWM_TRIP.kicad_sch` and `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`. KiCad 9.0.8 exact netlist evidence on SHA `5990230b6925f4bf32b029b8278b3170f4d97453`: 3 sheets / 59 components / 141 nets.
- CTRL-02 captures three ISO7741F DW-16 package-mapped symbol instances, 48/48 physical pins mapped; EN1/EN2 are tied LOW in their respective domains. This is not proof that external gate drivers are safe-off. Footprints remain blank.
- CTRL-03 captures 3 AMC1300B DWV-8, 4 OPA320 DBV-5 and 1 AMC1311B DWV-8 package-mapped instances, 52/52 physical pins mapped. Field and MCU returns remain separate; exact supply, reference, ADC and external contracts remain unresolved. Footprints remain blank.
- Exact KiCad artifact `16017515627`: DRC 0 violations / 40 unrouted pads / 0 footprint errors; C11 mismatch 0 and `FootprintNeedsUpdate=false`; hierarchical ERC 8 errors / 130 warnings (103 endpoint_off_grid, 24 global_label_dangling, 3 same_local_global_label).
- These are native functional candidate captures, not approved BOM/footprints, a completed electrical interface, clean ERC, fabrication release or hardware validation. **NO STACK / NO POWER**.


## AEL-002 exact-head KiCad verification — 2026-12-07

On candidate SHA 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7, exact Push run 47722301587 (#2522) and PR run 47722306531 (#2523) both passed, including KiCad 9.0.8. Both downloaded KiCad artifacts agree: 3 hierarchical sheets / 59 unique components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 violations / 40 unrouted pads / 0 footprint errors; C11 mismatch 0 and pcbnew FootprintNeedsUpdate=false. The eight ERC pins remain U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4 and U3VBUS.2. Warning classes remain 103 endpoint_off_grid, 24 global_label_dangling and 3 same_local_global_label. This is not a clean ERC or fabrication-ready PCB. Full evidence and artifact SHA-256 values: docs/experiments/2026-12-07-ael002-exact-head-kicad-3b79f9d.md. **NO STACK / NO POWER**.


### CTRL-03 ADC interface review (2026-12-07)

The current CTRL-03 analog-to-ADC path has a source-backed engineering review in projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md. The 100 Ω / 1 nF ADC placeholder has an ideal first-order pole of 1.592 MHz, which does not match the separate 100–200 kHz initial anti-alias assumption. The F28003x 75 ns sample-window minimum is conditional on source impedance ≤50 Ω; the current 100 Ω series placeholder does not meet that condition. No schematic values were changed. Bias, exact ADC channels, RC, acquisition window, shunt rating, VBUS divider and isolation interfaces remain TBD. **NO STACK / NO POWER**.

 
## Latest branch checkpoint — 2026-12-07

PR #3 is at ab9f77b38f8eb55abd5880f40f4ad0b0b469548f (Open/Draft/Unmerged, 1,619 ahead / 2 behind main); exact-head Push/PR run lookup returned no run IDs at one-time inspection. The immediately prior exact-head baseline 1957308ee8c53e9caed448506e397735879cda29 passed both workflows 9/9 and produced KiCad artifact 16019714710 (ZIP SHA-256 7d5663c551da6f1ae5ce102c78f1188e60374c9d8ab2f0812e2179135a975df6). PR #4 remains 6b62f195643299283d094d3685bbaa2dbac9d763 (Open/Draft/Unmerged, 28 ahead / 3 behind). The latest technical audit confirms ISO7741F EN1/EN2 both LOW, disabling both output banks (including reverse fault return) to Hi-Z when supplies are valid; system safe-off remains unverified. Official OPAx320 PSpice Rev.G SBOM437G download remains inaccessible, so no full transient or substitute model is claimed. NO-CHARGE. NO STACK / NO POWER.


## 2026-12-07 — post-closeout SHA and CI checkpoint

- Last complete dashboard/state/closeout/operator-loop checkpoint commit: 23f147754f63e9af81784bf227ae2f2b85ad42bb.
- At that exact SHA, Push run 47731555090 was pending and the exact PR-event lookup returned no run. Both were inspected once; no polling. The prior parent 1957308ee8c53e9caed448506e397735879cda29 had Push 47728950627 and PR 47728956804 success 9/9 each.
- Refresh the branch ref before doing any new work; this record is a checkpoint, not an instruction to assume the branch has not advanced.


## 2026-12-08 — live repository checkpoint
- main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3: `7d5b3b828a3bfc0a16cbca4daaafd3620b6c9ce0` (Open/Draft/Unmerged); PR #4: `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b` (Open/Draft/Unmerged). Eleven branch refs verified. No merge/rebase.
- Exact-head PR #3 Push `47990655098`: SUCCESS 9/9. PR `47990662933`: IN PROGRESS at one-time inspection, 8/9 jobs successful and `resistive-zero-event-mna-compare` still running. No polling.
- Exact-head PR #4 Push/PR `47985440667`/`47985447504`: SUCCESS 2/2 each. main Push `47047728894`: SUCCESS 2/2.
- Official TI-only retry still does not expose SPRUIW9C Rev.C ADC Chapter 16 body, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field rows. TRM OPEN / NOT SIGNED OFF. ADC settings remain TBD except candidate-only IA/IB/IC/VBUS mappings.
- New Korean Academy companion: `docs/academy/15A-adc-sampling-and-conversion-foundations.md`; general theory only, no MCU-specific setting is inferred.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.
