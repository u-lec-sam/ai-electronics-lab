# 저장소 전체 한국어화 감사표

**기준 정책:** [언어 및 문서화 정책](LANGUAGE_POLICY.md)  
**감사 기준:** 2026-11-29 작업 시작 시 PR 작업 브랜치 최종 검증 SHA `c5fa23a19a87472d7239937506455563f6818533`를 기준선으로 삼아 README 포털, LANGUAGE_POLICY, 기존 LANGUAGE_AUDIT, ONE_BUTTON_OPERATOR_LOOP, PROJECT_STATE, Chapters 00–19, SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST, AEL-001/AEL-002 README, 공통 운영 문서와 BOOSTXL/SENS007 문서를 재검토했다. Chapter 10·11·12·13·14·15·16은 1차 기술 교정 상태이며 완료가 아닌 부분으로 관리한다. Chapter 15의 션트 토폴로지·부담 전압·증폭기 오차/CMRR·ADC 정착·PWM 관측 창·보호 경로·INA240 EVM/데이터시트 조건은 아래 표와 출처 기록부를 참조한다. 새 최종 SHA의 Push/PR CI 및 README 링크 검증 결과는 프로젝트 상태와 PR #3 기록에서 확인한다.

**상태 정의**
- **완료:** 한국어 우선 설명을 검토하고 링크·기술 계약을 확인했다.
- **부분:** 한국어 설명은 있으나 영문 중심 절·표·주석 또는 문장 단위 교정이 남아 있다.
- **미착수:** 본문 전환을 아직 수행하지 않았다.

제목이 한국어이거나 도입부에 한국어 문단이 있다는 이유만으로 문서 전체를 완료 처리하지 않는다. 코드·수식·표준명 때문에 생기는 문자 비율도 완료 판정에 사용하지 않는다.

## 1. 아카데미 강의 00~19장

