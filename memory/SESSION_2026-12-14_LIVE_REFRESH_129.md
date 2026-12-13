# Session 129 — parser-backed bounded-body corpus and provenance reassessment

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Explicit write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live refresh
- Read memory/SESSION_2026-12-14_LIVE_REFRESH_128.md in full, including terminal closeout, and memory/NEXT_TASK_PROMPT_128.md.
- Starting live work-branch HEAD: 2ef28014801ab0e922b20411617e136bd908a40e. Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- All 11 refs refreshed:
  1. agent/ael-002-48v-modular-servo-brief → 2ef28014801ab0e922b20411617e136bd908a40e at start; later code commit 89279022bf437ea22f13fef2d425db3b7337c6e7.
  2. agent/ael-002-ch07-regeneration-exercise-20261202 → dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
  3. agent/ael-002-ci-closeout-20261202 → 0c50c282c03764f99cd58bf3c2481e846b3f221a
  4. agent/ael-002-ci-diagnostic-20261202 → 9ace4635a2d06342aae4f9f231ecd66034dc73c4
  5. agent/ael-002-ci-fixes2-20261202 → d31dccc67241b75c342a78262ec01ecf9b7d3584
  6. agent/ael-002-ci-fixes-20261202 → 0dd9c49f46c0244023503c7f8b80c5c7482904b9
  7. agent/ael-002-mna-event-heartbeat-20261202 → 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
  8. agent/mandatory-session-closeout → e24134876728467a15a8d512511eb3c2ee1813e5
  9. agent/one-button-operator-loop → 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
  10. agent/recursive-evaluation-bootstrap → ec2845ae7623f53ddba8d70fa2d138dda625c9e2
  11. main → d273b9be56a63566d9a2f684760cdd34ed0b7da2
- PR #3 at start: Open/Draft/Unmerged, head 2ef28014801ab0e922b20411617e136bd908a40e, 2,492 ahead / 0 behind, 386 changed files, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #4 at start: Open/Draft/Unmerged, head e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 0 behind, 11 changed files, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
- Session 128 record Blob ff5cb3604ea1031c5bd59aa793134f353822c17b; prompt Blob ab516be053527b2cd62ac94f453a5b20030f70af.

## Exact-SHA CI prerequisite and result review
- On code SHA 126eb50c98d2d457c2101f033612e2af02edab6e, parser-prototype Push run 49177375794 and PR run 49177381032 both completed success. Their tree-sitter-prototype jobs completed pinned wheel install, ABI report, existing validator regression suite and isolated parser/offset proof.
- General electronics-lab-ci Push run 49177375836 and PR run 49177381034 on that code SHA were cancelled. Do not describe the whole CI matrix as passing.
- On documentation SHA 2ef28014801ab0e922b20411617e136bd908a40e, Push electronics-lab-ci run 49177569247 succeeded; PR parser-prototype run 49177574305 succeeded; PR electronics-lab-ci run 49177574297 succeeded. Push parser-prototype was not surfaced. Combined status contexts were empty. Jobs were inspected once for all surfaced runs.
- All seven surfaced workflow runs across the two SHA checks had their Jobs endpoint inspected once. No polling. This satisfied the specific parser-prototype Push+PR prerequisite on 126eb50... and permitted isolated corpus expansion only.

## Isolated parser boundary work
- The prior prototype delegated DIL body boundary discovery to the production validator's lightweight brace scanner. That scanner intentionally does not lex regex literals; a closing brace in a regex character class could be mistaken for the DIL terminator.
- Replaced only the isolated prototype extractor with a Tree-sitter boundary proof. It examines candidate closing braces from the end of the bounded region; the prefix must parse completely, and including the candidate must create a root-level ERROR node covering that exact UTF-8 byte. Braces consumed by JS syntax, comments, regex literals, template interpolation or JSX are not accepted as DIL terminators. If no boundary is proven, extraction rejects closed.
- The extractor uses the last line-anchored canonical Run control as the end of the bounded body region. When no control is present, it can still handle isolated body-only fixtures. Fenced-code masking remains used for directive discovery.
- Added tests using the existing canonical fixture evals/test_operator_response_validator.py::VALID_CONTROLS:
  - regex character-class brace /[}]/;
  - quantifier braces /a{2,4}/;
  - escaped comment-like regex text containing a brace;
  - nested template interpolation with regex literal and braces;
  - JSX expressions and JSX block-comment braces;
  - negative case: a brace inside a line comment is not accepted as a missing DIL body terminator.
