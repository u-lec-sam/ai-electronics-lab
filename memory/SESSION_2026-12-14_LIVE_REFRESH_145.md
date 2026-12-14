# Session 145 — PEP 639 License-File-only metadata and notice-scope audit

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief
Starting live PR #3 HEAD: e9185e08981ccef565ff136fbea8e42e22d9cb11

## Prior-session read and live refresh

Read `memory/SESSION_2026-12-14_LIVE_REFRESH_144.md` including terminal closeout and `memory/NEXT_TASK_PROMPT_144.md` before continuing. Current branch ref was refreshed from GitHub, not assumed from the prior record.

All 11 refs at start:
1. agent/ael-002-48v-modular-servo-brief — e9185e08981ccef565ff136fbea8e42e22d9cb11
2. agent/ael-002-ch07-regeneration-exercise-20261202 — dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
3. agent/ael-002-ci-closeout-20261202 — 0c50c282c03764f99cd58bf3c2481e846b3f221a
4. agent/ael-002-ci-diagnostic-20261202 — 9ace4635a2d06342aae4f9f231ecd66034dc73c4
5. agent/ael-002-ci-fixes-20261202 — 0dd9c49f46c0244023503c7f8b80c5c7482904b9
6. agent/ael-002-ci-fixes2-20261202 — d31dccc67241b75c342a78262ec01ecf9b7d3584
7. agent/ael-002-mna-event-heartbeat-20261202 — 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
8. agent/mandatory-session-closeout — e24134876728467a15a8d512511eb3c2ee1813e5
9. agent/one-button-operator-loop — 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
10. agent/recursive-evaluation-bootstrap — ec2845ae7623f53ddba8d70fa2d138dda625c9e2
11. main — d273b9be56a63566d9a2f684760cdd34ed0b7da2

PR #3: Open / Draft / Unmerged; head e9185e08981ccef565ff136fbea8e42e22d9cb11; 2,531 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4: Open / Draft / Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. Main d273b9be56a63566d9a2f684760cdd34ed0b7da2.

Starting active Blob SHAs at PR #3 HEAD: parser assurance 6cc1de98f6a093b1be9f3a015dcd9c0077320918; project state 0b16223bfa73ddce5897620c51b6589740564f15; recursive improvement 583885181f254946b6870a48f54328cb1cc6c6a4; dashboard 420e5b508fa6e35c63a39a50d4aef8a41d098818; Session 144 log c36b9132839276344f2a6631742e89056060390d; next prompt 144 396074373b36cad0f18c24b391503c0f278851b2.

Exact-SHA CI at starting HEAD e9185e08981ccef565ff136fbea8e42e22d9cb11, each surfaced workflow Jobs endpoint inspected once:
- Push electronics-lab-ci run 49216073993: COMPLETED SUCCESS, 9/9 jobs success.
- PR electronics-lab-ci run 49216080549: COMPLETED SUCCESS, 9/9 jobs success.
- PR parser-prototype run 49216080566: COMPLETED SUCCESS, 1/1 job success.
- Combined status contexts: 0. No polling; no CI transferred from another SHA.

## Review scope and method

Source-only inspection of final PEP 639, current PyPA pyproject.toml/Core Metadata specifications, setuptools v77.0.3 and v84.2.1 generated pyproject validators, configuration mapping and metadata writers, and the five exact pinned candidate notice texts. For scope, cross-checked the py-tree-sitter v0.27.0 MANIFEST.in and setup.py extension source list plus the pinned Tree-sitter core Unicode/Wasm README files. No source archive/package/wheel/executable was downloaded; no build, install or test was run.

## Findings

### PEP 639 and backend behavior

- PEP 639: License-Expression is an optional Core Metadata field. License-File is a separate optional multi-use field. License-File may point to license text, attribution information or other legal notices. Build tools include each listed path in all distribution archives and emit a repeated License-File field.
- Current PyPA pyproject specification: only name and version are required; all other project keys are optional. project.license maps to License-Expression; project.license-files independently maps to License-File. No project.license is required when license-files is present.
- setuptools v77.0.3 generated schema blob c69368a83ff1bdb89cf4853e00429f0125ca3dce and v84.2.1 schema blob d8a03de9bfacf5e3401211ddb852354bb86c12f6 both use the condition “if license-files is present, then license has type string”. This prevents the deprecated table form when the new field is present; the condition does not require the license property.
- v77.0.3 / v84.2.1 _apply_pyprojecttoml.py blobs f6fd1e3d1e7be6ae5851556311e45f53568aa335 / 286ed43cb8f5207f12eca4eec6315e3a8c08c11a finalize expression and files separately. Their _core_metadata.py is identical blob a52d5cf755cdd6a502e752c2f7a3afa3b25897d5: License-Expression is emitted only when license_expression is truthy (otherwise legacy License may be emitted), then License-File is serialized independently from license_files. Therefore License-File-only metadata is supported by both exact backend source versions.
- Conclusion: a future project.license-files declaration can preserve all candidate notices while project.license is absent. This does not establish the overall license; no SPDX expression or LicenseRef is assigned. Keep binding/core SPDX HOLD.

