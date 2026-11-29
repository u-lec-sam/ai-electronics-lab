# 원버튼 운영 루프 (One-Button Operator Loop)

**목표:** 사용자가 매번 작업을 계획하거나 저장소 파일을 직접 관리하지 않아도 되도록 합니다. 일상적인 사용자 조작은 **다음 작업 실행(Run next task)** 버튼 하나를 중심으로 설계합니다.

## 프로젝트 관련 모든 실질적 응답의 운영 계약

1. **먼저 스스로 계획한다.** 최신 GitHub 저장소와 프로젝트 상태를 읽고, 의존성·차단 요인·근거·프로젝트 목표를 바탕으로 가장 가치 있고 안전한 다음 작업을 선정합니다.
2. **현재 응답에서도 실제 작업을 한다.** 버튼 클릭을 안내하는 것만으로 현재 차례의 작업을 대신하지 않습니다.
3. **활성 다음 작업은 하나로 유지한다.** 우선순위가 바뀌면 이 문서를 갱신합니다. 작업에는 구체적인 범위, 선정 이유, 완료 기준 및 차단 요인이 있어야 합니다.
4. **다음 동작을 클릭 가능하게 만든다.** 실질적인 진행 보고의 맨 아래에 **다음 작업 실행** 버튼을 제공합니다. 버튼은 현재 대화에 후속 사용자 메시지를 제출합니다.
5. **지속 실행을 과장하지 않는다.** 버튼은 백그라운드 데몬이 아닙니다. 사용자가 눌렀을 때만 실행되며, 실행할 때마다 GitHub 최신 상태를 다시 확인합니다.
6. **같은 설정을 반복해서 요구하지 않는다.** 연결된 도구로 가져올 수 있는 저장소 주소, 파일 내용, 명령어, 테스트 출력을 사용자에게 붙여 넣으라고 하지 않습니다.
7. **차단 질문은 최대 하나만 한다.** 물리적 작업, 필수 요구사항 누락 또는 중대한 안전·비용·보안 결정으로 안전한 진행이 막힐 때만 질문합니다.
8. **간결하고 검증 가능하게 보고한다.** 변경 사항, 확인된 결과, 미확인 항목, 다음 작업을 구분합니다.
9. **한국어를 기본 언어로 사용한다.** 설명·강의·설계 판단·작업 지시·테스트 보고는 한국어 우선이며, 전문 용어와 약어는 최초 등장 시 영어를 병기합니다. 공식 식별자와 원문 인용은 보존합니다. 세부 규칙은 docs/LANGUAGE_POLICY.md를 따릅니다.

## 자율 실행의 경계

- 사용자는 통상적이고 되돌릴 수 있는 저장소 작업을 자율적으로 수행하는 것을 선호합니다. 단, 이 선호가 새로운 플랫폼 권한을 부여하지는 않습니다.
- 사용자의 로컬 장치·컴퓨터·파일시스템·브라우저 프로필 또는 연결 도구 외부의 비공개 계정에 접근하지 않습니다.
- 비용을 발생시키거나, 민감한 정보를 공개하거나, 자격 증명을 노출하거나, 계정 권한을 변경하거나, 중대한 물리·전기 안전 결정을 내리기 전에는 적절한 승인과 보호 절차가 필요합니다.
- 백그라운드 실행을 주장하지 않습니다. GitHub Actions는 설정된 결정론적 워크플로만 실행합니다.
- **NO STACK / NO POWER:** 물리적 보드 결합·전원 인가·모터 구동·물리적 플래시 기록·HIL을 하지 않습니다. 문서·회로·PCB·펌웨어 설계, 호스트 테스트, SIL/시뮬레이션은 안전한 범위에서 계속합니다.

## 활성 다음 작업

### AEL-002 — 220/380 VAC 입력 아키텍처 요구사항 정정 및 추적

