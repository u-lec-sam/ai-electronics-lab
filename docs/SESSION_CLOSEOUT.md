# Mandatory Session Closeout

This file defines the minimum durable closeout for every substantive AI Electronics Lab session. It implements the completion gate in `docs/RECURSIVE_IMPROVEMENT.md`.

## Completion rule

A substantive task is **not complete until** its durable outcomes are recorded in GitHub and the resulting commit content has been re-fetched and verified. A message in chat, an apology, a plan, a tool write response, or an unverified commit SHA is not sufficient evidence of persistence.

## Required closeout

1. **Capture outcomes:** record user instructions and corrections that affect future work, decisions, verified facts, assumptions, unresolved questions, failures, cancellations, test results, and next actions.
2. **Choose canonical locations:** update the governing protocol for process changes; engineering/project docs for design facts; curated memory for current state; experiment/incident records for hypotheses, failures, and learning; and the one-button queue for exactly one active next task. Link related records instead of copying long histories.
3. **Add regression protection:** when a failure is repeatable and machine-checkable, add or extend a test that fails if the behavior regresses. Do not weaken or delete existing tests to make the new test pass.
4. **Use traceable change control:** changes to operating rules, memory policy, tests, CI, safety rules, or agent scaffolding go through a feature branch and pull request under the repository's L2 gated-evolution policy.
5. **Verify persistence:** re-fetch each changed file from GitHub and verify the expected content; fetch the resulting commit and confirm the changed paths and parent/head relationship.
6. **Verify validation:** inspect CI for the exact commit or PR head. Report each check as passed, failed, pending, skipped, or unavailable. Do not treat a green CI result as proof of hardware correctness.
7. **Close honestly:** if any required step is blocked, label the work **INCOMPLETE / NOT PERSISTED** (or **PERSISTED / VALIDATION PENDING** when the write is verified but CI is pending) and state the precise blocker plus recovery action.

## Minimal session record

For each meaningful session or incident, retain:
- Date and task/session identifier
- Baseline branch and commit
- User correction or problem statement (summarized without unnecessary personal data)
- Root cause, with evidence
- Files changed and why
- Candidate commit and PR
- Tests/checks and exact results, including skipped/unavailable checks
- What remains unverified
- One next action

## User-facing progress rule

Do not leave the user waiting silently during GitHub lookups, CI, or multi-step work. Share independently useful verified findings as soon as possible, identify the current stage, and explain material delays or tool failures. Never send repetitive status-only updates.

## Scope and safety

This gate does not authorize local-device access, credentials, paid services, public disclosure of sensitive data, consequential electrical decisions, physical assembly, energization, or tests outside the established safety boundaries. User approval and the one-button workflow do not override tool permissions or safety constraints.


## Cross-chat continuation controls

Every substantive final response must include both **Run next task** and **Copy for new chat** controls, using the identical canonical continuation prompt in `docs/ONE_BUTTON_OPERATOR_LOOP.md`. The copy control is required for starting a new conversation; do not rely on the old conversation's action button carrying over. The copied prompt is a user-pasted instruction, not a transfer of hidden chat state or background execution.


## Conversational feedback capture

At every user turn, including apparently casual questions, review whether it contains a durable project decision, correction, operating preference, defect report, failure observation, or improvement opportunity. If so, record it in the same session in the governing protocol, project state, and an incident/experiment record as appropriate. Do not wait for the user to explicitly say write this to GitHub. Avoid logging transient small talk or duplicating content without future value.

## Time accounting and waiting

- Report wall-clock elapsed time separately from active development/analysis, necessary CI/tool waiting, and avoidable idle waiting.
- Only report measured durations supported by timestamps or instrumentation. Otherwise mark active work duration as unknown.
- Waiting is acceptable when progress is observable or the result is a necessary dependency. When progress stalls, inspect job/step status and logs, report the delay, and continue independent safe work.
- Do not optimize for shortest total duration at the expense of engineering quality. Optimize for useful work and remove idle wait.


## 2026-12-07 — AEL-002 C11 and Academy continuation closeout