### Five notice texts and scope

1. Root binding LICENSE — standard MIT notice; py-tree-sitter v0.27.0 blob fd49b6ecaf742f1252c3f83b93d2b1651ae31411.
2. Core lib LICENSE — standard MIT notice; pinned core commit 3fb7be49145acfb07e33b61ed5689e2b6771b2e9, blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1.
3. Unicode LICENSE — blob 2e01e368768a4b992e22f98c05ead747134492a6. The adjacent README blob 623b8e38430406db87ea955934b1e461af38a5ea says the directory contains a small ICU subset: utf8.h, utf16.h, umachine.h and empty referenced stubs. The LICENSE contains ICU 58+ plus a broad third-party license catalogue, including legacy ICU and word-break dictionary/software notices. Its scope is broader than the small vendored header subset. Preserve it conservatively; do not claim all listed components are compiled or included.
4. portable/endian.h — blob 70df2c874ca8d510e42a70c8a3ed922ab413482f. Inline notice places the file in public domain and offers BSD/MIT/Apache alternatives if public-domain dedication is unsupported, but does not identify a BSD variant or a single definitive license choice. This header is in the reviewed native include closure. Retain exact notice; expression remains HOLD.
5. wasm-stdlib/libc/LICENSE — blob c1628e9ac84f927fe791124ec172fb61c760bb9b. Text says “musl as a whole”; adjacent Wasm README blob c8153977b5807307079dd0f85fe7d148d8b667dd says the libc directory is vendored from a wasi-libc revision and describes a Wasm-specific subset/module. setup.py's native extension source list does not compile wasm-stdlib. MANIFEST.in blob 15f6e744ec2293513f5ba3863556ad2f372baa3f grafts lib/src and prunes lib/src/wasm, not the distinct wasm-stdlib directory. This is source-graft relevant but outside the native extension compile closure; “musl as a whole” is broader than the evidenced wasi-libc subset. Keep candidate-only pending upstream wasi-libc scope confirmation.

The two MIT notices are direct. Unicode and musl notices are conservative broader-scope notices. The portable header is ambiguous. A unified project.license-files list applies to all archives; if the Wasm notice is retained in that list it will also be copied into a wheel as conservative notice preservation, not proof of native compiled content.

### Source identity inventory

- py-tree-sitter v0.27.0: LICENSE fd49b6ecaf742f1252c3f83b93d2b1651ae31411; MANIFEST.in 15f6e744ec2293513f5ba3863556ad2f372baa3f; setup.py 4569f6b6326e2bcd902f50e8ea5f8439f05fd368; pyproject.toml 6d84d21363c3ec0bbf988f57779cd26b75e68205.
- Tree-sitter core gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9; Unicode README 623b8e38430406db87ea955934b1e461af38a5ea; Wasm README c8153977b5807307079dd0f85fe7d148d8b667dd; all other notice blobs above.
- setuptools v77.0.3: validator c69368a83ff1bdb89cf4853e00429f0125ca3dce; _apply_pyprojecttoml.py f6fd1e3d1e7be6ae5851556311e45f53568aa335; _core_metadata.py a52d5cf755cdd6a502e752c2f7a3afa3b25897d5.
- setuptools v84.2.1: validator d8a03de9bfacf5e3401211ddb852354bb86c12f6; _apply_pyprojecttoml.py 286ed43cb8f5207f12eca4eec6315e3a8c08c11a; _core_metadata.py a52d5cf755cdd6a502e752c2f7a3afa3b25897d5.

## Disposition and restrictions

- License-File-only mechanism: SOURCE-REVIEW GO.
- Binding/core SPDX: HOLD. No expression or LicenseRef guessed.
- Five candidate paths remain candidate-only. Root LICENSE must remain explicit if an explicit list replaces setuptools defaults.
- Actual sdist/wheel members, PKG-INFO/METADATA, RECORD and emitted License-File-only metadata: NOT OBSERVED.
- Current pyproject/config/dependencies unchanged. No package/source archive/wheel/executable downloads; no installs/builds/tests; no validator/test changes; no corpus expansion; no hardware or local-device activity. NO-CHARGE / NO STACK / NO POWER.
- L1/L2 repository/source evidence only. L3/L4 host evidence remains separate; host rendering/mobile touch NOT VERIFIED.

## Engineering gates preserved

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

## Session 146 continuation target

Independently trace the exact wasi-libc revision/source provenance referenced by the pinned Tree-sitter Wasm stdlib and determine whether its vendored libc subtree's LICENSE is the correct full notice for that subset; separately verify the ICU README/license pairing and whether the broad third-party sections are intentionally shipped for the three non-empty ICU headers. Source-only; no archives/downloads/install/build/test, no SPDX/LicenseRef assignment, no config/dependency/validator/test/corpus change. Update the same parser assurance, project state, recursive-improvement, dashboard, Session 146 log and next prompt on PR #3 only. Refresh live refs/PRs/Blob SHAs and exact-SHA CI first. Preserve every existing engineering/safety gate and dual continuation controls.