- Changed only scripts/prototype_tree_sitter_regex_boundary.py and evals/test_tree_sitter_regex_prototype.py. Production validator, production validator tests, production dependency set and CI workflow unchanged. No production integration or adoption.
- Code commit: 89279022bf437ea22f13fef2d425db3b7337c6e7; parent 2ef28014801ab0e922b20411617e136bd908a40e; tree a5d28d35effb21aa461b40b9af7724710b95e751.
- Explicit branch update used expected parent SHA and force=false. Immediate live branch ref verification matched 89279022bf437ea22f13fef2d425db3b7337c6e7.

## Exact-SHA CI state for code commit 8927902
- Push parser-prototype run 49178530960: queued/in progress when inspected.
- Push electronics-lab-ci run 49178530954: queued/in progress when inspected.
- PR workflow lookup: no runs surfaced.
- Combined status contexts: empty.
- Jobs were inspected exactly once for both surfaced Push runs. Parser job was in progress; scaffold and several other general jobs were in progress. No polling. Do not claim the new extraction/corpus tests pass until exact-SHA parser-prototype Push and PR both complete successfully.

## Source-build and provenance alternative review
- Verified py-tree-sitter v0.27.0 source commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2: pyproject uses setuptools >=43 without an upper bound. Tagged PyPI workflow builds with cibuildwheel v4.3, GitHub-hosted runner labels, major-version Actions references, and pypa/gh-action-pypi-publish@release/v1. It does not itself prove each uploaded artifact has an attestation.
- Verified tree-sitter-javascript v0.25.0 source commit 44c892e0be055ac465d5eeddae6d3e194424e7de: pyproject requires setuptools >=62.4.0 and wheel; setup.py compiles binding.c plus src/parser.c and optional src/scanner.c, C11 flags, and CPython limited API/abi3 where applicable.
- Controlled source builds are technically feasible but are not automatically bit-for-bit equivalent to the PyPI wheels. A credible internal build requires immutable source/tag and submodule identity, pinned backend/wheel tools, compiler/toolchain and runner image, explicit flags/target ABI, clean isolation, exact output hashes, tests against those exact wheels, signed build provenance/attestation, and ideally an independent reproducibility comparison. No such pipeline was implemented or run.
- PyPI release pages report no provenance for the pinned runtime and grammar distributions. PyPI docs say missing provenance is not evidence of maliciousness, but artifact origin cannot be cryptographically verified; SLSA/PyPI Publish attestations bind distribution digests to publisher/build identity.
- Decision: controlled source build is a future investigation, not an immediate exception. No source installation into production, no package adoption, and no weakening of the provenance gate. Keep prototype workflow isolated, hash-pinned and no-charge.
- Evidence URLs:
  - https://pypi.org/project/tree-sitter/0.27.0/
  - https://pypi.org/project/tree-sitter-javascript/0.25.0/
  - https://docs.pypi.org/attestations/
  - https://docs.pypi.org/using-pypi/package-security/provenance/
  - https://raw.githubusercontent.com/tree-sitter/py-tree-sitter/79cb0b8e43cf12a9cdbd6613956176d1695020a2/pyproject.toml
  - https://raw.githubusercontent.com/tree-sitter/py-tree-sitter/79cb0b8e43cf12a9cdbd6613956176d1695020a2/.github/workflows/pypi.yml
  - https://raw.githubusercontent.com/tree-sitter/tree-sitter-javascript/44c892e0be055ac465d5eeddae6d3e194424e7de/pyproject.toml
  - https://raw.githubusercontent.com/tree-sitter/tree-sitter-javascript/44c892e0be055ac465d5eeddae6d3e194424e7de/setup.py

## Changed and active Blob SHAs before terminal documentation commit
- scripts/prototype_tree_sitter_regex_boundary.py: dba75260ceca0900914fe96eb923f2e3192de64a
- evals/test_tree_sitter_regex_prototype.py: 3e5ecb83a315fae4484fb929711c0346e8f6a1e1
- docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md candidate updated Blob: b080a12ea88000021cf305f6cd12c465d3668153
- memory/PROJECT_STATE.md candidate updated Blob: 8af3b1616ef40382ef46cf0e79c7fb88481657e3
- Production validator unchanged: 4367587ecc4b415aba88d012aaa098cdc47362ce
- Production validator tests unchanged: 9446fa4b532ceb5c809807b9e57a41d6b779038d
- Parser workflow unchanged: 1ad64b52c39e8564c8ce1f05845bbd1ef2a47a2f
- Prototype requirements unchanged: 6c624ebbe67f3b4e3c76776cc20fe604195b37b8
- Preflight contract unchanged: 7e438e1a01ee0118b13d972154858c6913eac497
- Recursive improvement protocol unchanged: db18e292ee374df423e426d292b205c39020ae3a
- One-button operator loop unchanged: 35463fad69d4f248c8fcd4a05689b46c7be6f4e4