- Starting main SHA: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 remains Open/Draft/Unmerged on branch `agent/ael-002-48v-modular-servo-brief`; PR #4 remains Open/Draft/Unmerged on this branch. No merge or rebase.
- On exact PR #3 SHA `5990230b6925f4bf32b029b8278b3170f4d97453`, Push `47719914837` and PR `47719919303` failed. Scaffold: 194 tests, two C11 test defects. KiCad artifact `16017515627` ZIP SHA-256 `11080b780bbbf6c58ebf24e0601f2fcea0f2c63086d575ef8258e8609cd74647` confirms netlist 3 sheets / 59 components / 141 nets; DRC 0 violations / 40 unconnected pads / 0 footprint errors; C11 mismatch 0 and `FootprintNeedsUpdate=false`; ERC 8 errors / 130 warnings. Disposable baseline and candidate both clean; pad-local geometry and all 11 graphics match; original board/library hashes unchanged. A library refresh worsened mismatch 0→1 and was not applied to the tracked board.
- Root causes: test expected unquoted KiCad net names but parser returns quoted tokens; a zero-degree unit fixture contained one pad while helper required exactly pads 1 and 2; experiment guard required historical mismatch even though tracked board was already clean. Fixed helper and tests in commits `b129b6d1c6758a459dd03740e67bb24e44d933b4` and `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`.
- Updated README dashboard, Academy portal, AEL-002 product baseline and preliminary design, CTRL capture report, project state, operator loop, Academy Chapter 14, Chapter 15 and SOURCE_REVIEW_REGISTER. Chapter 14 now distinguishes single-phase 220 VAC / three-phase 380 VAC AEL-002 product variants from BOOSTXL 24–48 VDC evaluation. Chapter 15 maps the native CTRL-03 candidate sheet without implying BOM/footprint approval.
- Latest PR #3 HEAD at closeout: `8d7a79fb90267f8f6c748c33c97d9efb9d5647be` (1,561 ahead / 2 behind main). Exact-head Push/PR lookup returned no runs and combined status was empty; no pass/fail conclusion is available. Earlier Push `47721189603` was pending on prior docs SHA `9965c3024bf672bf3599c7b9a6431aa55d5ab86b`; it does not validate the current head. Do not poll.
- Remaining work: inspect the current PR #3 exact-head Push/PR once each if runs become available; otherwise continue independent safe source-backed engineering and Academy work. ERC 8/130, 40 unrouted pads, provisional PZ land pattern and external supply/fault/reference/divider/connector/package contracts remain open. **NO-CHARGE; NO STACK / NO POWER**. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 — repeated missing Copy control and user trust concern

- User reported that the Copy button was again missing and asked whether every conversation was actually being recorded in GitHub. The user then explicitly expressed serious concern about whether recursive improvement was being performed reliably.
- Verified root cause: the Run + Copy requirement existed on PR #4 (docs/ONE_BUTTON_OPERATOR_LOOP.md and this closeout file), but was not present in the current main version of the operator contract. In addition, the assistant failed to render the Copy control even after reading the PR-side requirement. This is both a branch-integration gap and an execution/delivery defect.
- Corrective action on this PR branch: strengthen docs/RECURSIVE_IMPROVEMENT.md and docs/ONE_BUTTON_OPERATOR_LOOP.md with a mandatory pre-send rendering checklist, exact same-prompt rule, and honest CONTROL UNAVAILABLE fallback. CI can check written contract text but cannot prove the hosted ChatGPT UI actually rendered the controls.
- User's latest continuation instruction also requires the official TI SPRUIW9C Rev.C ADC Chapter 16 review to continue, preserving OPEN status until actual body/figure/register evidence is obtained. No PR merge or rebase is authorized.
- Current-turn verified repository baseline: main 3d9c08d701631d4adb2892d56fb4308d08659c0b; PR #3 branch comparison reports 1,739 ahead / 2 behind; PR #4 branch comparison reports 28 ahead / 3 behind. PR #3 exact SHA checked: cf9b4148f7a556dd4bb1eb6653e26cc0c46ad1ac; Push run 47775538389 success and PR run 47775543350 success. PR #4 exact SHA checked: 6b62f195643299283d094d3685bbaa2dbac9d763; Push run 47721468007 success and PR run 47721473264 success. These are the user-provided/currently checked SHAs; re-confirm branch HEAD metadata before any closeout claim.
- TI official PDF is located at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Search indexing exposes the table of contents and section/page map, but attempts to open/extract the PDF body at Chapter 16 failed. Therefore §16.5, §16.7, §16.12, §16.13.1–16.13.3 and Figures 16-12–16-18 are not body-verified in this session. Keep the TRM review OPEN. The prior SPRSP61C Rev.C evidence remains separate and unchanged.
- Exact-head CI for the new corrective commit must be inspected once for Push and once for PR event; do not poll. No claim of pass until that result is available.
- Active analysis/development duration is not instrumented and is unknown. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. NO-CHARGE / NO STACK / NO POWER. PR #3 remains unmerged.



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



