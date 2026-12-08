# Current Project State

**Snapshot date:** 2026-11-27  
**Repository:** `u-lec-sam/ai-electronics-lab`  
**Default branch at snapshot:** `main`  
**Status:** recursive-improvement and one-button operator contracts merged into main; one-button branch CI passed; main CI run 34 was running at snapshot time.

## Verified repository state

- Public GitHub repository; connected GitHub integration has read/write permissions.
- MCU families in scope: STM32, TI MSPM0, C2000, MSP430, ESP32, and future profiles.
- Active hardware project: AEL-001, STM32G0B1CET6 LQFP48 sensor and I/O reference board.
- AEL-001 is a preliminary design brief only.
- No committed native KiCad schematic or PCB was present at the baseline inspection.
- Firmware is a portable C scaffold, not a flashable target image.
- CI has a scaffold validation job and conditional KiCad ERC/DRC steps; baseline KiCad files were absent.
- Latest inspected main commit at baseline: `ccdf16b1fbb3c1b594440d9f7ccc63e05c53b89e`.
- Six recent GitHub Actions runs were listed; the latest inspected run completed with conclusion `success` for that commit. This confirms the configured workflow completed, not electrical correctness.

## Open engineering decisions for AEL-001

1. Input connector, voltage range, and maximum input current.
2. Board current budget and 3.3 V load budget.
3. Regulator selection and thermal/power analysis.
4. Reverse-polarity, overcurrent, ESD, and transient protection.
5. Exact MCU pin and alternate-function allocation from the LQFP48 datasheet.
6. Oscillator/RTC requirements.
7. Connector pitch, board outline, mounting, and assembly constraints.

## Latest scaffold improvement

- Candidate branch: `agent/recursive-evaluation-bootstrap`
- Candidate commit: `558fcbaa3fbb7c5c8dd0ed7a4a8f57084861ab49`
- GitHub Actions run 19: success.
- Repository-contract tests, scaffold validation, and C syntax check: passed.
- KiCad checks: skipped because no native KiCad files exist.
- Pull request #1: merged into main.
- Merge commit: `39136ea018436c2699988b307bbc91d5fe28f6b4`.
- Post-merge GitHub Actions run 23: success.

## One-button operator loop

- Protocol: `docs/ONE_BUTTON_OPERATOR_LOOP.md`.
- Pull request #2: merged into main.
- Merge commit: `b322b15e3f85f6b4981964d1dfda9b04f1042fc5`.
- Candidate CI run 32: success; repository validation, six contract tests, and C syntax check passed.
- Two earlier candidate CI runs failed because assertions did not match the documented wording. The assertions were corrected; the failures remain in Actions history.
- KiCad ERC/DRC were skipped because native KiCad files do not yet exist.

## Next action

1. Verify STM32G0B1CET6 LQFP48 package pins, power requirements, and alternate functions from official ST documentation; create a source-linked pin allocation and provisional power-tree proposal.

## Confidence and limitations

This snapshot is a dated summary, not a substitute for live repository reads. Refresh it from GitHub before relying on it. No schematic, PCB, firmware build, or hardware measurement is claimed.


## 2026-11-30 — session persistence failure and corrective action

- User identified a recurring process failure: workflow improvements and commitments were being discussed in chat without being consistently propagated into the repository's governing behavior rules and regression suite.
- Root cause confirmed by inspection: the recursive-improvement protocol described a record step, but completion was not gated on verified GitHub persistence; repository contract tests checked document existence/wording, not session closeout behavior.
- Corrective candidate branch: `agent/mandatory-session-closeout`.
- Changes: mandatory closeout gate in `docs/RECURSIVE_IMPROVEMENT.md`; persistence rules in `docs/ENGINEERING_RULES.md`; closeout contract and active AEL-002 next task in `docs/ONE_BUTTON_OPERATOR_LOOP.md`; new `docs/SESSION_CLOSEOUT.md`; regression assertions in `evals/test_repository_contract.py`.
- Candidate validation: pending GitHub Actions for the exact PR head at the time of this record. Do not claim tests passed until CI reports the result.
- Verification status: source writes returned commit SHAs; full branch/PR content re-fetch and exact-head CI inspection remain required before calling this corrective action complete.
- Safety: NO STACK / NO POWER remains unchanged.


## 2026-11-30 — cross-chat continuation requirement

- User reiterated that the next-task action button may not carry over into a new chat and requires a second button that copies a complete continuation prompt.
- Canonical requirement: every substantive response includes both Run next task and Copy for new chat, with identical prompt content. The prompt must direct the new chat to refresh GitHub and resume from repository state rather than depend on hidden chat context.
- Recorded in README, recursive-improvement protocol, session closeout, one-button operator loop, and regression tests. Do not report complete until exact PR-head CI and GitHub re-fetch verification pass.


## 2026-12-02 — conversational feedback capture and wait-efficiency incident

- User asked whether the preceding work had involved unnecessary waiting and how many minutes were spent. The available conversation did not provide reliable active-work telemetry; therefore active analysis/development duration is **unknown** and must not be inferred from elapsed time or a visible spinner.
- The previous response cited a roughly 30-minute CI interval and a roughly 29-minute interval without new test output, plus a later 30-minute wait/cancellation. These are reported elapsed intervals from the preceding incident summary, not independently re-verified in this session; exact job/run provenance and timestamps remain to be refreshed from Actions before treating them as audited measurements.
- User clarified the objective: do not force all work to be short; allow long work when technically necessary, but eliminate unnecessary idle waiting.
- Durable requirement: every user turn, including ordinary questions and complaints, must be screened for project-relevant feedback and logged in the same session when it contains a reusable decision, correction, failure, or improvement. No explicit GitHub-write request is needed.
- Process changes proposed on branch agent/mandatory-session-closeout: conversational feedback capture, explicit active-work vs necessary-wait vs avoidable-idle accounting, stalled-job diagnosis, reasonable polling, independent work during pending CI, and no arbitrary short cap on legitimate engineering analysis.
- Regression coverage added/updated in evals/test_repository_contract.py to enforce these operating rules.
- Exact candidate commit, re-fetch verification, and exact-HEAD CI are pending at the time of this state update; do not claim validated or merged until verified.
- Safety: NO STACK / NO POWER. PR #3 remains unmerged.


## 2026-12-02 — exact test failure and correction

- Actions run 46822072323 on candidate SHA fb3807cf8f58c3f5cc686756b38aa115da9ff1ef: scaffold validation passed; 9 repository contract tests ran, with one failure in the new conversational-feedback test due to an assertion wording mismatch ('explicit write this to github' versus policy wording 'explicitly say write this to github').
- KiCad job succeeded but KiCad install/ERC/DRC were skipped; no hardware/CAD validation is claimed.
- Inspected the full job log and corrected the assertion. Correction commit: d7a3e2e67de360923a7fcd4bd0978ff2ab570eae.
- All seven changed files were re-fetched and content markers verified at that commit. No exact-head CI run for the corrected SHA has yet been observed; prior failure is not attributed to the corrected SHA, and no pass is claimed.
- Next action: obtain and inspect CI for the exact corrected branch/PR head. PR #3 remains unmerged; NO STACK / NO POWER.


## 2026-12-07 — user trust concern, continuation-control regression, and ADC review

- User explicitly questioned whether recursive improvement is actually being performed and expressed serious concern after repeated missing Copy controls and uncertain GitHub persistence. Treat this as a high-priority reliability incident, not a cosmetic preference.
- Live repository baseline checked: main 3d9c08d701631d4adb2892d56fb4308d08659c0b; PR #3 and PR #4 remain open/draft/unmerged per the latest open-PR search. Branch comparisons: PR #3 1,739 ahead / 2 behind; PR #4 28 ahead / 3 behind. Do not merge/rebase either PR.
- Exact SHA CI queried once per event: PR #3 cf9b4148f7a556dd4bb1eb6653e26cc0c46ad1ac, Push run 47775538389 success, PR run 47775543350 success. PR #4 6b62f195643299283d094d3685bbaa2dbac9d763, Push run 47721468007 success, PR run 47721473264 success. Main SHA Push run 47047728894 success; no PR-event run. These checks validate only the specified SHAs.
- The Run + Copy requirement exists on PR #4 but is absent from main's operator contract. The assistant also omitted the Copy control in a response despite the requirement. Corrective documentation on this branch adds a pre-send rendering checklist, same-prompt invariant, and CONTROL UNAVAILABLE fallback. Hosted UI rendering cannot be validated by repository CI.
- TI official SPRUIW9C Rev.C PDF and TOC were found. TOC identifies §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883, and Chapter 16 register section §16.15 beginning p.1891. PDF body extraction/open failed in this session; do not mark the requested section bodies, Figures 16-12–16-18, or register definitions reviewed. TRM review remains OPEN.
- Preserve prior verified SPRSP61C Rev.C per-module ADC clock / per-SOC trigger and ACQPS / tSH,tLAT,tEOC,tINT / Figure 6-45 SOC0 ordering preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not invent SYSCLK, PRESCALE, SOC numbers, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR or PWM deadline.
- OPAx320 SBOM437G Rev.G remains unavailable; transient BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER. PR #3 remains unmerged.
- Next action: complete the response-control corrective branch commit and exact-head CI inspection, then resume official TI PDF acquisition by an alternate official delivery route without substituting nonofficial or other-family documentation.



## 2026-12-07 follow-up — official TI PDF parser reach and CI recheck

### Official-source retrieval result (SPRUIW9C Rev.C only)

The official TI PDF is accessible at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF reader identifies the document as **TMS320F28003x Real-Time Microcontrollers Technical Reference Manual**, literature number **SPRUIW9C**, revised March 2024. This confirms document identity and revision.

