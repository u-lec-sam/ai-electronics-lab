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