## 2026-12-07 final closeout snapshot — exact-head checks and contract correction

- PR #3 prior audit HEAD: 91685b8b19c6ab70045f6cddfc3c01a699dfada6. Push run 47782645254 was pending; PR run 47782650456 was in progress at one inspection. No polling and no pass claimed.
- PR #4 prior remediation HEAD: af5b587f9e8657c5a2c33e073aa71014d5832c59. Push run 47782681263 was pending; exact-head PR-event query returned no run. No polling and no pass claimed.
- Earlier PR #4 SHA 7f9fabc8cb6c3a4a54fca5bbc9f719d81cc6488c had Push run 47780537173 and PR run 47780546414 fail. Both failed scaffold repository-contract test test_cross_chat_continuation_has_run_and_copy_contract because the operator canonical prompt omitted the exact phrase “no physical assembly”; the dedicated response-control regression test passed. Both KiCad jobs passed.
- Remediation added the exact phrase to the canonical prompt and kept one shared prompt for both controls. The remediation's new CI was pending at the time of this closeout; not yet validated.
- Official TI SPRUIW9C Rev.C PDF parse now confirms the official document identity and TOC page index, but not Chapter 16 body or figure/register contents. Actual prose, Figures 16-12–18 and register field descriptions remain unavailable through the current parser and direct page rendering. TRM review remains OPEN / NOT SIGNED OFF.
- Preserve SPRSP61C Rev.C verified facts separately. IA=A0, IB=B0, IC=C0, VBUS=A1 are candidates only. All forbidden timing/configuration values remain unresolved. OPAx320 SBOM437G Rev.G remains unavailable / BLOCKED / NOT RUN.
- Safety unchanged: NO-CHARGE / NO STACK / NO POWER; no local access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3/#4 remain unmerged and unre-based.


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



## 2026-12-08 — current-session closeout

- Refreshed main and PR metadata: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged, 1,800 ahead / 2 behind; PR #4 Open/Draft/Unmerged, 83 ahead / 3 behind. No merge or rebase.
- Exact-head CI inspected once for the previously recorded SHA/run pairs: PR #3 Push `47956250574` and PR `47956258141` each had 8/9 jobs successful with `resistive-zero-event-mna-compare` still in progress. PR #4 Push `47956274367` and PR `47956284746` succeeded; KiCad install/ERC/DRC steps were skipped because there were no CAD file changes.
- Important limitation: the GitHub connector did not expose the current PR branch head SHA, so current branch-to-CI exact-head identity could not be freshly established. The run outcomes above apply only to their recorded SHAs.
- TI official SPRUIW9C Rev.C TOC confirms ADC chapter and figure/table page locations, but the extracted body stops at Chapter 3 / printed p.200 while ADC begins p.1849. Direct ADC-page open and official PDF download failed. No actual ADC chapter body, Figures 16-12–18 artwork, or field semantics retrieved; TRM review remains OPEN / NOT SIGNED OFF.
- Candidate ADC mappings remain candidates only; all unspecified timing/SOC/priority/ACQPS/data-path settings remain TBD. OPAx320 SBOM437G Rev.G unavailable, BLOCKED / NOT RUN.
- Safety boundary maintained: NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.

**Next:** obtain a usable official TI delivery path for the actual ADC Chapter 16 pages, then retrieve current branch HEAD SHAs through a GitHub API action that returns refs before attributing CI results to current heads.



## 2026-12-08 — current session closeout: exact-head CI passed, TI ADC body still blocked

- Refreshed current PR metadata and branch compare. main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `da2f1730901c05f82a359281d8f0e16ad21243db` (1,804 ahead / 2 behind); PR #4 HEAD `756e397184505533df6524f93a48c27413cfe6ec` (86 ahead / 3 behind). Both Open/Draft/Unmerged. No merge/rebase.
- PR #3 exact-head Push `47956929278` and PR `47956936112` completed success; all nine jobs passed in each. PR #4 exact-head Push `47956955707` and PR `47956968793` completed success; scaffold passed, KiCad CLI installation/ERC/DRC were skipped because no KiCad files changed. Each run and job list inspected once; no polling.
- Official TI SPRUIW9C Rev.C TOC locators: Chapter 16 p.1849; Figures 16-12/13 pp.1876/1877; Figures 16-14–18 pp.1878–1881; `ADCSOCPRICTL` Table 16-44 p.1930; `ADCSOC0CTL` Table 16-51 p.1951. These are TOC facts only.
- Official PDF extraction still exposes technical body only through Chapter 3 / printed p.200. TI product page lists PDF and HTML formats, but HTML/document-viewer route and direct ADC-page opening fail; direct screenshot at page index 1875 fails; direct official download fails DNS/network resolution. No actual ADC Chapter 16 prose, requested figure artwork, or register field semantics retrieved. TRM review OPEN / NOT SIGNED OFF.
- Candidate-only mappings and all TBD ADC clock/SOC/priority/ACQPS/trigger/data-path constraints unchanged. OPAx320 SBOM437G Rev.G unavailable, BLOCKED / NOT RUN. Preserve SPRSP61C Rev.C and Figure 6-45 preconditions.
- Safety boundary maintained: NO-CHARGE / NO STACK / NO POWER; no local device, external contact or physical/hardware activity.