A new full-document open through TI's own PDF URL returned a parsed document of 13,268 lines, but the extracted body stops around printed page 182. The ADC Chapter 16 body (printed pages 1849 onward) is therefore not present in the retrieved text. Searches within the opened PDF locate only table-of-contents entries, not the ADC body. Direct page-anchor opens for printed pages 1876, 1878 and 1930 still return an internal error.

The official TI PDF's indexed table of contents confirms:
- Figures 16-12 and 16-13: 12-bit ADC timing in early/late interrupt modes, printed pages 1876–1877.
- Figures 16-14 through 16-18: synchronous/asynchronous operation examples, printed pages 1878–1881.
- Table 16-44: ADCSOCPRICTL register field descriptions, printed page 1930.
- Tables 16-51 onward: ADCSOCxCTL register field descriptions, beginning printed page 1951.
- Chapter 16 register section starts at printed page 1891.

These are page/title indexes only. No waveform detail, synchronization condition, arbitration behavior, timing field semantics, register bit positions, reset values or field descriptions were extracted from those entries. Do not treat a figure title or table index as its contents.

**Disposition remains OPEN / NOT SIGNED OFF.** The retrieval limitation is the TI PDF text-delivery/parser boundary, not evidence that the manual is unavailable. No nonofficial copy, other MCU family, or API-only substitute was used to fill the gap. Next allowed attempts: official TI document endpoint variants/localized TI-hosted URL and TI official HTML document landing page/download links; if those fail, retain the explicit blocker and do not infer.

### Exact-head CI recheck (before this follow-up commit)

- PR #3 branch was identical to `67e5f95e8e0d899f55b0def11a036dbc27de6777`; exact-SHA Push run `47778793673` and PR run `47778800196` both completed **success**. Jobs scaffold, QRR runtime probe, PWR model validation, RK4 crosscheck, resistive zero-event probe, KiCad, MNA compare, Lian regression and post-QRR slice all succeeded in both runs.
- PR #4 branch was identical to `ff37669bdbb2d6b71997b4d6a8e940b89a6b1931`; exact-SHA Push run `47778812024` and PR run `47778823326` both completed **success**. Scaffold and KiCad jobs succeeded.
- The PR #4 repository contract regression `test_response_delivery_contract_documents_both_controls_and_limit` is present and checks the dual controls, shared canonical prompt, response-rendering limitation, and closeout incident.
- These CI results validate the named pre-follow-up SHAs only. They do not validate the new documentation commit created by this follow-up.

### Preserved project constraints

Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. Do not select SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline. Preserve the separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable; transient status is **BLOCKED / NOT RUN**.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 and PR #4 remain unmerged; do not merge or rebase.



## 2026-12-07 exact-head CI failure diagnosis and remediation

Latest pre-remediation PR #4 HEAD was 7f9fabc8cb6c3a4a54fca5bbc9f719d81cc6488c. Exact-head Push run 47780537173 and PR run 47780546414 both completed **failure**. The KiCad jobs succeeded; the scaffold job failed in the repository contract test.

Both runs failed the same parameterized assertion: test_cross_chat_continuation_has_run_and_copy_contract for operator document, expected text no physical assembly. The current canonical prompt had the words “physical assembly” but not the exact contiguous phrase “no physical assembly”. The new response-control regression test itself passed. This is a real documentation/test contract mismatch, not a CI infrastructure failure.

Remediation: update the canonical prompt to explicitly say “No physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing”; keep that exact same prompt for both Run and Copy controls. Re-run exact-head CI on the resulting new commit; do not claim this remediation is validated until those runs complete.

PR #3 at HEAD 3ad4117e4ed2fa70644185a1e1bcd3b3c6f22f0a: Push 47780389173 and PR 47780395576 both completed **success** across scaffold, QRR, PWR model, RK4, resistive zero-event, MNA comparison, KiCad, Lian regression and post-QRR test slice. These results apply only to that PR #3 SHA.



## Current continuation state — 2026-12-07

- PR #3 ADC evidence branch had HEAD 91685b8b19c6ab70045f6cddfc3c01a699dfada6 before the source-register CI snapshot update. Its exact-head Push run 47782645254 was pending and PR run 47782650456 was in progress at one inspection.
- PR #4 response-control remediation branch had HEAD af5b587f9e8657c5a2c33e073aa71014d5832c59 before this state update. Exact-head Push run 47782681263 was pending; PR-event query returned no run. The previous SHA failed only the operator safety-phrase contract; the exact phrase “no physical assembly” is now restored to the canonical prompt. New CI is not yet a pass.
- TI's official SPRUIW9C Rev.C PDF parser exposes only early manual pages and Chapter 16 TOC indexes. Page rendering at the requested Chapter 16 range fails. Actual ADC prose, Figures 16-12–18 and register field definitions remain unverified; review OPEN.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only; no timing/configuration assumptions. OPAx320 SBOM437G Rev.G unavailable, transient BLOCKED / NOT RUN.
- Active next task remains official TI-only Chapter 16 body/figure/register retrieval, then reconcile evidence and re-run exact-head CI. No merge/rebase.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 latest exact-HEAD closeout

- Refreshed actual GitHub refs and PR metadata: PR #4 HEAD `89e63aea968956da9f7842b4aabef4f9011bba31`, main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR remains Open/Draft/Unmerged. Compare: 45 ahead / 3 behind. No merge or rebase.
- Exact-HEAD Push run 47782769331 and PR run 47782782001 both completed **success**. Both scaffold jobs passed. Their KiCad jobs completed successfully but KiCad install/ERC/DRC steps were skipped because this PR changes no KiCad files; this is not a hardware validation result.
- PR #3, the active AEL-002 engineering branch, was independently refreshed at HEAD `23b6917b543d3adceca647e64186179f2eb4164a`; compare 1,752 ahead / 2 behind. Exact-HEAD Push 47782751524 and PR 47782762626 both completed **success**, and all returned jobs passed, including KiCad netlist/ERC/DRC and disposable-copy C11 checks.
- Official TI SPRUIW9C Rev.C PDF access improved to an opened TI PDF index (13,148 indexed lines), but the parser still exposes TOC/early content only. Actual Chapter 16 ADC prose, Figures 16-12–18 artwork and ADC register field definitions remain unretrieved. TRM review stays **OPEN / NOT SIGNED OFF**; no substitute MCU or nonofficial source used.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. No SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline is assumed. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety: NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 final-head verification and session closeout update

- Current main SHA: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 is Open/Draft/Unmerged at `ac05ac739d47e6f6ef2b4bc973da6b9d6d450a6d` (1,756 ahead / 2 behind); PR #4 is Open/Draft/Unmerged at `217a04296101f5f8fdaaca6c9e701ba6e47d977f` (48 ahead / 3 behind). Branch refs and PR metadata match. No merge or rebase.
- Exact-HEAD CI inspected once each: PR #3 Push 47792311243 and PR 47792325928 succeeded with all nine jobs successful. PR #4 Push 47792339215 and PR 47792354209 succeeded; scaffold and KiCad jobs passed. PR #4 KiCad install/ERC/DRC steps skipped because this PR changes no KiCad files. No polling.
- Official TI SPRUIW9C Rev.C PDF route has now been opened through two TI-delivered PDF variants. One extracted 13,451 lines but actual body ends at printed page 177; alternate extraction has 10,116 lines and ends at printed page 200. Both are before ADC Chapter 16 (printed p.1849). TI product page lists PDF and HTML options, but the HTML document viewer remains inaccessible. Direct page screenshots around 1875–1890 and the direct PDF download attempt failed. The TI index confirms page locations only; actual Chapter 16 prose, Figures 16-12–18 artwork, and ADC register field definitions remain unavailable.
- TRM review remains **OPEN / NOT SIGNED OFF**. Keep candidate mappings IA=A0, IB=B0, IC=C0, VBUS=A1 only; do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Next active task: obtain the actual official TI Chapter 16 pages by a supported official delivery route; until the body, figure artwork and field descriptions can be inspected, do not sign off or change ADC scheduling assumptions.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and official TI retrieval attempt

### GitHub verification

- Refreshed main and both PRs from GitHub. Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `16a06c79dbf172913a7f8179abfeceaa22a5bd0c`, Open/Draft/Unmerged, 1,760 ahead / 2 behind. PR #4 branch `agent/mandatory-session-closeout`: HEAD `1b09084973306629b78894ed73e7c77f9a1c71a3`, Open/Draft/Unmerged, 51 ahead / 3 behind. Branch refs match PR metadata. No merge or rebase.
- Exact-head CI (each workflow run and its job list inspected once; no polling): PR #3 Push run `47793947356` and PR run `47793955611` both completed success; all nine jobs passed in each. PR #4 Push run `47793970377` and PR run `47793983077` both completed success; scaffold and KiCad jobs passed in each. These results apply only to the SHAs above, before this documentation update.

### Official TI SPRUIW9C Rev.C retrieval