**범위:** 사용자 제품 요구를 3상 380 VAC 및 단상 220 VAC 입력으로 정정한다. AEL-002 README/PROJECT_STATE/설계 요구사항/회귀 계약에서 이전 24–48 VDC 제품 입력 프레이밍을 제거하고, BOOSTXL 24–48 VDC는 저전압 제어 평가 플랫폼으로 분리한다. 단일 SKU 대 입력별 모듈/SKU, 정류/PFC, DC-link, inrush/precharge, 단상 derating, 결상, 회생, 방전, 절연/PE/EMC/열/보호를 비교한다. 이후 Chapter 16 독립 기술 검토를 이어간다. ZOH와 PWM update delay, cascade bandwidth separation, deadtime/device-drop/minimum-pulse voltage compensation, phase peak/RMS·slew·thermal current-reference limits, 3-inline/2-shunt/single-DC-link current observability, ADC aperture/sample validity/DMA ownership, SENS007 comparator/OCP/enable/Trip Zone/re-arm 경로를 검토한다.

**완료 기준:** 3상 380 VAC/단상 220 VAC 요구사항이 README·PROJECT_STATE·요구사항 표·계약 테스트에 일관되게 반영되고, 24–48 VDC가 저전압 평가 플랫폼으로만 표현된다. 정류 후 이상 피크 계산은 설계 정격과 분리한다. 수식은 GitHub에서 렌더링되는 Markdown math로 쓰고 핵심 결과에는 평문 풀이를 병기한다. 기존 테스트를 삭제·약화하지 않는다. SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST, LANGUAGE_AUDIT, PROJECT_STATE 및 이 큐를 실제 상태로 갱신한다. README 링크를 검사하고 최종 정확한 SHA의 Push/PR CI를 확인한다.

**차단/안전 경계:** AEL-002 motor/MCU/SDK/current sensor/ADC/PWM/deadtime/current limit/PI gain/bandwidth/PM/GM은 TBD / NOT MEASURED다. 타깃 빌드, 측정, SIL/HIL 또는 물리 보호 시험을 수행했다고 주장하지 않는다. **NO STACK / NO POWER** 유지. PR #3은 Draft/Open으로 유지하고 병합하지 않는다.

**최신 진행 기록(2026-11-29, Chapter 16):**
- 작업 시작 시 PR #3 작업 브랜치 HEAD `5a69cf3b023d28cc6fc41b26e22c046b1b52beab`, PR(open/draft/unmerged), Push CI #712 및 PR CI #713 성공을 확인했다.
- Chapter 16의 기존 1차 한국어 교정을 Chapter 10 PWM/ADC event timing, Chapter 15 analog/current-sample validity, BOOSTXL 3x INA240 inline channels, SENS007 OCP/enable schematic path와 교차 검토했다.
- ZOH 주파수 응답과 이중 지연 계상 방지, deadtime/device-drop/minimum-pulse voltage error compensation, phase peak/RMS·slew·thermal envelope, 3-inline/2-shunt/single-DC-link observability, ADC timestamp/age/DMA ownership 및 fault-trip/re-arm 경계를 추가했다.
- SENS007 comparator→U16→U12→U4 OE는 조합형 PWM-buffer inhibit이며 MCU-visible latch, direct gate-driver shutdown 또는 STO로 입증되지 않는다고 명시했다. Comparator deassert 시 host enable이 유지되면 재활성화될 수 있으므로 host disable 및 감독 재무장을 요구했다.
- FOC-IL-009~012와 FI16-21~25를 추가하고 기존 식별자·시험을 유지했다. Chapter 16 한국어 계약 회귀 테스트를 추가했다.
- Chapter 16, SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST, LANGUAGE_AUDIT, PROJECT_STATE 및 BOOSTXL/SENS007/AEL-002 README 교차 참조를 갱신했다. 기존 테스트는 삭제·약화하지 않았다.
- 문서/계산/정적 계약만 검토했다. Host/SIL 실행, target build, Bode/ADC timing capture, current reconstruction measurement, OCP/OT injection, board inspection, stacking, power-up, motor test 및 HIL은 수행하지 않았다. **NO STACK / NO POWER** 유지.
- 최종 검증: SHA `c5fa23a19a87472d7239937506455563f6818533`에서 Push CI #716과 PR CI #717 성공. README 8개 파일/117 링크/깨진 로컬 링크 0개. Chapter 16은 독립 검토 전까지 부분 상태다. PR #3은 Open/Draft/Unmerged 유지한다.