**Next:** continue only TI-official delivery routes for actual Chapter 16 content; keep review open unless primary evidence is retrieved and checked. Maintain exact-head CI checks once per session, no polling.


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


## 2026-12-08 — session closeout: current TI retrieval boundary and CI audit

### Repository and CI
- Main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `089b5cecf777a001058428d4c6bc4b617dc12090`; PR #4 `b97aa5a2ff3a3c5241dcc20d60777e8a06fe9437`. PRs Open/Draft/Unmerged; no merge/rebase. Ten branches enumerated.
- PR #3 exact-head Push `47976521294` pending with no jobs available; PR `47976524414` in progress, 8 jobs success and MNA comparison in progress. This is not a completed CI pass.
- PR #4 exact-head Push `47976543867` and PR `47976552747` completed success, 2/2 jobs. KiCad CLI install/ERC/DRC were skipped because no KiCad files changed. Main Push `47047728894` success, 2/2, with KiCad steps skipped. Historical auxiliary failures/cancellations remain distinct from active PR heads.
- All run/job lists were inspected once; no polling. Empty job lists are unavailable, not success. Any commits made after this snapshot require their own exact-head inspection.

### TI source status
- TI product page lists SPRUIW9C Rev.C in PDF and HTML formats. Official indexed PDF TOC confirms Chapter 16 p.1849, Figures 16-12–16-18 pp.1876–1881, Tables 16-35–16-69 pp.1916–1988.
- Direct TI PDF page opens at pp.1876/1916 and the attempted TI HTML viewer route failed. Search results show only TOC locators; no actual Chapter 16 prose, figure artwork or register field descriptions retrieved. No guessed endpoint/GUID, unofficial copy or other MCU family used.
- TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

### Safety and next action
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Continue official TI-only acquisition; only actual reviewed Chapter 16 pages can unblock ADC register decisions. If unavailable, keep the blocker and do not sign off.
- Re-fetch every changed file, verify Blob SHAs and final branch/PR HEADs, then inspect exact-head Push/PR CI once. No polling; no merge/rebase.


## 2026-12-08 — session closeout: TI Rev.C index-only evidence

### GitHub
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `e9a444befa60a400a893b2a8eb479b8c70d6d6db`; PR #4 `fa1b14895af60f9eb7db62fdd91e0bb40847989b`. PRs Open/Draft/Unmerged. Ten branches enumerated; no merge/rebase.
- PR #3 Push `47977214127`: In Progress, 8 jobs success, MNA compare In Progress. PR `47977217665`: In Progress, 8 jobs success, scaffold In Progress.
- PR #4 Push `47977236486` and PR `47977245247`: run-list In Progress, jobs 2/2 success each; KiCad CLI install/ERC/DRC skipped. Main Push `47047728894`: success 2/2; KiCad steps skipped. One-button/recursive branch pairs success 2/2; KiCad steps skipped. Historical auxiliary failures/cancellations and unavailable job lists are in SOURCE_REVIEW_REGISTER. Every run/job list inspected once; no polling.

### TI retrieval
- Product page confirms exact SPRUIW9C Rev.C PDF/HTML options. TI-hosted PDF search index returns TOC page 70, including Table 16-35–16-69 titles/page locators and Figure 16-12–16-18 captions/page locators.
- This is TOC/index metadata only. Actual Chapter 16 prose, figure artwork and register field descriptions were not retrieved. Direct official PDF page opens (1876, 1881, 1916), localized PDF open and cloud download failed. No verified alternate TI HTML chapter/GUID. No guessed endpoint, unofficial copy or other MCU family.
- TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

### Safety and next action
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Continue official TI-only retrieval; only actual reviewed Chapter 16 pages can unblock ADC register decisions. After all documentation writes, re-fetch every file, verify Blob SHA and final branch/PR HEAD, then inspect exact-head Push/PR CI once. No polling, merge or rebase.