| 장 | 주제 | 상태 | 남은 작업 |
|---:|---|---|---|
| 00 | 학습·안전 | 부분 | 안전·검증 용어 병기와 전체 문장 검토 |
| 01 | 전기·회로 | 부분 | 전문 용어·기호·단위 표기 정리 |
| 02 | 수학·물리 | 부분 | 영문 기호·수식 설명과 본문 구분 |
| 03 | RC/RL 과도응답 | 부분 | 용어 일관성과 표·그림 설명 검토 |
| 04 | 교류·삼상 전력 | 부분 | 영문 약어·파형·표 설명 한국어화 |
| 05 | 자기·유도·모터 | 부분(수식 변환·1차 기술 검토) | 잔여 표·용어의 2차 한국어화, 독립 기술 검토 및 정확한 모터 SKU 자료 대조 |
| 06 | 모터 전기·기계·열 모델 | 부분(수식 변환·기술 1차 교차 검토) | 86개 표시/147개 인라인 수식 평문 변환, 17개 핵심 수식 카드, Ke/Kt 계수 정의, 다중 열 노드 한계 및 예제 재계산 반영. 잔여 표/용어 한국어화, 독립 검토 및 실제 모터 데이터시트 대조 필요 |
| 07 | DC 링크·삼상 인버터 | **부분(수식 평문 작성·1차 기술/수치 교차 검토)** | 26개 핵심 수식 읽기 카드, 단상 220 VAC/삼상 380 VAC 별도 유한 소스 R-L 정류 시간영역 등가 모델, 정류·DC 링크 예제(삼상 이상 포락선 모델 157 µF와 보수적 hold-up 상한 237 µF 구분), 2레벨 VSI, SPWM/SVPWM, deadtime, 손실, precharge/discharge, 회생·브레이크 검토를 반영했다. 잔여 표/용어 감사, 독립 전문가 리뷰, 정류 파형/실물 검증은 미완료 |
| 08 | Clarke/Park·PMSM FOC | 부분 | 좌표계·변환·부호 규약을 보존하며 교정 |
| 09 | 위치 센서·피드백 | 부분 | 센서·카운트·각도 용어와 표 한국어화 |
| 10 | MCU 시간 기반 주변장치·실시간 FOC 실행 | **부분(1차 기술 교정)** | PLL/clock tree·timer tick/overflow·capture/compare·QEP/eCAP·동기화/qualification·C28x/ePIE interrupt priority/nesting·latency/jitter·atomic snapshot·DMA ownership·PWM SOC/ADC aperture·timestamp angle prediction·WCET/response time·watchdog·F28003x Rev. E silicon advisory를 한국어 우선으로 교정했다. exact MCU/SDK/silicon revision/pin route/clock/ISR WCET 검증과 독립 리뷰는 미완료 |
| 11 | 임베디드 C·견고한 펌웨어 | **부분(1차 기술 교정)** | 정수 범위·signedness·UB·고정소수점·C 표준/ABI·메모리 모델·volatile/atomic·ISR/DMA 소유권·계층 구조·고장 래치·파라미터 검증·호스트 시험 절차를 한국어 우선으로 교정했다. 수식·단위·코드/API 심볼·SPSC 계약·PAR/FW 시험 ID·출처 링크를 보존했다. 잔여 표/도식 라벨과 용어 일관성, 독립 기술 검토 및 타깃별 ABI/atomic 확인은 미완료.
| 12 | 통신·진단 | **부분(1차 기술 교정)** | UART/RS-485·CAN/CAN FD 물리·링크 계층, 종단·bias, arbitration·bit timing·error confinement, wire schema/CRC, sequence·timestamp·timeout, command 권한·상태기계와 COM-01~COM-26 검증 절차를 한국어 우선으로 교정했다. CAN 부하 계산(62.4%), CAN 종단, ISO 11898-1:2024/11898-2:2026 판본, CRC 범위·escape 순서를 명확히 했다. 잔여 용어·표/도식 2차 검토, 독립 검토 및 실제 타깃 적용성 확인은 미완료 |
| 13 | 시스템 통합·검증 | 부분(1차 기술 교정) | 요구사항·추적성·V&V·타이밍·인터페이스·고장 경로·시험 기록 설명과 표/도식의 한국어를 보강했다. 잔여 영문 설명·시험 행렬·그림 라벨의 2차 검토 필요 |
| 14 | 전력 반도체·게이트 드라이버 | **부분(1차 기술 교정)** | Si MOSFET/e-mode GaN/IGBT 비교, gate charge·Miller, 루프 기생성분, 데드타임, 부트스트랩, UVLO/OCP/DESAT/soft turn-off, 손실·열 계산, 요구사항 서식과 GD-01~15 검증 행렬의 설명·표를 한국어 우선으로 교정했다. 전압 의존 Cgd, 턴온/턴오프 전류 경로, 데드타임 지연 중복, 도통 구간 평균/RMS와 손실 포함 범위를 기술적으로 명확히 했다. TI/Infineon 등 공식 출처의 적용 범위를 보강했다. 잔여 혼합 용어·독립 기술 검토 및 정확한 타깃 부품 검증은 미완료 |
| 15 | 전류 측정·아날로그 프런트엔드 | **부분(1차 기술 교정)** | 저측/상 직렬/DC 링크/절연형 측정 토폴로지와 관측 창, 션트 부담 전압·손실·TCR·Kelvin 배선, amplifier CMRR/CMTI·이득·오프셋·대역폭·회복, anti-alias RC·ADC S+H 정착/킥백, PWM aperture·유효 표본 창, 보정·불확도·비교기 고속 OCP와 CS-01~CS-16 행렬을 한국어 우선으로 교정했다. INA240 SBOS662C 데이터시트 수치와 BOOSTXL EVM의 약 2 µs 과도 설명/9.6 µs 데이터시트 settling metric을 서로 다른 조건으로 구분했다. 독립 검토, 정확한 AEL-002 부품·ADC·PWM 타이밍 적용성 검증과 잔여 용어·도식 검토는 미완료 |
| 16 | FOC 전류 루프 | **부분(1차 교정 + 2차 교차 검토)** | d/q 부호·PI 이산화·SVPWM 포화·anti-windup에 더해 ZOH, sample-to-actuation delay, cascade bandwidth separation, deadtime/device-drop/minimum-pulse 보상, current-reference peak/RMS/slew/thermal limits, 3-inline/2-shunt/single-shunt observability, ADC validity/DMA ownership, BOOSTXL/SENS007 OCP·enable 경로를 보강했다. FOC-IL-001~012와 FI16-01~25를 유지/확장했다. 독립 검토와 실제 타깃 ADC/PWM/driver 설정 검증은 미완료 |
| 17 | 속도·위치 루프 | 부분 | 제어 구조·한계·궤적 설명 정리 |
| 18 | 파라미터 식별·커미셔닝 | 부분 | 식별법·증거 등급·시험 절차 한국어화 |
| 19 | 파라미터 저장·무결성·롤백 | 완료(이번 개정) | 후속 수정 시 동일 기술 계약 유지 |

