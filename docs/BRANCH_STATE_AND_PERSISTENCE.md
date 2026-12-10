# Branch state and persistence boundary — 2026-12-08

## Executive finding

The repository is not losing every change. The changes are being committed to two separate feature branches, while `main` remains unchanged because neither pull request has been merged. This is a **branch-integration boundary**, not evidence that GitHub rejected the writes.

A file is durably persisted when its commit and content are present on a Git ref. It is **not integrated into the default project baseline** until the change reaches `main`. Reports must state which of those two conditions is true.

## Live refs at inspection

| Ref | Exact HEAD | State |
|---|---|---|
| `main` | `3d9c08d701631d4adb2892d56fb4308d08659c0b` | Default branch |
| PR #3 `agent/ael-002-48v-modular-servo-brief` | `baddd4dc69dc0cfa0cd2d49549d30cc6b421f454` | Open / Draft / Unmerged |
| PR #4 `agent/mandatory-session-closeout` | `ddff4d877179b54d5832e54fb15c202ef7ab72ee` | Open / Draft / Unmerged |

No merge or rebase was performed. Both PRs target `main`.

## Measured divergence from current main

GitHub's compare endpoint, using the exact current main SHA and each PR head SHA, returned:

| PR | Comparison | Ahead | Behind | Changed files | Additions | Deletions |
|---|---|---:|---:|---:|---:|---:|
| #3 | diverged | 1,907 | 2 | 199 | — | — |
| #4 | diverged | 149 | 3 | 11 | 2,268 | 24 |

The PR metadata's recorded base snapshots are older than live main: PR #3 base SHA `7262e002473f1cc39924d5c803ba9ee557f6b819`; PR #4 base SHA `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`. Do not silently update either branch. The user's no-merge/no-rebase constraint remains in force.

## Direct content evidence

- `main/memory/PROJECT_STATE.md` is a 2026-11-27 baseline snapshot; the PR #3 version contains later December project checkpoints.
- `main/docs/ONE_BUTTON_OPERATOR_LOOP.md` still has the older single-button contract. PR #4 contains the mandatory persistence closeout and paired Run/Copy controls.
- `main/docs/SESSION_CLOSEOUT.md` does not exist (GitHub contents lookup returned 404); it exists on PR #4.
- PR #3 contains the current Korean-first portal, ADC delivery audit, and AEL-002 engineering updates. Those are not in `main`.
- PR #4 contains the process-governance corrections. Those are not in `main` or automatically present on PR #3.

Therefore, “written to GitHub” and “present on main” must never be used interchangeably.

## Branch inventory and hygiene signal

Eleven branches were returned by the live branch listing: `main`, the two active PR branches, `agent/one-button-operator-loop`, `agent/recursive-evaluation-bootstrap`, and six dated AEL-002 experiment/diagnostic branches. The six dated branches include historical CI failures/cancellations recorded elsewhere. All listed branches reported `protected: false`.

This is a maintainability risk: there are several historical candidate branches, two large long-lived PRs with different baselines, and no branch protection visible in the branch listing. It is not by itself proof of data loss. Do not delete branches, change protection, or merge/rebase without an explicit approved change plan.

## Required operating rules

1. At session start, refresh default branch, all open PR base/head refs, all branches, and exact-head CI.
2. For every PR, compare the **live** `main` SHA with the PR head; report ahead/behind and divergence.
3. Label each outcome as `PR-BRANCH PERSISTED`, `MAIN INTEGRATED`, or `NOT PERSISTED`. A successful commit on a feature branch is not a main integration.
4. Keep process-governance changes, project engineering changes, and session state traceable to their owning PR; do not assume separate PR branches share commits.
5. When merge/rebase is prohibited, leave the refs untouched, retain the changes on their current branches, and explicitly state that `main` remains behind.
6. Before any future integration proposal, review PR size/history, base drift, overlapping files, and CI; propose a minimal safe integration strategy rather than performing it implicitly.

## CI snapshot at baseline HEADs

- main Push run `47047728894`: success, 2/2 jobs; KiCad install/ERC/DRC steps skipped because no KiCad files changed.
- PR #3 Push `48000951256`: success, 9/9 jobs, including netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics.
- PR #3 pull_request `48000962031`: success, 9/9 jobs, same key CAD and regression stages.
- PR #4 Push `48000287355`: success, 2/2 jobs; KiCad install/ERC/DRC skipped.
- PR #4 pull_request `48000296043`: success, 2/2 jobs; KiCad install/ERC/DRC skipped.

These results validate only the exact SHAs listed above. Green PR CI does not move changes to `main`.

## Next action

Continue the official TI-only SPRUIW9C Rev.C Chapter 16 retrieval on PR #3. Keep PR #3/#4 unmerged and unre-based. Separately prepare a reviewable integration map for the user when the no-merge constraint is lifted; do not execute integration preemptively.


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