## 2026-12-08 — session closeout #3

### Repository / CI
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bc63321026b83eef3d356126654bd7431626b5a1`; PR #4 `d3b2a484a3cf0e1f62fa3048d9f05662ba300ce5`. Both PRs Open/Draft/Unmerged. Eleven branches refreshed; no merge/rebase.
- PR #3 Push `47977834704`: In Progress, 8 jobs success and MNA compare in progress. PR `47977839179`: In Progress, 7 jobs success, MNA compare/scaffold in progress. PR #4 Push `47977855733` and PR `47977863095`: completed success 2/2 each, KiCad CLI/ERC/DRC skipped. Main Push `47047728894`: success 2/2, KiCad steps skipped. one-button/recursive-bootstrap Push/PR pairs success 2/2; KiCad steps skipped. Historical failures/cancellations documented in SOURCE_REVIEW_REGISTER.
- Each surfaced run and jobs list inspected once; no polling. No-job cancelled runs unavailable, not passes.

### TI source state
- Official TI PDF index returns TOC page 70 with Table 16-35–16-69 names/page locators only; target term searches return TOC/index text only. Figures 16-12–16-18 captions/locators only; artwork unavailable. Direct TI PDF opens at pp.1876/1916 and official HTML viewer failed. No verified alternate TI delivery route/GUID; none invented.
- Actual Chapter 16 prose, figures and register field descriptions remain NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

### Safety / next step
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware tests.
- Continue official TI-only source retrieval; review actual pages before ADC decisions. After writes, re-fetch changed files, verify Blob SHA and final branch/PR HEADs, then inspect exact-head Push/PR once; no polling. Do not merge/rebase.
## 2026-12-08 — session closeout #4: live GitHub and TI source retry

### Repository / branches
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `69f05fff53e4e6ff6b5c478c7fc16f58c9420797`, Open/Draft/Unmerged.
- PR #4 `906b8c6dc985d21cd297812cf448abbab1d2809c`, Open/Draft/Unmerged.
- All 11 branches enumerated and each ref refreshed. No merge/rebase.

### Exact-head CI (one inspection per run and job list; no polling)
- main Push `47047728894`: success, 2/2; KiCad CLI/ERC/DRC skipped.
- PR #3 Push `47978315012`: success, 9/9. Netlist export, hierarchical ERC, DRC and disposable C11 diagnostics passed along with scaffold/model/probe jobs.
- PR #3 PR `47978321950`: In Progress; 8/9 jobs succeeded; MNA comparison was still running. No completion claim.
- PR #4 Push `47978336114` and PR `47978344273`: success, 2/2 each; KiCad CLI/ERC/DRC skipped because no KiCad files changed.
- one-button and recursive-bootstrap Push/PR pairs success, 2/2 each; KiCad steps skipped. Historical auxiliary failures/cancellations and empty-job unavailable runs are detailed in SOURCE_REVIEW_REGISTER.
- No polling. Results apply only to the exact SHAs inspected before this closeout write.

### TI Rev.C retrieval
- Official TI PDF search results return TOC page 70 for Tables 16-35–16-69 and TOC page 35 for Figure 16-12–16-18 captions/page locators. Actual field rows and artwork were not exposed.
- Exact TI searches for ADCCTL1/ADCPWDNZ/ADCSOC0CTL did not retrieve Chapter 16 field descriptions. Direct official PDF page opens at pp.1876, 1916, 1930 and 1951 returned internal errors. No verified alternate TI endpoint/GUID.
- Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field rows remain NOT RETRIEVED. No unofficial source or other MCU family used. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

### Safety / next task
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Continue verified TI-only retrieval. No ADC settings may be approved from TOC metadata. After this write, re-fetch all six changed files, verify Blob SHAs and branch/PR HEADs, then inspect resulting exact-head Push/PR CI once. Do not poll or merge/rebase.
## 2026-12-08 — session closeout #5: exact-head CI completion

### Live refs
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `735737a331e6853cc4e8d482bfe05541634ab700`; PR #4 `ea906cfb2517e72d4c4b5bc0103ae32c15383ff1`.
- PR #3/#4 remain Open/Draft/Unmerged. All 11 branches refreshed. No merge/rebase.

### CI — exact current HEADs, one inspection each
- PR #3 Push `47978969883`: success 9/9, including KiCad netlist export, hierarchical ERC, DRC, C11 disposable-copy comparison and pad-orientation diagnostics.
- PR #3 PR `47978973616`: success 9/9, same stages.
- PR #4 Push `47978988817` and PR `47978998321`: success 2/2 each; KiCad install/ERC/DRC skipped.
- main Push `47047728894`: success 2/2; KiCad steps skipped.
- one-button and recursive-bootstrap Push/PR runs success 2/2 each. Historical auxiliary branch failures/cancellations remain itemized in SOURCE_REVIEW_REGISTER. No polling.

### TI Rev.C retrieval
- Official TI PDF TOC page 35 exposes Figure 16-12–16-18 captions/page locators; TOC page 70 exposes Table 16-35–16-69 names/page locators.
- Direct TI PDF opens and direct PDF download failed. Actual Chapter 16 prose, figure artwork and field rows remain NOT RETRIEVED. No alternate verified TI endpoint/GUID, no unofficial source, no other MCU family. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

### Safety / next task
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Continue official TI retrieval only. No ADC settings approved from TOC metadata.


## 2026-12-08 — session closeout: live CI and TI delivery boundary

### Verified live refs
- main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: Open/Draft/Unmerged, HEAD `1812c72d47a110b9ef43de4ad3361bdadb4b12ca`.
- PR #4: Open/Draft/Unmerged, HEAD `3c21e1f12f9c70c317e3e4421483803a3b1a9fac`.
- All 11 branches refreshed. No merge or rebase.

### Exact-head CI (each surfaced run and job list inspected once; no polling)
- PR #3 Push `47979659072` and PR `47979668178`: both completed success. Push job list showed 9 successful jobs, including netlist export, hierarchical ERC, DRC and C11 disposable-copy diagnostics. PR run also completed success.
- PR #4 Push `47979678673` and PR `47979685890`: both completed success, 2 jobs each. KiCad install/ERC/DRC skipped because this branch changed no KiCad files; not CAD validation.
- main Push `47047728894`: success, 2 jobs; KiCad install/ERC/DRC skipped.
- Historical auxiliary refs: ch07 `46806347239` failed zero-event probe; ci-closeout `46806234061` and `46806176324` failed zero-event probe with scaffold cancelled, `46806185439` cancelled/no jobs; ci-diagnostic `46806146515`, `46806067031`, `46806047218` failed zero-event probe with scaffold cancelled; ci-fixes2 `46811550556` failed zero-event probe and KiCad DRC, `46811874874` Push and `46811881708` PR cancelled/no jobs; ci-fixes `46808740059` failed scaffold and zero-event probe, `46808619024` failed scaffold/zero-event with KiCad cancelled, `46808664345` cancelled/no jobs, PR `46808670972` failed scaffold/zero-event; mna-heartbeat `46807779810` failed scaffold, netlist export and zero-event probe, `46807833101` cancelled/no jobs. one-button and recursive-bootstrap Push/PR runs succeeded with KiCad CLI/ERC/DRC skipped.
- Empty job lists on cancelled runs are unavailable, not passes. Do not transfer historical run conclusions to PR #3/#4.

### TI retrieval outcome
- Official TI PDF search/open route is reachable but the extracted PDF body ends at printed p.196 / Chapter 3. TOC metadata locates Chapter 16 p.1849, Figures 16-12–16-18 pp.1876–1881 and Tables 16-35–16-69 pp.1916–1988. Actual prose, figure artwork and field rows remain NOT RETRIEVED.
- Direct page-anchored PDF opens and official HTML viewer remain inaccessible. No guessed endpoints/GUIDs, unofficial sources or other MCU families used. TRM remains **OPEN / NOT SIGNED OFF**.

### Unchanged gates
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Next task
- Continue official TI-only delivery acquisition and review of the actual ADC Chapter 16 pages. If inaccessible, preserve the blocker; do not promote candidate mappings or infer register settings. Re-fetch all changed files, verify Blob SHAs/branch HEADs and inspect exact-head CI once after final writes; no polling.


## 2026-12-08 — session closeout #6: live exact-head CI and official TI index retry

### Live repository state
- Repository: `u-lec-sam/ai-electronics-lab`, default branch `main`.
- main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `828f0b86304aaf3c643d8d8acd256cdc4d04015a`, Open / Draft / Unmerged.
- PR #4: `agent/mandatory-session-closeout`, HEAD before this closeout commit `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`, Open / Draft / Unmerged.
- Ten branches enumerated: `agent/ael-002-48v-modular-servo-brief` `828f0b86304aaf3c643d8d8acd256cdc4d04015a`; `agent/ael-002-ch07-regeneration-exercise-20261202` `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`; `agent/ael-002-ci-closeout-20261202` `0c50c282c03764f99cd58bf3c2481e846b3f221a`; `agent/ael-002-ci-diagnostic-20261202` `9ace4635a2d06342aae4f9f231ecd66034dc73c4`; `agent/ael-002-ci-fixes2-20261202` `d31dccc67241b75c342a78262ec01ecf9b7d3584`; `agent/ael-002-ci-fixes-20261202` `0dd9c49f46c0244023503c7f8b80c5c7482904b9`; `agent/ael-002-mna-event-heartbeat-20261202` `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`; `agent/mandatory-session-closeout` `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`; `agent/one-button-operator-loop` `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`; `agent/recursive-evaluation-bootstrap` `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`.
- No merge or rebase was performed.

### Exact-head CI — each run and jobs endpoint inspected once; no polling
| Target | Event | Run ID | Result | Jobs |
|---|---|---:|---|---:|
| main `3d9c08d...` | push | `47047728894` | success | 2/2 |
| PR #3 `828f0b8...` | push | `47994660822` | success | 9/9 |
| PR #3 `828f0b8...` | pull_request | `47994667680` | success | 9/9 |
| PR #4 `4ba1d34...` | push | `47985440667` | success | 2/2 |
| PR #4 `4ba1d34...` | pull_request | `47985447504` | success | 2/2 |

PR #3 successful stages include F280039C symbol electrical pin types, 100PZ package pin allocation, repository contracts, parameter schema/provenance, parameter-store and 62-byte codec host tests, PWR-01/PWR-02 model validation, independent resistive-zero-event MNA comparison, netlist export, hierarchical ERC, DRC and disposable-copy C11 footprint diagnostics. PR #3's KiCad job ran actual CLI/netlist/ERC/DRC stages successfully. This does not establish completed-board electrical correctness or hardware validation. PR #4 and main KiCad jobs had Install/ERC/DRC steps skipped because no KiCad files changed; their CI success is not AEL-002 CAD validation.

### Official TI SPRUIW9C Rev.C delivery audit
- TI product page `https://www.ti.com/product/TMS320F280039` lists the F28003x Technical Reference Manual Rev.C with PDF and HTML format options. The extracted page does not expose the HTML anchor href. Exact HTML delivery target/GUID remains unverified; no URL/GUID was guessed.
- Official TI PDF search index exposes TOC page 70 with Table 16-35–16-69 titles and printed page locators: 16-35 ADCCTL1 p.1916; 16-36 ADCCTL2 p.1918; 16-37 ADCBURSTCTL p.1919; 16-38..16-43 ADC interrupt flags/select registers pp.1921–1928; 16-44 ADCSOCPRICTL p.1930; 16-45/46 ADCINTSOCSEL pp.1932/1934; 16-47..16-50 SOC flags/force/overflow pp.1936–1948; 16-51..16-66 ADCSOC0CTL..ADCSOC15CTL pp.1951–1981; 16-67 ADCEVTSTAT p.1983; 16-68 ADCEVTCLR p.1986; 16-69 ADCEVTSEL p.1988. These are names/page locators only, not field definitions.
- Official TI PDF search index page 35 exposes captions/page locators: Figure 16-12 early-interrupt ADC timing p.1876; 16-13 late-interrupt timing p.1877; 16-14 basic synchronous operation p.1878; 16-15 multiple trigger sources p.1879; 16-16 uneven SOC numbers synchronous p.1880; 16-17 asynchronous operation/trigger overflow p.1880; 16-18 synchronous equivalent with non-overlapping conversions p.1881. Captions are not actual figure artwork or timing data.
- Searches and direct page-open attempts still did not retrieve actual Chapter 16 body, figure artwork or register field rows. Official PDF parser output remains limited to earlier chapters plus TOC/index metadata. TRM remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.

