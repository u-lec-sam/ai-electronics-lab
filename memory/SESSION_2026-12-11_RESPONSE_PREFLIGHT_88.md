# Session 88 — exact-head CI diagnosis and single-body contract (2026-12-11)

## Live refresh at start
- PR #3 branch HEAD: `ad8868f2e462d035dad0460ee66b2fee54928b25`.
- Main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 refs refreshed. PR #3 Open/Draft/Unmerged; PR #4 Open/Draft/Unmerged. No merge/rebase/force-push/deletion.
- PR #3: 2,265 ahead / 6 behind, 296 files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4: 150 ahead / 7 behind, 11 files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.

## CI lookup discrepancy and actual failure
The commit-filtered workflow-run tool returned empty lists for SHA `ad8868f2e462d035dad0460ee66b2fee54928b25`, leading to the previous session's incorrect "no run" conclusion. The repository-wide Actions runs collection did contain both exact-SHA runs:
- Push `48673816370`: failure.
- pull_request `48673823725`: failure.
- Both had 9 jobs; 8 jobs succeeded, scaffold failed.
- Each Jobs endpoint inspected once. Both scaffold logs fetched once.
- Both failed in `Test repository and recursive-improvement contracts with per-test heartbeat`, before `Validate interactive continuation controls against positive and negative fixtures`.
- Exact failing subtest: `test_operator_response_validator_accepts_only_wired_dual_controls`, case `prompt declared only in a different body`; assertion expected validator to reject it, but it returned no errors.
- Root cause: balanced scanner correctly extracted declarations from each body, but merged declarations from all body directives into one set. It did not reject multiple body directives. Therefore the cross-body fixture was accepted.
- This is a demonstrated validator defect, not a CI infrastructure outage. The workflow file `.github/workflows/ci.yml` is active and declares both push and pull_request triggers.

## Fix committed to PR #3 branch only
- Validator now returns declaration set plus body-directive count and rejects anything other than exactly one top-level `{@body}` directive for this dual-control response contract.
- Existing self-test and repository unittest already contain the cross-body negative fixture; they now exercise the single-body guard.
- Preflight documentation now states single-body requirement.
- Recursive improvement and operator loop docs record the actual run IDs, failure and CI lookup discrepancy.
- No changes to the test's negative expectation and no weakening.

Commits:
- Validator single-body enforcement: `bcd3e8279a0856e16c3261cf3290e2e33fdad41a`.
- Preflight docs: `17c73fc9c701704b47528f0d7c17e346f9527831`.
- Recursive improvement: `9a582883e5a5fbb1fa67f02ca785562eae60810e`.
- Operator loop: `900e5cf2a155cf212b718212c42f23a9f62102d8`.

## Verification remaining
- Refresh actual branch HEAD and all refs.
- Inspect final exact-SHA Push and pull_request. IMPORTANT: commit-filtered workflow query returned empty for ad8868..., so also inspect repository-wide Actions runs collection and filter exact head_sha + event. Do not call this polling: one lookup per final SHA, one Jobs endpoint per surfaced run.
- If final SHA run exists, inspect each Jobs once and scaffold logs once only if needed. Confirm repository unittest passes, then response self-test executes and reports one valid plus six invalid fixtures rejected.
- Re-fetch all changed files at final SHA and record Blob SHAs.
- Record accurate exact-SHA CI. If no run surfaces in either source, state unverified, not pass.
- Preserve NO-CHARGE / NO STACK / NO POWER; no local hardware or device operations.