**최신 진행 기록(2026-11-29, BOOSTXL/SENS007):**
- BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md와 SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md 전체를 TI 공식 guide·schematic·assembly·LaunchPad schematic·SDK release notes·정확한 component datasheet에 대조했다.
- SPRUJ26A Rev. A/SDK 5.02의 F280039C+BOOSTXL pairing을 확인하고, SDK 6.00.00.00 feature list에서 F280039C가 Universal Motor Control SysConfig Lab named list에 없다는 현재 경계를 추가했다. 이는 6.00에서의 exact project support가 미확인이라는 뜻이며, removal/total incompatibility 증거로 과장하지 않았다.
- SENS007 J2/J4-11 nEn_uC→LaunchPad Site-1 GPIO23, GPIO22 pin12, DIR pin19→GPIO5_BP, OT pin33→GPIO48을 정정·확정했다. nEnable은 U12 output→U4 OE의 내부 신호다.
- U16 SN74LVC1G332는 3-input OR, U12 SN74LVC1G32는 2-input OR, U4 SN74AVC8T245 buffer임을 datasheet로 확인했다. TMP302BQDRLRQ1 source를 정확한 TMP302-Q1 SLOS889C Rev. C로 정정했다.
- EVM 3.5-A SDK table, 7-A RMS product-page claim, 12-A OCP/1-A hysteresis를 서로 다른 vendor evidence로 분리했다. J5/J6, JP1/JP2A/JP2B/JP4–JP7/J101, GND/PGND/USB/earth의 실제 sample state는 미확인이다.
- OCP는 comparator→U16→IComp→U12→nEnable→U4 OE의 combinational inhibit이며 MCU-visible latch로 입증되지 않았다. R79는 OCP path 0-Ω link이므로 제거/우회 금지. TMP302 hysteresis는 MCU software latch가 아니다.
- 두 문서에 한국어 요약과 한국어 heading을 추가했고, SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST(R), LANGUAGE_AUDIT, PROJECT_STATE를 갱신했다. BOOSTXL/SENS007 documentary contract test를 추가했으며 기존 테스트는 삭제/약화하지 않았다.
- 실제 보드 pin-1/revision/jumper population/ground path/GPIO23 runtime ownership/OCP·OT dynamic behavior는 NOT INSPECTED / NOT MEASURED. 물리 보드 검사·continuity·stack·power·motor·HIL·protection test는 하지 않았다. NO STACK / NO POWER 유지.
- BOOSTXL/SENS007은 부분(1차 문서 기술 감사)이며 전체 본문 한국어화, independent review, SDK project/HAL source review, authorized sample-specific inspection은 남아 있다.
- 다음 순서: Chapter 16 PMSM FOC current-loop cross-review. 그 후 필요에 따라 Chapter 18/19와 전체 아카데미/프로젝트 문서의 independent review를 진행한다.
- 이 진행 기록과 문서 변경 후의 정확한 최종 SHA Push/PR CI 및 README link validation은 후속 검증에서 확인한다.

