# Session 128 — parser fixture correction and provenance recheck

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Explicit write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live refresh
- Read `memory/SESSION_2026-12-14_LIVE_REFRESH_127.md` (Blob `812b101d7acae72a103c01c10f82948388e64602`) including terminal closeout, and `memory/NEXT_TASK_PROMPT_127.md` (Blob `a97a9349997f26720ad28d6e7ce4a322cb30f960`).
- Starting live HEAD was `31da52e0ac697bdb64ed3463872541d93cc6d352`; main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- Re-enumerated all 11 refs:
  1. `agent/ael-002-48v-modular-servo-brief` → `31da52e0ac697bdb64ed3463872541d93cc6d352` at start; later Session 128 code commit `126eb50c98d2d457c2101f033612e2af02edab6e`.
  2. `agent/ael-002-ch07-regeneration-exercise-20261202` → `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  3. `agent/ael-002-ci-closeout-20261202` → `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  4. `agent/ael-002-ci-diagnostic-20261202` → `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  5. `agent/ael-002-ci-fixes2-20261202` → `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  6. `agent/ael-002-ci-fixes-20261202` → `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  7. `agent/ael-002-mna-event-heartbeat-20261202` → `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  8. `agent/mandatory-session-closeout` → `e24134876728467a15a8d512511eb3c2ee1813e5`
  9. `agent/one-button-operator-loop` → `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  10. `agent/recursive-evaluation-bootstrap` → `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  11. `main` → `d273b9be56a63566d9a2f684760cdd34ed0b7da2`
- PR #3 Open/Draft/Unmerged; after the code commit its head matched `126eb50c98d2d457c2101f033612e2af02edab6e`, 2,490 ahead / 6 behind, 384 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 0 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.

## Exact-SHA CI diagnosis on Session 127 HEAD
For `31da52e0ac697bdb64ed3463872541d93cc6d352`:
- Push electronics-lab-ci run `49173698140`: success.
- PR electronics-lab-ci run `49173701902`: success.
- Push parser-prototype run `49173698278`: failure.
- PR parser-prototype run `49173701918`: failure.
- Combined status contexts empty. Jobs inspected once for all four runs.
- Both parser runs installed pinned wheels successfully; runtime/grammar ABI report was ABI 15; all 16 existing validator tests passed; parser suite had 8 pass / 2 fail.
- Fetched both parser job logs. Both failures are the same two assertions:
  - `test_live_controls_before_and_after_regex_are_not_masked`
  - `test_crlf_and_unicode_offsets_are_preserved`
- Root cause is fixture construction, not parser masking or offsets: each fixture placed one continuation button before the `{@body}` and the other after it. The production response contract requires Run and Copy controls to be adjacent and the final response content. The validator therefore correctly rejected the artificial fixture with “must be adjacent with no intervening content.” The test had accidentally asked an invalid response to pass.
- No parser-corpus expansion was made because the two CI paths did not pass.

## Narrow correction committed
- Rewrote only `evals/test_tree_sitter_regex_prototype.py` fixtures so the regex-bearing `{@body}` precedes the two adjacent canonical controls. This keeps live buttons outside the regex span, validates the canonical response shape, and retains CRLF/Unicode offset checks.
- Renamed the affected test to `test_live_controls_after_regex_body_remain_unmasked`.
- Production validator, its tests, prototype parser implementation, requirements, and CI workflow were not changed.
- Code commit: `126eb50c98d2d457c2101f033612e2af02edab6e`; parent `31da52e0ac697bdb64ed3463872541d93cc6d352`; tree `03c20c9bb9691036c765a6997ffc7ca45489b74f`.
- Explicit target branch update used expected parent SHA and force=false; immediate live branch-ref verification returned exactly `126eb50c98d2d457c2101f033612e2af02edab6e`.
- Commit signature is unsigned (normal repository commit); this does not alter upstream package evidence.