## 2. 진입·공통 운영 문서

| 문서 | 상태 | 남은 작업 |
|---|---|---|
| `README.md` | 완료(포털 개편) | 새 문서 추가 시 포털 링크 동기화 |
| `docs/LANGUAGE_POLICY.md` | 완료 | 새 문서와 수정 문서에 지속 적용 |
| `docs/ONE_BUTTON_OPERATOR_LOOP.md` | 부분 | 작업 운영 규칙은 한국어, 과거 기록/잔여 표현 교정 |
| `docs/ARCHITECTURE.md` | 완료(이번 개정) | 신규 아키텍처 변경 시 한국어 갱신 |
| `docs/ENGINEERING_RULES.md` | 완료(이번 개정) | 규칙 변경 시 한국어 갱신 |
| `docs/RECURSIVE_IMPROVEMENT.md` | 완료(이번 개정) | 운영 절차 변경 시 한국어 갱신 |
| `docs/RESEARCH_NOTES.md` | 완료(이번 개정) | 새 연구 추가 시 한국어 요약·한계 기록 |
| `docs/academy/README.md` | 부분 | 목차와 언어 원칙 보강, 학습 안내 전체 검토 |
| `docs/academy/SOURCE_REVIEW_REGISTER.md` | 부분 | 안내문 한국어화, 출처별 설명 전수 검토 |
| `docs/academy/LESSON_REVIEW_CHECKLIST.md` | 부분 | 한국어 품질 항목 추가, 기존 항목 설명 교정 |
| `memory/README.md` | 완료(이번 개정) | 기억 구조 변경 시 한국어 갱신 |
| `memory/PROJECT_STATE.md` | 부분 | 과거 기록은 추적성 보존, 최신 상태·요약 한국어 관리 |
| `evals/README.md` | 완료(이번 개정) | 평가 항목 변경 시 한국어 갱신 |

## 3. 프로젝트·보조 자료

| 문서/영역 | 상태 | 남은 작업 |
|---|---|---|
| AEL-001 README | 완료(이번 개정) | 신규 기능·실제 검증 상태 변경 시 한국어 갱신 |
| AEL-002 README | 완료(이번 개정) | 요구사항·후속 설계 변경 시 한국어 갱신 |
| AEL-002 BOOSTXL 인터페이스·시험 계획 | **부분(1차 기술 감사 + Chapter 16 교차 검토)** | 기존 3 INA240 inline-current channel, PWM interface 및 OCP/enable 문서 사실을 Chapter 16의 sample observability, ADC timing, current-reference and trip path와 대조했다. 실제 simultaneous SOC/DMA route, sample aperture, current calibration 및 driver response는 미확정이다. 잔여 본문 한국어화와 independent hardware/software review 필요 |
| AEL-002 SENS007 점퍼 감사 | **부분(1차 기술 감사 + Chapter 16 교차 검토)** | 기존 GPIO23/enable/OCP/TMP302·전원 점퍼 추적을 Chapter 16의 hardware trip/re-arm 요구와 대조했다. OCP는 조합형 PWM-buffer inhibit이며 MCU latch/status 또는 direct gate-driver shutdown으로 입증되지 않는다. R79 유지, host disable 및 명시적 재무장 요구를 반영했다. 잔여 본문 한국어화와 실제 sample revision·pin-1·점퍼·ground 확인은 미완료 |
| AEL-002 펌웨어 C·JSON 스키마 | 혼합/기계 판독 | 기계 식별자는 영어 유지, 주석·사용 설명 한국어 우선 |
| `docs/decisions/` | 순차 검토 | 결정 근거·영향·승인 상태를 보존하며 한국어 요약 |
| `docs/experiments/` | 순차 검토 | 원시 로그 보존, 목적·결과·한계 한국어화 |
| `platforms/`, `scripts/`, `.github/workflows/` | 순차 검토 | 코드·CI 식별자 보존, 사용자 안내·주석 한국어화 |

