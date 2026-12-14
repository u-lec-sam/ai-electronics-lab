# Session 134 — live refresh and pinned-pair source-build assurance specification

Date: 2026-12-14 (Asia/Seoul)  
Repository: u-lec-sam/ai-electronics-lab  
Write target: `agent/ael-002-48v-modular-servo-brief`

## Read-first and live refresh

- Read `memory/SESSION_2026-12-14_LIVE_REFRESH_133.md`, including terminal closeout, and `memory/NEXT_TASK_PROMPT_133.md`.
- Actual current work-branch HEAD at start: `8ab63df28420a241a60ef3093556134d340a2551`; it is one commit after Session 133 recorded start `420d108e0eb7bce6984f71a1f52bb3fc6d17952a`. The new commit is `Record Session 133 parser provenance and offline compatibility review`, parent exactly `420d108e0eb7bce6984f71a1f52bb3fc6d17952a`.
- Current main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 refs refreshed:
  1. agent/ael-002-48v-modular-servo-brief → `8ab63df28420a241a60ef3093556134d340a2551`
  2. agent/ael-002-ch07-regeneration-exercise-20261202 → `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  3. agent/ael-002-ci-closeout-20261202 → `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  4. agent/ael-002-ci-diagnostic-20261202 → `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  5. agent/ael-002-ci-fixes-20261202 → `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  6. agent/ael-002-ci-fixes2-20261202 → `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  7. agent/ael-002-mna-event-heartbeat-20261202 → `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  8. agent/mandatory-session-closeout → `e24134876728467a15a8d512511eb3c2ee1813e5`
  9. agent/one-button-operator-loop → `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  10. agent/recursive-evaluation-bootstrap → `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  11. main → `d273b9be56a63566d9a2f684760cdd34ed0b7da2`

## PR state and exact starting-HEAD CI

- PR #3 Open/Draft/Unmerged; head `8ab63df28420a241a60ef3093556134d340a2551`; 2,502 ahead / 6 behind main; 394 changed files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged; head `e24134876728467a15a8d512511eb3c2ee1813e5`; 150 ahead / 7 behind; 11 files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact starting SHA Push electronics-lab-ci `49181972389`: success, 9/9.
- Exact starting SHA PR parser-prototype `49181977478`: success, 1/1.
- Exact starting SHA PR electronics-lab-ci `49181977486`: success, 9/9.
- Jobs endpoint inspected exactly once per surfaced run; 19/19 jobs successful. Combined status contexts for starting SHA empty (legacy status API state pending with total_count 0). No polling. These results do not transfer to the new documentation SHA.

## Active starting Blob SHAs

- `memory/PROJECT_STATE.md`: `845b779e420aa002b01ad372705c8fd0a7df9f0f`
- `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`: `b28bf37cd575f34a389ad307a179351c8a47df92`
- `docs/RECURSIVE_IMPROVEMENT.md`: `db18e292ee374df423e426d292b205c39020ae3a`
- `docs/ONE_BUTTON_OPERATOR_LOOP.md`: `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`
- `scripts/requirements_tree_sitter_prototype.txt`: `6c624ebbe67f3b4e3c76776cc20fe604195b37b8`
- `docs/SESSION_CLOSEOUT.md`: `63087c8b8f70e1a944d0e03b7bc392cc536ec63f`
- `docs/ENGINEERING_RULES.md`: `211a6dfec3aed6041cf28fc5a19f13b983b29c59`
- `memory/SESSION_2026-12-14_LIVE_REFRESH_132.md`: `6328720fedda3d8018767273a5e276f60fef1101`
- `memory/NEXT_TASK_PROMPT_132.md`: `c8d31d3071e0484293422c87065d8ca32694efe4`
- `memory/SESSION_2026-12-14_LIVE_REFRESH_133.md`: `966964a078401917220122f482d15b06cd27c93f`
- `memory/NEXT_TASK_PROMPT_133.md`: `474d1e3a7ff302536e28269a11b26bd3314858b9`

## Source-only research and new findings