- TI-hosted PDF indexed result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` returned its Table of Contents only. It confirms the index titles/pages for Figures 16-12 through 16-18 (printed pp.1876–1881), Table 16-44 ADCSOCPRICTL (p.1930), and Table 16-57 ADCSOC0CTL (p.1951). This is navigation/index evidence, not the figure artwork or register-field content.
- Retried the official TI HTML document viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and direct TI PDF page access around printed p.1876. The viewer and PDF page route remain inaccessible through the available reader. No Chapter 16 body, requested figure artwork, or ADC register field definitions were retrieved. No nonofficial copy or other MCU family was used as a substitute.
- Therefore TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC scheduling or hardware design decision is authorized by this retrieval attempt.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 follow-up — second exact-head CI inspection and TI PDF route

- Refreshed repository refs and PR metadata again. Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. Before this note was committed, PR #3 HEAD was `6d4fac344d60eb7cc27e681cd60e1646893ee55c` (Open/Draft/Unmerged; 1,764 ahead / 2 behind); PR #4 HEAD was `587516f0756896bab01383ca9da9f76f2993d695` (Open/Draft/Unmerged; 54 ahead / 3 behind). No merge/rebase.
- Exact-head CI was inspected once, with each job list inspected once and no polling. PR #3 Push `47946563441` and PR `47946567951`: eight of nine jobs completed successfully; `resistive-zero-event-mna-compare` remained in progress in both. PR #4 PR run `47946602618` completed successfully (scaffold and KiCad). PR #4 Push run `47946589685` was pending and exposed no jobs at inspection. These are the observed pre-update states only.
- Official TI PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` exposed the TOC entries: Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14 through 16-18 (synchronous/asynchronous examples), Table 16-50 ADCSOCPRICTL and Table 16-57 ADCSOC0CTL page locations. This remains TOC/index metadata, not actual figure artwork or register field descriptions. A direct open at the Figure 16-12 printed page anchor (1876) returned an internal error. No ADC Chapter 16 body, figure image or field definition was obtained.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary: **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


### TOC figure/table numbering correction (2026-12-08)

The official TI TOC distinguishes register diagrams from field-description tables: **Figure 16-50** is the `ADCSOCPRICTL` register diagram (p.1930), and **Table 16-44** is its field-description table. **Figure 16-57** is the `ADCSOC0CTL` register diagram (p.1951), and **Table 16-51** is its field-description table. Earlier notes that described Table 16-50 or Table 16-57 as the field-description tables conflated Figure and Table numbering and are superseded by this correction. This remains TOC/index metadata only; the actual register field definitions and bitfield semantics have not yet been retrieved. The TRM remains **OPEN / NOT SIGNED OFF**.


## 2026-12-08 — exact-head refresh and TI SPRUIW9C index/body-extraction correction

### GitHub state before this documentation-only update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`, HEAD `2d35241c436aa3cbcdc7121ee32f3f1ba31db675`, Open/Draft/Unmerged, 1,772 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`, HEAD `e0cc53b000863f47a847dc1a57b7200ca3f57f98`, Open/Draft/Unmerged, 60 ahead / 3 behind.
- PR metadata head SHAs matched the corresponding branch refs. No merge or rebase.
- Exact-head Push and PR runs were each inspected once, and each run's job list was inspected once; no polling. PR #3 Push `47947191763` and PR `47947203006` completed success with all nine jobs successful in each, including KiCad, scaffold, PWR model, Lian, RK4, Qrr, resistive zero-event and MNA comparison jobs. PR #4 Push `47947216787` and PR `47947226393` completed success; scaffold passed in both, while KiCad install/ERC/DRC steps were skipped because this PR has no KiCad changes. PR #4 success is not a KiCad validation claim.

### Official TI SPRUIW9C Rev.C evidence and correction

- The official TI PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` is now openable as a PDF text extraction. However, the extracted body ends around printed page 194 (parser total 13,451 lines); Chapter 16 starts at printed page 1849. Thus this route exposes early document body plus the Table of Contents, but not the requested ADC Chapter 16 body, Figures 16-12 through 16-18 artwork, or register field tables. Direct access to printed page 1876 still returns an internal error. No unofficial source or other MCU family was substituted.
- **Corrected Figure/Table numbering from the official TI TOC:** Figure 16-50 is the `ADCSOCPRICTL` register diagram (p.1930), while Table 16-44 is its register-field description. Figure 16-57 is the `ADCSOC0CTL` register diagram (p.1951), while Table 16-51 is its register-field description. Prior notes that called Table 16-50 or Table 16-57 the field-description tables incorrectly conflated figure numbers with table numbers. This correction is TOC/index metadata only; no bit positions, access types, reset values or field semantics have been read from the actual Chapter 16 tables.
- The TOC confirms Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14–18 (synchronous/asynchronous trigger and conversion examples), printed pp.1876–1881. Figure artwork remains unavailable.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, and `VBUS=A1` remain candidates only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC schedule, register setting or hardware design decision is authorized by the TOC-only findings.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation gate

These are documentation-only updates. They create new branch HEADs; the pre-update CI results above do not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once, without polling. Record pending or missing runs honestly.


## 2026-12-08 — subsequent exact-head CI refresh and official TI PDF extraction

### Current repository state (before this documentation update)

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `2365e4896aad7e8d78e4cf19c2627d974cfc33bc`, Open/Draft/Unmerged, 1,776 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `7fa44774a0ded10d1174f0240983ee6321a07350`, Open/Draft/Unmerged, 63 ahead / 3 behind.
- PR metadata HEADs matched branch refs. No merge or rebase.
- Exact-head CI inspected once per event and each job list inspected once; no polling. PR #3 Push run `47949533331`: 8/9 jobs success; `resistive-zero-event-mna-compare` still in progress. PR #3 PR run `47949536885`: 9/9 jobs success. PR #4 Push run `47949554147`: scaffold success; KiCad job completed with install/ERC/DRC steps skipped (no KiCad changes). PR #4 PR run `47949563646`: scaffold success; KiCad install/ERC/DRC steps skipped. Do not interpret skipped KiCad steps as KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route findings

- Official source remains `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The TI-hosted PDF now opens through text extraction with 13,287 lines; however extraction ends around printed page 191 (lines around 12,600), far before ADC Chapter 16 begins at printed page 1849. Direct opens anchored at printed pp.1876 and 1930 return Internal Error. Thus actual ADC Chapter 16 narrative, Figures 16-12–16-18 artwork and field-description tables remain unretrieved.
- Official TI TOC confirms Figures 16-12 and 16-13 are early/late interrupt timing diagrams (pp.1876–1877), and Figures 16-14 through 16-18 are synchronous/asynchronous conversion/trigger examples (pp.1878–1881). This is index metadata only, not diagram content.
- Official TI TOC separately distinguishes register figures from field tables: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = ADCSOCPRICTL field descriptions. Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = ADCSOC0CTL field descriptions. Table 16-57 instead describes ADCSOC6CTL (p.1963). Do not conflate figure numbers and table numbers. These TOC labels do not reveal bitfield definitions, field encodings, reset values or operational semantics.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.
- No ADC schedule or register configuration is approved by TOC-only evidence. No nonofficial copy or other MCU family was used as a substitute.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation

This is a documentation-only update. Previous exact-head CI does not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once without polling; report pending runs honestly.


## 2026-12-08 — latest GitHub/CI refresh and official TI route recheck (09:05 KST)

### Repository state before this documentation update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b` (confirmed as latest main commit in repository commit listing).
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `e015756272b36b4392e1027ed504ac437b73670d`, Open/Draft/Unmerged; compare to main: 1,780 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`: HEAD `51c2138bbf22a34025b52e81fa409c6f3a02de3d`, Open/Draft/Unmerged; compare to main: 66 ahead / 3 behind.
- PR metadata and branch names were refreshed; PR metadata reports the exact HEAD SHAs above. No merge or rebase.

### Exact-head CI (one run lookup and one job-list lookup per run; no polling)

- PR #3 Push run `47950159492`: eight of nine jobs succeeded; `resistive-zero-event-mna-compare` remained in progress. KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparison/diagnostics, scaffold, PWR model, Lian, Qrr, RK4, resistive event probe and post-Qrr slice jobs reported success except the still-running MNA comparison.
- PR #3 PR run `47950168987`: PWR model, Lian, KiCad (including netlist/ERC/DRC and C11 disposable-copy checks), post-Qrr, RK4 and Qrr jobs succeeded; scaffold, resistive-zero-event probe and MNA comparison were still in progress. Do not claim final workflow success.
- PR #4 Push run `47950182786`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR run `47950187650`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. These skips are not KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route recheck

- Official TI product page for TMS320F280039C lists SPRUIW9C Rev.C as a Technical Reference Manual and advertises both PDF and HTML format options (document date 2024-03-28): https://www.ti.com/product/TMS320F280039C
- Official TI PDF TOC search route confirms Figures 16-12 and 16-13 are 12-bit early/late interrupt timing diagrams (printed pp.1876–1877), and Figures 16-14 through 16-18 are basic synchronous, multiple-trigger synchronous, uneven-SOC synchronous, asynchronous trigger-overflow, and non-overlapping synchronous-equivalent examples (pp.1878–1881): https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- The same official TOC confirms the correct diagram/table distinction: Figure 16-50 is the ADCSOCPRICTL register diagram; Table 16-44 is its field-description table (p.1930). Figure 16-57 is the ADCSOC0CTL register diagram; Table 16-51 is its field-description table (p.1951). Table 16-57 instead describes ADCSOC6CTL (p.1963). This is index metadata only.
- Tried the official product-page HTML option, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, and the direct TI HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; both remain inaccessible through the available reader. The official PDF parser exposes TOC/early pages only and direct Chapter 16 page access fails. **No actual Chapter 16 narrative, Figures 16-12–16-18 artwork, or register field definitions/bit semantics were retrieved.** No nonofficial copy or other MCU family was used.
- The official SPRSP61C Rev.C datasheet remains a separate source for already verified device-specific facts and Figure 6-45 preconditions; its timing diagram is not substituted for the requested TRM material. Preserve its preconditions and independently verified facts.
- TRM review remains **OPEN / NOT SIGNED OFF**. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**. No ADC schedule/register decision is authorized by TOC metadata.

### Safety and validation gate

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. These documentation updates create new HEADs; the CI runs above validate only the pre-update SHAs. Inspect new exact-head Push/PR runs once each and their job lists once; do not poll.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh (current session)

### GitHub state at session start

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fba8676651ee12919225b30c1c8b5de470a38de6`, Open/Draft/Unmerged, 1,784 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `902751266363c0775ab5d2a1893f3cb21613e073`, Open/Draft/Unmerged, 69 ahead / 3 behind.
- PR metadata and compare endpoint confirmed both branch refs and ahead/behind counts. No merge/rebase.