## Terminal closeout — Session 145

- Documentation commit: `f063d0a9c7afee06b59387a448ea9c9ecc5501ae`, parent `e9185e08981ccef565ff136fbea8e42e22d9cb11`, tree `de1ad2b4e10c6961dbb2b03f60a73b868f76ed3b`. PR #3 branch only. Six updated/created files: parser assurance, project state, recursive improvement, dashboard, Session 145 log and next prompt.
- Re-fetched all six files at the documentation commit. Blob SHAs: parser assurance `2abf52354c9f70a413a1c3390cd37621f01721f2`; project state `03e32e275ea3040002665871c8c57a4ba8b57cd0`; recursive improvement `c5003ab607fa959449a5bb893f2e3ead90b4c42e`; dashboard `41743429295e315ea03f0d4291c64f76271bd423`; Session 145 log `e6a94f26c96c7240c579191cad673c28ee578e7a`; next prompt 145 `3e58581ab731cb7542d2d544bee32b871a644061`.
- At this docs commit, PR #3 remained Open/Draft/Unmerged, 2,532 ahead / 6 behind main, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remained Open/Draft/Unmerged, 150 ahead / 7 behind, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`. Main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`; all 11 refs refreshed and unchanged except PR #3 work branch.
- Exact-SHA Push electronics-lab-ci run `49218237605`: IN_PROGRESS at one-time lookup; Jobs inspected once: lian-regression, qrr-runtime-probe and pwr-model-validation SUCCESS; resistive-zero-event-probe, resistive-zero-event-mna-compare, post-qrr-test-slice, rk4-crosscheck-probe, KiCad and scaffold IN_PROGRESS.
- Exact-SHA PR electronics-lab-ci run `49218243621`: IN_PROGRESS; Jobs inspected once: qrr-runtime-probe, pwr-model-validation and lian-regression SUCCESS; scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice, rk4-crosscheck-probe, KiCad and resistive-zero-event-probe IN_PROGRESS.
- Exact-SHA PR parser-prototype run `49218243531`: COMPLETED SUCCESS, 1/1 tree-sitter-prototype job success. Combined commit status contexts 0. Exact docs commit overall CI PENDING. No polling and no CI transfer.
- Final closeout record-only commit follows; its new exact SHA requires its own one-time Push/PR workflow inspection. No merge/rebase/force-push/delete.


## Final terminal closeout — Session 145

- Final docs closeout commit: `f55709fc43e5a6531093c3ce5fc67ee8a7e1b43d`, parent `f063d0a9c7afee06b59387a448ea9c9ecc5501ae`, tree `7ee57ee62e5fd7b27fa255000669e6d0bbe1c1b6`. PR #3 branch only; no merge/rebase/force-push/delete.
- Final PR #3 HEAD matches the work-branch ref: `f55709fc43e5a6531093c3ce5fc67ee8a7e1b43d`. PR #3 Open/Draft/Unmerged, 2,533 ahead / 6 behind main, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`. Main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 refs were re-fetched at final closeout; the ten non-work refs remain exactly as listed in the start refresh; only PR #3 work branch advanced to the final SHA.
- Final re-fetched active Blob SHAs: parser assurance `2abf52354c9f70a413a1c3390cd37621f01721f2`; project state `03e32e275ea3040002665871c8c57a4ba8b57cd0`; recursive improvement `c5003ab607fa959449a5bb893f2e3ead90b4c42e`; dashboard `c96c7fbf2d835685537b4eabf8247c2c1113d255`; Session 145 log `c97343f6385f4ff658b75c2f642fba9330e36248`; next prompt 145 `3e58581ab731cb7542d2d544bee32b871a644061`.
- Exact-SHA Push electronics-lab-ci run `49218351664`: IN_PROGRESS at one-time lookup; Jobs inspected once: pwr-model-validation SUCCESS; KiCad, scaffold, qrr-runtime-probe, resistive-zero-event-mna-compare, rk4-crosscheck-probe, lian-regression, post-qrr-test-slice and resistive-zero-event-probe IN_PROGRESS.
- Exact-SHA PR electronics-lab-ci run `49218357892`: QUEUED at workflow lookup; Jobs inspected once: qrr-runtime-probe and pwr-model-validation SUCCESS; rk4-crosscheck-probe, scaffold, resistive-zero-event-probe, post-qrr-test-slice, resistive-zero-event-mna-compare, lian-regression and KiCad IN_PROGRESS.
- Exact-SHA PR parser-prototype run `49218357980`: COMPLETED SUCCESS, 1/1 tree-sitter-prototype job success. Combined status contexts 0. Final SHA overall CI PENDING; no polling and no transfer from parent SHA.
- This record-only closeout commit itself creates a new SHA; its exact-SHA workflows must be inspected once and reported separately. All engineering and safety gates remain unchanged.