### Safety and next work
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Continue official TI-only retrieval of actual Chapter 16 content. Do not infer ADC register values from TOC captions or table names. Continue Korean-first Academy and safe documentary AEL-002 engineering in parallel.
- Re-fetch every changed file, verify Blob SHAs and final refs, then inspect resulting exact-head Push/PR CI once; no polling. Do not merge/rebase either PR.

## 2026-12-08 — branch persistence / main integration root-cause audit

### Baseline refs and PR state
- main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `4f68239070418df720bb3aa97a2d65c374e9599b`, Open/Draft/Unmerged.
- PR #4: `e8ffd3e00d33e9dc2f19937aaaa3329e0dff1bcf`, Open/Draft/Unmerged.
- Live compare against main: PR #3 diverged 1,905 ahead / 2 behind (199 files); PR #4 diverged 146 ahead / 3 behind (10 files). Both PRs retain older recorded base snapshots. No merge/rebase.

### Root cause and evidence
- Feature-branch commits are persisted on GitHub, but are not integrated into main because both PRs remain unmerged and merge/rebase is explicitly prohibited.
- Main still has the older 2026-11-27 PROJECT_STATE snapshot and single-button operator wording; SESSION_CLOSEOUT.md is absent on main. PR #3 carries the current AEL-002/ADC artifacts; PR #4 carries mandatory persistence closeout and paired Run/Copy controls.
- The two PR branches are independent; a change on one does not appear on the other. Ten branches are listed; all report unprotected. Six auxiliary dated branches are historical diagnostic/experiment branches with prior failures/cancellations.

