# Session 137 — exact pinned source, wheel inventory, license and Provenance v1 audit

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: `agent/ael-002-48v-modular-servo-brief`

## Read-first and live baseline

- Read Session 136 including terminal closeout and NEXT_TASK_PROMPT_136 from the live work branch.
- Live work branch at start: `1f6f9dbb9b634a04a2571632feeee7f13df5d2b4`.
- main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 branch refs were refreshed; the branch set and exact SHAs are recorded in the terminal closeout below.
- PR #3 Open/Draft/Unmerged at start; PR #4 Open/Draft/Unmerged at start.

## Source trees and exact inspection scope

- py-tree-sitter v0.27.0: commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`, root tree `32a9c997b3f82e6962efb666f61cdc7251800da4`.
- Embedded core gitlink: `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, root tree `14789cafc5332f4b7f7f3dd47cb736ce9a155311`.
- JavaScript grammar v0.25.0: commit `44c892e0be055ac465d5eeddae6d3e194424e7de`, root tree `dbbfc601604794797974d4b7aad5d2882156ec54`.
- Inspected GitHub recursive trees, setup.py, pyproject.toml, MANIFEST.in, core amalgamation, candidate C/header include directives, license texts and grammar package files. This was source/text inspection only.

## Findings and corrections

### Core source/header closure

- py-tree-sitter setup.py names core `lib.c` plus 12 binding C files.
- Core `lib.c` textually includes 13 C files: alloc.c, get_changed_ranges.c, language.c, lexer.c, node.c, parser.c, point.c, query.c, stack.c, subtree.c, tree_cursor.c, tree.c and wasm_store.c.
- Source-inspected header closure includes public `tree_sitter/api.h`, core internal headers, `unicode.h`, ICU-derived `unicode/utf8.h`, `utf16.h`, `umachine.h`, `ptypes.h`, `urename.h`, `utf.h`, and `portable/endian.h`. This is not a compiler dependency manifest. Exact platform/system headers and preprocessor-selected closure remain unverified because no compiler/preprocessor execution is allowed.

### Source manifest and license mapping

- py-tree-sitter MANIFEST.in includes binding/types.h, grafts core lib/src and core lib/include/tree_sitter, and prunes only core lib/src/wasm. Pinned core contains lib/src/wasm-stdlib, not lib/src/wasm; therefore the WASM standard library source and its musl license remain in source-sdist material.
- Default setup flags do not define TREE_SITTER_WASM_STDLIB; lib.c includes wasm-stdlib/libc.c and stdio.c only under that macro. WASM stdlib is therefore not an active default compile input by source inspection, while remaining source-sdist material.
- Unicode LICENSE is in the source graft and relates to ICU-derived Unicode helper headers. Its text lists notices for dictionary/time-zone/Google-related components, but corresponding dictionary/time-zone payload files were not located in the pinned core lib/src tree. Do not represent those notice references as proof those data sets are shipped.
- Core root LICENSE and lib/LICENSE are outside the explicit graft/include rules and are not explicitly included by the current py-tree-sitter MANIFEST.in. This is a material notice-inclusion gap to remediate before any source/wheel acceptance. The binding's own root MIT LICENSE is not a substitute for the core MIT notice.
- No exact source-to-object compiler closure or wheel license file list can be claimed.

### Wheel package inventory and backend metadata

