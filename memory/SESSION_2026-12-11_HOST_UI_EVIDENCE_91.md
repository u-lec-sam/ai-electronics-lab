# Session 91 — host UI interaction evidence boundary (2026-12-11)

## User request
Investigate whether there is a supported way to verify that the AI Electronics Lab improvement button is actually rendered by the ChatGPT host UI and tappable on mobile. Do not conflate GitHub source checks with real host interaction evidence. If the boundary cannot be crossed, document it without weakening existing regression tests. Preserve PR #3/#4 and NO-CHARGE / NO STACK / NO POWER.

## Findings from official OpenAI documentation
- OpenAI Support's "How can I contact support?" says screenshots and screen recordings are useful evidence for support requests, and describes HAR capture for browser UI troubleshooting when requested. HAR may contain sensitive data and must be sanitized before sharing. https://help.openai.com/en/articles/6614161-how-can-i-contact-support
- "Troubleshooting the ChatGPT mobile app" recommends trying the same account on ChatGPT web and comparing the result when diagnosing mobile-app issues. https://help.openai.com/en/articles/7910461-troubleshooting-the-chatgpt-mobile-app
- "Using cloud browser in ChatGPT" states that Work cloud browser runs on a separate computer and uses its own browser sessions. It can interact with supported websites, but it is not the user's Android app or local browser session. https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt
- No supported interface was identified in the connected GitHub/repository tools or these official help pages that exposes the live ChatGPT response render tree, mobile hit targets, touch dispatch, or host-side click/action telemetry to this repository CI. Do not claim this evidence exists.

## Evidence model
- L1 Repository/CI: committed validators and regression fixtures behave as expected.
- L2 Response-source: a captured response source passes the source validator.
- L3 Host visual: a user-provided screenshot from the actual ChatGPT client shows the control rendered.
- L4 Host interaction: user-provided recording or before/after evidence shows the tap and expected outcome. For Copy, paste into an unsent composer/scratch area and compare; for Run/Improve, verify the intended prompt appears as the submitted user turn.
- Android app and mobile browser are separate clients and need separate evidence.
- A screenshot alone proves visibility, not successful click. Without L3/L4 artifacts, report host rendering/interaction as NOT VERIFIED.
- Do not place raw screenshots, recordings, HAR files or sensitive conversation data in the public repository. Use redacted user-provided evidence only when necessary.

## GitHub changes on PR #3 branch
- Added `docs/HOST_UI_INTERACTION_EVIDENCE.md` with L1–L4 evidence levels, a mobile test protocol, redaction/security cautions, and reporting template.
- Updated `docs/OPERATOR_RESPONSE_PREFLIGHT.md` to explicitly separate L1/L2 from L3/L4 and state that GitHub CI cannot access host render/hit-target/touch/action telemetry.
- Added `test_host_ui_evidence_levels_are_separate_from_ci` to `evals/test_repository_contract.py`, asserting the documentation preserves the evidence boundary.
- Existing response-validator positive/negative fixtures and CI self-test remain unchanged; no test was removed or weakened.

## Live GitHub baseline before edits
- Branch `agent/ael-002-48v-modular-servo-brief`: `c0225b876e355ff60c8a60fcd973a024336c1dfe`.
- main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- PR #3 Open / Draft / Unmerged, 2,290 ahead / 6 behind, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open / Draft / Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- All 11 branch refs were refreshed; only the working PR #3 branch is changed by this session.
  - agent/ael-002-48v-modular-servo-brief: c0225b876e355ff60c8a60fcd973a024336c1dfe (pre-edit)
  - agent/ael-002-ch07-regeneration-exercise-20261202: dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
  - agent/ael-002-ci-closeout-20261202: 0c50c282c03764f99cd58bf3c2481e846b3f221a
  - agent/ael-002-ci-diagnostic-20261202: 9ace4635a2d06342aae4f9f231ecd66034dc73c4
  - agent/ael-002-ci-fixes-20261202: 0dd9c49f46c0244023503c7f8b80c5c7482904b9
  - agent/ael-002-ci-fixes2-20261202: d31dccc67241b75c342a78262ec01ecf9b7d3584
  - agent/ael-002-mna-event-heartbeat-20261202: 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
  - agent/mandatory-session-closeout: e24134876728467a15a8d512511eb3c2ee1813e5
  - agent/one-button-operator-loop: 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
  - agent/recursive-evaluation-bootstrap: ec2845ae7623f53ddba8d70fa2d138dda625c9e2
  - main: d273b9be56a63566d9a2f684760cdd34ed0b7da2

