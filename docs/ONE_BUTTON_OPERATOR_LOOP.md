# 원버튼 운영 루프 (One-Button Operator Loop)

**목표:** 사용자가 매번 작업을 계획하거나 저장소 파일을 직접 관리하지 않아도 되도록 합니다. 실질적인 작업 응답에는 현재 대화용 **Run next task**와 새 대화창용 **Copy for new chat** 버튼을 함께 제공합니다. 두 버튼은 같은 canonical continuation prompt를 사용합니다.

## 프로젝트 관련 모든 실질적 응답의 운영 계약

1. **먼저 스스로 계획한다.** 최신 GitHub 저장소와 프로젝트 상태를 읽고, 의존성·차단 요인·근거·프로젝트 목표를 바탕으로 가장 가치 있고 안전한 다음 작업을 선정합니다.
2. **현재 응답에서도 실제 작업을 한다.** 버튼 클릭을 안내하는 것만으로 현재 차례의 작업을 대신하지 않습니다.
3. **활성 다음 작업은 하나로 유지한다.** 우선순위가 바뀌면 이 문서를 갱신합니다. 작업에는 구체적인 범위, 선정 이유, 완료 기준 및 차단 요인이 있어야 합니다.
4. **두 가지 이어가기 동작을 함께 제공한다.** 실질적인 진행 보고의 맨 아래에 **Run next task**와 **Copy for new chat** 버튼을 함께 제공합니다. 두 버튼은 동일한 canonical continuation prompt를 사용합니다. 첫 버튼은 현재 대화에 후속 메시지를 제출하고, 두 번째는 새 대화창에 붙여 넣을 수 있도록 같은 문구를 복사합니다.
5. **지속 실행을 과장하지 않는다.** 버튼은 백그라운드 데몬이 아닙니다. 사용자가 눌렀을 때만 실행되며, 실행할 때마다 GitHub 최신 상태를 다시 확인합니다.
6. **같은 설정을 반복해서 요구하지 않는다.** 연결된 도구로 가져올 수 있는 저장소 주소, 파일 내용, 명령어, 테스트 출력을 사용자에게 붙여 넣으라고 하지 않습니다.
7. **차단 질문은 최대 하나만 한다.** 물리적 작업, 필수 요구사항 누락 또는 중대한 안전·비용·보안 결정으로 안전한 진행이 막힐 때만 질문합니다.
8. **간결하고 검증 가능하게 보고한다.** 변경 사항, 확인된 결과, 미확인 항목, 다음 작업을 구분합니다.
9. **한국어를 기본 언어로 사용한다.** 설명·강의·설계 판단·작업 지시·테스트 보고는 한국어 우선이며, 전문 용어와 약어는 최초 등장 시 영어를 병기합니다. 공식 식별자와 원문 인용은 보존합니다. 세부 규칙은 docs/LANGUAGE_POLICY.md를 따릅니다.
10. **수식은 읽을 수 있게 제공한다.** 사용자용 설명에서는 raw LaTeX 명령어만 내놓지 않습니다. 일반 텍스트/Unicode 수식, 한국어로 읽는 문장, 기호 정의, 단위와 적용 조건을 함께 제공합니다. LaTeX 렌더링은 복잡한 식의 보조 표현으로만 사용합니다.
11. **프로젝트 현황판을 시작점으로 삼는다.** 작업 시작·종료 시 docs/PROJECT_DASHBOARD.md와 memory/PROJECT_STATE.md를 맞추고, branch/HEAD/PR/CI를 구분합니다. 이전 SHA의 성공을 최신 HEAD의 성공으로 옮겨 쓰지 않습니다.

## 자율 실행의 경계

- 사용자는 통상적이고 되돌릴 수 있는 저장소 작업을 자율적으로 수행하는 것을 선호합니다. 단, 이 선호가 새로운 플랫폼 권한을 부여하지는 않습니다.
- 사용자의 로컬 장치·컴퓨터·파일시스템·브라우저 프로필 또는 연결 도구 외부의 비공개 계정에 접근하지 않습니다.
- 비용을 발생시키거나, 민감한 정보를 공개하거나, 자격 증명을 노출하거나, 계정 권한을 변경하거나, 중대한 물리·전기 안전 결정을 내리기 전에는 적절한 승인과 보호 절차가 필요합니다.
- 백그라운드 실행을 주장하지 않습니다. GitHub Actions는 설정된 결정론적 워크플로만 실행합니다.
- **NO STACK / NO POWER:** 물리적 보드 결합·전원 인가·모터 구동·물리적 플래시 기록·HIL을 하지 않습니다. 문서·회로·PCB·펌웨어 설계, 호스트 테스트, SIL/시뮬레이션은 안전한 범위에서 계속합니다.

## 활성 다음 작업

### Chapter 07 검증 + AEL-002 설계 + resistive zero-event 진단

**기준 SHA:** `90239a99d285682dd902854e7bc18c0dba54d8ba`. Exact-head Push #46797207876 completed with mixed job results; refresh branch HEAD and Push/PR CI separately after each new commit.

**완료 산출물**
- Chapter 07: 학습 경로, 7개 계산 연습, 정답/단위 검산, 자기 점검표. Source-by-source and independent technical review remain open.
- AEL-002: native control-board capture baseline, C1–C10/R1/R2 pad-net mapping, PZ package evidence audit. Exact PZ land pattern remains unverified; U1 footprint provisional.
- CI: exact-head Qrr probe, Lian regression and KiCad jobs succeeded. Qrr is not the stalled test.

**확인된 문제**
- Resistive-zero-event probe completed the 0.50/0.25/0.125 µs simulations in 1.524/3.172/6.441 s but failed the unchanged event-key equality assertion. Recorded event counts were 9,952/19,881/39,980; event topology is timestep-sensitive and requires diagnosis.
- Scaffold was cancelled at 30 minutes after the Qrr unittest printed OK; no following test-start line or unittest summary exists. The next name-sorted method is the resistive zero-event test, but its isolated calls complete in ~11 s, so this does not explain the full-suite cancellation. Root cause remains unconfirmed.
- C syntax, parameter schema, parameter-store and payload-codec stages were skipped on this exact run.

**다음 개발**
1. Use the updated probe's event-key count/first-difference diagnostics; preserve every existing assertion and threshold.
2. Isolate the exact unittest method and compare it with the script; compare event sequences against independent active-set MNA before changing event detection.
3. Add per-test timeout/heartbeat localization without reducing the 30-minute suite timeout or skipping tests.
4. Continue Chapter 07 source review and AEL-002 VREFHI/VREFLO, AGND, reset/boot/JTAG evidence closure.

**안전·모델:** NO STACK / NO POWER; no local-device access; PR #3/#4 Open/Draft/Unmerged; never merge. Preserve six-diode KCL/branch constraints, Qrr stress-only/no-feedback and reduced two-diode DCM/full six-diode MNA boundary.


### ael-001: 별도 STM32 센서 I/O 프로젝트는 AEL-002 우선 작업 이후 보류한다.

**제품/안전 경계:** iX7-style 단상 220 VAC와 삼상 380 VAC는 별도 제품 입력 변형이다. AEL-002 24–48 VDC 저전압 평가 후보와 BOOSTXL-3PHGANINV 12–60 VDC 제조사 EVM 범위를 분리한다. 실제 부품·계통 정격은 TBD. **NO STACK / NO POWER**. PR #3 Open/Draft/Unmerged, PR #4 Draft 유지.

## 2026-11-29 — AEL-002 native CAD checkpoint

**산출물:** hardware/AEL-002_CONTROL_BOARD.kicad_sch, hardware/AEL-002_CONTROL_BOARD.kicad_pcb, custom 100-pin symbol, 100-pad provisional PZ footprint, F280039C_PZ_CAD_AUDIT.md. 현재는 MCU symbol/placement checkpoint다. 전원·decoupling·reset·boot·JTAG/cJTAG 회로는 아직 배선되지 않았고 PCB는 U1 배치만 있으며 copper routing/net 없음. ERC/DRC는 exact SHA CI 결과를 확인한 후 기록한다.

**다음 활성 작업:** AEL-002 제어보드 upstream auxiliary power source를 사용자에게 확인한다. 3.3/5V regulated, 별도 저전압 DC auxiliary(정격 범위 명시), main power module의 isolated auxiliary, mains/DC-link-derived isolated supply 중 실제 제품 계약을 확인한 뒤 regulator와 input protection을 설계한다. 답을 받기 전에는 24V/48V를 가정하거나 부품을 선택하지 않는다. NO STACK / NO POWER 및 PR #3 Open/Draft/Unmerged를 유지한다.