### Exact-head CI at session start (each run and its job list inspected once; no polling)

- PR #3 Push `47950707515`: completed success; all nine jobs succeeded, including KiCad.
- PR #3 PR `47950715854`: completed success; all nine jobs succeeded, including KiCad.
- PR #4 Push `47950732944`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR `47950740855`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. Do not represent these skips as KiCad validation.

### New official TI SPRUIW9C Rev.C extraction finding

- Opened the official TI PDF through its indexed result URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf . The accessible extraction contains 13,148 lines and exposes the full TOC through Chapter 16, but the extracted body stops at printed page 197 (Chapter 3), far before ADC Chapter 16 printed pages 1849–2024. This is a materially more precise parser boundary than earlier estimates of approximately p.191.
- Official extracted TOC confirms Chapter 16 starts p.1849; subsections include clock configuration p.1853, SOC principle/trigger/acquisition/channel selection pp.1856–1858, SOC examples pp.1859–1861, conversion priority p.1861, burst mode pp.1864–1865, EOC/interrupt pp.1866–1867, and ADC timings pp.1875–1877. This is TOC metadata only, not chapter-body evidence.
- Figures 16-12 through 16-18 are listed at pp.1876–1881: early/late 12-bit interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and synchronous-equivalent non-overlapping conversions.
- Official TOC register distinction is confirmed: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = its field descriptions (p.1930). Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = its field descriptions (p.1951). Table 16-57 describes ADCSOC6CTL (p.1963), not ADCSOC0CTL.
- Tried direct official PDF page 1876 and official TI HTML document viewer again; both returned an internal/access error. The PDF text extraction still stops at page 197. Therefore **no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions/bit semantics have been retrieved**. No unofficial sources or other MCU families were substituted.
- Keep TRM review **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate-only mapping remains IA=A0, IB=B0, IC=C0, VBUS=A1. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Any commits made for this note require new exact-head Push/PR CI inspection once each, with job lists once and no polling.


## 2026-12-08 — verified session closeout: latest exact-head CI and TI source boundary

### GitHub state at session start
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 HEAD `fa1a60d2dde4bfa481264e39adb34a3d5826d642`, Open/Draft/Unmerged, 1,788 ahead / 2 behind.
- PR #4 HEAD `8f699cd83ed73d601fb0ae3fbcb50f27559a1957`, Open/Draft/Unmerged, 72 ahead / 3 behind.
- No merge or rebase. Both PRs remain unmerged.

### Exact-head CI — inspected once, no polling
- PR #3 Push run `47953054444`: success; 9/9 jobs successful.
- PR #3 PR run `47953063284`: success; 9/9 jobs successful.
- PR #4 Push run `47953085006`: success; scaffold passed; KiCad install/ERC/DRC skipped because no KiCad files changed.
- PR #4 PR run `47953092367`: success; scaffold passed; KiCad install/ERC/DRC skipped because no KiCad files changed.
- PR #4 skips do not constitute KiCad validation. Combined status contexts were empty; the workflow runs are the recorded CI evidence.

### TI SPRUIW9C Rev.C retrieval status
- Rechecked standard and official Japan regional TI PDF delivery URLs. The regional extraction exposes the full TOC but readable body only through printed p.188, not Chapter 16 (pp.1849 onward). Figure 16-12–16-18 titles and page locations, plus Figure/Table numbering distinctions, are confirmed from the official TOC only.
- Official PDF short URL, direct Chapter 16 page anchors, and TI HTML viewer did not yield the actual requested material. Direct PDF download also failed.
- No Chapter 16 narrative, requested figure artwork, or ADC register field descriptions/semantics were obtained. TRM review remains **OPEN / NOT SIGNED OFF**; no nonofficial or other-family substitution.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. Candidate mappings only: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`. All timing, SOC, priority, ACQPS and transfer-path details remain unassigned. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.

### Completion gate and safety
No ADC schedule/register decision is approved. **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. This documentation update requires new exact-head Push/PR CI inspection once each; no polling.


## 2026-12-08 — post-update exact-head CI result

- PR #3 final documentation-update HEAD before this closeout record: `68087309c6fcb6946e287314e9114750a0aecbee` (Open/Draft/Unmerged; 1,792 ahead / 2 behind main). Exact-head Push run `47955543050` and PR run `47955553612` were each queried once and their job lists inspected once. Both remained **in progress** at inspection. Push had Qrr runtime and Lian completed successfully; PWR model passed; MNA, KiCad, scaffold, RK4, post-Qrr and resistive-zero-event jobs remained in progress. PR run had PWR model success; remaining jobs were in progress. No polling and no final success claim.
- PR #4 final documentation-update HEAD before this closeout record: `aab94f8db2ec8806352441a83c704e443902c9a1` (Open/Draft/Unmerged; 75 ahead / 3 behind main). Exact-head Push `47955568852` and PR `47955575280` both completed success; scaffold passed. KiCad install/ERC/DRC were skipped because no KiCad files changed. Do not call this a KiCad ERC/DRC pass.
- The seven edited files were re-fetched from their respective PR branches. All seven returned the new expected blob SHAs and contained the current-session marker and NO-CHARGE / NO STACK / NO POWER safety boundary.
- This note is a documentation-only closeout addition. Its own new PR #4 HEAD requires a fresh exact-head CI lookup; no polling.


## 2026-12-08 — session refresh: TI product-folder route and exact-head CI

- Refreshed `main` at `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `68087309c6fcb6946e287314e9114750a0aecbee` (Open/Draft/Unmerged, 1,792 ahead / 2 behind); PR #4 HEAD `64fa69e63240418999a22b836902fcb251751a68` (Open/Draft/Unmerged, 77 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 Push `47955543050` and PR `47955553612` were each inspected once: 8/9 jobs succeeded, MNA compare still in progress, no failures observed.
- Exact-head PR #4 Push `47955665560` pending with no jobs returned; PR `47955671076` successful, but KiCad install/ERC/DRC skipped because no KiCad files changed. No polling.
- Tried the official TI TMS320F280037 product-folder documentation index and the official standard/Japan HTML viewer paths. Product page confirms the Rev.C TRM document listing, but did not yield a usable chapter link through the available reader. The official PDF TOC remains extractable; Chapter 16 body and requested figure artwork remain inaccessible. No field semantics were obtained.
- ADC technical sign-off remains **OPEN / NOT SIGNED OFF**. Candidate mappings and TBD timing/priority/register constraints are unchanged. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety remains **NO-CHARGE / NO STACK / NO POWER**; no local device, external contact or physical/hardware activity.


## 2026-12-08 — post-write exact-head CI and TI extraction boundary

- Following the seven-file update, PR #3 HEAD `2e7ec56e4665c1399804d582da7eb0b6d62ff78e` had Push `47956125112` queued and PR `47956127739` in progress; only PWR model validation had completed successfully at the single inspection, with the remaining jobs in progress.
- PR #4 HEAD `5e4bb87f37ea332cd2ff376fb6715155f402f213` had Push `47956146512` pending with no jobs and PR `47956156033` queued with KiCad/scaffold in progress.
- Each run and job list was inspected once; no polling. No failure reported at inspection. These are pre-closeout documentation-update heads; subsequent writes require new exact-head CI inspection.
- Official TI PDF extraction contains 13,148 lines but readable technical content ends at printed page 200 in Chapter 3; ADC Chapter 16 starts at printed page 1849 per the same official TOC. The requested ADC chapter text, figures and field descriptions remain absent. Product-folder metadata lists both PDF and HTML, but the available HTML reader route did not expose a usable chapter URL.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve ADC candidate-only mappings, TBD timing/configuration values, unavailable OPAx320 source status and **NO-CHARGE / NO STACK / NO POWER**.



## 2026-12-08 — TI ADC TOC retrieval and CI closeout

- Official TI SPRUIW9C Rev.C PDF TOC metadata confirms ADC Chapter 16 starts p.1849; Figures 16-12/13 are pp.1876/1877; Figures 16-14–18 are pp.1878–1881; `ADCSOCPRICTL` Table 16-44 is p.1930; `ADCSOC0CTL` Table 16-51 is p.1951. These are page locators only.
- The official PDF extraction has 13,456 lines but ends in Chapter 3 at printed p.200. Direct open of the ADC pages and direct official PDF download failed. ADC chapter body, figures and field semantics remain unreviewed. **TRM review OPEN / NOT SIGNED OFF.**
- Recorded PR #3 head `3258fe44d0a44ad8bacd5f7e7bfaa085aa22b98c`: Push `47956250574` and PR `47956258141`, each with 8/9 jobs successful and only MNA compare in progress at one inspection. Recorded PR #4 head `4a6cb69fab1f0b8acf8030795042a8f65a9af8aa`: Push `47956274367` and PR `47956284746` successful; KiCad install/ERC/DRC skipped because no CAD changes.
- GitHub connector returned ahead/behind counts but no current branch head SHA. Do not represent the above remembered SHA/run pairs as a fresh current-ref match. PR #3/#4 remain Open/Draft/Unmerged; no merge/rebase.
- Preserve `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` as candidates only; keep all timing, SOC, priority, ACQPS and data-path choices TBD. OPAx320 SBOM437G Rev.G remains unavailable, transient BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware tests.



## 2026-12-08 — latest branch-head refresh, final CI and TI retrieval boundary

