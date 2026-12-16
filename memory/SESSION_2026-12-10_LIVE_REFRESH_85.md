# Session 85 — live GitHub refresh, response-control regression and TI HTML route discovery

Date: 2026-12-10 (Asia/Seoul)

## Live repository baseline and closeout before session record/prompt writes

- PR #3 branch HEAD: `848f9fa717f670633cc507cd1cfeb1cb3e165a06`.
- `main`: `670d1aefef45288d979c5098a2c32565781b1bde`.
- All 11 branch refs:
  - `agent/ael-002-48v-modular-servo-brief`: `848f9fa717f670633cc507cd1cfeb1cb3e165a06`
  - `agent/ael-002-ch07-regeneration-exercise-20261202`: `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  - `agent/ael-002-ci-closeout-20261202`: `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  - `agent/ael-002-ci-diagnostic-20261202`: `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  - `agent/ael-002-ci-fixes2-20261202`: `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  - `agent/ael-002-ci-fixes-20261202`: `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  - `agent/ael-002-mna-event-heartbeat-20261202`: `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  - `agent/mandatory-session-closeout`: `e24134876728467a15a8d512511eb3c2ee1813e5`
  - `agent/one-button-operator-loop`: `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  - `agent/recursive-evaluation-bootstrap`: `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  - `main`: `670d1aefef45288d979c5098a2c32565781b1bde`
- PR #3 Open / Draft / Unmerged; 2,242 ahead / 4 behind; 288 changed files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open / Draft / Unmerged; HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`; 150 ahead / 5 behind; 11 changed files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- No merge, rebase, force-push, branch deletion, or PR state change.

## GitHub access diagnosis

- The first attempt used the repository `git/refs` collection URL, which the connected GitHub fetch wrapper rejected as an unsupported endpoint (HTTP 400).
- Recovered using the supported `/branches?per_page=100` API. It returned all 11 refs, including main and PR branch heads. Repository metadata, PR #3/#4, files, comparisons and workflow endpoints were subsequently readable.
- Conclusion: no evidence of a GitHub repository outage or permission failure. The initial error was an endpoint/allowlist mismatch in the selected read route. Prefer supported branch and fetch endpoints; if one route fails, report the exact failure and try a documented equivalent once rather than treating the repository as unreadable.

## Response-control failure and corrective change

- User reported the required buttons were missing from the assistant response.
- Root cause found in the repository contract: documentation required both controls, but existing regression assertions only checked that the labels/phrases existed in the operator/protocol documents. They did not ensure that the final assistant response actually rendered clickable host controls.
- Updated `docs/RECURSIVE_IMPROVEMENT.md` to require two real interactive controls in every substantive response, not plain text or Markdown links; Run submits the canonical prompt and Copy copies the exact same string.
- Updated `docs/ONE_BUTTON_OPERATOR_LOOP.md` with an explicit render-and-action contract.
- Updated `evals/test_repository_contract.py` to assert the new response-control requirement is present in both governing documents. This is a repository-policy regression assertion; it does **not** execute or independently inspect the ChatGPT UI renderer. The assistant must still render the two actual controls in the response.
- Exact changed-file Blob SHAs at pre-record HEAD `848f9fa717f670633cc507cd1cfeb1cb3e165a06`:
  - `docs/RECURSIVE_IMPROVEMENT.md`: `2455de73d60d7bb2850a27cb0c63eceb328a802a`
  - `docs/ONE_BUTTON_OPERATOR_LOOP.md`: `6377e3871739861297a16869181f923aa3218650`
  - `evals/test_repository_contract.py`: `3b09fc999f522f3f45756b66643f4dfebeb03ef8`
  - `docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md`: `8ba540fcb1ab4d4c48d845fe0dd461add5b66b7c`
- All four changed files were fetched back at that exact SHA and their Blob SHAs recorded above.
- The previous exact PR #3 HEAD `575cc1bce57f4787fa320349aab2d3b65bd9c83c` had Push run `48503434770` and pull_request run `48503439049`, both completed success, 9/9 jobs each. These results do not validate later commits.
- Exact SHA `848f9fa717f670633cc507cd1cfeb1cb3e165a06`: one Push lookup and one pull_request lookup returned no workflow runs. No Jobs endpoint was available. No polling. Exact-head CI for this SHA is **NOT ESTABLISHED**.

## Official TI SPRUIW9C Rev.C HTML route

- Official product page: https://www.ti.com/product/TMS320F280039. Its documentation table lists the exact F28003x Technical Reference Manual Rev.C as a User guide dated 2024-03-28 and exposes an HTML link (web evidence `turn102639view0`, lines 276–284).
- Following the actual HTML link (link 42) resolves to the verified official viewer URL: https://www.ti.com/document-viewer/lit/html/SPRUIW9 (web evidence `turn525292view0`). The viewer identifies SPRUIW9C, October 2021–March 2024, and the F28003x device family.
- The accessible text extraction exposes the Chapter 16 TOC, sections 16.1–16.15 and page locators 1849 onward (`turn942992view0`, lines 706–789; `turn461021view0`, lines 745–789).
- It does not expose actual Chapter 16 body text, Figure 16-12–16-18 artwork or register tables. Find for “Table 16-35” returned no match (`turn461021view2`); “Figure 16-12” only surfaced TOC context (`turn461021view3`).
- This is a verified official route discovery, not retrieval of the required technical content. Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 complete field/access/reset/description rows remain **NOT RETRIEVED**. **TRM OPEN / NOT SIGNED OFF.** Do not infer register semantics or substitute Driverlib/datasheet content.

## Active source and safety gates

- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only; all other ADC settings remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

## Next work

1. Refresh live HEAD, all 11 refs, main, PR #3/#4 and active Blob SHAs before any work.
2. Inspect exact current HEAD Push and pull_request once each; inspect each surfaced Jobs endpoint once only; no polling.
3. Continue official TI-only investigation through the verified viewer route. Find an actual supported chapter navigation/resource path without guessing query parameters, GUIDs or endpoints. If content remains inaccessible, preserve the blocker explicitly.
4. Re-fetch all modified files at the final HEAD and report exact Blob SHAs and CI state.
5. Keep PR #3/#4 Open/Draft/Unmerged. No merge/rebase/force-push/deletion.