**최신 진행 기록(2026-11-29, Chapter 10):**
- Chapter 15의 정확한 HEAD 736f4f63591838c62bb7a54d8b70d6b72a5cbae2에서 Push CI #648/PR CI #649 성공, Python 계약 테스트 40개 통과, README 링크 67/47/0을 확인한 뒤 Chapter 10을 시작했다.
- Chapter 10 전체(21개 주요 절), 기존 Chapter 00–19와 공통 운영/프로젝트 문서, Chapter 10 관련 TRM/DriverLib/ePWM/errata 출처를 다시 검토했다.
- 한국어 우선으로 clock tree/PLL, timer tick/period/overflow, input capture/output compare, QEP x1/x2/x4와 M/T 속도 계산, metastability/qualification, interrupt latency/jitter/C28x ePIE nesting, critical section/atomic snapshot, DMA double-buffer ownership, PWM SOC/ADC aperture·conversion·shadow load, sensor timestamp→Park angle prediction, WCET/response-time·utilization·watchdog를 교정했다.
- F28003x 후보군의 datasheet/TRM/DriverLib/Peripheral Guide 문서 역할을 구분했다. SPRZ496E Rev. E silicon revision 0의 ADC INTxCONT·fractional ADCCLK·조건부 stale DMA result, PIE nested interrupt, FID/DIVF64, ePWM blanking/trip, eQEP PCRM=0 index-direction advisory를 조건과 함께 추가했다. C2000 ePWM Developer's Guide의 TMS320F28388D 예시를 F28003x 설정 근거로 복사하지 않도록 제한했다.
- Chapter 10 한국어 계약 회귀 테스트를 추가했으며 기존 테스트를 삭제·약화하지 않았다. SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST, LANGUAGE_AUDIT를 갱신했다.
- AEL-002 MCU/order code/silicon revision/clock/pin mux/peripheral instance/DMA route/interrupt priority/PWM·ADC timing/WCET/watchdog는 모두 TBD / NOT MEASURED다. target build, timing measurement, logic-analyzer, HIL, hardware inspection, power-up, motor test는 수행하지 않았다. NO STACK / NO POWER 유지.
- Chapter 10은 부분(1차 기술 교정)이며 independent review와 exact target/SDK/silicon applicability가 남아 있다.
- 다음 순서: BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md → SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md.
- 이 기록과 문서 변경 후의 정확한 최종 SHA Push/PR CI는 후속 검증에서 확인한다.

**최신 진행 기록(2026-11-29, Chapter 15):**
- 시작 시 branch HEAD c1867563aae882d765ba6228db0ae1a478b83c33, PR #3(open/draft/unmerged), 정확한 HEAD의 Push CI #608과 PR CI #609 성공을 재확인했다.
- README 포털, 언어 정책·감사표·운영 큐·프로젝트 상태, Chapters 00–19, 출처 기록부, 품질 체크리스트, AEL-001/AEL-002 README, 공통 운영 문서와 BOOSTXL/SENS007 문서를 재검토했다.
- Chapter 15의 저측 1/2/3션트, 상 직렬 3션트, DC 링크 션트, 절연형 션트·홀 센서, 전류 관측 창, 부담 전압·손실·TCR·켈빈 배선, CMRR/CMTI·이득·오프셋·대역폭·회복, anti-alias RC, ADC S+H 정착·킥백, PWM aperture·timestamp, 보정·불확도, comparator fast OCP와 CS-01~CS-16을 한국어 우선으로 1차 교정했다.
- INA240 SBOS662C Rev. C의 −4 V~80 V 공통 모드, DC/AC CMRR, 20/50/100/200 V/V gain, offset·drift, 400 kHz −3 dB bandwidth, A1/A4 output settling metric을 데이터시트 조건과 함께 반영했다. BOOSTXL EVM guide의 약 2 µs transient 설명과 데이터시트의 9.6/9.8 µs 0.5% settling metric은 서로 다른 시험 정의이므로 평균하거나 대체하지 않도록 명시했다.
- TI SPRACT6A와 Understanding and Using SAR ADC SPICE Micromodel (SBAA531)의 역할을 정확한 MCU 입력 모델·TRM 대체 근거가 아닌 설계·시뮬레이션 지침으로 한정했다. F28003x silicon errata Rev. E는 silicon revision 0 적용표와 advisory 조건을 확인하도록 유지했다.
- evals/test_repository_contract.py에 Chapter 15 한국어 계약 회귀 테스트를 추가했다. 기존 테스트는 삭제하거나 약화하지 않았다. LANGUAGE_AUDIT, SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST를 갱신했다.
- AEL-002 실제 션트·증폭기·ADC·PWM·전류 제한·OCP 임계값·보정 상수·보드 리비전은 TBD / NOT MEASURED다. SPICE·bench·CMTI·EMI·thermal·OCP 물리 시험은 수행하지 않았다. NO STACK / NO POWER 유지.
- Chapter 15는 부분(1차 기술 교정)이며 독립 검토, 정확한 타깃 적용성, 잔여 혼합 용어·도식 검토가 남아 있다.
- 다음 순서: Chapter 10 → BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md → SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md.