- Refreshed current refs: `main` `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #4 branch HEAD `756e397184505533df6524f93a48c27413cfe6ec`, Open/Draft/Unmerged, 86 ahead / 3 behind. PR #3 current HEAD `da2f1730901c05f82a359281d8f0e16ad21243db`, Open/Draft/Unmerged, 1,804 ahead / 2 behind. No merge or rebase.
- PR #3 exact-head Push `47956929278` and PR `47956936112`: both completed successfully, all nine jobs passed. PR #4 exact-head Push `47956955707` and `47956968793`: both success; scaffold passed, but KiCad install/ERC/DRC skipped due no KiCad file changes. Each run and job list inspected once, no polling.
- TI official SPRUIW9C Rev.C PDF TOC confirms ADC Chapter 16 p.1849, Figures 16-12/13 pp.1876/1877, Figures 16-14–18 pp.1878–1881, `ADCSOCPRICTL` Table 16-44 p.1930, and `ADCSOC0CTL` Table 16-51 p.1951. The accessible PDF text extraction stops at Chapter 3 / p.200. Official HTML/document-viewer and direct ADC-page access failed; screenshot of PDF page index 1875 failed; direct PDF download failed DNS/network resolution. TI product metadata lists PDF and HTML (Rev.C, 2024-03-28), but the actual ADC body is not accessible through current routes.
- No actual ADC prose, Figures 16-12–18 artwork, or register field semantics retrieved. TRM review remains **OPEN / NOT SIGNED OFF**. No unofficial sources or other MCU families used.
- Candidate-only mappings `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`; all clock/SOC/priority/ACQPS/PWM phase/cadence/DMA/ISR/deadline values remain TBD. Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and TI ADC retrieval boundary

- Live GitHub refs before this note: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `3c08b7e15b1b448fcdb69f0729c9e4fc135d5d00` (1,808 ahead / 2 behind); PR #4 HEAD `ff75cface95fa8d1851eef65b00a266346f2208f` (89 ahead / 3 behind). Both PRs Open/Draft/Unmerged. No merge/rebase.
- PR #4 exact-head PR run `47960638318`: completed success. Scaffold checks passed. KiCad job succeeded, but Install KiCad CLI, ERC and DRC steps were explicitly **skipped** because this PR had no KiCad file changes; this is not AEL-002 CAD validation.
- PR #4 exact-head Push run `47960626913`: pending; the one jobs lookup returned an empty job list. Do not claim Push success.
- TI-only route retry confirms the official product page lists SPRUIW9C Rev.C PDF and HTML, while the PDF and HTML reader routes did not expose Chapter 16. Only TOC locators were available; actual ADC prose, Figures 16-12–16-18 artwork and field descriptions remain unreviewed. No nonofficial source or other MCU family was substituted.
- Keep TRM review **OPEN / NOT SIGNED OFF**; preserve ADC candidate-only mappings and all timing/register TBDs; OPAx320 SBOM437G Rev.G unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI completion and official TI ADC access boundary

- Live GitHub refs: `main` `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `24d733aa16aa970daf23c131fbc4840c0a124d33` (1,812 ahead / 2 behind); PR #4 HEAD `0fc70d232a320e55b3155b92e7a4bcfbe6d1933f` (92 ahead / 3 behind). Both PRs Open/Draft/Unmerged. No merge/rebase.
- PR #3 exact-head Push `47961547234` and PR `47961554503`: completed success, all 9 jobs each. Both KiCad jobs ran and passed CLI, netlist, hierarchical ERC, DRC-if-board, and disposable-copy C11 diagnostics. Other model/regression/probe jobs passed.
- PR #4 exact-head Push `47961572305` and PR `47961581129`: completed success. Scaffold passed; KiCad CLI install/ERC/DRC steps were skipped due no KiCad file changes. This is not AEL-002 CAD verification.
- TI official product page confirms SPRUIW9C Rev.C PDF/HTML, dated 2024-03-28. TI-hosted PDF extraction still exposes only the TOC and technical content through printed p.200; Chapter 16 body, Figures 16-12–16-18 artwork and ADC register field semantics remain unavailable. Direct TI HTML viewer, direct HTML path and regional TI PDF path returned access/internal errors. No unofficial source or other MCU family substituted.
- TRM review stays **OPEN / NOT SIGNED OFF**. Preserve candidate-only ADC mappings and all clock/SOC/priority/ACQPS/trigger/data-path/deadline TBDs. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**. Preserve SPRSP61C Rev.C and Figure 6-45 preconditions.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh

- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `01be20a0a40899c00a79b6c1743a1444f6a73cc6` (1,816 ahead / 2 behind); PR #4 HEAD `ee7929d074fa84fa2d453c02fe6ed47fd4fe8a0c` (95 ahead / 3 behind). Both PRs Open/Draft/Unmerged. No merge/rebase.
- Exact-head PR #3 Push `47964189789` pending with no jobs surfaced; PR `47964198547` in progress, no failures observed. KiCad netlist/ERC/DRC and C11 disposable-copy diagnostics passed; remaining listed jobs were in progress. No polling.
- Exact-head PR #4 Push `47964214922` pending with no jobs surfaced; PR `47964219166` success. KiCad install/ERC/DRC skipped due no KiCad changes; this is not AEL-002 CAD validation.
- TI official PDF endpoint now yields an indexed PDF response but extraction ends at printed p.200 / Chapter 3 (corrected from an earlier erroneous p.173 note). Direct access to requested PDF page 1876 fails. Official TI search-indexed material exposes only Chapter 16 TOC locators, not body/figure artwork/field semantics. Nonofficial, community-mirror, older-generation and other-MCU results excluded.
- ADC TRM review remains **OPEN / NOT SIGNED OFF**. Preserve candidate-only mappings, all TBD clock/SOC/priority/ACQPS/trigger/data-path/deadline items, SPRSP61C Rev.C / Figure 6-45 preconditions, and OPAx320 SBOM437G Rev.G unavailable / transient BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER**; no physical or local-device activity.


## 2026-12-08 — correction to PDF extraction endpoint pagination note

- Correction: prior note's printed p.173 endpoint was inaccurate. The last parsed content from the official TI SPRUIW9C Rev.C PDF is Chapter 3, Section 3.16.3.11 / Table 3-53, footer printed p.200 (extraction lines 10110–10114). Extraction remains truncated before Chapter 4, well before ADC Chapter 16 p.1849. No ADC body, requested figure artwork or field semantics retrieved; TRM remains OPEN / NOT SIGNED OFF.


## 2026-12-08 — exact-head CI completion check and TI official-route retry

- At session refresh, main was `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #4 HEAD before this update `c92264d7cc4c81c3e9918e7b217ff975907406ec`, Open/Draft/Unmerged, 101 ahead / 3 behind. No merge/rebase.
- PR #4 exact-head Push `47964740926` and PR `47964749389` both completed success. Scaffold passed. KiCad CLI install/ERC/DRC steps were skipped because no KiCad files changed; these runs do not validate AEL-002 CAD.
- Official TI document-viewer, direct HTML, PDF page 1876 and PDF query-string URL attempts all failed to open. TI-domain searches did not expose the target Rev.C ADC Chapter 16 body, figures or register field descriptions. Results for other C2000 families and E2E/community mirrors excluded. Official PDF extraction still ends at Chapter 3 / printed p.200. TRM remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C / Figure 6-45 preconditions; candidate-only ADC mappings and all TBD timing/configuration/data-path items; OPAx320 SBOM437G Rev.G unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no physical or local-device activity.


## 2026-12-08 — live HEAD refresh, one-shot CI inspection, and TI ADC retrieval boundary

- Live repository refresh: `main` = `3d9c08d701631d4adb2892d56fb4308d08659c0b`. All 11 current branch heads were resolved directly:
  - `agent/ael-002-48v-modular-servo-brief`: `6b88061d171a69b123dc68657e3b832cf505b7c5` (PR #3)
  - `agent/ael-002-ch07-regeneration-exercise-20261202`: `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  - `agent/ael-002-ci-closeout-20261202`: `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  - `agent/ael-002-ci-diagnostic-20261202`: `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  - `agent/ael-002-ci-fixes2-20261202`: `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  - `agent/ael-002-ci-fixes-20261202`: `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  - `agent/ael-002-mna-event-heartbeat-20261202`: `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  - `agent/mandatory-session-closeout`: `0d6990b0b9e3a92f5b1094215d821e745b9f943b` (PR #4)
  - `agent/one-button-operator-loop`: `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  - `agent/recursive-evaluation-bootstrap`: `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  - `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`
- PR #3 remains Open/Draft/Unmerged at exact HEAD `6b88061d171a69b123dc68657e3b832cf505b7c5`. Exact-head Push `47972700908` and PR `47972709765` were each inspected once. Each had 6 completed-success jobs and 3 in-progress jobs; no failures observed. No polling.
- PR #4 remains Open/Draft/Unmerged at exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. Exact-head Push `47965447343` and PR `47965454111` both completed success; scaffold and KiCad jobs succeeded in each. This is CI evidence only; do not infer new AEL-002 CAD work beyond the actual changed-file scope. No merge/rebase.
- TI official route recheck: the TI product page confirms the Rev.C TRM is offered in PDF and HTML formats (2024-03-28), but no usable HTML destination was exposed by the page/search result. Official PDF extraction returns 13,287 lines only through printed p.200 / Chapter 3. The TI PDF TOC/index confirms ADC Chapter 16 starts p.1849; Figures 16-12–16-18 are indexed at pp.1876–1881; Tables 16-35–16-69 are indexed at pp.1916–1988. These are locator metadata only. Direct open of the official PDF page 1876 returns an internal access error; no figure artwork, Chapter 16 prose or table field definitions were retrieved. Do not use TOC entries as technical evidence or invent a TI endpoint.
- Keep TRM **OPEN / NOT SIGNED OFF**. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only mappings; every other ADC setting remains TBD. Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable, **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device or hardware action, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — subsequent session: exact-head CI completion and official TI endpoint retry

- Re-read README operating entry, Recursive Improvement Protocol, One-Button Operator Loop, Project State and Session Closeout from live GitHub before work. Active task remains retrieval and verification of official TI SPRUIW9C Rev.C ADC Chapter 16 content; acceptance criteria and safety limits unchanged.
- Live repository heads: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `6b88061d171a69b123dc68657e3b832cf505b7c5`; PR #4 Open/Draft/Unmerged at `13c797c2c6301b19beabc7461ddcb8291d3f7851`. All 11 branches enumerated; no merge/rebase.
- PR #3 exact-head Push `47972700908` and PR `47972709765` are now both **completed success**. Each was inspected once; all 9/9 jobs succeeded, including scaffold, KiCad, power-model validation, MNA comparison, QRR, RK4, Lian regression and post-QRR test slice.
- PR #4 exact-head Push `47973167712` and PR `47973174608` are both **completed success**. Each was inspected once; scaffold and KiCad jobs succeeded (2/2 each). No polling. The run is tied to PR #4 HEAD `13c797c2...`; CI is not interpreted as proof of hardware or physical safety.
- Official TI retrieval retry: search-indexed TI PDF source `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` confirms SPRUIW9C Rev.C and exposes Chapter 16 TOC locators. Opening the PDF in the browser extraction now exposes 13,172 lines, but the last actual extracted technical content is still Chapter 3 / Table 3-53, printed p.200 (lines 13103–13164). The Chapter 16 prose and register body are not in the extracted content. Official PDF opens with page anchors at printed pp.1876 and 1930 return internal errors. The explicit TI HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html` also returns an internal error. No alternate verified TI page-delivery endpoint was found. Search hits for requested figures/tables are TOC/index only, not artwork or field definitions.
- Therefore no new ADC engineering claims are promoted. Keep TRM **OPEN / NOT SIGNED OFF**; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access or hardware/physical actions, no external contact, no assembly, routing, energization, motor drive, flashing or HIL.
- Next action unchanged: continue official TI-only retrieval via verified TI landing/download routes; do not invent endpoint identifiers. If content remains unavailable, retain the explicit blocker and keep the TRM open rather than substituting unofficial copies or another MCU family.