## 2026-11-29 — native KiCad baseline verified

MCU-only native schematic and U1-only PCB placement exist. KiCad 9 exact baseline SHA 28bc565f45d69e7be2af149170f0a874a03244c4: ERC 0 errors/0 warnings; DRC 0 violations/0 unconnected pads/0 footprint errors; Push #838 and PR #839 both passed. The zero ERC result is only an ERC-neutral parse baseline because all MCU pins are temporarily passive and no circuits are wired. DRC is only for U1 placement; there are no board nets or copper routes. Report artifact: https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46270289018/artifacts/15313813228.

**Next active work:** electrical pin type and GPIO mux audit against SPRSP61C/C2000Ware/SysConfig/errata; complete VDDIO/VDD/VDDA/VSS/VSSA/VREF power and decoupling, VREGENZ, XRSn, boot and JTAG/cJTAG circuits; then add PWM/ADC/eQEP/MCAN circuits under explicit TBD connector contracts. Route only after net definitions, stack-up and return-current constraints are approved. Maintain NO STACK / NO POWER and PR #3 Open/Draft/Unmerged.


## 2026-11-30 — next electrical design checkpoint

1. Use the 100-row pin electrical audit; eQEP1 GPIO6/7/9 PZ97/84/90; MCAN GPIO60/61 PZ44/91 to avoid GPIO50/51 eQEP conflict.
2. Capture VDDIO/VDDA/VDD/VSS/VSSA/VREF, decoupling and VREGENZ using TI SPRSP61C values.
3. Capture XRSn with 2.2–10 kΩ pull-up and ≤100 nF filter; external reset open-drain only; never distribute raw XRSn to other ICs due SPRZ496E BOR erratum.
4. Capture JTAG/cJTAG; retain debugger header contract TBD.
5. Preserve zero-pin Flash boot until USER OTP and recovery/security policy are defined.
6. Add PWM/ADC/eQEP/MCAN circuits only after interface voltage, direction, protection, termination and isolation contracts are approved.
7. Current native schematic/PCB remain MCU-only/U1-only without nets or copper; do not claim circuit capture/routing. Run exact-HEAD ERC/DRC after each native capture step.

Maintain PR #3 Open/Draft/Unmerged and NO STACK / NO POWER.


## 2026-11-30 — native netlist, PCB mapping and symbol audit checkpoint

- PR #3 baseline inspected at `1ba0771332ce6810efce295c2c03c4203e3bbece`.
- KiCad CLI exported the actual schematic XML netlist in Push/PR CI. 43 connected pin-to-net assignments across U1, C1–C10, R1 and R2 passed; the 13 actual PCB footprints carry the same 43 pad-net assignments.
- ERC: 0 errors / 0 warnings. DRC: 0 geometry violations / 37 expected unrouted pads / 0 footprint errors. No copper or zones.
- Corrected nine MCU symbol pin electrical types (pin 16 and pins 35–42 from bidirectional to input); adjusted audit rows for muxed DAC and GPIO/JTAG directions. Added a 100-pin symbol-vs-CSV validator and tightened schematic/PCB validators to reject unexpected connected pins/pads and extra/missing refs.
- Latest branch changes now require fresh exact-HEAD CI. Do not reuse the earlier baseline CI as evidence for the new commits.
- **Next active task:** inspect exact-HEAD Push/PR CI for these validator and symbol updates, re-fetch the changed files, then continue external connector-contract design.
- Safety: **NO STACK / NO POWER**. The PCB is placement-only; no physical assembly, energization, motor drive, or HIL.


### 2026-11-30 ERC follow-up

The first updated candidate head `420df9a4edf6ad0fbfc66ca3da0103a58fe62a7b` failed KiCad ERC due to one `lib_symbol_mismatch` warning after the external U1 symbol pin types changed but the schematic's embedded symbol copy remained stale. The embedded copy has now been synchronized, and the validator checks library/embedded/audit pin signatures. Latest candidate head `f09caa9f097b1c55c3893168f6a74850149b039f`; exact-head CI is pending. Do not report completion until Push/PR CI and ERC/DRC evidence are inspected.


## 2026-11-30 — next engineering task after native CAD verification

### AEL-002: review and design external low-voltage connector interfaces

**Scope:**
- Review the current PWM/gate-driver, trip/fault, ADC/sensing, encoder/eQEP, MCAN/CAN-FD and debug contracts.
- Check the F280039C electrical limits, mux assignments, analog input requirements, GPIO drive/thresholds, and applicable errata against official TI sources.
- Define candidate interface blocks (driver/buffer, fault receiver, analog protection/filter, differential encoder receiver, CAN transceiver, isolation and connector protection) only where source-backed requirements support them.
- Keep external equipment voltage, encoder standard, sensor ranges, cable length, isolation working voltage, connector family and termination values as TBD until the user/product requirement or selected part datasheet supports a value.
- Update schematic only for circuits whose electrical contract is sufficiently defined; otherwise record the missing requirement and design alternatives.

**Acceptance criteria:**
- Every interface signal has MCU pin/mux, direction, electrical domain, absolute/operating range, source/sink/current or analog range, frequency/bandwidth, protection and fail-safe requirements documented where known.
- Each proposed external IC has an exact part number and official datasheet/errata review before placement.
- No 5-V tolerance, encoder standard, isolation rating, CAN data rate, connector pinout or cable assumptions are invented.
- Open questions and decisions are explicit; no copper until stack-up, return path and AGND/GND strategy are approved.
- CI, ERC/DRC and GitHub persistence closeout are inspected on the exact candidate HEAD.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL, or hardware tests.


## 2026-11-30 — next task: interface block architecture

Create block-level interface options and a requirement-gap table for:
1. ePWM command and trip/fault return;
2. phase-current, DC-bus and temperature ADC sensing;
3. incremental encoder/eQEP (differential RS-422 vs single-ended alternatives kept separate);
4. MCAN/CAN-FD transceiver and bus protection;
5. debug/JTAG/cJTAG connector boundary.

Use the MCU-side limits now recorded in `F280039C_CONNECTOR_CONTRACTS.md`. Do not assume external voltage, signal standard, cable, connector, sensor output, CAN-FD data rate, isolation rating or termination. Each block should show the MCU-side pins/domain, external-side boundary, protection/translation/isolation function, power domains, fault behavior and unresolved inputs. Do not place an external IC until its exact datasheet and required interface contract are known.


## 2026-11-30 — next task: source-backed interface IC candidate review

Research candidate families and, where evidence is sufficient, exact parts for:
- CAN/CAN-FD transceiver (MCAN logic-side VIO, bus common-mode, data rate, standby/wakeup, ESD/surge, optional isolation);
- differential encoder receiver (RS-422 A/B/Z) versus single-ended buffer alternatives;
- ADC front-end options (precision amplifier, current-sense amplifier, differential/isolated amplifier) matched to still-TBD sensor topology;
- PWM logic buffer/digital isolator and fault receiver.

For each candidate, capture exact orderable part/package, supply rails, logic thresholds, data-rate/bandwidth, output drive, protection, isolation rating, temperature range, fail-safe behavior, errata and official datasheet revision. Do not choose a final component or value until the external equipment requirements and power/isolation domains are defined.


## 2026-11-30 — next task: low-voltage control-board power topology options

Develop source-backed options for the low-voltage control-board power tree:
- +3V3_MCU source and input protection;
- optional +5V_IF for CAN / interface devices;
- optional isolated +5V_BUS for ISO1042 or other isolated interfaces;
- internal 1.2-V VREG already generated by F280039C when VREGENZ is low;
- GND/AGND, isolated return and chassis/shield domains;
- sequencing, reset release, back-power prevention and safe PWM default state.

Do not assume the system provides 24 V, 48 V, or an auxiliary AC/DC rail. Compare possible source architectures and mark dependencies. Do not choose a regulator, input range, isolation working voltage or connector until the upstream power contract is known.


## 2026-11-30 — next task: upstream auxiliary power contract

Compare possible upstream sources without assuming one exists:
- externally regulated 3.3 V;
- externally regulated 5 V;
- a separate low-voltage DC auxiliary source with its actual voltage range **TBD**;
- an isolated auxiliary output from the main power-conversion assembly;
- a mains/DC-link-derived isolated supply (conceptual comparison only; no offline power-stage design or safety claim).