## 4. 전체 전환 순서

1. 저장소 첫 화면 포털과 모든 핵심 문서 링크 유지
2. Chapter 19 전체 한국어 개정 및 저장소/코덱 테스트 계약 보존
3. AEL-002·AEL-001 README와 보조 설계 문서
4. Chapter 10~18 중 영문 밀도가 높은 절부터 전문 검토(10장·11장·12장·13장·14장·15장·16장 1차 기술 교정, 전체 완료 아님)
5. Chapter 00~09의 용어·표·그림·연습문제 검토
6. 아키텍처·공학 규칙·반복 개선·연구·기억·평가 문서
7. 결정·실험 기록과 코드 주석·자동화 안내

## 5. 완료 승인 체크리스트

- [ ] 설명은 한국어가 기본이며 전문 용어 첫 등장에 영어 병기
- [ ] 표준·데이터시트·API·코드·JSON 키·파일 경로는 공식 원문 유지
- [ ] 수식·단위·부호·좌표계·바이트 오프셋·CRC·알고리즘 의미 불변
- [ ] 내부 링크·목차·상호 참조 유효
- [ ] 기존 테스트를 삭제하거나 약화하지 않음
- [ ] 문서 변경 뒤 정확한 HEAD의 Push/PR CI 확인
- [ ] 미확인·미번역 구간을 완료로 과장하지 않음


**2026-11-29 Chapter 16 교차 검토 추가:** Chapter 16의 1차 한국어 교정 이후 Chapter 10/15, BOOSTXL/SENS007와 재대조했다. ZOH 위상, 전류 지령 peak/RMS/열 제한, deadtime 전압 오차 부호, 토폴로지별 current observability, ADC/DMA sample validity, 조합형 OCP inhibit와 재무장 한계를 추가했다. Chapter 16 상태는 **부분**이며 독립 검토와 정확한 MCU/SDK/ADC/PWM/driver 설정 검증이 남아 있다.


**최종 검증 체크포인트(2026-11-29):** PR #3 작업 브랜치 SHA `c5fa23a19a87472d7239937506455563f6818533`에서 Push CI #716과 PR CI #717이 모두 성공했다. 주요 README 8개 파일의 Markdown 링크 117개를 검사해 깨진 로컬 링크 0개를 확인했다. Chapter 16은 독립 기술 검토와 잔여 한국어 우선 감사가 남아 있어 **부분**이다.


**2026-11-29 Chapter 16 지연 모델 추가 감사:** Td의 시작·끝 이벤트, 겹치는 DMA/CPU 구간, AFE/센서 필터의 주파수 의존 군지연, PWM shadow-load 대기와 ZOH의 중복 계상을 한국어로 명시했다. 전류 루프/속도 루프의 5~10배 분리는 전류 루프가 더 빠르다는 방향을 분명히 하고 초기 휴리스틱으로 한정했다. Chapter 16은 여전히 **부분**이며, 독립 기술 검토·잔여 표/그림의 문장 단위 언어 감사·실제 타깃 설정 근거 확인이 남아 있다. 실제 측정·타깃 빌드·SIL/HIL은 수행하지 않았다.


**최종 콘텐츠 검증 체크포인트(2026-11-29):** Chapter 16 지연 예산/표본 시점 개정 및 계약 회귀 테스트를 포함한 SHA a24661773673c24aa10d3f0eb10ded02dce0497b에서 Push CI #726과 PR CI #727이 모두 성공했다. 8개 README의 로컬 Markdown 링크 96개, 깨진 링크 0개. Chapter 16은 **부분**으로 유지하며 독립 기술 검토와 잔여 표·그림·실습 문장의 언어 감사가 남아 있다. KiCad ERC/DRC는 native design files가 없어 skipped이며, 실제 측정·타깃 빌드·SIL/HIL·물리 시험은 수행하지 않았다. **NO STACK / NO POWER**.


## 2026-11-29 — AEL-002 제품 입력 요구사항 정정