## Exact-head CI observation at pre-edit SHA c0225b876e355ff60c8a60fcd973a024336c1dfe
- Push run `48676804519` and pull_request run `48676811729` were both found by commit-filtered lookup and repository-wide Actions listing.
- Each Jobs endpoint was inspected once. Push: scaffold and resistive-zero-event-mna-compare in progress; seven jobs succeeded. PR: scaffold, resistive-zero-event-probe, and resistive-zero-event-mna-compare in progress; six jobs succeeded. No polling.
- These runs target the pre-edit SHA only and cannot validate this session's new commits.

## New evidence artifacts
- `docs/HOST_UI_INTERACTION_EVIDENCE.md` was committed at `882c599df2dc3bb6ab4cde521bd7edc376f4f563`.
- `docs/OPERATOR_RESPONSE_PREFLIGHT.md` was updated at `d13a2a2e3d6a49f7c2d7c9787601bccf249d9846`.
- `evals/test_repository_contract.py` was updated at `a65b8e4b41d9bd74a2eb01d98f8bfdd9ae14b1e6`.

## Next task
- Refresh actual GitHub state and check exact-tip Push/PR CI once each; inspect each surfaced Jobs endpoint once only, no polling. Do not transfer c0225b... CI results to later commits.
- Continue the official TI-only retrieval for SPRUIW9C Rev.C Chapter 16 as recorded in `memory/NEXT_TASK_PROMPT_90.md`: locate the real TI-provided HTML link, retrieve actual Chapter 16 prose, Figures 16-12–16-18, and Tables 16-35–16-69. Do not infer content from TOC locators. Keep TRM OPEN / NOT SIGNED OFF.
- PR #3/#4 remain Open/Draft/Unmerged; no merge/rebase/force-push/branch deletion.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## Closeout snapshot before this record update
- Working branch after the next-task pointer update: `ba343831e3bd38891f90f1e569f05530e27dea64`.
- main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- PR #3 Open/Draft/Unmerged, 2,295 ahead / 6 behind, 305 files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind, 11 files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- All 11 refs refreshed at this snapshot:
  - agent/ael-002-48v-modular-servo-brief: `ba343831e3bd38891f90f1e569f05530e27dea64`
  - agent/ael-002-ch07-regeneration-exercise-20261202: `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  - agent/ael-002-ci-closeout-20261202: `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  - agent/ael-002-ci-diagnostic-20261202: `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  - agent/ael-002-ci-fixes-20261202: `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  - agent/ael-002-ci-fixes2-20261202: `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  - agent/ael-002-mna-event-heartbeat-20261202: `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  - agent/mandatory-session-closeout: `e24134876728467a15a8d512511eb3c2ee1813e5`
  - agent/one-button-operator-loop: `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  - agent/recursive-evaluation-bootstrap: `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  - main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`

### Exact-head CI at `907dcccd1ebfc31417aaad986b7307445bb501bd`
- Push run `48677292974` was pending; its one Jobs inspection returned zero jobs.
- Commit-filtered pull_request lookup returned no run, but the repository-wide Actions list found exact-head pull_request run `48677302027`, pending; its one Jobs inspection returned zero jobs.
- No polling. Exact-head CI is **PENDING / NOT VERIFIED**. The earlier c0225b... runs are in progress and do not validate this newer tip.

### Re-fetched Blob SHAs at `907dcccd1ebfc31417aaad986b7307445bb501bd`
- `docs/HOST_UI_INTERACTION_EVIDENCE.md`: `07e74deaad2c008c05246f1e54a2a06c2fedb2bf`
- `docs/OPERATOR_RESPONSE_PREFLIGHT.md`: `2d7e761d4d3c8d9d4d5349374c4c7740adf522fd`
- `evals/test_repository_contract.py`: `9c3c3a7810b58d4cb31e9654156bc716576c9c66`
- `scripts/validate_operator_response.py` (unchanged): `d21ab28e17c05ab2f9004c8cae41529c289f6a73`
- `memory/SESSION_2026-12-11_HOST_UI_EVIDENCE_91.md` before this closeout update: `552d5b4097862b9a252c4907fa5bb7449bb544af`
- `memory/NEXT_TASK_PROMPT_91.md` before this closeout update: `d42c428b66a572d382a6899472ef51b6e4e0765d`