### Governance repair
- Added `docs/BRANCH_STATE_AND_PERSISTENCE.md`, updated README, recursive-improvement protocol, engineering rules, operator loop, and project state.
- Added regression test `test_branch_persistence_is_distinguished_from_main_integration`.
- This change is intended for PR #4 only; it does not update main or PR #3. No branch was merged, rebased, deleted, or protected.

### Validation and closeout
- Baseline exact-head CI was successful: main Push 47047728894 (2/2, KiCad skipped); PR #3 Push 48000951256 and PR 48000962031 (9/9 each, including KiCad netlist/ERC/DRC); PR #4 Push 48000287355 and PR 48000296043 (2/2 each, KiCad skipped).
- The new commit's exact-head Push/PR CI must be inspected after the branch update. Do not inherit the baseline CI results.
- Required final status: distinguish **PR-BRANCH PERSISTED** from **MAIN INTEGRATED**; report the exact commit, verified blobs, and exact-head CI. If CI is pending or unavailable, mark validation pending.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh #7

- Current baseline main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3: `4f68239070418df720bb3aa97a2d65c374e9599b`; PR #4: `6a5964340a3d62d5c65d98637aa4b35251c0f910` before this update. Both PRs Open/Draft/Unmerged. Eleven branches; all returned unprotected.
- Compare: PR #3 1,905 ahead / 2 behind / 199 files; PR #4 148 ahead / 3 behind / 11 files. No merge/rebase.
- Exact-head CI: main Push `47047728894` success 2/2; PR #3 Push `48000951256` and PR `48000962031` success 9/9 each, including KiCad netlist/ERC/DRC; PR #4 Push `48002060420` and PR `48002069854` success 2/2 each, KiCad steps skipped. Each run/jobs endpoint inspected once; no polling.
- Combined commit status API for each SHA returned pending/zero contexts while Actions runs were completed/success. Record this discrepancy explicitly; do not mislabel successful Actions as pending.
- PR #3 new documentation commit `0843d005e8969268ac655eaf9153ab61d0509ef9`: exact-head Push `48002738397` and PR `48002745263` are in progress at one-time inspection. Jobs endpoint inspected once for each run; several jobs remain in progress. No polling; do not claim CI success.
- Next PR #4 documentation commit must be checked against its own exact-head CI; no parent result transfers.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live refresh #8 closeout and regression repair

- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `baddd4dc69dc0cfa0cd2d49549d30cc6b421f454`; PR #4 `ddff4d877179b54d5832e54fb15c202ef7ab72ee`. PRs remain Open/Draft/Unmerged. 11 branches, all unprotected in listing. Divergence: PR #3 1,907 ahead / 2 behind / 199 files; PR #4 149 ahead / 3 behind / 11 files.
- Exact-head Actions: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48003212129` SUCCESS 9/9; PR #3 PR `48003217365` IN_PROGRESS (8/9 jobs success; MNA compare in progress); PR #4 Push `48002947258` FAILURE and PR `48002955734` FAILURE. Jobs inspected once, no polling.
- PR #4 failure diagnosis from failed scaffold job logs: new regression assertion expected `exact-head actions ci`, but branch-state document used `exact-head actions workflow runs`. This single assertion failed; 11 other tests passed. KiCad job succeeded with checks skipped because no KiCad files changed.
- Corrective commit updates the assertion to the canonical documented phrase. Its exact-head Push/PR CI must be checked independently; no parent CI transfer. Combined commit status pending/zero contexts is separate from Actions runs.
- TI: official PDF/HTML source identity verified; current PDF extraction only reaches printed p.186 and HTML exposes TOC. Chapter 16 body, Figures 16-12–16-18 artwork, Tables 16-35–16-69 rows remain unavailable through current extraction. TRM OPEN / NOT SIGNED OFF.
- NO-CHARGE / NO STACK / NO POWER; no local access, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