**최신 진행 기록(2026-11-29, Chapter 12):**
- 시작 시 branch HEAD `071a2eba1cbcb334273edaf1ad6d43ecea4751bc`, PR #3(open/draft/unmerged), 정확한 HEAD의 Push CI #562와 PR CI #563 성공을 재확인했다.
- README 포털, LANGUAGE_POLICY/AUDIT, 원버튼 큐, PROJECT_STATE, Chapters 00–19, 출처 기록부, 품질 체크리스트, AEL-001/AEL-002 README, 공통 운영 문서 및 BOOSTXL/SENS007 문서를 재검토했다.
- Chapter 12의 UART 8-N-1, RS-485 half-duplex DE/RE·TC·종단·bias, Classical CAN/CAN FD frame·identifier·arbitration·bit timing·error confinement, framing/serialization/endian/version/length/CRC, sequence/timestamp/timeout/replay, command 권한·상태기계·fault response를 검토했다.
- CAN 평균 부하 예제에서 산술 오류를 발견해 130 bit/frame × 2,400 frame/s = 312,000 bit/s, 500 kbit/s 대비 62.4%로 수정했다. CAN 물리계층 양 끝 종단과 RS-485 fail-safe bias 차이를 추가하고, RS-485 680 Ω 예제의 명목 11 mV noise margin만 남는 한계를 명시했다.
- ISO 11898-1:2024와 ISO 11898-2:2026 판본 및 CAN XL 범위를 구분했다. CAN FD CRC 17/21 bit payload 범위, CRC coverage와 escape 순서, 16-bit sequence의 C 정수 승격 주의사항, 송신자 인증 한계를 명확히 했다.
- COM-01~COM-26 기존 시험 ID를 보존하고 호스트/SIL 시험 실행 절차를 추가했다. Chapter 12는 **부분(1차 기술 교정)**이며 독립 기술 검토, 잔여 한국어·표·도식 검토, 정확한 타깃 적용성 검증이 남아 있다.
- `evals/test_repository_contract.py`에 Chapter 12 한국어 계약 회귀 테스트를 추가했다. 기존 테스트는 삭제하거나 약화하지 않았다. SOURCE_REVIEW_REGISTER, LESSON_REVIEW_CHECKLIST, LANGUAGE_AUDIT를 갱신했다.
- 실제 AEL-002 통신 MCU/peripheral/transceiver/pinout/bit rate/network/termination/timeout/stop profile은 TBD / NOT MEASURED다. 버스·EMC·절연·HIL·모터 물리 시험은 수행하지 않았다. **NO STACK / NO POWER** 유지.
- **다음 순서:** Chapter 15 → Chapter 10 → BOOSTXL 인터페이스·시험 계획 → SENS007 Enable·전원 점퍼 감사.

**최신 진행 기록(2026-11-29, Chapter 14):**
- 시작 시 PR #3 HEAD `db1d053e131ff50b80df00654a4615c6098187ff`, PR(open/draft/unmerged), Push CI #536과 PR CI #537의 정확한 SHA 성공을 재확인했다.
- README 포털, 언어 정책·감사표·운영 큐·프로젝트 상태, Chapters 00–19, 출처 기록부, 품질 체크리스트, AEL-001/AEL-002 README와 공통 운영 문서를 재검토했다. AEL-001의 실제 경로는 `projects/001-stm32g0b1-sensor-io/README.md`, 반복 개선 프로토콜은 `docs/RECURSIVE_IMPROVEMENT.md`임을 확인했다.
- Chapter 14의 Si MOSFET/e-mode GaN/IGBT 특성, gate charge·Miller plateau, Cgd의 전압 의존성, gate/power loop, Kelvin 경로, deadtime worst-case budget, bootstrap charge, UVLO/OCP/DESAT/Miller clamp/soft-off, 도통·스위칭·게이트 구동 손실, fault energy를 한국어 우선으로 교정했다.
- MOSFET RMS와 IGBT 평균 전류의 도통 구간 정의, Miller turn-on 근사와 turn-off sink의 구분, deadtime 지연 중복 방지, bootstrap 추가 전하, 손실 예제의 포함/제외 항목, 음전압 게이트 구동 시 전원 레일 에너지 계산을 명확히 했다.
- AEL-002 요구사항 표와 GD-01~GD-15 검증 행렬, 연습문제·출처 적용 한계를 교정했다. TI SLUA618A와 Infineon 게이트 드라이버 기능/파라미터 안내를 출처 교차검토에 추가했다. 수식·단위·예제값·시험 ID·공식 제목/링크는 보존했다.
- Chapter 14는 **부분(1차 기술 교정)**이다. 특정 스위치/드라이버 BOM, VGS/VGE, Qg, Rg, deadtime, 보호 임계값, 열 경로와 실측값은 TBD / NOT MEASURED로 유지한다. 물리 DPT·게이트 파형·고장 주입은 승인하지 않았다.
- `evals/test_repository_contract.py`에 Chapter 14 한국어 계약 회귀 테스트를 추가했고 기존 테스트는 삭제·약화하지 않았다. `LESSON_REVIEW_CHECKLIST.md`, `SOURCE_REVIEW_REGISTER.md`, `LANGUAGE_AUDIT.md`를 갱신했다. 새 HEAD의 CI와 README 링크 검증은 다음 단계에서 확인한다.
- **다음 순서:** Chapter 12 → Chapter 15 → Chapter 10 → BOOSTXL 인터페이스·시험 계획 → SENS007 Enable·전원 점퍼 감사.