## Exact-SHA CI state for code commit 126eb50
- Push workflow lookup returned electronics-lab-ci run `49177375836`, queued when first observed; its Jobs endpoint was inspected once and showed several jobs in progress/queued.
- No parser-prototype Push run was surfaced in that lookup.
- pull_request workflow lookup returned no runs.
- Combined status contexts empty.
- No polling. This code commit is NOT CI-verified. Do not claim the two fixture tests pass until exact-SHA parser-prototype Push and PR workflows report success.

## Upstream source signatures and PyPI provenance reassessment
- Runtime source tag ref `tree-sitter/py-tree-sitter:v0.27.0` is lightweight and points directly to commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`; there is no annotated signed tag object. GitHub reports the target commit's PGP signature as verified/valid.
- Grammar tag `tree-sitter/tree-sitter-javascript:v0.25.0` is an annotated SSH-signed tag object `f76aea6aa47322ea5c208c9c2e67f4a350d554f3`, GitHub verification valid; it points to commit `44c892e0be055ac465d5eeddae6d3e194424e7de`, whose signature is also verified/valid.
- PyPI release metadata reviewed in Session 127 showed no provenance attestations for either pinned distribution. PyPI's current documentation explains that “no provenance” does not itself imply maliciousness, but it means artifact origin cannot be cryptographically verified; attestations can link a distribution digest to a publisher/workflow and, for SLSA, source/build details.
- Thus upstream signed source commits/tags improve source identity but do NOT prove that the downloaded wheels were built from those commits. Wheel SHA-256 pins prove byte integrity against the lock file only, not build origin. Production adoption remains BLOCKED.
- Viable future alternatives to evaluate: (a) build wheels from the verified upstream source commits in a controlled, documented pipeline, compare outputs/reproducibility and internally attest the resulting artifacts; (b) select an alternative package release with verifiable PyPI publish/SLSA provenance and prove API/grammar/ABI equivalence. Neither alternative is implemented or approved here.
- Sources: https://docs.pypi.org/using-pypi/package-security/provenance/ ; https://docs.pypi.org/attestations/ ; https://docs.github.com/en/authentication/troubleshooting-commit-signature-verification/checking-your-commit-and-tag-signature-verification ; https://docs.github.com/en/rest/git/tags?apiVersion=2022-11-28

## Blob SHA snapshot before session closeout commit
- `evals/test_tree_sitter_regex_prototype.py`: `eb7e7597a96c528cf569aced2ce8298878316798`
- `scripts/prototype_tree_sitter_regex_boundary.py`: `45d1bb11f17e93adaa2c942d8124178c7c885fe8`
- `scripts/validate_operator_response.py`: `4367587ecc4b415aba88d012aaa098cdc47362ce` (unchanged)
- `evals/test_operator_response_validator.py`: `9446fa4b532ceb5c809807b9e57a41d6b779038d` (unchanged)
- `scripts/requirements_tree_sitter_prototype.txt`: `6c624ebbe67f3b4e3c76776cc20fe604195b37b8` (unchanged)
- `.github/workflows/parser-prototype.yml`: `1ad64b52c39e8564c8ce1f05845bbd1ef2a47a2f` (unchanged)
- `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`: `84d1de915fd7b657ef9ab079f25823a880b9ca4b`
- `docs/OPERATOR_RESPONSE_PREFLIGHT.md`: `7e438e1a01ee0118b13d972154858c6913eac497`
- `docs/RECURSIVE_IMPROVEMENT.md`: `db18e292ee374df423e426d292b205c39020ae3a`
- `memory/PROJECT_STATE.md`: `c239559bc371fe629d3e36bfc73463e2d4dda1a7`
- `docs/ONE_BUTTON_OPERATOR_LOOP.md`: `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`
- Session 127 record: `812b101d7acae72a103c01c10f82948388e64602`; prompt 127: `a97a9349997f26720ad28d6e7ce4a322cb30f960`.

## Preserved engineering and safety gates
SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware tests. L1/L2 repository/source evidence remains separate from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.

## Terminal closeout
- Session 128 code commit `126eb50c98d2d457c2101f033612e2af02edab6e` is the only code-bearing change. This session record and next prompt are documentation-only.
- After committing this record/prompt, verify the branch ref immediately, re-fetch both files and all changed/active Blob SHAs, refresh PR #3/#4 and main/refs.
- Query Push and pull_request CI exactly once each for the resulting final HEAD; query combined status separately; inspect Jobs once for every surfaced run. Do not poll. The earlier code commit's run state must not be transferred to the documentation-only final HEAD.
- Keep PR #3/#4 Open/Draft/Unmerged; no merge/rebase/force-push/delete.


## Terminal closeout — verified repository state
- Documentation closeout commit `970cce6fb13a83097e7002c147ab1842ae1091d9` (parent code commit `126eb50c98d2d457c2101f033612e2af02edab6e`) was pushed with explicit branch target and immediately verified against live ref.
- At that checkpoint, final-HEAD Push and pull_request workflow lookups for `970cce6fb13a83097e7002c147ab1842ae1091d9` both returned no runs; combined status contexts were empty. No Jobs surfaced. This is NO CI EVIDENCE, not a pass. The separate code-bearing commit `126eb50...` had one observed queued electronics-lab-ci Push run `49177375836`; no parser-prototype run and no PR run were surfaced in its single lookup. Do not transfer any run to another SHA.
- Final re-enumeration before this terminal-record amendment showed all 11 refs unchanged except work branch: work branch `970cce6fb13a83097e7002c147ab1842ae1091d9`; ch07 `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`; ci-closeout `0c50c282c03764f99cd58bf3c2481e846b3f221a`; ci-diagnostic `9ace4635a2d06342aae4f9f231ecd66034dc73c4`; ci-fixes2 `d31dccc67241b75c342a78262ec01ecf9b7d3584`; ci-fixes `0dd9c49f46c0244023503c7f8b80c5c7482904b9`; mna-event-heartbeat `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`; mandatory-session-closeout `e24134876728467a15a8d512511eb3c2ee1813e5`; one-button-operator-loop `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`; recursive-evaluation-bootstrap `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`; main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- PR #3 Open/Draft/Unmerged, head `970cce6fb13a83097e7002c147ab1842ae1091d9`, 2,491 ahead / 0 behind, 386 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 0 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Re-fetched terminal Blob SHAs: prototype test `eb7e7597a96c528cf569aced2ce8298878316798`; parser prototype `45d1bb11f17e93adaa2c942d8124178c7c885fe8`; production validator `4367587ecc4b415aba88d012aaa098cdc47362ce`; validator tests `9446fa4b532ceb5c809807b9e57a41d6b779038d`; pinned requirements `6c624ebbe67f3b4e3c76776cc20fe604195b37b8`; parser workflow `1ad64b52c39e8564c8ce1f05845bbd1ef2a47a2f`; assessment `84d1de915fd7b657ef9ab079f25823a880b9ca4b`; preflight `7e438e1a01ee0118b13d972154858c6913eac497`; recursive improvement `db18e292ee374df423e426d292b205c39020ae3a`; project state `c239559bc371fe629d3e36bfc73463e2d4dda1a7`; operator loop `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`; prompt 128 `ab516be053527b2cd62ac94f453a5b20030f70af`.
- This amendment is documentation-only. After creating it, move only the explicit work branch with expected SHA `970cce6...`, immediately verify the new live ref, re-fetch record and prompt Blobs, then query Push and pull_request exactly once each for the new final SHA and combined status separately. Inspect Jobs once per surfaced run; no polling.
- PR #3 closeout comment should state both the code-bearing SHA's observed CI gap and the final documentation SHA's exact no-run status. Do not call the parser tests passed.