- 사용자 명시 요구에 따라 제품 목표를 iX7 스타일 모듈형 산업용 서보 드라이브로 정정: 3상 380 VAC 및 단상 220 VAC 입력을 모두 제품 요구사항으로 추적한다.
- 과거 24–48 VDC 단독 제품 입력/주전원 비포함 경계는 잘못된 프로젝트 프레이밍으로 교체한다. BOOSTXL-3PHGANINV의 24–48 VDC 경로는 저전압 FOC·센싱·펌웨어 평가 플랫폼일 뿐 최종 AC 입력 제품이 아니다.
- 단상 220 VAC와 3상 380 VAC의 정류·DC 링크·입력전류·리플·출력 디레이팅·PFC·프리차지·회생·절연·PE·EMC·열 요구를 분리한다. 단일 SKU 지원 여부와 입력별 전력 모듈/SKU 여부는 TBD로 유지한다.
- 220√2≈311 VDC 및 380√2≈537 V는 이상 피크 설명용이며 DC 링크 설계 정격이 아니다.
- Chapter 16 수식 표시는 raw LaTeX 구문을 노출하지 않도록 GitHub Markdown math delimiter($...$, $$...$$)와 핵심 식의 평문 풀이를 적용한다.
- 실제 AC 전력단 제작/측정/전원 인가 없음. **NO STACK / NO POWER**.


## 2026-11-29 — AEL-002 제품 설계 문서 전환

- 강의 문서 추가 중심에서 실제 제품 설계 산출물 중심으로 우선순위를 전환했다.
- 신규 한국어 설계 문서: 시스템·AC 입력 전력단 아키텍처, 저전압 제어 보드 예비 설계, 입력 모듈 경계 ADR.
- 수식은 Markdown math로 표시하고 바로 아래 한국어 평문으로 의미·단위·가정을 설명한다. 이상 피크 계산과 설계 정격을 구분한다.
- TI 공식 문서 제목·문서번호·부품명·API/핀 식별자는 원문 보존, 설계 판단과 적용 한계는 한국어로 기록한다.
- 네이티브 KiCad 파일이 아직 없으므로 회로도/PCB 완료 및 ERC/DRC 통과로 표시하지 않는다.


## AEL-002 native CAD status — 2026-11-29

The initial native KiCad files and 100-pin symbol/pad map have been added. This is a **partial capture**: MCU symbol and PCB placement only. Power/reset/boot/JTAG wiring, external connectors, nets, copper routing and final land-pattern approval remain incomplete. The provisional pad size is not a manufacturer-approved land pattern. KiCad ERC/DRC and exact-SHA Push/PR CI status must be reported separately; a job being skipped is not a pass. **NO STACK / NO POWER**.


## AEL-002 native KiCad status — 2026-11-29

Native files now exist: MCU-only schematic, U1-only PCB placement, 100-pin custom symbol, 100-pad provisional footprint and local library tables. KiCad 9 on exact baseline SHA 28bc565f45d69e7be2af149170f0a874a03244c4 reported ERC 0 errors/0 warnings and DRC 0 violations/0 unconnected pads/0 footprint errors; Push #838 and PR #839 both passed. This is a limited CAD parse/placement baseline only: pin electrical types are passive placeholders, no power/reset/boot/JTAG/I/O circuits are wired, and no nets or copper routing exist. The footprint is not a manufacturer-approved land pattern. **NO STACK / NO POWER**.


## AEL-002 pin electrical/mux audit update — 2026-11-30

SPRSP61C Rev. C pin attributes now have a separate 100-row audit CSV. Corrected candidate allocation: eQEP1 GPIO6/7/9 (PZ97/84/90); MCAN GPIO60/61 (PZ44/91). GPIO50/51 PZ9/10 can mux to MCAN but also eQEP1_A/B, so they are not used for both. cJTAG is supported using TMS/TCK. Power/reset design basis is documented but not yet captured as native wires/components. KiCad MCU-only schematic and U1-only PCB are not a complete controller board.