**최신 진행 기록(2026-11-29, Chapter 11):**
- 작업 시작 시 PR #3 HEAD `4c29ae71de702c4cdd212ee15f7e320cd30caffc`, PR(open/draft/unmerged), Push CI #502와 PR CI #503을 재확인했다. 두 CI 모두 정확히 동일한 SHA에서 성공했다.
- README 포털, 언어 정책·감사표·운영 큐·프로젝트 상태, Chapters 00–19, 출처 기록부, 품질 체크리스트, AEL-001/AEL-002 README, 공통 운영 문서와 BOOSTXL/SENS007 보조 문서를 재검토했다.
- Chapter 11의 정수 표현/승격/signedness/overflow, 단위·범위 계약, Q-format과 rounding/saturation, IEEE-754 한계, object lifetime·메모리 배치·startup/linker, const/volatile/C11 atomic, release/acquire SPSC, CPU 메모리 모델과 DMA/cache ownership, 계층 구조, fault latch, CRC/versioned parameter, host-test seam, 정적 분석·재현 빌드, 검토표·연습문제·시험 행렬을 한국어 우선으로 교정했다. C standard/implementation-defined/UB/ABI 설명을 보강했다.
- 코드 심볼·API·레지스터 예시·수식·단위·정수 경계·Q15 결과·SPSC 용량·PAR/FW 시험 ID·표준/출처 링크와 NO STACK / NO POWER 경계를 보존했다. MCU/compiler/ABI/SDK/메모리 맵/atomic lock-free 및 DMA coherency의 타깃 적용성은 TBD로 남겼다.
- `evals/test_repository_contract.py`에 Chapter 11 한국어 계약 검사를 추가하고, 기존 검사는 삭제·약화하지 않았다. Chapter 11은 **부분(1차 기술 교정)**이며 잔여 용어/표/도식 라벨, 독립 기술 검토, 정확한 타깃 적용성 검증은 남아 있다.
- Chapter 11과 함께 언어 감사표, 임베디드 C 검토 체크리스트, 출처 범위 기록부를 갱신했다. 프로젝트 상태는 최종 SHA/CI 결과 확인 후 동기화한다.
- **다음 작업 순서:** Chapter 14 → Chapter 12 → Chapter 15 → Chapter 10 → BOOSTXL 인터페이스·시험 계획 → SENS007 Enable·전원 점퍼 감사.