- Closeout verification after the documentation update: branch HEAD is now `4f9e7f5792628d99b8f443605751373ffede57da`; all three edited files were re-fetched at that branch and their Blob SHAs/content markers matched the write results. PR #4 now points to this exact HEAD. Exact-SHA Push and PR workflow-run listings returned no runs at the one-time check; this new documentation commit's CI is **NOT YET AVAILABLE / NOT VERIFIED**. No polling was performed. Do not inherit the preceding HEAD's green CI as evidence for this commit.


## 2026-12-08 — continuation from requested HEAD 02bb86f2: exact-head CI and official TI route recheck

### Live GitHub baseline
- User-supplied continuation SHA `02bb86f2e7ea22836d93a114a417cc42983310c7` was confirmed as the current `agent/mandatory-session-closeout` branch and PR #4 HEAD.
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `6b88061d171a69b123dc68657e3b832cf505b7c5`, Open / Draft / Unmerged.
- PR #4: `02bb86f2e7ea22836d93a114a417cc42983310c7`, Open / Draft / Unmerged.
- All 11 branches were enumerated. No merge or rebase. Combined commit-status contexts were empty for both PR heads; workflow runs below are the available CI evidence.

### Exact-head CI — one inspection per run and job list; no polling
- PR #3 Push `47972700908` and PR `47972709765`: completed success; all 9/9 jobs successful on the exact PR #3 SHA. KiCad job completed CLI setup, custom symbol/footprint library checks, netlist export, hierarchical ERC, board DRC-if-present, and disposable-copy C11 footprint diagnostics. Scaffold, power-model, MNA, Lian, zero-event, QRR, post-QRR and RK4 jobs all passed.
- PR #4 Push `47974486766` and PR `47974494379`: completed success; both 2/2 jobs successful on exact PR #4 SHA. Scaffold passed. KiCad job itself concluded success, but Install KiCad CLI, ERC and DRC steps were explicitly skipped because no KiCad files changed. This is not AEL-002 CAD validation.
- Every run and its jobs were inspected once. No polling. CI does not establish physical/electrical safety or product readiness.

### Official TI SPRUIW9C Rev.C retrieval boundary
- Rechecked the official TI TMS320F280039C product page. It lists SPRUIW9C Rev.C as a User Guide but does not expose a usable separate HTML chapter destination in the retrieved page.
- The official TI PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` remains indexable for its TOC. Search/find results locate ADC Chapter 16 at printed p.1849; Figures 16-12–16-18 at pp.1876–1881; Tables 16-35–16-69 at pp.1916–1988. These are locator/title metadata only, not actual figure artwork or register field descriptions.
- Reopening the official PDF at printed pp.1876 and 1930 returned an internal access error. The currently extracted PDF text still ends at printed p.200 / Chapter 3 (13,172 extracted lines); it does not contain Chapter 16 body. No actual Chapter 16 prose, requested figure artwork, or Table 16-35–16-69 field descriptions were retrieved or reviewed.
- No alternate verified TI page-delivery endpoint was found. No guessed endpoint, unofficial copy, community mirror, or other MCU family was used. Keep TRM review **OPEN / NOT SIGNED OFF**.

### Engineering state and next task
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions.
- ADC mapping candidates only: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`. All other ADC settings remain TBD; do not infer clocks, SOC numbering, priority, ACQPS, trigger timing, PWM phase, VBUS cadence, DMA/ISR path or deadline.
- OPAx320 `SBOM437G Rev.G` remains unavailable: **BLOCKED / NOT RUN**.
- Highest-priority next task: continue official TI-only acquisition of the actual Rev.C Chapter 16 pages through a verified TI delivery route; if unavailable, preserve the blocker and do not sign off. After actual retrieval, review prose, Figures 16-12–16-18 and every Table 16-35–16-69 field description against the source before changing ADC proposal or source register.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Closeout status
- This record is a documentation/memory update on PR #4 only; it does not alter `main` or PR #3. Re-fetch all changed files, verify their Blob SHAs and resulting branch/PR HEAD, then inspect exact-head Push/PR CI once each. Do not poll and do not inherit older-head CI.


## 2026-12-08 — post-write exact-head CI snapshot (no polling)

- Documentation update HEAD: `f4eb302b55f773ddbf42d214833d636d5562f7c5`; PR #4 still Open / Draft / Unmerged.
- Exact-head Push run `47975547479`: run status **in_progress** at the single inspection. Both listed jobs had completed: scaffold success; KiCad job success, with KiCad CLI install, ERC and DRC steps **skipped** because no KiCad files changed.
- Exact-head PR run `47975554263`: run status **pending** at the single inspection. Scaffold job success; KiCad job in progress, with CLI install/ERC/DRC steps skipped and only post-checkout still running at inspection. Do not call this PR CI complete or successful.
- Combined status contexts were empty. Each run and job list was inspected once; no polling. This is the state of `f4eb302...` only; any further documentation commit needs its own exact-head inspection.
- Next action remains official TI-only retrieval of SPRUIW9C Rev.C ADC Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field descriptions. TRM remains OPEN / NOT SIGNED OFF; no TOC-only inference.


## 2026-12-08 — live refresh, branch-wide exact-head CI audit and TI ADC delivery retry

### Live GitHub state
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 Open / Draft / Unmerged: `agent/ael-002-48v-modular-servo-brief`, HEAD `6b88061d171a69b123dc68657e3b832cf505b7c5` at initial refresh; ADC source/proposal/mapping/experiment updates were then committed on this branch (new final HEAD recorded after re-fetch).
- PR #4 Open / Draft / Unmerged: `agent/mandatory-session-closeout`, initial HEAD `38c5b2b0787827c15f456e933d5e1173ad72f94f`. This branch receives only project memory / closeout / operator-loop updates.
- All 11 branches were refreshed. No PR merged, rebased or closed.

### One-shot CI inspection for all current branch heads
- `main` Push `47047728894`: success, 2/2 jobs.
- PR #3 initial HEAD Push `47972700908` and PR `47972709765`: success, 9/9 jobs each.
- PR #4 initial HEAD Push `47975644986` and PR `47975652881`: success, 2/2 jobs each.
- `agent/one-button-operator-loop` Push `45949196745`: success, 2/2.
- `agent/recursive-evaluation-bootstrap` Push `45942875998`: success, 2/2.
- Older auxiliary heads remain red/cancelled and are not the active PR heads: `agent/ael-002-ch07-regeneration-exercise-20261202` run `46806347239` failed (resistive-zero-event-probe failure; scaffold cancelled); `agent/ael-002-ci-closeout-20261202` runs `46806234061` and `46806176324` failed (resistive-zero-event-probe failure; scaffold cancelled), `46806185439` cancelled with no jobs; `agent/ael-002-ci-diagnostic-20261202` runs `46806146515`, `46806067031`, `46806047218` failed (resistive-zero-event-probe failure; scaffold cancelled); `agent/ael-002-ci-fixes2-20261202` run `46811550556` failed (resistive-zero-event-probe and KiCad failed; scaffold/post-QRR cancelled), `46811874874` cancelled with no jobs; `agent/ael-002-ci-fixes-20261202` run `46808740059` failed (scaffold and resistive-zero-event-probe), `46808619024` failed (scaffold and resistive-zero-event-probe; KiCad cancelled), `46808664345` cancelled with no jobs; `agent/ael-002-mna-event-heartbeat-20261202` run `46807779810` failed (scaffold, KiCad and resistive-zero-event-probe), `46807833101` cancelled with no jobs.
- Each surfaced run and its job list was inspected once; no polling. Empty job lists on cancelled runs are reported as unavailable, not as passed. Combined status contexts were empty on the active latest documentation SHA. The current PR #3 and PR #4 green results apply only to their exact inspected SHAs, not subsequent documentation commits.
- PR #4 KiCad job reports success, but CLI installation, ERC and DRC steps were skipped because no KiCad files changed. Do not claim CAD validation from those jobs.

