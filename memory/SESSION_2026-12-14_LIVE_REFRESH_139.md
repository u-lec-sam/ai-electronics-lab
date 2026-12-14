# Session 139 — final source-only license and wheel packaging reconciliation

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief

## Live read and refreshed baseline

- Read memory/SESSION_2026-12-14_LIVE_REFRESH_138.md including terminal closeout and memory/NEXT_TASK_PROMPT_138.md from the live branch.
- Work branch start HEAD: bdfef24f607f0bbd5c370696737740bc810cef59; PR #3 head: bdfef24f607f0bbd5c370696737740bc810cef59; main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- All 11 refs re-fetched:
  1. agent/ael-002-48v-modular-servo-brief → bdfef24f607f0bbd5c370696737740bc810cef59
  2. agent/ael-002-ch07-regeneration-exercise-20261202 → dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
  3. agent/ael-002-ci-closeout-20261202 → 0c50c282c03764f99cd58bf3c2481e846b3f221a
  4. agent/ael-002-ci-diagnostic-20261202 → 9ace4635a2d06342aae4f9f231ecd66034dc73c4
  5. agent/ael-002-ci-fixes-20261202 → 0dd9c49f46c0244023503c7f8b80c5c7482904b9
  6. agent/ael-002-ci-fixes2-20261202 → d31dccc67241b75c342a78262ec01ecf9b7d3584
  7. agent/ael-002-mna-event-heartbeat-20261202 → 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
  8. agent/mandatory-session-closeout → e24134876728467a15a8d512511eb3c2ee1813e5
  9. agent/one-button-operator-loop → 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
  10. agent/recursive-evaluation-bootstrap → ec2845ae7623f53ddba8d70fa2d138dda625c9e2
  11. main → d273b9be56a63566d9a2f684760cdd34ed0b7da2
- PR #3 Open/Draft/Unmerged, 2,512 ahead / 6 behind main, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819, 407 changed files.
- PR #4 Open/Draft/Unmerged at e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind main, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f, 11 changed files.
- No merge, rebase, force-push or branch deletion.

## Active document Blob SHAs at start HEAD

- docs/PARSER_SOURCE_BUILD_ASSURANCE.md: 2c514dceac26615a707fff3b95335c08766d98b0
- docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md: aa578dfd6dbb045125b97e1bf5327460c1e17d03
- memory/PROJECT_STATE.md: 227681d4f7db18d319335cad6a3d1ba558c4e966
- docs/RECURSIVE_IMPROVEMENT.md: 3b1bdbec6229f3275e5037cd84a808f7f4d2fa52
- docs/PROJECT_DASHBOARD.md: 647c9bffcc5a0864f104c7d8a91043fd74bdd9e7
- docs/ONE_BUTTON_OPERATOR_LOOP.md: 35463fad69d4f248c8fcd4a05689b46c7be6f4e4
- docs/SESSION_CLOSEOUT.md: 63087c8b8f70e1a944d0e03b7bc392cc536ec63f
- docs/ENGINEERING_RULES.md: 211a6dfec3aed6041cf28fc5a19f13b983b29c59
- docs/RESEARCH_NOTES.md: 118463c547a63517e5c7270ad94e6986e0bd69da
- scripts/requirements_tree_sitter_prototype.txt: 6c624ebbe67f3b4e3c76776cc20fe604195b37b8
- memory/SESSION_2026-12-14_LIVE_REFRESH_138.md: dd3a5e71f963c6caaaeb7ecd619fedba4561e362
- memory/NEXT_TASK_PROMPT_138.md: 797e53749a2056b7655cc93704371a758791f83d

## Source-only legal and packaging findings

### PEP 639 and expression semantics

- Core Metadata License-Expression applies to the distribution archive containing that metadata, not globally to the project or other archives. PEP 639 identifies differing sdist/binary license scopes as a non-goal.
- A static project.license value is shared project source metadata and does not provide an ordinary per-format expression switch. If sdist and wheel license scopes differ, do not infer one expression; leave binding project.license unset/dynamic pending exact file-to-license mapping and a reviewed per-archive strategy.
- project.license-files is archive-wide: each matched file must be in all distribution archives and named in License-File metadata. It is appropriate to carry conservative notice files across archives without asserting that the corresponding source code is compiled into each wheel.
- If a valid License-Expression is later declared, remove the binding's legacy MIT license classifier. Do not emit legacy License and License-Expression together.