**2026-12-01 Chapter 06 검토:** 86개 표시 수식과 147개 인라인 수식을 일반 텍스트/Unicode로 변환하고 17개 핵심 수식 카드에 독음·기호/단위·조건·차원 검산·AEL-002 적용을 추가했다. TI TIDUF67, imperix TN111, MathWorks PMSM DQ0, Kollmorgen 기술 용어, NASA 다중 열 노드 모델과 교차 검토했다. PMSM 토크·관성·RMS·동손·열 예제를 재계산했다. Chapter 06은 수식/기술 1차 검토 상태이며 잔여 표·용어 한국어화와 독립 리뷰가 남아 있어 **부분**이다. 실제 모터 SKU·데이터시트·측정·열 시험은 확보/수행하지 않았다. **NO STACK / NO POWER**.


**2026-12-01 Chapter 07 1차 검토:** 단상 220 VAC와 삼상 380 VAC를 별도 iX7 입력 변형으로 유지하고, BOOSTXL-3PHGANINV 저전압 평가 경로는 분리했다. DC 링크/정류·VSI·SPWM/SVPWM·deadtime·손실·프리차지/방전·회생 식을 한국어 평문/Unicode로 작성하고 18개 읽기 카드에 독음·기호/단위·조건·차원 검산·AEL-002 적용을 포함했다. Chapter 07은 **부분**이며 잔여 언어 감사와 독립 검토가 남아 있다. 실물 전력 시험 없음. **NO STACK / NO POWER**.


## 2026-12-01 — Chapter 07 finite-source rectifier model language/technical audit
- Added Korean plain-text/Unicode state equations with Korean readings for a DC-side equivalent finite-source R-L rectifier model; each symbol and unit, assumptions, dimensions and AEL-002 boundary are explicit.
- Chapter 07 now has 22 formula reading cards. Raw LaTeX delimiters/commands remain absent in the chapter.
- New numerical model is clearly labelled first-order DC-side equivalent, not a phase-resolved six-diode commutation/overlap model. Diode RMS is symmetry-derived and diode peak is not a validated device stress.
- ESR/thermal examples use assumed 20 mΩ and 5 K/W only; PWM-frequency ripple, frequency-dependent ESR, hot spot and lifetime are not predicted.
- Preserve product input separation: iX7-style single-phase 220 VAC and three-phase 380 VAC variants; low-voltage 24–48 VDC evaluation candidate and BOOSTXL 12–60 VDC EVM remain separate. **NO STACK / NO POWER**.


## 2026-12-01 — Chapter 07 finite-source model audit
- The DC-side equivalent model adds finite line-pair R-L, two fixed diode drops and a constant-power DC load. Its assumptions and limitations are explicitly documented.
- 22 formula reading cards now include Korean readings, symbols/units, assumptions and dimensional checks. Raw LaTeX remains absent from the chapter.
- Push CI #1160 passed on SHA 498ef34b7123011bbafb434fdff7012cf1fe1167: 89 tests + KiCad success. PR CI was not found.
- Phase-resolved diode overlap/reverse recovery and PWM-band capacitor thermal analysis remain unverified. Chapter 07 remains partial; **NO STACK / NO POWER**.


- Added a separate continuous-current 6-pulse commutation-angle estimate, μ≈2.693° at the illustrative 0.50 mH/1.889 A case and μ≈3.808° at 1.00 mH. This is not applied as an exact capacitor-input overlap prediction.


- Added manufacturer-backed multi-frequency ESR loss, frequency-corrected ripple RMS and core-temperature-rise approximations. Nichicon CAT.8101H and Nippon Chemi-Con guidance show that ESR, frequency correction, thermal rise and life limits are series-specific.
- The current time-domain rectifier model still covers only low-frequency rectifier/load current; PWM-band ripple spectrum and actual capacitor thermal limits remain unverified pending exact capacitor-series data.