### Official TI-only SPRUIW9C Rev.C retrieval update
- TI product page confirms the exact F28003x Technical Reference Manual Rev.C is listed with PDF and HTML options: https://www.ti.com/product/TMS320F280039C (retrieved lines 285–293).
- Official localized TI PDF route opened: https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780. It yields TOC plus early Chapter 3 content only (10,116 extracted lines ending around printed p.198), not ADC Chapter 16 body.
- TI TOC lines locate Chapter 16 at printed p.1849; Figures 16-12–16-18 at pp.1876–1881; Tables 16-35–16-69 at pp.1916–1988. Captions/titles/page positions are navigation metadata only.
- TI's HTML option is verified on the product page, but the exact attempted official viewer path `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` returned an internal access error. Direct PDF opens at pp.1876 and 1930 and screenshot pageno 1875 also failed. No page-specific delivery URL or GUID was verified; none was fabricated.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED. Keep TRM **OPEN / NOT SIGNED OFF**. No unofficial copies or other MCU families used.

### Engineering state unchanged
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions; same-trigger SOC0/SOC1, no other pending/converting SOC, round-robin pointer selects SOC0 first, and ADCINTSEL configured for SOC0 EOC flag are assumptions, not general guarantees.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All other ADC settings remain TBD; no SOC numbering, priority, SYSCLK, PRESCALE, ACQPS, trigger phase, interrupt or DMA/ISR choice is promoted.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware test.

### Next task queue
1. Continue official TI-only acquisition of the actual SPRUIW9C Rev.C Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field rows through verified TI delivery routes.
2. Review retrieved pages claim-by-claim and reconcile the ADC proposal/source register before approving any settings.
3. If official content remains inaccessible, retain the explicit blocker and all ADC TBDs; do not substitute TOC, unofficial sources or another MCU family.
4. Re-fetch every edited file, verify Blob SHAs and branch/PR HEADs, then inspect each exact-head Push/PR run and jobs once; no polling.


## 2026-12-08 — final post-update exact-head CI snapshot (single inspection; no polling)

- Project-memory update HEAD: `c32809bf07b1d451aa4c71530d1768270f347879`; PR #4 remains Open / Draft / Unmerged.
- Push run `47976448153`: completed success, 2/2 jobs. Scaffold success. KiCad job success, but Install KiCad CLI, ERC and DRC steps were explicitly skipped because no KiCad files changed; this is not CAD validation.
- PR run `47976453624`: queued at the one-time run inspection. Job inspection: scaffold queued; KiCad job completed success with CLI install/ERC/DRC steps skipped. Do not call PR CI complete.
- Combined status contexts empty. No polling. This status applies only to this exact SHA.


## 2026-12-08 — current session refresh: TI ADC source blocker and branch CI

- Live main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`: `089b5cecf777a001058428d4c6bc4b617dc12090`, Open/Draft/Unmerged.
- PR #4 branch `agent/mandatory-session-closeout`: `b97aa5a2ff3a3c5241dcc20d60777e8a06fe9437`, Open/Draft/Unmerged.
- All 10 branches refreshed; no merge/rebase. PR #3 Push `47976521294` pending/no jobs; PR `47976524414` in progress (8 jobs successful, MNA compare still in progress at single inspection). PR #4 Push `47976543867` and PR `47976552747` success, 2/2; KiCad install/ERC/DRC skipped because no KiCad files changed. Main Push `47047728894` success, 2/2; KiCad steps skipped. Auxiliary branch failures/cancellations are recorded in SOURCE_REVIEW_REGISTER; all run/job inspections were one-shot, no polling.
- TI product page confirms SPRUIW9C Rev.C PDF and HTML options, but actual Chapter 16 body, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field descriptions remain inaccessible. TOC locators only: chapter p.1849, figures pp.1876–1881, tables pp.1916–1988. Direct official PDF page opens and the attempted TI HTML viewer route failed. No endpoint/GUID invented; no non-TI source or other MCU family used.
- TRM remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- Next action: continue official TI-only retrieval through a verifiable TI route. If actual pages remain unavailable, preserve the blocker and do not infer configuration from TOC. After any documentation write, re-fetch each file/Blob SHA, verify branch and PR HEAD, then inspect exact-head Push/PR CI once.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live continuation checkpoint: TI index-only retrieval and CI

- Live main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3: `e9a444befa60a400a893b2a8eb479b8c70d6d6db`; PR #4: `fa1b14895af60f9eb7db62fdd91e0bb40847989b`. Both PRs Open/Draft/Unmerged. Ten branches enumerated; no merge/rebase.
- PR #3 Push `47977214127`: run-list In Progress; 8 jobs success and MNA compare still In Progress at job inspection. PR `47977217665`: run-list In Progress; 8 jobs success and scaffold still In Progress. No polling.
- PR #4 Push `47977236486` and PR `47977245247`: run-list In Progress; job inspection returned 2/2 success each. KiCad CLI install/ERC/DRC skipped. Main Push `47047728894`: success 2/2; KiCad steps skipped. One-button and recursive-bootstrap branch Push/PR pairs succeeded 2/2, with KiCad steps skipped. Auxiliary branch failures/cancellations and no-job runs documented in SOURCE_REVIEW_REGISTER.
- TI product page confirms SPRUIW9C Rev.C PDF and HTML options. Official TI PDF search index returns TOC page 70 with exact Table 16-35–16-69 names and printed page locators, and Figure 16-12–16-18 captions/pages. It does not return actual Chapter 16 body, artwork or field descriptions. Direct TI PDF page anchors and localized PDF open failed; cloud download failed. No verified alternate HTML chapter/GUID route. No invented endpoint, non-TI source or other MCU family.
- TRM remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- Next: pursue only verifiable TI-hosted page delivery; if actual Chapter 16 still unavailable, retain blocker and do not infer settings. Re-fetch all docs after writes, verify Blob SHAs/branch/PR HEADs, then inspect exact-head Push/PR CI once.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live continuation #3

- Current refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bc63321026b83eef3d356126654bd7431626b5a1`; PR #4 `d3b2a484a3cf0e1f62fa3048d9f05662ba300ce5`. Both PRs Open/Draft/Unmerged; eleven branches enumerated. No merge/rebase.
- Exact-head CI: PR #3 Push `47977834704` had 8 success jobs and MNA compare in progress; PR `47977839179` had 7 success jobs, MNA compare and scaffold in progress. PR #4 Push `47977855733` and PR `47977863095` completed success 2/2, but KiCad CLI/ERC/DRC skipped. Main Push `47047728894` success 2/2, KiCad steps skipped. one-button and recursive-bootstrap Push/PR pairs success 2/2; KiCad steps skipped. Historical auxiliary failures/cancellations recorded in source register. Each surfaced run/job list inspected once; no polling.
- TI official PDF TOC page 70 again lists Tables 16-35–16-69 and page locators only. Searches for ADCCTL1, ADCINTSEL1N2, ADCSOCPRICTL, ADCSOC0CTL and Figure 16-12–16-18 exposed no actual field rows or artwork. Direct PDF page opens at 1876/1916 and official HTML viewer failed. No verified alternate TI endpoint/GUID. No unofficial source or other MCU family used.
- TRM remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 conditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- Next: continue verified TI-only retrieval. Only actual Chapter 16 source pages can unblock ADC register decisions. After these documentation writes, re-fetch all files, verify Blob SHAs/branch/PR HEADs, and inspect new exact-head Push/PR CI once; no polling.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware tests.
## 2026-12-08 — live refresh #4: verified branch state, CI and TI blocker

- main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 HEAD: `69f05fff53e4e6ff6b5c478c7fc16f58c9420797`, Open/Draft/Unmerged.
- PR #4 HEAD: `906b8c6dc985d21cd297812cf448abbab1d2809c`, Open/Draft/Unmerged.
- All 11 branch refs refreshed. Other current branch heads: ch07 `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`; ci-closeout `0c50c282c03764f99cd58bf3c2481e846b3f221a`; ci-diagnostic `9ace4635a2d06342aae4f9f231ecd66034dc73c4`; ci-fixes2 `d31dccc67241b75c342a78262ec01ecf9b7d3584`; ci-fixes `0dd9c49f46c0244023503c7f8b80c5c7482904b9`; mna-event-heartbeat `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`; one-button `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`; recursive-bootstrap `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`.
- Exact-head CI: PR #3 Push `47978315012` success 9/9, including KiCad netlist/ERC/DRC and disposable C11 diagnostics. PR #3 PR `47978321950` In Progress, 8/9 success, MNA comparison still running at the single inspection. PR #4 Push `47978336114` and PR `47978344273` success 2/2 each; KiCad steps skipped. Main Push `47047728894` success 2/2; KiCad steps skipped. One-button and recursive-bootstrap Push/PR pairs success 2/2 each; KiCad steps skipped. Historical auxiliary failures/cancellations remain as recorded in SOURCE_REVIEW_REGISTER. No polling.
- Official TI-only retry: SPRUIW9C Rev.C PDF search exposes TOC only (Figures 16-12–16-18 captions/pages; Tables 16-35–16-69 titles/pages). Exact ADC field searches yield no field rows. Direct PDF opens at pp.1876/1916/1930/1951 fail. Actual prose, artwork and field rows remain NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge/rebase.
- This entry precedes the current documentation commits. Re-fetch each changed file and verify Blob SHA and resulting PR HEAD; inspect each resulting exact-head Push/PR run and job list once only. Do not poll or inherit prior-head CI.
## 2026-12-08 — live refresh #5: CI completed; TI Rev.C delivery remains blocked