**이번 진행 기록(2026-11-29):**
- 시작 시 최신 PR #3 HEAD `ee05db1c28441746a5b3f7202a2cd79372b74e8a`, PR 상태(open/draft/unmerged), 기존 Push/PR CI 성공을 재확인했다.
- Chapter 10~18의 영문 전용 행 비율을 비교했다. 13장 약 37%, 11장 약 28%, 16장 약 29%로 13장을 첫 대상으로 선택했다. 이는 코드·수식 행을 포함한 단순 탐지 지표이며 완료 판정 기준이 아니다.
- 13장 본문, 표, 추적성 도식, 타이밍 경로, 인터페이스 계약, 고장 응답, 시험 구조, 출처 검토와 릴리스 게이트를 1차 한국어 기술 교정했다. 커밋 `977056cc0a5562ced3308bf2225f7df6ecae69ac`. 잔여 영문 라벨·문장과 표의 2차 검토가 남아 있어 감사 상태는 **부분**이다.
- 16장은 11장보다 영문 전용 행 비율이 높아 우선 선택했다(16장 295/1,032행 약 28.6%, 11장 263/956행 약 27.5%). 16장 본문·표·계산 예제·시험 기준·고장 주입·출처 설명을 한국어 우선으로 1차 교정했고, 수식·단위·부호·좌표계·요구사항/고장 ID·공식 표준 및 데이터시트 제목·링크를 보존했다. 잔여 혼합 용어는 언어 감사표에서 **부분**으로 유지한다.
- 16장 개정 커밋은 `4bf247211fdd11d9c3d0e64af45f6598ae9b94b2`이며, 언어 계약 회귀 테스트를 추가했다. 정확한 최종 SHA CI 검증은 이번 배치가 끝난 뒤 수행한다.
- 다음 작업은 11장(임베디드 C) 심층 한국어 교정이다. 이후 14·12·15·10장 순으로 진행하고, BOOSTXL/SENS007 보조 문서를 각각 별도 배치로 교정한다.

**작업 범위:**
- Chapter 10~18을 우선 대상으로 본문, 표, 그림 설명, 코드 주석, 실습 및 시험 절차를 기술 검토와 함께 한국어 우선으로 교정한다. MCU 타이머·인터럽트·C 표준·통신 프로토콜·전력 반도체·전류 센싱·FOC 수식 등 공식 식별자는 유지한다.
- Chapter 00~09는 수식·물리 설명·표·그림·연습문제까지 전수 검토하고 전문 용어 첫 등장에 영어를 병기한다.
- 아카데미 목차, 강의 품질 체크리스트, 출처 기록부의 남은 영문 설명을 교정하고 언어 감사표를 실제 상태에 맞춰 갱신한다.
- AEL-002 BOOSTXL 인터페이스/시험 계획 및 SENS007 점퍼 감사 문서를 한국어화한다.
- docs/decisions, docs/experiments, platforms, scripts, .github/workflows의 사용자 안내·설명·주석을 점검한다. 코드 심볼·기계 판독 필드·원문 로그는 보존한다.
- README 포털의 링크가 모든 주요 문서와 실제 저장소 경로를 가리키는지 확인하고 새 문서 추가 시 링크를 갱신한다.
- 기존 테스트를 삭제하거나 약화하지 않고 언어 계약을 추가한다. 문서 변경 후 정확한 SHA의 Push/PR CI를 확인한다.

**현재 배치 완료 기준:** Chapter 14·12·15·10과 BOOSTXL/SENS007 문서의 본문·표·도식·시험 절차 한국어 우선 교정, 기술 계약·출처·링크 검토, 기존 테스트 보존 및 언어 계약 회귀 테스트, README 링크 검증, 정확한 최종 SHA의 Push/PR CI 성공. 전체 00~19장 및 모든 프로젝트 문서의 완료 판정은 별도 전수 감사 후에만 부여한다.

**차후 보류:** 서명된 커미셔닝 패키지 및 롤백 방지 위협 모델은 문서 한국어화가 충분히 정리된 뒤 재개한다. MCU·부트 체인·보안 저장소 미확정 상태를 유지한다.

### 하드웨어 작업 보류

- AEL-002 실물 샘플 리비전·핀 1·점퍼 확인, 보드 결합, 전원 인가 및 모터 시험은 금지 상태입니다.
- 네이티브 회로도/PCB 설계는 별도의 실제 엔지니어링 작업으로 계속 추진할 수 있습니다. 네이티브 KiCad 파일이 없으므로 ERC/DRC 통과를 주장하지 않습니다.

### AEL-001: STM32G0B1CET6 핀맵 및 예비 전원 트리 확인 (보류)