## 2026-12-01 — Chapter 07 phase-resolved rectifier / PWM capacitor spectrum audit
- Chapter 07 now has 31 Korean formula reading cards; raw LaTeX delimiters/commands remain absent.
- Added a separate phase-resolved six-diode continuous-DC-current model with per-phase source R/L, diode conduction transitions, 3-diode commutation overlap, RK4 current transfer and phase-current KCL regression.
- Cross-checked 0.50 mH overlap: simulation≈2.688°, continuous-current analytical estimate≈2.693°. Mean rectifier voltage simulation≈510.159 V vs analytical≈510.141 V under the stated R/L/Vf assumptions.
- Added an illustrative triangular reverse-recovery Qrr pulse sensitivity; it is not a device junction model and uses no selected diode part.
- Added center-aligned min/max-injection PWM switching-current model and selected FFT bins. Kolar-Round analytical PWM capacitor RMS≈2.925 A vs time-domain≈2.923 A for the specified illustrative operating point.
- Combined 2.6065 A low-frequency rectifier ripple and 2.9228 A PWM ripple to≈3.9175 A only under non-overlapping frequency bands and negligible cross-correlation. ESR(f,T), Kf, core temperature and lifetime remain symbolic because no exact capacitor series is selected.
- Chapter 07 remains **partial**: capacitor-input phase-resolved pulsed commutation and actual series-specific capacitor/diode validation remain open. No physical test. **NO STACK / NO POWER**.



## 2026-12-01 — Chapter 07 capacitor-input phase-resolved rectifier extension
- Added Korean-first explanation and plain-text/Unicode equations for phase voltages, line-pair source R/L, diode current transfer, DC-link capacitor energy state and bounded triangular Q_rr stress pulse.
- Model distinction is explicit: capacitor-input pulsed current vs DC-side equivalent R-L vs continuous-current DC-choke commutation model.
- New code/test identifiers are preserved exactly: `simulate_capacitor_input_rectifier`, `Q_rr`, `I_RRM`, `t_rr`, `evals/three_phase_cap_input.py`.
- External terms (commutation overlap, 3-diode conduction, reverse recovery, constant-power load) receive Korean explanations at first use. Raw LaTeX is not introduced in the new section.
- This language audit is provisional until full chapter language scan and exact-head CI complete. Chapter 07 remains partial. **NO STACK / NO POWER**.


## 2026-12-01 — Chapter 07 six-diode phase-current correction
- Corrected the previous 22-section description: evals/three_phase_cap_input.py remains a historical one-current, one-group-at-a-time hybrid and is not the full six-diode phase-current model.
- Added evals/three_phase_cap_input_six_diode.py with three phase-current states constrained by source KCL and six individually reported upper/lower diode branch currents. Both diode-group active sets may change in the same integration step.
- State-count language is physically constrained: three phase currents with zero-sum KCL have two independent electrical degrees of freedom; six diode currents are branch currents derived under diode direction/complementarity constraints.
- Added independently coded midpoint and RK4 integrators. Preliminary dt=0.50→0.25 µs comparison is within about 4.7% for key current/ripple metrics. This is not yet a PLECS or published waveform match, and Chapter 07 remains partial.
- Korean terminology, equations, model boundaries and distinction from DC-side equivalent and continuous-current DC-choke models are explicit. No raw LaTeX was added.


## 2026-12-01 — independent active-set reference and evidence labels
- Correctly distinguishes the production midpoint solver, same-equations RK4 integrator cross-check, independent active-set MNA formulation, and external PLECS/analytical validation.
- Records the 1.0 µs timestep convergence failure (17.68% DC-link ripple difference) and the refined 0.50 / 0.25 / 0.125 µs test that passed.
- Keeps the legacy one-group-at-a-time line-pair model labelled as a bounded approximation; it is not conflated with the six-diode phase-current model.
- Keeps constant-power capacitor-input pulse current distinct from continuous DC-choke current and its overlap assumptions.
- No claim of external PLECS execution, hardware measurement, selected diode or capacitor series, or Q_rr charge-control validation.

## 2026-12-01 — Chapter 07 Lian equivalent-resistive-load benchmark language audit

- Korean-first explanation distinguishes 등가 저항 부하(equivalent resistive load), 정전력 부하(constant-power load), 불연속 전도 모드(DCM), 도통 시작(γ), 도통 지속시간(η), 전류 소멸(current-zero event), and 60° 주기 고정점(periodic fixed point).
- Preserve exact paper title, DOI, Table I symbols, code identifiers, SI units and source link.
- Explain why two per-phase source impedances become a 2R_s / 2L_s conducting loop; include the on/off equations and their current sign convention in Korean.
- Do not call the reduced Lian DCM segment model the full six-diode active-set MNA reference or a PLECS/PSCAD reproduction.
- Keep the existing constant-power case and its 3-phase KCL / six diode branch-current constraints explicitly separate.