### Setuptools v84.2.1 manifest ordering

- Exact setuptools v84.2.1 egg_info source: manifest_maker.run() applies MANIFEST.in through read_template(), then add_license_files() extends the list with resolved distribution.metadata.license_files paths. Explicit patterns are resolved with match enforcement in setuptools/dist.py.
- Therefore project.license-files re-adds paths after MANIFEST.in's prune tree_sitter/core. The two proposed explicit MANIFEST include directives for core root and core/lib are redundant; do not add them.
- Refined binding candidate list:
  - LICENSE
  - tree_sitter/core/lib/LICENSE
  - tree_sitter/core/lib/src/unicode/LICENSE
  - tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE
- Core root LICENSE and core lib/LICENSE are distinct paths with identical blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1. Retain only core/lib/LICENSE because it is the provenance path adjacent to the vendored lib sources. Keep the binding root LICENSE separately.
- Unicode and musl notices remain included. The Unicode notice has multiple third-party sections; the musl notice covers musl and compatible third-party components. Do not infer a complete SPDX expression from the first paragraph or filename. The musl/WASM source is in the sdist graft but is not an active default native compile input; including its notice in all archives is conservative notice preservation, not evidence that the wheel contains WASM code.

### Grammar wheel query path

- Grammar setup imports wheel.bdist_wheel. In wheel 0.48.0, that shim delegates to setuptools.command.bdist_wheel when available; with setuptools 84.2.1, that is the resolved command. Older setuptools may trigger the wheel package's legacy _bdist_wheel fallback.
- Grammar build requirements remain unbounded (setuptools>=62.4.0 and wheel). Thus actual command dispatch is not locked by source tag. A future builder must pin/hash both packages; setuptools 84.2.1 + wheel 0.48.0 is a reviewed candidate only, not an adopted dependency change.
- Custom Build.run copies queries/ into build_lib/tree_sitter_javascript/queries before standard build. The wheel command runs build, installs into a temporary bdist tree, converts egg-info to dist-info, then writes the installed tree into the wheel archive.
- setuptools _distutils copy_tree copies current source files but does not delete destination-only files. build_py does not clean the whole build_lib; wheel's cleanup removes the temporary bdist directory, not reusable build_lib. Stale query files can leak into a reused build. Future wheel verification requires a genuinely fresh build base and no --skip-build.

## Exact future build assertions (not run)