For each option, record the actual input range, available continuous/peak power, isolation relationship, startup/brownout/hold-up behavior, transient/surge/EMI environment, thermal and service implications. **Do not use 24 V or 48 V as assumed or default input values.** Do not select a regulator, fuse, connector, or isolation component until the actual upstream source contract is known. Ask the user only for the missing product-level source decision.

## 2026-11-30 — product-level blocker requiring one user decision

The control-board power-entry topology cannot be selected without the actual upstream auxiliary source and its voltage range/isolation relationship. The main 3-phase 380-VAC / single-phase 220-VAC drive input specification does not establish that the control board receives 24 V, 48 V, regulated 5 V, or a mains-derived isolated rail. The exact blocker and alternatives are documented in `design/AEL-002_UPSTREAM_AUX_POWER_SOURCE_DECISION.md`. Do not infer this requirement.


## 2026-11-30 — active task and verified power architecture comparison

### Completed in current turn
- Re-fetched the repository identity, active PRs, operating protocol, PR #4 closeout document, current AEL-002 power-domain documents and native KiCad CI artifact.
- Exact PR #3 candidate baseline `0aebc886bccfca4ffa68a76e3581913e5a63b320`, Push run `46381290175`: scaffold + KiCad jobs passed. Netlist has 43 connected assignments across 13 components; ERC 0/0; DRC 0 geometric violations, 37 expected unrouted pads, 0 footprint errors. PR CI for this SHA not observed.
- Compared five upstream auxiliary source architectures and separated the mandatory/conditional rail functions in `design/AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md`; experiment 0006 records the baseline and evidence.

### Deferred product blocker — obtain upstream auxiliary power contract (after Chapter 04)

**Scope:** ask for the actual source type and nominal/minimum/maximum voltage, available continuous/peak power, and isolation relationship to the HV DC link, PE/chassis and external interfaces. Then derive the power tree and rail budgets. Do not assume 24 V, 48 V or mains-derived power.

**Why:** A regulator/input protection design cannot be calculated without the source envelope. The 220/380-VAC product input does not define the control-board auxiliary rail.

**Acceptance:** source and voltage range explicit; available power and isolation boundary explicit; startup/brownout/transient environment specified or left as named TBDs; no regulator/fuse/connector/isolation component selected without evidence; exact-head CI and file re-fetch verified.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware tests.

## Cross-chat continuation controls

Every substantive response must include both buttons with identical prompt text:

```text
Continue AI Electronics Lab autonomously from the latest GitHub state. First refresh the repository default branch, active PRs (especially PR #3 and PR #4), exact branch HEADs and CI, docs/PROJECT_DASHBOARD.md, docs/RECURSIVE_IMPROVEMENT.md, docs/SESSION_CLOSEOUT.md, docs/ENGINEERING_RULES.md, docs/ONE_BUTTON_OPERATOR_LOOP.md, memory/PROJECT_STATE.md, and the active project's source files. Keep equations human-readable: provide a plain-text/Unicode equation, Korean verbal reading, symbol definitions, units and assumptions; never leave raw LaTeX commands as the only presentation. Do not rely on prior chat summaries when GitHub can be checked. Execute the next Academy task, currently convert Chapter 04 AC circuits and three-phase power after reading its entire source, cross-checking authoritative references, and preserving equation meaning in Korean plain-text/Unicode. Include Korean readings, symbol/unit definitions, conditions, semantic review, learning rationale and AEL-002 applications for every core equation. Keep the separate AEL-002 upstream auxiliary source contract as an unresolved product blocker for a later task; do not assume 24 V, 48 V or mains-derived auxiliary power. Preserve NO STACK / NO POWER. Inspect actual native files and CI evidence; require CI to compare the just-exported schematic netlist against every connected native PCB pad; do not infer mappings from prose or hard-coded validator expectations alone. Report material GitHub/tool delays and independently useful intermediate findings promptly. Record user feedback, decisions, changes, exact test outcomes, failures, blockers, and next action in canonical GitHub files. Add regression tests for repeatable process failures. Commit on a traceable branch, re-fetch changed files and commit metadata, and inspect CI for the exact commit/PR HEAD before claiming completion. If any closeout step is blocked, explicitly say INCOMPLETE / NOT PERSISTED and record the blocker. Do not access my local device. NO STACK / NO POWER: no physical assembly, energization, motor drive, or hardware tests.
```


## 2026-11-30 — native schematic/PCB cross-check requirement

The native PCB currently contains 13 footprints and 43 connected pad-net assignments at the audited starting revision. That is a PCB-only observation, not a schematic-to-PCB match. CI must pass the netlist exported from the native schematic into the PCB validator and compare the complete connected pin/pad mapping in both directions. The former static PCB expectation table was removed from the cross-check path; its regression tests and exact-head CI remain pending until the current branch tip is validated.


## AEL-002 reference product — do not ask again

The user has explicitly identified the LS Mecapion iX7 series as the reference product family. Research official iX7 variant manuals first; distinguish iX700M (380–480 VAC family), iX7M (200–240 VAC), and iX7NH (100–120/200–240 VAC). AEL-002's stated target remains three-phase 380 VAC and single-phase 220 VAC. Do not apply one variant's ratings to another or assume control-power isolation from terminal separation alone. Never ask the user again which product example they meant.


## 사용자용 문서 가독성 및 운영 확인 개선 — 2026-11-30