**보류 이유:** 현재 AEL-002의 파라미터 저장·서보 제어 의존성이 더 높은 우선순위입니다. AEL-002 제어/플랫폼 인터페이스가 충분히 정리된 뒤 재개하되, 구체적인 의존성 변화가 있으면 우선순위를 다시 평가합니다.

**완료 기준:** 정확한 주문 가능 MCU/패키지, 데이터시트·레퍼런스 매뉴얼·정오표 핀 교차 확인, 리셋/부트/디버그 및 전원 트리 검토, 출처 기록 갱신, 호스트/CI 검사. 물리적 전원 인가나 하드웨어 조립은 하지 않습니다.


**추가 진행 기록(2026-11-29, Chapter 16 지연 모델 정밀 검토):**
- 기준 HEAD f1938977813b30a48afa8c0981710a7613337d5a와 PR #3 Open/Draft/Unmerged, Push CI #718 및 PR CI #719 성공을 확인했다.
- Chapter 16의 sample-to-actuation 지연 정의를 ADC aperture 중심부터 유효 전압 적용까지로 구체화했다. 겹치는 DMA/CPU 구간의 중복 합산을 금지하고, AFE/센서 필터의 주파수 의존 위상은 전달함수 또는 교차 주파수 군지연으로 취급하도록 보강했다.
- PWM shadow-load 대기와 ZOH hold 응답을 별도 요소로 명확히 구분했다. ZOH를 이산시간 모델에 직접 포함하면 Ts/2 등가 지연을 중복 적용하지 않는다. 전류 루프가 속도 루프보다 빠른 5~10배 분리는 초기 휴리스틱으로만 표시했다.
- 기존 Chapter 16 계약 검사와 FOC-IL-001~012/FI16-01~25를 유지하고, 지연·교차 도메인 계약 회귀 검사를 추가했다. 기존 테스트 삭제·약화 없음.
- Chapter 16은 **부분**으로 유지한다. 독립 검토, 표/그림의 잔여 한국어 문장 감사, 정확한 MCU/SDK/ADC/PWM/AFE 설정 근거 확인이 남아 있다.
- 정적 문서·계약 검토만 수행했다. 타깃 빌드, Bode 측정, ADC/PWM 타이밍 캡처, current reconstruction 측정, OCP/OT injection, board inspection, stacking, power-up, motor test, HIL은 수행하지 않았다. **NO STACK / NO POWER**.


**계약 검사 진단(2026-11-29):** 중간 SHA 0b38c22daf89db355654c2f6f3d373aa16a48989에서 새 회귀 검사의 ZOH 문구가 LaTeX inline delimiter를 포함한 실제 본문과 정확히 일치하지 않아 CI가 실패했다. 본문 기술 계약이나 기존 테스트를 약화하지 않고 assertion을 실제 문구에 맞춰 수정했으며, 최종 Push/PR CI를 다시 확인한다.


**검증 완료 기록(2026-11-29):** 콘텐츠 SHA a24661773673c24aa10d3f0eb10ded02dce0497b에서 Push CI #726 / PR CI #727이 모두 성공했다. 8개 README의 로컬 Markdown 링크 96개 중 깨진 링크는 0개다. Chapter 16 계약 회귀, C scaffold, 파라미터 스키마/출처, parameter-store 및 payload-codec Host 테스트가 통과했다. KiCad ERC/DRC는 native design file 부재로 실행되지 않았다. PR #3 Open/Draft/Unmerged, NO STACK / NO POWER 유지. 다음 활성 작업은 Chapter 16 독립 기술 검토와 잔여 표·그림·실습 문장의 한국어 우선 감사다.


**사용자 요구 정정(2026-11-29):** 제품 입력 요구사항은 3상 380 VAC 및 단상 220 VAC다. 이전 24–48 VDC 단독 제품 범위는 잘못된 해석으로 폐기하고, 24–48 VDC BOOSTXL은 저전압 제어 검증 플랫폼으로만 분리한다. 현재 우선 작업은 AEL-002 요구사항/아키텍처/회귀 테스트의 정정이다. 버튼은 매 실질 응답 맨 아래에 표시한다.