- Python binding repository `tree-sitter/py-tree-sitter`, tag v0.27.0, commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`, root tree `32a9c997b3f82e6962efb666f61cdc7251800da4`; GitHub reports valid PGP commit signature.
- Its `.gitmodules` pins `tree_sitter/core` to `tree-sitter/tree-sitter` gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, tag v0.27.2, root tree `14789cafc5332f4b7f7f3dd47cb736ce9a155311`. GitHub reports this core commit unsigned. Binding 0.27.0 therefore embeds core 0.27.2; record both versions distinctly.
- JavaScript grammar v0.25.0 annotated tag object `f76aea6aa47322ea5c208c9c2e67f4a350d554f3` targets commit `44c892e0be055ac465d5eeddae6d3e194424e7de`, root tree `dbbfc601604794797974d4b7aad5d2882156ec54`; GitHub verifies target commit signature. Generated parser source was produced by CLI 0.25.8 and declares ABI 15; core API declares ABI 15 and minimum 13. Source-level match only; no runtime test.
- Binding backend is setuptools.build_meta with `setuptools>=43`; its setup.py compiles Python binding C files plus embedded core lib.c with C11 flags/macros. Grammar backend is setuptools.build_meta with `setuptools>=62.4.0` and wheel; it compiles binding.c, parser.c and scanner.c, C11 flags, and conditionally uses `Py_LIMITED_API=0x030A0000` / cp310-abi3.
- Upstream workflows leave build requirements/toolchain unpinned, use mutable action/reusable workflow refs, and do not demonstrate SLSA build provenance. Resolved action ref SHAs and reusable workflow commit are documented in the new assurance spec.
- Source tree licensing is not just two MIT declarations: embedded core has Unicode/ICU third-party notices and a musl license subtree; full file-to-license inventory remains incomplete.
- Detailed specification: `docs/PARSER_SOURCE_BUILD_ASSURANCE.md`. It defines material lock, build backend/ABI/flags, exact action pin requirements, two-phase no-network ephemeral build design, reproducible dual-build acceptance, wheel/RECORD/SBOM checks, in-toto/SLSA v1 predicate, independent signature/issuer/transparency verification, and unresolved blockers.

## Work performed / boundaries

- Source/text-only GitHub inspection. No source archives, wheels, executable artifacts or packages downloaded. No package installation, source compilation, dependency change, production validator/test change, integration or corpus expansion.
- Added the detailed specification and linked it from the parser assessment; appended concise findings to project state.
- Decision remains **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED FOR ADOPTION**. Core submodule signature, complete license inventory, exact toolchain/image, source bundle digest, reproducibility, SBOM, attestation and independent verification remain unresolved.

## Preserved engineering and safety gates

- SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13.
- Preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Pending final documentation commit, live-ref verification, final changed-file Blob SHAs, exact final-SHA Push/PR workflow lookups, one-time Jobs inspection, combined status contexts and final PR comparisons. No polling.


## First documentation SHA CI lookup — `e2a9d72d39af207d3bfd440e44297751a2642a72`

- Push electronics-lab-ci run `49184566034`: queued at the single workflow lookup. Its Jobs endpoint was inspected once: qrr-runtime-probe and pwr-model-validation completed success; lian-regression, scaffold, resistive-zero-event-probe, rk4-crosscheck-probe, kicad, resistive-zero-event-mna-compare and post-qrr-test-slice were in progress.
- Pull-request electronics-lab-ci run `49184572041`: queued at the single workflow lookup. Its Jobs endpoint was inspected once: lian-regression, qrr-runtime-probe and pwr-model-validation completed success; scaffold, resistive-zero-event-probe, rk4-crosscheck-probe, kicad, resistive-zero-event-mna-compare and post-qrr-test-slice were in progress.
- Pull-request parser-prototype run `49184572091`: in_progress at the workflow lookup; its one job `tree-sitter-prototype` was completed success.
- Combined status contexts were empty (legacy status API state pending, total_count 0). No polling. These are observations for `e2a9d72d39af207d3bfd440e44297751a2642a72` only and do not transfer to a later closeout SHA.
- The five changed files were re-fetched at `e2a9d72d39af207d3bfd440e44297751a2642a72`; verified Blob SHAs: assurance spec `b37d90f7a89e74558c781754d3de4e9bb5ebc37f`; parser assessment `b281333f37f6b82541037000ffea4a71fc6bbc34`; project state `25b7c4296aa03c670910aee914d36d2a7d30aded`; this session record `b6a619848a6ce2d4561e434d7a67c8cdd916ee07`; next prompt `b440710b1bec685a3a2afcaf698a658261953e8e`.
- PR #3 remains Open/Draft/Unmerged at `e2a9d72d39af207d3bfd440e44297751a2642a72`, 2,503 ahead / 6 behind main, 399 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.


## Session 135 — independent peer-review findings

- Starting live HEAD: `6731dd44a1f231f57e28f911a56a30d839756a69`; branch `agent/ael-002-48v-modular-servo-brief`. Read Session 134 including its terminal closeout and read NEXT_TASK_PROMPT_134. Refreshed all 11 refs, main and PR #3/#4 before review.
- Source-only review examined exact pinned upstream files and current SLSA v1.2 / in-toto Statement v1 / PEP 440 requirements. Findings and corrections are recorded in `docs/PARSER_SOURCE_BUILD_ASSURANCE.md` and `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`.
- Material corrections: `tree-sitter~=0.24` admits 0.27.0; py-tree-sitter extension ABI is CPython-minor-specific while grammar uses cp310-abi3 for GIL-enabled CPython; free-threaded tag override needs caution; grammar PyPI workflow regenerates parser with a setup action defaulting to latest CLI; release attestation applies to WASM/source tarball, not Python wheels; PyPI reusable workflow upgrades build tools unpinned and sdist is continue-on-error; SLSA builder.id is platform trust boundary and Provenance v1 has no metadata.completeness; no SLSA level follows from container network=none.
- Core Unicode license inventory includes ICU/Unicode and legacy IBM ICU, Chinese/Japanese, Lao/Burmese dictionary, TZ database and Google/V8 notices; musl license contains TRE/BSD, Android/Bionic/BSD and Arm notices. Full path-to-license mapping remains incomplete.
- No source archive, wheel, executable or package downloaded; no build/install/test, dependency changes, production validator/tests, integration or corpus expansion. No charge incurred.
- All engineering gates and malformed/restoration commit protections preserved. NO-CHARGE / NO STACK / NO POWER. Host rendering and mobile touch remain NOT VERIFIED.

## Terminal closeout — reviewed content SHA `97876eaafb1de37f93ba8ed6778762ec1cb80031`

- Review-content commit: `97876eaafb1de37f93ba8ed6778762ec1cb80031`, parent `6731dd44a1f231f57e28f911a56a30d839756a69`; message `Peer review parser source-build assurance specification`.
- Exact SHA Push electronics-lab-ci run `49186322819`: `in_progress` at one-time lookup. Jobs endpoint inspected once: scaffold, kicad, resistive-zero-event-probe, post-qrr-test-slice, rk4-crosscheck-probe and resistive-zero-event-mna-compare in progress; pwr-model-validation, qrr-runtime-probe and lian-regression success (3/9).
- Exact SHA PR electronics-lab-ci run `49186327180`: `in_progress` at one-time lookup. Jobs endpoint inspected once: resistive-zero-event-mna-compare, scaffold, kicad, post-qrr-test-slice, resistive-zero-event-probe and rk4-crosscheck-probe in progress; qrr-runtime-probe, pwr-model-validation and lian-regression success (3/9).
- Exact SHA PR parser-prototype run `49186327116`: completed success; its one job `tree-sitter-prototype` success (1/1).
- Combined legacy status contexts: empty (`statuses=[]`). No polling. The two electronics-lab-ci runs were not complete; do not claim all tests passed. These results apply only to `97876eaafb1de37f93ba8ed6778762ec1cb80031`.
- Review-content Blob SHAs at that SHA: assurance spec `e21b1a1f0426c13efad68fd3da1f0aa0eb1cb0ba`; parser assessment `d444760adf328d29cbc054dfc163e56ede1eb7da`; project state `b4070ae4e677773da4a92e7e24665de53e1f73ec`; session record before this closeout append `40608b79a6b57463480ac757e900dd0fd437bd22`; next prompt `bd06dd631a7e6dbf189c560fc909932903407ad4`.
- Current main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`; all 11 refs refreshed. Work branch points to `97876eaafb1de37f93ba8ed6778762ec1cb80031` before this closeout-only commit.
- PR #3 Open/Draft/Unmerged, head `97876eaafb1de37f93ba8ed6778762ec1cb80031`, 2,505 ahead / 6 behind, 399 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- A separate closeout-only commit follows this record. CI for that new SHA must be looked up independently; no result above transfers to it. No polling.