- Live main HEAD `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `735737a331e6853cc4e8d482bfe05541634ab700`; PR #4 `ea906cfb2517e72d4c4b5bc0103ae32c15383ff1`. Both PRs Open/Draft/Unmerged. All 11 branches refreshed; no merge/rebase.
- PR #3 exact-head Push `47978969883` and PR `47978973616`: success 9/9 each, including netlist export, hierarchical ERC, DRC and C11 disposable-copy diagnostics. PR #4 Push `47978988817` and PR `47978998321`: success 2/2 each, but KiCad install/ERC/DRC skipped. main Push `47047728894`: success 2/2, KiCad steps skipped.
- One-button and recursive-bootstrap Push/PR pairs success 2/2; auxiliary historical branch failures/cancellations are recorded in SOURCE_REVIEW_REGISTER. All surfaced runs and job lists inspected once; no polling.
- Official TI TOC results: page 35 lists Figure 16-12–16-18 captions/pages; page 70 lists Table 16-35–16-69 titles/pages. Direct TI PDF page opens and download failed. Actual Chapter 16 prose, artwork and field rows remain NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live refresh and ADC delivery audit

- Live baseline: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `1812c72d47a110b9ef43de4ad3361bdadb4b12ca`; PR #4 `3c21e1f12f9c70c317e3e4421483803a3b1a9fac`. Both PRs Open/Draft/Unmerged. All 11 branch refs were refreshed; no merge/rebase.
- Exact-head CI before this memory write: PR #3 Push `47979659072` and PR `47979668178` completed success. Push job list: 9/9 success, including KiCad netlist/ERC/DRC and C11 disposable-copy diagnostics. PR run completed success. PR #4 Push `47979678673` and PR `47979685890` completed success, 2 jobs each; KiCad install/ERC/DRC steps skipped. main Push `47047728894` success, 2 jobs; KiCad install/ERC/DRC skipped.
- Auxiliary branch CI was inspected once per surfaced run/job list, no polling. Failures remain isolated to historical refs: resistive-zero-event-probe and/or scaffold failures on ch07, ci-closeout, ci-diagnostic, ci-fixes2, ci-fixes, mna-heartbeat; ci-fixes2 also had DRC failure. Cancelled runs with empty job lists are unavailable, not passes. one-button and recursive-bootstrap branch Push/PR runs succeeded, but KiCad CLI/ERC/DRC steps were skipped.
- Official TI SPRUIW9C Rev.C PDF opened from TI-hosted search result, but extraction is truncated at printed p.196 / Chapter 3. TOC only confirms Chapter 16 p.1849, Figures 16-12–16-18 pp.1876–1881 and Tables 16-35–16-69 pp.1916–1988. Actual Chapter 16 prose, figure artwork and register field rows remain NOT RETRIEVED. Direct page opens and official HTML viewer remain inaccessible. No guessed endpoint/GUID, unofficial copy or other MCU family used. TRM **OPEN / NOT SIGNED OFF**.
- Preserve Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; every other ADC setting TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live exact-head refresh and TI index-only discovery

- main HEAD `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `828f0b86304aaf3c643d8d8acd256cdc4d04015a`; PR #4 pre-closeout HEAD `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`. Both PRs Open/Draft/Unmerged; ten branches enumerated. No merge/rebase.
- Exact-head CI, one run/jobs inspection each, no polling: main Push `47047728894` success 2/2; PR #3 Push `47994660822` and PR `47994667680` success 9/9 each; PR #4 Push `47985440667` and PR `47985447504` success 2/2 each. PR #3 ran netlist export, hierarchical ERC and DRC plus symbol/pinmap, parameter/codec, PWR model, MNA and probe jobs. PR #4/main KiCad install/ERC/DRC steps skipped because no KiCad files changed.
- Official TI product page lists SPRUIW9C Rev.C PDF/HTML formats, but the exact HTML href/GUID is not exposed in the extracted page. Official TI PDF TOC index provides figure captions/page locators for Figures 16-12–16-18 and table names/page locators for Tables 16-35–16-69. This is navigation metadata only; actual prose, figure artwork and register field definitions remain NOT RETRIEVED. No guessed URL/GUID, unofficial source or other MCU family used.
- TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- Continue Korean-first Academy and safe AEL-002 documentary engineering in parallel. **NO-CHARGE / NO STACK / NO POWER**; no local access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

## 2026-12-08 — branch persistence vs main integration audit

- Live main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 HEAD: `4f68239070418df720bb3aa97a2d65c374e9599b`, Open/Draft/Unmerged; exact compare to live main: diverged, 1,905 ahead / 2 behind, 199 changed files.
- PR #4 HEAD: `e8ffd3e00d33e9dc2f19937aaaa3329e0dff1bcf`, Open/Draft/Unmerged; exact compare to live main: diverged, 146 ahead / 3 behind, 10 changed files.
- Main still contains the older 2026-11-27 project-state snapshot and single-button operator-loop wording; main has no `docs/SESSION_CLOSEOUT.md`. PR #3 contains current AEL-002/ADC work; PR #4 contains mandatory closeout and paired Run/Copy governance. These branches do not automatically share commits.
- Root cause of “GitHub did not reflect it” reports: verified changes were being written to feature branches while merge/rebase into main was prohibited. The changes were branch-persisted but not main-integrated. Future reports must state both states explicitly.
- Ten branches were listed; all reported unprotected. Six dated diagnostic/experiment branches remain historical and include prior CI failures/cancellations. No branch deletion, protection change, merge or rebase performed.
- Exact-head CI on the baseline SHAs: main Push 47047728894 success 2/2 (KiCad skipped); PR #3 Push 48000951256 and PR 48000962031 success 9/9 each, including netlist/ERC/DRC; PR #4 Push 48000287355 and PR 48000296043 success 2/2 each (KiCad skipped). These validate only the exact listed SHAs.
- New governance change is committed to PR #4 branch; it is not integrated into main. See `docs/BRANCH_STATE_AND_PERSISTENCE.md`. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live refresh #7: exact-head CI and branch inventory

- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `4f68239070418df720bb3aa97a2d65c374e9599b`; PR #4 baseline `6a5964340a3d62d5c65d98637aa4b35251c0f910`. Both PRs Open/Draft/Unmerged. Eleven branches enumerated, all unprotected in the returned branch listing. This is 11 total: main, two active PR branches, two older named agent branches, and six dated AEL-002 diagnostic/experiment branches.
- Live compare against main: PR #3 diverged 1,905 ahead / 2 behind / 199 files; PR #4 diverged 148 ahead / 3 behind / 11 files. No merge/rebase or branch deletion.
- Exact-head Actions workflow runs and their jobs were each inspected once; no polling. main Push `47047728894` SUCCESS 2/2; PR #3 Push `48000951256` and PR `48000962031` SUCCESS 9/9 each; PR #4 Push `48002060420` and PR `48002069854` SUCCESS 2/2 each. PR #3 includes successful netlist export, hierarchical ERC, DRC and C11 disposable-copy diagnostics. PR #4 and main KiCad install/ERC/DRC steps were skipped because no KiCad files changed.
- **Status API discrepancy:** GitHub combined commit-status endpoint returned `pending` with zero status contexts for main, PR #3 and PR #4, while the Actions workflow-run endpoint returned completed/success for the exact same SHAs. Report the exact Actions runs as successful and separately disclose the empty combined-status response; do not collapse these distinct interfaces into one status.
- These runs validate only the exact SHAs above. PR #4 has no KiCad artifact validation, and PR #3's CAD checks do not prove electrical pin-type sign-off, completed PCB layout, hardware behavior or safety.
- PR #4 governance changes remain **PR-BRANCH PERSISTED / MAIN NOT INTEGRATED**. The main ref remains unchanged. NO merge/rebase.


## 2026-12-08 — live refresh #8 and CI failure diagnosis

- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `baddd4dc69dc0cfa0cd2d49549d30cc6b421f454`; PR #4 `ddff4d877179b54d5832e54fb15c202ef7ab72ee`. Both PRs Open/Draft/Unmerged. Eleven branches enumerated; all returned unprotected. PR #3 is 1,907 ahead / 2 behind / 199 files; PR #4 is 149 ahead / 3 behind / 11 files. No merge/rebase.
- Exact-head Actions workflow runs/jobs inspected once, no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48003212129` SUCCESS 9/9; PR #3 pull_request `48003217365` IN_PROGRESS at snapshot (8 jobs success, `resistive-zero-event-mna-compare` in progress); PR #4 Push `48002947258` FAILURE; PR #4 pull_request `48002955734` FAILURE.
- PR #4 failure root cause retrieved from failed scaffold job logs (job IDs `147262219913` and `147262249920`): only new test `test_ci_reporting_distinguishes_actions_runs_from_commit_status` failed because it asserted literal `exact-head actions ci`, while the evidence document correctly used `exact-head actions workflow runs`. All other 11 tests passed. KiCad job succeeded; install/ERC/DRC were skipped because no KiCad files changed. This is a test/document wording defect introduced by our last change, not a hardware or KiCad failure.
- Corrective change: update the regression assertion to the actual canonical wording `exact-head actions workflow runs`; preserve assertions for `status api discrepancy`, `actions workflow-run endpoint`, and `zero status contexts`. New commit CI must be checked independently; do not inherit parent results.
- GitHub combined commit-status API continues to return pending with zero contexts for these refs; this is distinct from Actions workflow-run conclusions.
- **PR-BRANCH PERSISTED / MAIN NOT INTEGRATED**. NO merge/rebase. NO-CHARGE / NO STACK / NO POWER.