- Binding setup.py uses packages=[tree_sitter], include_package_data=False, and package_data for py.typed and *.pyi. Expected wheel package files: __init__.py, __init__.pyi, py.typed and compiled tree_sitter._binding. C sources/core source are build materials, not expected wheel members.
- Grammar find_packages discovers tree_sitter_javascript; package includes __init__.py, __init__.pyi, py.typed and compiled _binding. Six root queries/*.scm files are copied to build_lib by custom Build.run. queries has no __init__.py; package_data mapping alone is not proof. EggInfo separately includes queries/*.scm and src/tree_sitter/*.h in sdist.
- Setuptools PEP 639 support starts at 77.0.0. Binding floor is setuptools>=43 and only declares a legacy MIT classifier; grammar floor is setuptools>=62.4.0 and uses legacy license.text="MIT". Neither pins a backend version or modern project.license/project.license-files. Actual wheel License-Expression, License-File and .dist-info/licenses contents remain unknown until an exact backend is locked and a wheel inspected.

### SLSA Provenance v1 schema

- Exact in-toto Statement v1 envelope: _type https://in-toto.io/Statement/v1; subject contains output wheel digest(s); predicateType https://slsa.dev/provenance/v1.
- Required predicate fields: buildDefinition, runDetails; buildDefinition.buildType and externalParameters; runDetails.builder and builder.id.
- internalParameters, resolvedDependencies, builder.version, builder.builderDependencies, metadata and byproducts are schema-optional. invocationId/startedOn/finishedOn should be populated where available but are not required schema fields.
- externalParameters represent actual externally controlled top-level inputs; dependency digests belong in resolvedDependencies. internalParameters are platform-controlled inputs, not a catch-all environment dump. builder.id is the trusted platform boundary. resolvedDependencies completeness is best effort even at L3. AEL's complete locked material list is stricter internal policy. byproducts should identify useful digest-bearing evidence, not indiscriminately every intermediate file.
- No predicate was generated.

## Go/no-go matrix

| Gate | State | Disposition |
|---|---|---|
| Exact source commits/tree identities | Re-read from GitHub | GO — source inspection only |
| Core C amalgamation and candidate header map | 13 textual includes + candidate header closure; no compiler trace | HOLD |
| Source-sdist notice inventory | Unicode and musl/WASM notice identified; core root MIT notice not explicit in current manifest | NO-GO |
| PEP 639 license metadata | backend floors below guaranteed support; declarations legacy/unpinned | NO-GO |
| Binding wheel member list | setup declarations reviewed; no wheel built | HOLD |
| Grammar six-query inclusion | explicit Build.run copy path found; no wheel built | HOLD |
| SLSA Provenance v1 schema mapping | required/optional fields and semantics reconciled | GO — documentation only |
| Build/reproducibility/SBOM/attestation/independent verification | not executed | NO-GO |

Overall decision: **GO for bounded source/documentation review only; NO-GO for build, wheel acceptance, installation, adoption or production use. SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED.** No SLSA level claimed.

## Work and safety boundaries

- No source archives, packages, wheels or executables downloaded. No installation, build, test, dependency change, production validator/test modification, integration or corpus expansion. No charge.
- All electrical gates preserved: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; SPRSP61C Fig 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13.
- Preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Pending atomic documentation commit, exact branch-ref re-fetch, changed-file Blob SHAs, exact-final-SHA Push/PR workflow lookup, one-time job inspection per surfaced run, status contexts and PR comparisons. No polling.


## Terminal closeout — content SHA 9a4d794c50ea289bcd2ad088951f68e5a69338b0

- Content commit: `9a4d794c50ea289bcd2ad088951f68e5a69338b0`, parent `1f6f9dbb9b634a04a2571632feeee7f13df5d2b4`, message `Audit pinned parser source inventory and provenance schema`, created 2026-12-14T00:59:15Z.
- Content commit re-fetch verified the exact SHA and tree `fc8ef04b3a7a073039cca7e4a72905fd254e14f7`. The work branch ref was advanced with a non-force expected-SHA update and re-read at the content SHA.
- Content-SHA Push electronics-lab-ci run `49188614234`: `in_progress` at the one-time workflow lookup. Jobs endpoint inspected once: qrr-runtime-probe, lian-regression and pwr-model-validation completed success; resistive-zero-event-probe, kicad, post-qrr-test-slice, rk4-crosscheck-probe, resistive-zero-event-mna-compare and scaffold remained in progress.
- Content-SHA PR parser-prototype run `49188619256`: `in_progress`; its sole `tree-sitter-prototype` job was in progress at the one-time job inspection.
- Content-SHA PR electronics-lab-ci run `49188619260`: `in_progress`. Jobs endpoint inspected once: qrr-runtime-probe and pwr-model-validation completed success; resistive-zero-event-probe, lian-regression, scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice, kicad and rk4-crosscheck-probe remained in progress.
- Legacy combined commit status: `state=pending`, `total_count=0`, `statuses=[]`. No polling. These CI observations apply only to content SHA `9a4d794c50ea289bcd2ad088951f68e5a69338b0`; no full pass is claimed.
- Content-SHA changed-file Blob SHAs, re-fetched:
  - `docs/PARSER_SOURCE_BUILD_ASSURANCE.md`: `7c62f3c4703d69e4e35e5eaaf280e19e37b7e68a`
  - `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`: `2f2d3fc343891ed480f76dfec46a6fe7df3e77d6`
  - `memory/PROJECT_STATE.md`: `a80382d74a5d3aaf3b66fbad59c85e9a456d60d5`
  - `memory/SESSION_2026-12-14_LIVE_REFRESH_137.md` before this closeout append: `f648bb196f4501dde23a440e3105f779172ab160`
  - `memory/NEXT_TASK_PROMPT_137.md`: `676d73090738130ab68f4185946ca1f1eed6a1bd`
- Other active document Blob SHAs re-fetched at the content SHA:
  - `docs/RECURSIVE_IMPROVEMENT.md`: `db18e292ee374df423e426d292b205c39020ae3a`
  - `docs/ONE_BUTTON_OPERATOR_LOOP.md`: `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`
  - `docs/SESSION_CLOSEOUT.md`: `63087c8b8f70e1a944d0e03b7bc392cc536ec63f`
  - `docs/ENGINEERING_RULES.md`: `211a6dfec3aed6041cf28fc5a19f13b983b29c59`
  - `scripts/requirements_tree_sitter_prototype.txt`: `6c624ebbe67f3b4e3c76776cc20fe604195b37b8`
  - `docs/RESEARCH_NOTES.md`: `118463c547a63517e5c7270ad94e6986e0bd69da`
  - `docs/PROJECT_DASHBOARD.md`: `a853b649dda8f3a00963645739da64cbf089fd73`
- main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`. All 11 branch refs refreshed:
  1. `agent/ael-002-48v-modular-servo-brief` → `9a4d794c50ea289bcd2ad088951f68e5a69338b0`
  2. `agent/ael-002-ch07-regeneration-exercise-20261202` → `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`
  3. `agent/ael-002-ci-closeout-20261202` → `0c50c282c03764f99cd58bf3c2481e846b3f221a`
  4. `agent/ael-002-ci-diagnostic-20261202` → `9ace4635a2d06342aae4f9f231ecd66034dc73c4`
  5. `agent/ael-002-ci-fixes-20261202` → `0dd9c49f46c0244023503c7f8b80c5c7482904b9`
  6. `agent/ael-002-ci-fixes2-20261202` → `d31dccc67241b75c342a78262ec01ecf9b7d3584`
  7. `agent/ael-002-mna-event-heartbeat-20261202` → `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`
  8. `agent/mandatory-session-closeout` → `e24134876728467a15a8d512511eb3c2ee1813e5`
  9. `agent/one-button-operator-loop` → `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`
  10. `agent/recursive-evaluation-bootstrap` → `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`
  11. `main` → `d273b9be56a63566d9a2f684760cdd34ed0b7da2`
- PR #3 remains Open/Draft/Unmerged at `9a4d794c50ea289bcd2ad088951f68e5a69338b0`, 2,509 ahead / 6 behind main, 405 changed files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 remains Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind main, 11 changed files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- A separate closeout-only commit follows this content SHA. Its exact-SHA CI must be looked up independently. No polling.