## Session 136 — independent wheel/SLSA/build-material peer review

- Starting live HEAD refreshed as 0c57a18ee48d53a536b538fe491633140ad90ba6; main d273b9be56a63566d9a2f684760cdd34ed0b7da2; all 11 branch refs re-read. Session 135 record (including terminal closeout) and next-task prompt read from live branch. PR #3/#4 remain Open/Draft/Unmerged.
- Inspected current PyPA wheel specification and approved SLSA v1.2 Build requirements. Wheel spec: minimum .dist-info files METADATA/WHEEL/RECORD; every ordinary file except RECORD and deprecated RECORD.jws/RECORD.p7s must have SHA-256-or-stronger hash; MD5/SHA-1 forbidden; signature files are not listed in RECORD; PEP 639 licenses and PEP 770 SBOM directory semantics apply. PEP 815 deprecates RECORD.jws/p7s (Jan 2026), so builders must not generate them; only legacy verification compatibility remains.
- Strengthened wheel acceptance criteria: validate expanded WHEEL tags vs filename, native Root-Is-Purelib=false, byte-size/hash CSV semantics, exact archive-to-RECORD set, unique member names and safe path policy. Explicitly distinguish defensive path/duplicate/symlink policies from normative wheel requirements; directory entries need not have RECORD rows.
- Corrected provenance placement and semantics: SBOM embedded under .dist-info/sboms becomes a wheel member and must be in RECORD before final digest; external SBOM/logs/RECORD/license/dual-build reports are runDetails.byproducts. Only independently released artifacts become separate subjects. Current internal complete resolved-dependency lock is stricter than SLSA L2 normative requirements.
- Important SLSA v1.2 nuance: L2 authentic provenance is control-plane generated from platform data and hosted; resolvedDependencies may be tenant-generated and completeness is best effort. L3 requires unforgeability, protected signing secrets, platform-verified provenance fields, fully enumerated externalParameters and isolation across concurrent/subsequent builds, caches and remote services. SLSA explicitly distinguishes L3 isolation from hermetic/no-network execution; --network=none is additional policy, not sufficient proof.
- Important C-core build-closure discovery: py-tree-sitter setup.py names core lib.c, but that file textually includes 13 core C implementation files (alloc, get_changed_ranges, language, lexer, node, parser, point, query, stack, subtree, tree_cursor, tree, wasm_store). The material lock must include all transitive source/header files, not just lib.c. Grammar setup compiles binding.c/parser.c/optional scanner.c; Build.run copies six query files into the wheel; src/tree_sitter/*.h are material. These packaged queries and source/header dependencies are material. Under no-regeneration, grammar.js/CLI/Rust/Node are not direct build execution dependencies; immutable source tree identity remains recorded.
- Refined dependency roles: build frontend build plus pyproject_hooks/packaging, setuptools, grammar's wheel backend package and their transitive closures are build-step inputs. pip is only an image/wheelhouse provisioning tool if not invoked in builder; auditwheel/patchelf only if repair; SBOM/attestation tools are separate post-build evidence tools unless they mutate wheel.
- Compiler dependency output and exact sysroot/header closure remain unobserved because compilation is prohibited. No source archive, wheel, executable or package downloaded; no install/build/test/dependency change/production validator/test modification/integration/corpus expansion. No charge.
- Specification remains **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED**. No SLSA level claimed. All electrical gates, NO-CHARGE / NO STACK / NO POWER and host/mobile NOT VERIFIED boundaries remain unchanged.


## Terminal closeout — content SHA 2446943bcbec1c2259dc352eda25a667ecffd22c

- Content commit: `2446943bcbec1c2259dc352eda25a667ecffd22c`, parent `0c57a18ee48d53a536b538fe491633140ad90ba6`, message `Peer review wheel RECORD and SLSA build assurance`.
- Exact content-SHA Push electronics-lab-ci run `49186962659`: queued at workflow lookup; run metadata reports status queued. Jobs endpoint inspected once: 9 jobs returned — post-qrr-test-slice, scaffold, resistive-zero-event-mna-compare, lian-regression, pwr-model-validation, resistive-zero-event-probe, qrr-runtime-probe and kicad in progress; rk4-crosscheck-probe queued. No job conclusions yet.
- Exact content-SHA pull_request workflow lookup returned no runs. Combined legacy status contexts empty (`statuses=[]`). No polling. This is not a green CI result and does not transfer to the closeout-only commit below.
- Content-SHA Blob SHAs: assurance spec `b26ca03130f0b93b9b59c411c6ecf855b516c5fe`; parser assessment `dde905c0593c76ec05480015f6be517413ce493f`; project state `2a3c9b9f77645254661d0baf98683e80633ca59a`; Session 136 before closeout append `cfe58cc1d5416014afe4ad5a1e151524e65f39c9`; next prompt `f6cda6610d824fad8fc10cb75c8cb1f8768b2633`.
- Additional active Blob SHAs: recursive improvement `db18e292ee374df423e426d292b205c39020ae3a`; one-button operator loop `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`; pinned requirements `6c624ebbe67f3b4e3c76776cc20fe604195b37b8`; session closeout policy `63087c8b8f70e1a944d0e03b7bc392cc536ec63f`; engineering rules `211a6dfec3aed6041cf28fc5a19f13b983b29c59`.
- main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`; all 11 refs refreshed. PR #3 Open/Draft/Unmerged at this content SHA, 2,507 ahead / 6 behind, 403 changed files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind, 11 changed files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- A separate closeout-only commit follows. Its CI must be looked up separately. No polling.

## Session 136 final disposition

- Source-only peer review corrected wheel RECORD legacy-signature policy, PEP 770 SBOM inclusion semantics, SLSA v1.2 L2/L3 normative requirements, provenance field placement and the C core's transitive amalgamation closure. Six grammar query files copied by Build.run are runtime package data. Full compiler-observed headers/sysroot/license mapping remains open.
- No source archive, package, wheel or executable downloaded; no build/install/test, dependency changes, production validator/test edits, integration or corpus expansion. No charge.
- Decision remains SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED; no SLSA level claimed. Electrical gates, NO-CHARGE / NO STACK / NO POWER, L1/L2 vs L3/L4 distinction, host rendering and mobile touch NOT VERIFIED all preserved.