## 2026-12-01 — full-model load-law separation audit

- The full six-diode production solver and active-set reference expose `load_model` explicitly; `constant_power` remains the default and `equivalent_resistive` requires a positive `load_resistance_ohm`.
- Explain P_load=V_DC²/R_L and I_load=V_DC/R_L for the resistor; do not reuse P₀/V_DC from the constant-power case.
- Keep the reduced Lian DCM two-diode periodic reference separate from the full three-phase six-diode MNA solver. Their agreement has different evidence meanings.

## 2026-12-01 — Lian DCM harmonic plot terminology

- Distinguish complex current space-vector harmonic coefficients from phase-current peak/RMS values.
- Use “도표 디지타이징 근사값” for manually read Figure 10/11 bars; do not call them published tabulated data.
- State Figure 10 linear 0–14 A axis and Figure 11 logarithmic 0.01–400 V axis, plus explicit read uncertainty.
- Keep Table I exact values (γ, η, v_dc(γ)) separate from Figure 10/11 approximate harmonic reads and model-derived Fourier coefficients.

## 2026-12-01 — event-grid statistics and current-zero terminology

- For nonuniform event-grid samples, use time-weighted mean/RMS rather than sample-count averages.
- State the piecewise-linear segment formulas explicitly: mean integral Δt(a+b)/2; square integral Δt(a²+ab+b²)/3.
- Distinguish current-zero event timestamp interpolation from an actual device commutation measurement.
- Diagnostic transition hysteresis may change event/group counters only; it must not change electrical state integration.
- Keep Q_rr symbolic/stress-only; no reverse-recovery feedback is represented.


## 2026-12-02 — Chapter 07 Lian 30k terminology and evidence-state audit

- Korean-first labels remain distinct: 등가 저항 부하(equivalent resistive load), 정전력 부하(constant-power load), 불연속 전도 모드(DCM), 정류기 전류(rectifier current), 커패시터 전류(capacitor current), 상대 RMS 오차(relative RMS error), 미배선 패드(unrouted pads).
- Correct current matched-waveform description to 30,000 samples per 60-Hz line cycle. Keep the earlier 12,000-sample capacitor-current error 12.5281% as a historical failed candidate; it is not the current benchmark result.
- Exact Push run #1294 / 46777546941 on SHA 71e8be158f4ac432f2b0efda4b17956512bc795c: isolated Lian test passed with errors 0.09337% / 3.6123% / 4.74435%; limits remain 1% / 12% / 12%. KiCad netlist/ERC/DRC job passed with 43 matched pin/pad nets, ERC 0 violations, DRC 0 geometry violations and 37 explicitly expected unrouted pads.
- Overall Push run was Cancelled because scaffold did not finish within 30 minutes. Its repository-contract test failed on a stale expected value (15 rather than workflow's 30 minutes); update the expected value without removing the test. Do not label the full suite passed.
- PR-triggered CI for this exact SHA was not found and remains unverified. Korean language completeness and technical chapter completion remain partial; this CI closeout is not a chapter-completion claim.
- Preserve model scope: reduced two-diode Lian DCM reference versus full six-diode active-set MNA; no extrapolation to overlap/CCM/reverse recovery; Q_rr remains stress-only/no-feedback. **NO STACK / NO POWER**.


## 2026-12-02 — language-audit status and CI boundary

- This exact-head CI result does not mark Chapter 07 or the overall Korean-first language audit complete. Chapter status remains governed by the existing per-chapter technical and language review criteria.
- Push run #46788590952 on candidate SHA `4b248f6d550101f12405e1ed2648cddb82e7fc32`: Lian and KiCad jobs passed; scaffold was cancelled at its 30-minute limit during `test_qrr_is_stress_only_and_does_not_change_electrical_waveforms`. No full unittest summary; later C syntax, schema/provenance and host-test stages were skipped.
- Preserve exact identifiers, units, model boundaries and Korean explanations. Do not translate or alter code/API identifiers, equations' meaning, thresholds or engineering assumptions to make CI pass.
- The repeated Q_rr test runtime is a software-test diagnosis lead, not proof of a technical-model failure or chapter completion. **NO STACK / NO POWER**.