1. Use exact source commits and initialized core gitlink; record source manifest and every build tool/input digest.
2. Sdist: require the four refined binding license paths with expected source hashes and matching License-File entries in PKG-INFO; assert core root duplicate and excluded crates/*/LICENSE files absent unless legal/source review changes scope.
3. Wheel: require the same four files under dist-info/licenses at metadata-relative paths, corresponding License-File entries, and valid RECORD SHA-256 entries. Reject conflicting legacy License with License-Expression.
4. Do not assert binding License-Expression until legal review proves a valid SPDX expression for exact archive contents and resolves any per-archive differences.
5. Grammar wheel: exactly six .scm members under tree_sitter_javascript/queries/, no extras or omissions, content hashes matching the six pinned query source blobs. Confirm importlib.resources lookup in the later authorized install-test phase.
6. Inspect complete ZIP members, METADATA, WHEEL and RECORD; verify RECORD coverage and final wheel digest after SBOM decisions.
7. Build only after separate approval; keep host/toolchain evidence distinct from source evidence.

## Exact source identities

- py-tree-sitter v0.27.0: MANIFEST.in 15f6e744ec2293513f5ba3863556ad2f372baa3f; pyproject 6d84d21363c3ec0bbf988f57779cd26b75e68205; setup.py 4569f6b6326e2bcd902f50e8ea5f8439f05fd368; root LICENSE fd49b6ecaf742f1252c3f83b93d2b1651ae31411.
- Core gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9: root/lib MIT 971b81f9a86c0c91827e225aeac9159a13bfd3c1; Unicode notice 2e01e368768a4b992e22f98c05ead747134492a6; musl notice c1628e9ac84f927fe791124ec172fb61c760bb9b.
- Grammar v0.25.0: setup.py 2313a61991f94d40369653c1f6c69fb508d5cb9b; pyproject 4b7fa51cc1987485e8f6be9b9c83c572c11dfb08.
- setuptools v84.2.1: egg_info.py de368e9c0d589a5d06f257ffd2751f9f8f4a50c7; dist.py a9eda67e54f3d72004778e8bce623a11c33f964c; build_py.py 3c7c2d1bd6ac84dfaf82a0906d34cb30f69b9dc3; bdist_wheel.py 298fc40dbdcbbde8d776a132766eaef8eb58b813; dir_util.py 144478ccbf6a2331dbfa4c273b65da32cb3c81b2.
- wheel 0.48.0: bdist_wheel.py shim 24199c246d44a6874ad991c2f3492ca30fc10f27; legacy fallback _bdist_wheel.py 575fbfb35105eb82faee5a368781ecf818379354.

## Go/no-go and preserved gates

- GO: bounded source/legal/packaging reconciliation and documentation corrections only.
- HOLD: binding SPDX expression, actual sdist/wheel metadata, six-query wheel member observation, compiler-observed source closure, build/reproducibility/SBOM/attestation.
- No archives/packages/wheels/executables downloaded; no install/build/test; no dependencies, production validators/tests, corpus or integration changed.
- SPRUIW9C Rev.C Ch.16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Fig 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13.
- Preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Content commit and final closeout commit, exact SHA CI, changed-file Blob SHAs, refs and PR comparisons are pending. No polling.


## Terminal closeout — content SHA e40ff361409ef1952131823e9b1583356c0385bf

- Content commit: e40ff361409ef1952131823e9b1583356c0385bf, parent bdfef24f607f0bbd5c370696737740bc810cef59, message "Reconcile parser license metadata and wheel packaging path", tree 7776e81c367edc9d2370737c111c38cfe8fdec47.
- Re-fetched changed-file Blob SHAs:
  - docs/PARSER_SOURCE_BUILD_ASSURANCE.md: 1fef27390767b9ea7b390c3800f03dfa12fbc627
  - memory/PROJECT_STATE.md: 26f4f599fe355f0462f1f2c51a44258b33853711
  - docs/RECURSIVE_IMPROVEMENT.md: a93436db7aeaa62f7eafa27678f833cffc059cfd
  - docs/PROJECT_DASHBOARD.md: 3d3971991c5d132d07d7edd83681f0c43ef55a1a
  - memory/SESSION_2026-12-14_LIVE_REFRESH_139.md (pre-closeout): 64b3f7c2a16c57a08e95984815719de58226ac69
  - memory/NEXT_TASK_PROMPT_139.md: b062d01f6a8b3124e0f538f3256481f22b8dfdf4
  - memory/SESSION_2026-12-14_LIVE_REFRESH_138.md: dd3a5e71f963c6caaaeb7ecd619fedba4561e362
- Content-SHA Push electronics-lab-ci run 49198873344: in_progress at the one-time lookup. Jobs inspected once: lian-regression, qrr-runtime-probe and pwr-model-validation success; resistive-zero-event-mna-compare, scaffold, rk4-crosscheck-probe, kicad, resistive-zero-event-probe and post-qrr-test-slice in_progress.
- Content-SHA PR electronics-lab-ci run 49198878631: in_progress at the one-time lookup. Jobs inspected once: qrr-runtime-probe, lian-regression and pwr-model-validation success; resistive-zero-event-probe, resistive-zero-event-mna-compare, rk4-crosscheck-probe, scaffold, kicad and post-qrr-test-slice in_progress.
- Content-SHA PR parser-prototype run 49198878797: completed/success; its only job tree-sitter-prototype completed/success.
- Combined commit status endpoint returned no status contexts. These Actions results apply only to content SHA e40ff361409ef1952131823e9b1583356c0385bf. No polling and no full CI pass claimed.
- PR #3 compare at content SHA: 2,513 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4 remains 150 ahead / 7 behind, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. Both remain Open/Draft/Unmerged.
- The final closeout-only commit's exact-SHA Push/PR workflow and combined-status inspection must be performed independently. Do not transfer the content-SHA run results to it.