- GitHub는 단순 저장소가 아니라 사용자가 스마트폰에서 직접 읽고 현재 상태를 파악하는 기본 문서 포털이다. 모든 설명은 한국어 우선, 짧은 문단, 적절한 제목·목록·최소 열 표로 작성한다.
- 수식은 일반 텍스트/Unicode를 기본으로 한다. 핵심 수식마다 읽기, 기호 정의, 단위, 적용 조건, 원문 의미 동등성, 설계 사용 예를 제공한다. LaTeX 소스만 제시하지 않는다.
- 각 주요 이론·법칙·수학 도구·부품 특성에는 왜 배워야 하는지, 실제 설계에서 어디에 쓰는지, 어떻게 확인하는지, 한계가 무엇인지 설명한다.
- 상시 확인(기본 브랜치/작업 HEAD/PR #3/exact-head CI/공통 운영 문서/안전 경계/최근 미완료 기록)과 상황별 확인(교육·수식·회로·PCB·펌웨어·부품·CI·출처 조사)을 분리해 [운영 확인 매트릭스](OPERATING_CHECK_MATRIX.md)에 기록했다.
- 세부 작성 기준은 [GitHub 문서 가독성 표준](GITHUB_DOCUMENTATION_STANDARD.md)을 따른다. 변경한 파일은 GitHub에서 다시 읽고 검증 수준을 분리해 기록한다.


## 2026-12-01 — Chapter 04 active task (equation conversion complete; final exact-head CI pending)

**Task:** Continue the sequential Engineering Academy readability and technical review with Chapter 04, AC circuits and three-phase power.

**Required start checks:** refresh main, PR #3/#4, branch HEAD, exact-head Push/PR CI, operating matrix and current active-task documents; read the entire Chapter 04 source, lesson checklist, language policy/audit, source register, and related AEL-002 AC input architecture and iX7 variant source records.

**Scope:** preserve AC peak/RMS/phase/phasor meanings, frequency/period, impedance and power-factor definitions, balanced three-phase line/phase relationships, active/reactive/apparent power, sign conventions and all applicability assumptions. Use Korean plain-text/Unicode equations and per-equation reading, symbols, units, conditions, semantic check, why it matters and AEL-002 application. Distinguish educational examples from product ratings.

**Acceptance:** full source comparison; source register update; chapter-specific audit/checklist; regression tests; GitHub re-fetch of changed files; exact final HEAD CI verified. Report only tests actually executed. PR #3 remains Open/Draft/Unmerged; no rebase/merge without explicit approval. **NO STACK / NO POWER**.

## 2026-12-01 — Chapter 04 execution correction

The active Academy task remains Chapter 04 AC circuits and three-phase power. The upstream auxiliary power source contract is a deferred AEL-002 product blocker, not the current active task. Do not allow the older auxiliary-power heading to override the latest Chapter 04 queue entry.

Chapter 04 was fully re-read. Its previous AEL-002 text incorrectly described a first 24–48 VDC prototype as the product baseline. The chapter's AEL-002 section, exercises and answers were corrected to the LS Mecapion iX7 series reference and the separate single-phase 220 VAC / three-phase 380 VAC product requirements. Exact SKU and phase capability remain TBD pending model-specific official manuals. BOOSTXL low-voltage evaluation context is kept separate.

The Chapter 04 source register, review checklist and equation audit were updated. A regression test was added. First run #1109 exposed an assertion wording mismatch (the test expected bold markdown not present in the actual heading); the assertion was corrected in the next commit. Do not claim the corrected test passes until exact-head CI for the corrected SHA completes.

## 2026-12-01 — Chapter 04 conversion closeout and next queue

**Current state:** the full Chapter 04 readability conversion is now implemented and GitHub-re-fetched. All 81 display-math blocks and 107 inline math expressions were converted to plain-text/Unicode. The chapter contains 21 core-equation reading cards with Korean reading, symbols/units, applicability, semantic/dimensional check, learning rationale and AEL-002 application. The examples and answer values were recomputed.

**CI distinction:** Push CI #1112 passed at exact SHA `da01e3f210ae3f42992158c86c93704a2305a433` with 71 tests and KiCad checks. That SHA predates the full Chapter 04 conversion and the four new conversion regression tests. The new tests have been added but must not be marked passed until Push CI for the final current SHA completes. PR-triggered CI remains a separate check; a missing PR run is not success.

**Product-source limitation:** LS Mecapion official product listings and model-specific manual post metadata for iX700M Ver1.4, iX7M Ver1.3 and iX7NH Ver1.7 were found. The manufacturer PDF download endpoint returned an invalid-access error, so model-specific input phase/wiring and exact SKU tables remain unverified and TBD. Do not claim PDF-body review. AEL-002 remains the user's iX7-series product reference with separate single-phase 220 VAC and three-phase 380 VAC input requirements; no single-SKU dual-input assumption. BOOSTXL 24–48 VDC remains separate.

**Chapter 04 closeout:** Push CI #1129 completed successfully on exact SHA `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`; 75 tests, all Chapter 04 tests, and KiCad jobs passed. Dashboard/state/checklist and changed files were re-fetched. PR-triggered CI was not observed and remains unverified.

**Next active Academy task:** Chapter 05 — magnetism, induction and motor fundamentals. Re-read the complete chapter, source register, checklist, related AEL-002 motor/encoder docs and adjacent chapters before editing. Apply the same full equation readability and source cross-check standard.

PR #3 stays Open/Draft/Unmerged; no rebase/merge. **NO STACK / NO POWER**.


## 2026-12-01 — Chapter 04 final closeout and Chapter 05 queue activation

Push CI #1129 completed successfully on exact branch HEAD `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`: 75 tests passed, all Chapter 04 checks passed, and KiCad netlist/ERC/DRC jobs passed. Artifact ID `15432032747`. PR-triggered CI was not observed. The dashboard, checklist, audit and project state have been reconciled with this evidence.

**Next active task:** Chapter 05 — magnetism, electromagnetic induction and motor fundamentals. Keep the LS Mecapion iX7 series product reference and separate single-phase 220 VAC / three-phase 380 VAC requirements. Continue NO STACK / NO POWER. Do not claim model-specific iX7 manual review until the PDF body is accessible.


## 2026-12-01 — Chapter 05 closeout and next task

Chapter 05 was reviewed against OpenStax University Physics Vol. 2 §§11.4, 11.5, 12.5–12.7 and 13.1–13.3/13.6, NIST CODATA 2022, imperix TN111 and TI C2000Ware MotorControl SDK documentation. The chapter now uses readable plain-text/Unicode equations (47 display blocks and 38 inline expressions converted) and 20 complete core-equation reading cards.

AEL-002 product correction: the reference product is LS Mecapion iX7 series; product input requirements are separate single-phase 220 VAC and three-phase 380 VAC variants. Do not assume a single SKU supports both. BOOSTXL-3PHGANINV 24–48 VDC remains a separate low-voltage evaluation path, not the product input. Exact iX7 SKU input wiring and motor parameters remain TBD until official model-specific source material is available.

The full Lorentz-force expression and magnetic-force component are distinguished; Ampère's integral form is scoped to magnetostatic/quasi-static conditions; μ₀ CODATA 2022 and the conventional engineering approximation are distinguished. No physical testing was performed. **NO STACK / NO POWER**.

The next active Academy task is **Chapter 07 capacitor-input phase-resolved six-diode/DC-link-capacitor coupling model**. Refresh Chapter 07, source register, checklist, language audit, dashboard/state and exact-head CI before editing. Keep the continuous-current DC-choke overlap model distinct from the capacitor-input pulsed model.


## User operating rule — no idle waiting (2026-12-01)

The user explicitly permits long substantive engineering work, potentially up to a day when justified, but prohibits idle waiting. Apply this to every autonomous operator-loop run:

1. Never leave the conversation silent while GitHub API, Actions, CI, downloads or remote review is pending. Report meaningful delays and the exact current status.
2. Use bounded remote checks. Do not run long polling loops or hold the entire task for one pending job.
3. When a remote job is queued/in progress, immediately switch to independent useful work: inspect logs from completed jobs, review source material, check calculations, audit artifacts, prepare regression tests, or improve documentation.
4. If the remaining step genuinely requires a remote result, return the verified partial state and resume after the result is available. Do not pretend a pending check passed.
5. Spend time on correctness, evidence, design rationale, tests and artifact quality—not on waiting. Record the reason, intended outcome, test evidence, unresolved items and next task in GitHub.
6. Long elapsed time is acceptable only when it produces substantive engineering value. No idle waiting, no unannounced delays, no fabricated completion.


## 2026-12-01 — Chapter 05 finalization and Chapter 06 preparation

Chapter 05 now distinguishes the AEL-002 project-defined 24–48 VDC evaluation candidate window from the BOOSTXL-3PHGANINV EVM's published 12–60 VDC input range (nominal 48 V, TI SLUUBP1A Rev. A §1.3.1 p.4). Do not treat either range as authorization to power hardware. EVM current/thermal values remain source-condition dependent and are not AEL-002 ratings.

Chapter 05 additionally distinguishes induction-machine rotor slip frequency f_r=s×f_s from synchronous rotor electrical frequency f_e=p×n/60. Its educational example at 3% slip and 60 Hz gives 1.8 Hz rotor frequency. This distinction is cross-checked against MIT OCW 6.685 and the Wiley induction-motor excerpt.

**Next active Academy task:** Chapter 06 — motor electrical, mechanical and thermal models. The current Chapter 06 source still contains the stale phrase that AEL-002 begins as a 24–48 VDC product and should be corrected to the iX7 product requirements (single-phase 220 VAC and three-phase 380 VAC variants), while keeping low-voltage evaluation as a separate path. Chapter 06 contains 86 display-math blocks and 147 inline math expressions; apply full readability conversion, source cross-check, data-sheet convention checks, example recalculation and regression tests.


**Chapter 06 closeout (2026-12-01):** 86 display equations and 147 inline expressions were converted to readable plain text/Unicode; 17 core equation cards were added. TI TIDUF67, imperix TN111, MathWorks PMSM DQ0, Kollmorgen terminology and NASA lumped-mass thermal model were cross-checked. Numerical examples were recalculated. Chapter 06 remains **partial** for remaining table/terminology localization and independent review. Actual motor parameters remain TBD. iX7 220/380 VAC input variants remain separate; BOOSTXL is a distinct low-voltage evaluation path. NO STACK / NO POWER.


## 2026-12-01 — Chapter 07 closeout and next task

Chapter 07 received a first-pass technical and numerical review. It distinguishes single-phase 220 VAC and three-phase 380 VAC iX7-style product input variants, keeps BOOSTXL-3PHGANINV low-voltage evaluation separate, and documents rectifier/PFC/AFE choices, DC-link energy/ripple/capacitor sizing, 2-level VSI states, SPWM/SVPWM voltage limits, deadtime, losses, precharge/discharge and regeneration/brake chopper models. Eighteen formula reading cards include Korean readings, symbols/units, assumptions, dimensional checks and AEL-002 relevance. Chapter 07 remains **partial** pending remaining language review and independent engineering review. No physical test or high-voltage design release is claimed. **NO STACK / NO POWER**.

**Next active task:** Chapter 07 independent review — verify rectifier waveform and capacitor recharge conduction-angle models, cross-check ripple/ESR and source applicability, finish Korean table/terminology audit. Chapter 08 Clarke/Park transforms and PMSM FOC begins only after the Chapter 07 review gate passes.

**Canonical continuation prompt for both controls:**

Continue AI Electronics Lab autonomously from the latest GitHub state. Refresh main, PR #3/#4, active branch HEAD, dashboard, project state, operating protocol, AEL-002 power architecture documents, native KiCad schematic/PCB, source register, and exact-head Push/PR CI separately. Do not rely on prior chat summaries when GitHub can be checked. Continue the AEL-002 upstream auxiliary power comparison by obtaining an inspectable official iX700M DRIVE 400[V] Manual Ver1.4 or another official LS source that specifies its C1/C2 control-power input voltage, frequency, tolerance, startup sequence and isolation relationship. The official iX7M single-phase 230-V technical sheet already confirms L/N to L1/L3 for main power and L/N to C1/C2 for control power; preserve model-specific torque derating. The iX7NH Ver.1.1 evidence is also model/size-specific. Do not transfer iX7NH or iX7M ratings to iX700M or other variants. If the iX700M manual remains inaccessible, record that source-access blocker and leave its C1/C2 contract TBD rather than guessing. Keep AEL-002 source type, min/nominal/max voltage, continuous/peak power, isolation relationship, startup/hold-up/brownout, transient/EMI and ambient requirements TBD until supported by product evidence or user input. Preserve mandatory +3V3_MCU, conditional +5V_IF, conditional isolated +5V_BUS_ISO, and internal +1V2_CORE; do not assume 24 V, 48 V or mains-derived supply. Inspect native files and netlist/CI evidence, not prose alone. Diagnose the current PR #3 resistive zero-event and KiCad DRC failures without weakening assertions or hiding categories. Keep PR #3 and PR #4 Open/Draft/Unmerged. Record all durable user feedback, technical decisions, failures, exact test outcomes and next actions in GitHub during the same session. Add regression tests for repeatable process errors. Re-fetch changed files and commit metadata; inspect exact final SHA Push and PR CI separately. Report material delays and continue independent safe work during waits. Do not access my local device. NO STACK / NO POWER: no physical assembly, energization, motor drive or hardware tests.

## Chapter 07 CI #1150 correction — 2026-12-01

Push CI #1150 on SHA 1f4523bf790f860ae341a6ffb82e06b4810e40c4 found one new regression assertion mismatch: 85 of 86 scaffold tests passed; the KiCad job completed successfully. The chapter wording was made explicit and the assertion was preserved. Follow-up commit SHA: 6da5b96a0ae956ca4626540c14d10932a3c224f0. Do not idle-wait: continue review while exact-head CI starts. Keep PR #3 Open/Draft/Unmerged and NO STACK / NO POWER.


## Chapter 07 derivation expansion — 2026-12-01

Chapter 07 now includes a derivation supplement for the three-phase six-pulse rectifier average (60° line-to-line segment integration), capacitor charge/current/energy and sizing, SPWM/SVPWM voltage limits, dwell-time vector averaging, deadtime volt-seconds, ESR loss, RC precharge/discharge and regenerative/brake energy. The formula cards are 18. Prior exact-head Push CI #1152 passed on SHA 642526eac6c38182fff4f4f74507be5f6b69fda2 (86 tests + KiCad success); this derivation change needs a fresh exact-head run.


## Chapter 07 exact-head validation — 2026-12-01

Push CI #1153 succeeded on exact SHA 1f411d57f98e8f4fe7adf0af6c3eb977db96ae6a: scaffold 86 tests OK; KiCad job success. ERC 0 errors/0 warnings; DRC 0 geometry violations with 37 unconnected pads still present at placement-only stage. PR-triggered CI was not found for this SHA. Chapter 07 now contains 18 formula reading cards and a derivation supplement; it remains partial pending independent expert review, full Korean table audit and detailed rectifier waveform analysis. The current documentation closeout commit will need its own CI check. Next active task after the Chapter 07 review gate: Chapter 08 Clarke/Park transforms and PMSM FOC. NO STACK / NO POWER.


## Chapter 07 three-phase rectifier waveform refinement — 2026-12-01

The ideal six-pulse capacitor-input envelope model now distinguishes two estimates: 237 µF for the conservative assumption of no recharge during a full 60° interval, and 157.0 µF from a 2 µs discrete-time ideal-envelope/constant-power model at 380 V line-line, 50 Hz, 1 kW and 5% peak-to-peak ripple. The numerical model is validated by a new regression test. It omits finite source impedance, wiring inductance, diode drops/commutation overlap, ESR/ESL and thermal current stress. These are not AEL-002 component values. Continue Chapter 07 independent review and model refinement; Chapter 08 remains queued behind this review gate.


## Chapter 07 exact-head model regression — Push CI #1156

Push CI #1156 succeeded on content SHA 715253108261894af576800ae3370791b489ef84: 87 scaffold tests OK, KiCad job success. The added ideal 6-pulse rectifier-envelope model yields C≈157.0 µF for 380 V line-line, 50 Hz, 1 kW and 5% peak-to-peak ripple under zero-source-impedance, constant-power, instantaneous-clamp assumptions. The 237 µF full-60° no-recharge estimate remains a separate conservative bound. Neither is a component selection. Next active task remains Chapter 07 finite-source-impedance/diode-current/capacitor-thermal review and Korean table audit. PR CI remains unverified. NO STACK / NO POWER.


## Academy portal boundary alignment — 2026-12-01

The Engineering Academy README was corrected to match the AEL-002 iX7-style product concept: separate single-phase 220 VAC and three-phase 380 VAC product input variants; 24–48 VDC project candidate and BOOSTXL 12–60 VDC EVM remain separate low-voltage evaluation paths. It no longer describes AEL-002 as a 24–48 VDC bench prototype or 200/400 VAC as an unrelated product stage. Preserve NO STACK / NO POWER. The correction requires exact-head CI.


## Academy README alignment — exact-head Push CI #1158

The portal boundary correction passed Push CI #1158 on content SHA 4bcdf6a43f798b266013ccee578b40d272d3866c: 87 scaffold tests OK and KiCad job success. It now clearly separates the iX7-style 220 VAC single-phase / 380 VAC three-phase product input variants from the 24–48 VDC evaluation candidate and BOOSTXL's 12–60 VDC EVM range. PR CI for that SHA was not found. Continue Chapter 07 finite-source-impedance and capacitor thermal review; Chapter 08 remains queued.


## Chapter 07 phase-resolved bridge and PWM spectrum — current review gate

The continuous-current DC-choke six-diode model is implemented with per-phase R_s/L_s, upper/lower diode transitions, three-diode overlap, RK4 transfer and a phase-current KCL invariant. Its 380 V/50 Hz/1.889 A/0.50 mH case gives 2.688° overlap versus 2.693° analytical and 510.159 V average versus 510.141 V analytical. A separate illustrative triangular Q_rr pulse is a stress sensitivity, not a device model. The ideal min/max-injection PWM model gives 2.923 A capacitor ripple RMS versus 2.925 A Kolar-Round Eq. (28); FFT bins are recorded. Kolar Eq. (25) separated-band sum gives 3.9175 A; Eq. (26) fully correlated bound gives 5.5293 A.

**Not yet complete:** the continuous-current model is not the capacitor-input pulsed rectifier. Next build the phase-resolved capacitor-input six-diode/source-R-L/DC-link-capacitor coupled model and compare with the existing DC-side equivalent model. No actual diode or capacitor series is selected, so keep Q_rr/ESR(f,T)/K_f/thermal/lifetime inputs illustrative or symbolic. Chapter 07 remains partial. **NO STACK / NO POWER**.

### Chapter 07 finite-source model CI evidence — 2026-12-01
Push CI #1160 passed on exact content SHA 498ef34b7123011bbafb434fdff7012cf1fe1167: 89 scaffold tests OK, KiCad job success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. The model is a first-order DC-side equivalent with lumped R-L; the next gate is a phase-resolved six-diode source R-L model with commutation overlap/reverse recovery and PWM-band capacitor thermal-current analysis. Chapter 07 remains partial. **NO STACK / NO POWER**.


**추가 기술 구분:** Chapter 07에는 이제 연속 DC 전류 6펄스 브리지의 overlap-angle 근사식도 있다. 이는 stiff sinusoidal source 조건의 이론 참고이며, 커패시터 입력 정류기의 실제 펄스 도통/overlap을 대체하지 않는다. 다음 단계는 위상별 다이오드 상태를 직접 모델링하는 것이다.


**커패시터 열 모델 완료 기준 보강:** 제조사 시리즈별 주파수 보정계수와 ESR(f,T), 복합 주파수 손실 합산, 주변/코어 온도 및 수명 한계를 반영한다. 현재 저주파 정류 모델의 20 mΩ/5 K/W 예제는 가상 가정이며 제조사 열 한계를 의미하지 않는다.


### Chapter 07 exact-head CI #1163 and next review gate
Push CI #1163 succeeded on content SHA 3cfee5e663b2ea50cac89f4ac14b262dbba95be2: 89 scaffold tests OK; KiCad success; ERC 0/0; DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. Chapter 07 has 26 formula cards and manufacturer-backed frequency-dependent capacitor loss/thermal guidance. Continue with phase-resolved six-diode commutation/reverse-recovery and PWM-band capacitor-current/thermal analysis; Chapter 07 remains partial. **NO STACK / NO POWER**.


### Exact-head Push CI #1166
Content SHA a17214fe61411a97172f675824b0ee862c7032d7 passed Push CI #1166: 93 scaffold tests OK, KiCad job success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR CI was not found. The capacitor ripple note now includes both separated-band quadrature (3.9175 A) and fully correlated worst-case sum (5.5293 A) per Kolar-Round Eqs. (25)–(26). **NO STACK / NO POWER**.


### Exact-head Push CI #1167
SHA e13766d08a3a4475015e3ba41fe898169058e6af passed Push CI #1167: 93 scaffold tests OK, KiCad success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR CI was not found. Follow-up review keeps T_core and T_can separate; exact capacitor series remains unselected.


### Exact-head Push CI #1168 — final reviewed state
SHA ec74d3eba7fb0897a5089397021ff4c57f045c50 passed Push CI #1168: 93 scaffold tests OK, KiCad success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. The core/can temperature notation is corrected: T_core=T_amb+ΔT_core; T_can is estimated separately from ESR loss and can-to-ambient thermal resistance. **NO STACK / NO POWER**.



## Previous task — Chapter 07 capacitor-input phase-resolved rectifier

Continue from the latest GitHub state, not conversation assumptions. Refresh PR #3 active branch HEAD, PR #3/#4, main, dashboard, project state, operating rules, Chapter 07, source register, lesson checklist, language policy/audit, and exact-head Push/PR CI. Implement and independently verify the phase-resolved three-phase six-diode capacitor-input rectifier/DC-link model; compare against the existing DC-side equivalent and continuous-current DC-choke models. Keep Q_rr explicitly bounded and stress-only unless a selected diode datasheet supports a more detailed model. Keep iX7 single-phase 220 VAC and three-phase 380 VAC as separate product variants; keep AEL-002 24–48 VDC evaluation candidate separate from BOOSTXL 12–60 VDC EVM range. Do not invent exact diode/capacitor series values. Add regression tests without weakening existing tests, update all governing records and experiment notes, re-fetch every changed file, inspect the complete diff, and inspect final exact-SHA Push CI and PR CI separately. Do not idle-wait for remote jobs. Preserve PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER, no local-device access.



## Next active task — exact-head CI closeout and full-model transient/harmonic cross-validation

Continue autonomously from the latest GitHub state. Refresh main, PR #3/#4, active branch HEAD, dashboard, PROJECT_STATE, operating protocol, Chapter 07, source register, checklist, language policy/audit and exact-head Push/PR CI. First inspect the exact current HEAD and obtain the matching Push CI run from an Actions run-list interface; the currently available commit-run wrapper exposes PR-triggered runs only. If Push CI cannot be queried, explicitly record it as unverified and continue useful engineering work without idle-wait. Inspect PR-triggered CI separately and never infer a pass from a previous SHA.

The Lian–Perkins–Lehn (2008) DCM reference now reconstructs six 60° sectors and calculates current space-vector harmonics h=−17,−11,−5,1,7,13,19 and DC-link harmonics h=0,6,12,18. Figure 10/11 approximate bar values and digitization uncertainties are documented and covered by tests. Next, validate these tests on exact HEAD; then compare full six-diode resistive-load production and independent active-set MNA waveforms/harmonics against the reduced DCM reference under the matched Lian conditions. Do not claim full-model pointwise equality with the reduced two-diode mode where commutation/overlap changes the operating mode.

Extend the full six-diode resistive-load event timing and test 0.50 / 0.25 / 0.125 µs convergence, current-zero interpolation and diagnostic transition hysteresis sensitivity. Confirm hysteresis does not feed back into electrical states. Preserve the constant-power case as the unchanged default, existing independent active-set MNA cross-checks, six diode branch-current complementarity and three-phase KCL. Q_rr remains symbolic and stress-only.

Keep iX7 220 VAC single-phase and 380 VAC three-phase separate, AEL-002 24–48 VDC separate from BOOSTXL 12–60 VDC, PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER, and no local-device access.

## Next active task — refine and diagnose the Lian capacitor-current waveform mismatch

**Exact isolated failure on SHA `00aa4ced16a57be9add05dee3151688894b0c709`:** `test_lian_matched_full_six_diode_waveforms_and_harmonics` fails only at the Lian reduced-DCM comparison for waveform column 2 (capacitor current): relative RMS error = `0.1252814657142626`, limit = `0.12`. The isolated job ran in 2.885 s and emitted the full traceback. VDC and rectifier-current comparisons passed before the failure.

**Next action:** refine the matched line-cycle sample grid from 12,000 to 30,000 samples/cycle while retaining the 12% capacitor-current threshold. Print all three relative RMS errors before assertions. Run the isolated regression and full suite on the new exact SHA. If the error remains, independently investigate time origin, initial conditions, midpoint integration error, source-loop equivalence and DCM conduction-mode differences. Do not increase tolerances or suppress harmonics without a physics-backed explanation.

**CI safeguards:** `cancel-in-progress: false`; isolated Lian job timeout 5 min; scaffold timeout 15 min. A full suite that exceeds its bound must be reported as timed out, not passed.

**Acceptance:** all Lian waveform errors meet existing thresholds on the refined grid; independent active-set MNA phase and six branch-current comparisons/harmonics pass; KCL and complementarity remain intact; exact Push and PR CI outcomes recorded separately.

**Safety:** NO STACK / NO POWER. PR #3 remains Open/Draft/Unmerged; PR #4 remains Draft. No physical assembly, energization, motor drive, HIL or hardware tests.

## Canonical continuation prompt for both controls

Continue AI Electronics Lab autonomously from the latest GitHub state. Refresh main, PR #3/#4, active branch HEAD, dashboard, PROJECT_STATE, operating protocol, Chapter 07, source register, checklist, language policy/audit and exact-head Push/PR CI. First fix the stale repository-contract assertion that still expects scaffold timeout-minutes: 15 although the workflow intentionally uses 30; preserve the assertion and all tests. Then re-run exact-head Push CI and profile the full scaffold suite because run 46777546941 was cancelled at its 30-minute bound after the last visible unittest completion; do not guess which test is slow. The 30,000-sample Lian isolated regression passed with relative RMS errors 0.0009337089 / 0.0361232701 / 0.0474434970 and unchanged 1% / 12% / 12% limits. KiCad netlist mapping passed 43/43 across 13 components/footprints, ERC 0 violations, DRC 0 geometric violations and 37 expected unrouted pads at the NO STACK / NO POWER placement checkpoint. PR-triggered CI for SHA 71e8be158f4ac432f2b0efda4b17956512bc795c was not found and remains unverified. Keep cancel-in-progress false, Lian timeout 5 min, scaffold timeout 30 min and KiCad timeout 20 min unless profiling justifies a bounded change. Preserve six-diode KCL/branch complementarity, Q_rr stress-only/no-feedback, reduced two-diode DCM versus full six-diode MNA boundaries, and constant-power versus equivalent-resistive load distinction. Record evidence immediately in GitHub and re-fetch changed files. PR #3 Open/Draft/Unmerged; PR #4 Draft; NO STACK / NO POWER; no local-device access.


## 2026-12-02 — exact-head CI #1294 closeout and corrective action

- Repository: u-lec-sam/ai-electronics-lab; branch: agent/ael-002-48v-modular-servo-brief; inspected HEAD: 71e8be158f4ac432f2b0efda4b17956512bc795c; default main: 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #3: Open / Draft / Unmerged, head 71e8be158f4ac432f2b0efda4b17956512bc795c; PR #4: Open / Draft / Unmerged. No merge, rebase, stack, or local-device access.
- Push workflow run #1294 / 46777546941, event push, exact SHA 71e8be158f4ac432f2b0efda4b17956512bc795c: overall Completed / Cancelled, not green.
- lian-regression: Success. One test / 7.401 s. Relative RMS errors: VDC 0.0009337089 (0.09337%, limit 1%); rectifier current 0.0361232701 (3.6123%, limit 12%); capacitor current 0.0474434970 (4.74435%, limit 12%). The 30,000-sample-per-60-Hz-cycle matched test passes without changing thresholds. The prior 12,000-sample capacitor-current error 0.1252814657 (12.5281%) against 0.12 remains historical failure evidence.
- kicad: Success. Netlist validation reports 43 schematic pin-to-net assignments across 13 components and 43/43 corresponding PCB pad-net assignments across 13 footprints; no copper routing. ERC reports 0 violations (0 errors / 0 warnings). DRC reports 0 geometry violations, 37 unconnected pads, 0 footprint errors. The 37 unrouted pads are explicitly accepted only at the NO STACK / NO POWER placement checkpoint; this is not routed-board or powered validation. Artifact kicad-validation-reports-71e8be158f4ac432f2b0efda4b17956512bc795c (ID 15557500511; 5,212 bytes) was uploaded.
- scaffold: Cancelled after 30 minutes. Structure/table validation and F280039C symbol pin-type validation passed. The repository-contract test test_ci_preserves_running_jobs_and_isolates_lian_regression emitted FAIL because its assertion still expected timeout-minutes: 15, while the intentional workflow setting is now timeout-minutes: 30. This is a stale test expectation, not a reason to revert the bounded timeout. The test must assert 30 minutes; no assertion is removed and no engineering threshold is relaxed.
- The last visible unittest completion in the scaffold log was the Q_rr stress-only/no-feedback test at 00:18:21 UTC; no final unittest summary was emitted before cancellation at 00:47:34 UTC. Logs do not establish which subsequent test or process consumed the remaining time. Profile the full suite after correcting the stale assertion; do not speculate about the exact slow test.
- Exact-SHA check-runs show only the three Push jobs above. The PR-triggered workflow-run lookup returned no PR run; PR CI remains unverified, not passed.
- Corrective source change in this commit: update the repository contract to expect the existing 30-minute scaffold bound. Preserve cancel-in-progress: false, Lian 5-minute bound, KiCad 20-minute bound, all test coverage and numerical thresholds.
- Preserve three-wire KCL, all six diode branch-current direction/complementarity constraints, Q_rr stress-only/no-feedback, reduced two-diode DCM versus full six-diode active-set MNA boundaries, and the distinct constant-power / equivalent-resistive load laws.
- Safety: NO STACK / NO POWER. No physical assembly, power application, motor drive, HIL, or local-device access.

Next task: re-run exact-head Push CI after this contract correction; inspect the full scaffold job log and profile any remaining long-running suite segment. Check exact-head PR-triggered CI independently. Do not increase timeouts or reduce test coverage without measured runtime evidence.


## 2026-12-02 — Push #46788590952 scaffold 30-minute cancellation

- Exact candidate SHA: `4b248f6d550101f12405e1ed2648cddb82e7fc32`; Push run #46788590952 completed with overall conclusion `cancelled`. Lian regression and KiCad jobs succeeded; scaffold job 143144892607 was cancelled at the configured 30-minute job limit (log cancellation 02:06:56 UTC).
- Scaffold steps 1–5 succeeded, including repository structure/table validation and F280039C electrical pin-type audit (100 audited MCU pin types). Step 6, `Test repository and recursive-improvement contracts`, was cancelled. Steps 7–10 (C syntax, AEL-002 parameter schema/provenance, parameter-store host tests, payload codec host tests) were skipped. No full unittest summary exists.
- Correction: the full logs show the Qrr stress-only/no-feedback test completed 'ok' before cancellation; Qrr was not the stalled test. The next name-sorted candidate is the resistive-load current-zero event timing test, but buffered unittest output means the active test at cancellation is not proven. See the 2026-12-02 correction below.
- The earlier apparent repeated Q_rr stall was a log-buffering misinterpretation; both retrieved logs show the Qrr test passed.
- Lian regression passed: 30,000 samples / 60-Hz line cycle; relative RMS errors VDC 0.0009337089330984141, rectifier current 0.0361232700602991, capacitor current 0.04744349699772158. Existing 1% / 12% / 12% thresholds unchanged.
- KiCad passed: 43 schematic pin-to-net assignments across 13 components and 43 matching PCB pad-net assignments across 13 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations, 37 unconnected pads and 0 footprint errors. The 37 unconnected pads are consistent with the placement-only checkpoint; no copper routing is claimed.
- PR #3 remains Open/Draft/Unmerged at this SHA; PR #4 remains Open/Draft/Unmerged. No PR-triggered run was returned for this exact SHA; PR CI is unverified, not passed.
- Do not claim full-suite completion. Do not change the 30-minute timeout, test coverage, thresholds, model constraints or safety boundary without measured evidence and a separately reviewed change. **NO STACK / NO POWER**.

**Active next task:** diagnose the Q_rr waveform no-feedback test's runtime and computational complexity; reproduce it independently and preserve its waveform-invariance assertion. Then rerun exact-head Push and separately verify PR CI.


## 2026-12-02 — correction: Qrr test passed; next candidate is resistive event timing

Full scaffold logs for both cancelled runs #46788590952 (SHA 4b248f6d...) and #46792811794 (SHA 92552170...) show 'test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok'. Qrr completed; it was not the test left running. The earlier diagnosis naming Qrr as the stall was incorrect and is superseded by this note.

The next test in the name-sorted SixDiodeCapacitorInputTests order is 'test_resistive_load_current_zero_event_timing_converges', which calls the six-diode model at 0.50, 0.25 and 0.125 µs with the equivalent-resistive load. However, unittest progress output buffers the next test's start line until it completes; therefore the missing line does not prove that this exact method was active at cancellation. Treat it as the first candidate to isolate, not a confirmed root cause.

Corrective CI instrumentation: the full suite now runs as 'python -u -m unittest ...' to expose test starts immediately; a separate 5-minute 'resistive-zero-event-probe' repeats the exact three calls and event-time convergence assertions with per-run wall-time output. The separate 5-minute Qrr probe remains a no-feedback invariant check, not a stall diagnosis. No solver equations, test coverage, timesteps, tolerances or thresholds were weakened. Full-suite summary is still absent; later C syntax/schema/host-test stages remain unverified on the cancelled runs.


## 2026-12-02 — isolated probe harness correction

The first Qrr runtime-probe job failed immediately with `ModuleNotFoundError: No module named 'evals'` because executing a script under `scripts/` places that directory, not the repository root, at `sys.path[0]`. This was a probe harness/import-path failure, not a Qrr simulation or invariant failure. Both Qrr and resistive-zero-event probe scripts now prepend the repository root to `sys.path`; rerun them on a new exact SHA before interpreting timing. The full unittest suite's module invocation is separate and was not affected by this script import issue.

## 2026-12-02 — exact-head #46797207876 diagnostic closeout

See [Experiment 0006](experiments/0006-resistive-zero-event-diagnostic.md). The isolated resistive probe exposed timestep-sensitive event-key lists; the full scaffold cancellation is still not localized. The probe now prints event-key distributions and first-difference context before retaining the original assertion.


## 2026-12-02 — final remote status boundary

The diagnostic persistence chain was fast-forwarded to the active branch with an expected-SHA lease. Its pre-refresh HEAD was `9ace4635a2d06342aae4f9f231ecd66034dc73c4`. PR #3/#4 were re-queried and both remain Open/Draft/Unmerged. For that pre-refresh SHA, the available connector returned no combined status contexts and no PR-triggered workflow runs; it does not expose Push-run listing. Do not claim exact-head Push or PR CI success until the new SHA is independently checked. The only verified mixed-result run is #46797207876 on parent SHA `90239a99...`.


## 2026-12-02 — Chapter 07 회생 에너지 학습 문제 추가

Chapter 07에 일곱 번째 계산 연습을 추가했다. 가상 470 µF / 500 V 커패시터에 20 J가 회생될 때 최종 버스 전압은 약 578.88 V이며, 550 V까지의 에너지 여유는 12.3375 J, 초과 에너지는 7.6625 J다. 계산은 기존 E=½CV² 식에서 유도했고 예제값은 AEL-002 사양이 아니다. Source review and independent technical review remain open.


## 2026-12-02 — Chapter 07 seven-exercise closeout

Chapter 07 now has seven worked exercises, including a regenerative DC-link energy margin calculation. The final content was added after the tested SHA 90239a99, so exact-head Push/PR CI remains unverified. The last parent run #46797207876 had Qrr/Lian/KiCad success, resistive event-key failure and scaffold cancellation; do not transfer those results to the new HEAD. The current branch's pre-closeout HEAD was `eb5c20c47a050fe84c835937938ac6844a1ce002`. PR #3/#4 remain Open/Draft/Unmerged; NO STACK / NO POWER.


## 2026-12-02 — current active development batch

Working branch: `agent/ael-002-mna-event-heartbeat-20261202`, based on active HEAD `12f5b7daeede73df211d4d37847434f9c5d81762`. Changes staged on this branch:
- Isolated RK4 cross-check stage timers and a 10-minute exact-method CI job; the test's existing assertions are unchanged.
- Full-suite runner with per-test start/end and 30-second heartbeat, without changing discovery or suite timeout.
- Diagnostic comparison of the resistive current-zero event sequences against independent active-set MNA.
- AEL-002 C11 capture between `ADC_VREFHI_TBD` and `AGND`, with both PZ VREFHI pins connected; provisional 0603 footprint and effective capacitance/MPN remain TBD.
- Exact-target VREF design gate and source-review register updates.
- Corrected cancellation candidate: after Qrr, the next lexicographic method is `test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence`; resistive current-zero timing is later and separately failing.
- New changes are not yet validated by exact-head Push or PR CI. Refresh both independently after fast-forwarding the candidate branch. Never merge PR #3/#4; **NO STACK / NO POWER**.


## User-facing progress and latency reporting

- Do not leave the user waiting silently during GitHub or other tool operations. When a repository lookup, CI run, file inspection, or multi-step operation is taking noticeable time, send a concise progress message in the conversation as soon as practical.
- Work incrementally and report useful verified findings while continuing. Do not withhold all results until a long workflow finishes.
- Explicitly identify the current stage (repository/HEAD lookup, file review, implementation, validation, commit/PR) and distinguish a slow response from an actual tool/API failure.
- If an operation is blocked, times out, is cancelled, or cannot be verified, say so promptly. Never imply that a cancelled or uncompleted operation succeeded.
- Before claiming that an instruction or decision is persisted, verify the corresponding GitHub file/commit.
- Keep progress reports concise and factual; do not send repetitive status-only messages when there is no new information.



## 2026-12-02 — verified C11 KiCad and remaining test diagnosis

- Exact PR CI #46808670972 / SHA `0dd9c49f46c0244023503c7f8b80c5c7482904b9`: C11 native capture validated (47/47 schematic and PCB pad-net assignments, ERC 0/0, DRC 0 geometry, 40 expected unrouted pad islands, 0 footprint errors). Artifact 15570271887.
- Qrr, Lian, RK4 and MNA diagnostic passed; raw zero-event probe retains its failure; scaffold failed because explicit top_level_dir made evals non-importable. RK4 is ruled out as 30-minute stall cause (32.854 s). The next method after RK4 is independent active-set MNA waveform comparison.
- Follow-up branch `agent/ael-002-ci-fixes2-20261202` removes explicit top_level_dir while retaining root sys.path and extends hysteretic event timing comparison to 62.5 ns. Exact-head CI is pending.
- See Experiment 0007 for current-zero versus hysteretic conduction-state findings. Do not change the original raw event assertion until the event definition is reviewed.
- NO STACK / NO POWER; PR #3/#4 remain Open/Draft/Unmerged; never merge.


## 2026-12-02 — bounded post-Qrr isolation added

The current candidate adds a 10-minute post-Qrr test slice with 30-second per-method heartbeat, in addition to the full-suite heartbeat. It runs all methods lexicographically after Qrr in the same class and preserves their existing assertions. The MNA event diagnostic now extends to 31.25 ns; its output is pending. The previous PR run #46809204345 on SHA 53c7 still had the full-suite test step in progress at the last poll. C11 KiCad validation on SHA 0dd9 passed (47/47 nets, ERC 0/0, DRC 0 geometry / 40 expected unrouted pads). Keep raw zero-event assertion unchanged; NO STACK / NO POWER; never merge PR #3/#4.


## 2026-12-02 — current active HEAD d31dccc

Active branch HEAD is `d31dccc67241b75c342a78262ec01ecf9b7d3584`; main is `7262e002473f1cc39924d5c803ba9ee557f6b819` (983 ahead / 0 behind). PR #3/#4 remain Open/Draft/Unmerged. Exact Push runs #46811550556 and #46811874874 pending; PR CI #46811881708 pending. Prior run #46809204345 on SHA 53c7 is still in progress at last poll and does not validate this HEAD.

Current changes: Chapter 07 has seven worked exercises; Experiment 0007 and the F280039C VREF gate are Korean-first. C11 is a provisional TDK C2012X7R1A475K125AC 4.7 µF / 10 V / X7R 0805 candidate (Commercial Grade, AEC-Q200 NO). The custom footprint uses TDK PA/PB/PC midpoint geometry, is placed at (91,108) rotated 180° with VREFHI pad toward U1, and deliberately has no generic 3D model. Effective capacitance approval and exact-head KiCad DRC remain open. Historical KiCad #46808670972 applies only to the old 0603 placement.

A 10-minute post-Qrr test slice with 30-second per-method heartbeat was added alongside the 30-minute full suite. Preserve all existing assertions. NO STACK / NO POWER; no local-device access; never merge PR #3/#4.


## 2026-12-02 — continuation from snapshot parent 5841646172acf532ed8a7906b02fd2a199297328

The next exact branch HEAD is the documentation-only descendant of snapshot parent 5841646172acf532ed8a7906b02fd2a199297328; refresh the branch ref before continuing. Main HEAD is 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #3/#4 remain Open/Draft/Unmerged. Exact Push run #46811991609 and PR run #46811997115 were pending at snapshot time.

Continue by polling those exact-SHA runs separately. Inspect previous PR run #46809204345 on SHA 53c7 after completion; its scaffold heartbeat step was still in progress. Then inspect the new 10-minute post-Qrr slice and full-suite heartbeat, preserving every assertion. Run the 31.25 ns MNA event-time comparison and inspect the new C11 0805 KiCad ERC/DRC. C11 remains a provisional TDK C2012X7R1A475K125AC candidate; verify guaranteed effective capacitance and land-pattern approval before release. Chapter 07 has seven worked exercises and source review remains open. NO STACK / NO POWER; no local-device access; never merge PR #3/#4.

Next operator prompt: Continue AI Electronics Lab from the refreshed exact branch HEAD. Poll Push and PR CI separately; inspect run #46809204345 after completion; verify the 10-minute post-Qrr slice; compare 62.5 ns and 31.25 ns event times against active-set MNA; validate the C11 0805 KiCad netlist/ERC/DRC; continue Chapter 07 source review and C2000 control-board work. Preserve all tests, thresholds, KCL, branch-current and waveform assertions. Record verified results with SHA-guarded commits.


## 2026-12-02 — AEL-002 auxiliary-power research refresh

- Refreshed exact repository state and confirmed PR #3/#4 remain Open/Draft/Unmerged. PR #3's current PR run #1459 had zero-event assertion failure and KiCad DRC validator failure; see Experiment 0006 and PROJECT_STATE for exact SHA/run details.
- Verified actual schematic/PCB power nets; +5V_IF, +5V_BUS_ISO and auxiliary input connector remain absent.
- Added model-scoped iX7NH Ver.1.1 C1/C2 200–240 Vac evidence, explicitly not an AEL-002 input decision or proof of galvanic isolation. Standardized +5V_BUS_ISO naming.
- Next task is exact official iX7M/iX700M manual comparison and source-contract gap analysis. No source or regulator selection without evidence.
- **NO STACK / NO POWER**; never merge PR #3/#4.


## 2026-12-02 — iX7 variant-specific source research

- Official iX7M single-phase 230-V technical sheet confirms separate main and control AC input terminal groups (L1/L3 and C1/C2 respectively) with model-specific torque derating.
- Official iX700M Ver1.4 manual is listed by LS Mecapion, but its attachment download endpoint returned an access-error page. C1/C2 voltage remains TBD until an inspectable official source is obtained.
- Continue source research without transferring ratings between iX7 variants. PR #3/#4 remain Open/Draft/Unmerged; **NO STACK / NO POWER**.