## Preserved engineering and safety gates
SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware tests. L1/L2 repository/source evidence remains separate from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.

## Terminal closeout
- Documentation-only closeout will record the final commit SHA, immediate live ref verification, exact final-SHA Push/PR run lookup and combined status, Jobs once per surfaced run, final PR state, and re-fetched Blob SHAs.
- Do not poll. The code-bearing SHA 8927902... Push run state and the final documentation SHA's CI state must remain separately attributed.
- PR #3/#4 remain Open/Draft/Unmerged. No merge, rebase, force-push or branch deletion.


## Terminal closeout checkpoint before final record commit
- Session 129 documentation checkpoint HEAD: ed5c383074d21d96bd63e4ca984641ae7e96eb3a. Its immediate parent code commit is 89279022bf437ea22f13fef2d425db3b7337c6e7.
- Exact checkpoint SHA Push: electronics-lab-ci run 49178705498 pending; Jobs endpoint inspected once and returned an empty list. Exact pull_request lookup returned no runs. Combined status contexts empty. No polling. No parser-prototype Push run surfaced on this documentation-only checkpoint.
- Exact code SHA 8927902... Push: parser-prototype run 49178530960 and electronics-lab-ci run 49178530954 were queued/in progress at the one Jobs inspection. PR lookup returned no runs. Do not infer their completion or transfer results to the documentation checkpoint.
- Final live refs at this checkpoint: work branch ed5c383074d21d96bd63e4ca984641ae7e96eb3a; ch07 dc72d8c1d3f626fb28b303845f7c8e6355bc22f1; ci-closeout 0c50c282c03764f99cd58bf3c2481e846b3f221a; ci-diagnostic 9ace4635a2d06342aae4f9f231ecd66034dc73c4; ci-fixes2 d31dccc67241b75c342a78262ec01ecf9b7d3584; ci-fixes 0dd9c49f46c0244023503c7f8b80c5c7482904b9; mna-event-heartbeat 72c7e217c896f919fbdaca9e10bdfae1e4e8acad; mandatory-session-closeout e24134876728467a15a8d512511eb3c2ee1813e5; one-button-operator-loop 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d; recursive-evaluation-bootstrap ec2845ae7623f53ddba8d70fa2d138dda625c9e2; main d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- PR #3 remains Open/Draft/Unmerged at ed5c383074d21d96bd63e4ca984641ae7e96eb3a, 2,494 ahead / 6 behind current main, 388 changed files, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #4 remains Open/Draft/Unmerged at e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind current main, 11 changed files, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
- Re-fetched Blob SHAs: parser prototype dba75260ceca0900914fe96eb923f2e3192de64a; parser tests 3e5ecb83a315fae4484fb929711c0346e8f6a1e1; assessment b080a12ea88000021cf305f6cd12c465d3668153; project state 8af3b1616ef40382ef46cf0e79c7fb88481657e3; session record 86728917f8f66e4f47bcdfe37fe269c41716ce44; next prompt 862d676191851fe80eaed1e38d10540f8bc41821; production validator 4367587ecc4b415aba88d012aaa098cdc47362ce; production validator tests 9446fa4b532ceb5c809807b9e57a41d6b779038d; parser workflow 1ad64b52c39e8564c8ce1f05845bbd1ef2a47a2f; pinned requirements 6c624ebbe67f3b4e3c76776cc20fe604195b37b8; preflight 7e438e1a01ee0118b13d972154858c6913eac497; recursive improvement db18e292ee374df423e426d292b205c39020ae3a; operator loop 35463fad69d4f248c8fcd4a05689b46c7be6f4e4.
- This terminal record amendment is documentation-only. After commit, update only the explicit work branch with expected parent ed5c383074d21d96bd63e4ca984641ae7e96eb3a and force=false; immediately verify live ref. Re-fetch changed files and query Push and pull_request exactly once each for the resulting final SHA, combined status separately, Jobs once per surfaced run. No polling.
- PR #3 comment should summarize Session 129 code SHA, parser CI checkpoint and final documentation SHA status. Do not claim new corpus tests passed until parser-prototype Push+PR both pass on 8927902...
