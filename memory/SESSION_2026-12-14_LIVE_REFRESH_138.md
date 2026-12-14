# Session 138 — independent parser packaging, licensing and SLSA peer review

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live baseline

- Read memory/SESSION_2026-12-14_LIVE_REFRESH_137.md including terminal closeout and memory/NEXT_TASK_PROMPT_137.md.
- Refreshed all 11 refs. Work branch start HEAD: 92401a2c43d45f548a05ba23275b406bb9c42037; main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- PR #3 Open/Draft/Unmerged at start, head 92401a2c43d45f548a05ba23275b406bb9c42037; PR #4 Open/Draft/Unmerged, head e24134876728467a15a8d512511eb3c2ee1813e5.

## Exact source review

- py-tree-sitter v0.27.0 commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2; embedded core gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9; grammar v0.25.0 commit 44c892e0be055ac465d5eeddae6d3e194424e7de.
- Core recursive tree SHA 14789cafc5332f4b7f7f3dd47cb736ce9a155311, truncated=false. It contains 11 license-named paths. Only lib/src/unicode/LICENSE and lib/src/wasm-stdlib/libc/LICENSE fall within py-tree-sitter's current grafts. Root LICENSE and lib/LICENSE are not explicitly included; both share blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1. Seven crates/*/LICENSE files are outside the graft.
- Included nested notices: Unicode blob 2e01e368768a4b992e22f98c05ead747134492a6; musl/WASM blob c1628e9ac84f927fe791124ec172fb61c760bb9b.
- Grammar query blobs:
  - highlights-jsx.scm: 0bdd886ad2e96d195ad7278070ba1394635072f0
  - highlights-params.scm: 95ffc72485b5f20bd18c0bc2f48bfd467e53236b
  - highlights.scm: 9312d68288070c3c2b90eb8275e8031661c95850
  - injections.scm: eb4c83635e7262ceab6ee41c6b8387e195f813bd
  - locals.scm: fa1a9677ffc424da506da3e1bb9cd9ab480c6c26
  - tags.scm: 7a156e7ee4ca3cdaedd2ddb15b17d8f6be29317d

## Findings

### Core notice and PEP 639

- Current py-tree-sitter MANIFEST.in prunes tree_sitter/core, then grafts lib/src and lib/include/tree_sitter; neither core root LICENSE nor lib/LICENSE is re-added. Existing default license globs do not close this: setuptools v84.2.1 defaults to root-level LICEN[CS]E*, COPYING*, NOTICE*, AUTHORS* patterns and does not recursively discover nested core notices.
- No-build proposal only: append include tree_sitter/core/LICENSE and include tree_sitter/core/lib/LICENSE after prune directives; add explicit PEP 639 project.license-files for root package LICENSE, core root LICENSE, core lib LICENSE, Unicode LICENSE and musl LICENSE. PEP 639 requires these files in all distribution archives and corresponding License-File metadata.
- Setuptools PEP 639 support begins at 77.0.0; current upstream floors are >=43 and >=62.4.0. A future build needs a chosen exact hashed backend. Do not apply dependency edits in this session.
- Do not yet declare binding license = MIT: the sdist and wheel contain different source scopes, and file-to-license applicability is incomplete. A static expression must describe all archives. Leave unset/dynamic until an audited expression is known; if a new SPDX expression is added, remove the binding's legacy MIT classifier. Grammar's legacy license.text = MIT can be migrated to SPDX string form with license-files=[LICENSE] only after backend floor/lock is approved.

### Grammar queries and setuptools behavior

- find_packages("bindings/python") discovers tree_sitter_javascript; root queries/ has no __init__.py. Its package_data["tree_sitter_javascript.queries"] key does not create a package.
- Inspected setuptools v84.2.1 tag object 0bd1a74f8056b50274167982b9f1357da150afbc, commit 3895f9829fc0e51882981773a823a658eb1d1636, tree 8ddd8dd8ae53ab06f94813db95c4c07c92bbd9cd. build_py blob 3c7c2d1bd6ac84dfaf82a0906d34cb30f69b9dc3 loops only self.packages and checks the generic package-data key and exact package key; the nonexistent tree_sitter_javascript.queries package key is not consulted.
- The custom grammar Build.run copies root queries/ directly into build_lib/tree_sitter_javascript/queries before the standard build. This is the source-visible intended wheel path. EggInfo separately adds queries to sdist. Actual wheel ZIP members remain unverified; a future build requires a fresh build directory and an exact six-file member check to exclude stale artifacts.

### SLSA/in-toto schema corrections

- Generic in-toto Statement v1 requires _type, subject and predicateType; subject digest is required. Generic predicate is optional. SLSA Build L1 nevertheless requires buildDefinition and runDetails, and nested buildType, externalParameters, builder, builder.id.
- internalParameters, resolvedDependencies, builder.version, builder.builderDependencies, metadata, byproducts are optional schema fields. At L3, externalParameters must be complete; resolvedDependencies completeness remains best effort. AEL full material lock remains a stricter internal policy.
- Subject vs byproduct: wheel and any standalone SBOM intentionally emitted as build outputs are subjects; auxiliary evidence generated in the same invocation is byproduct; later separately generated evidence needs its own attestation; PEP 770 embedded SBOM is a wheel member in RECORD/digest.

## Go/no-go

| Gate | Decision |
|---|---|
| Exact source/manifests/package behavior review | GO — documentation only |
| Core MIT notice inclusion | NO-GO pending explicit manifest/license-files remediation |
| PEP 639 license metadata | NO-GO pending backend floor/lock and file-to-license expression |
| Grammar query copy path | GO — source-path proof only |
| Actual wheel query member list | HOLD — no wheel built |
| Compiler-observed source/header closure | HOLD — no compiler/preprocessor run |
| SLSA/in-toto field mapping | GO — documentation only |
| Build/reproducibility/SBOM/attestation/adoption | NO-GO |

Overall SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED. No SLSA level claimed.

## Constraints preserved

- No source archives, packages, wheels or executables downloaded. No install/build/test, dependency change, production validator/test modification, integration or corpus expansion. No charge.
- SPRUIW9C Rev.C Ch.16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; SPRSP61C Fig 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13.
- Preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Pending docs-only commit, final branch/ref/PR re-fetch, changed-file Blob SHAs, exact-final-SHA Push/PR workflow lookup, one-time job inspection per surfaced run, status contexts, PR comparisons and verified GitHub closeout comment. No polling.


## Terminal closeout — content SHA c5ddb8e62e40b1f003927e57bb034a16e63dd2bc

- Content commit: `c5ddb8e62e40b1f003927e57bb034a16e63dd2bc`, parent `92401a2c43d45f548a05ba23275b406bb9c42037`, message `Peer review parser package and provenance assurance`, created 2026-12-14T02:08:38Z. Commit tree `ab24130ebe4d9a0b8461ca27b20eafaf3ece5e14`.
- Content-SHA Push electronics-lab-ci run `49196388452`: `in_progress` at the one-time workflow lookup. Jobs endpoint inspected once: pwr-model-validation completed success; scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice, rk4-crosscheck-probe, qrr-runtime-probe, lian-regression, resistive-zero-event-probe and kicad remained in progress.
- Content-SHA PR electronics-lab-ci run `49196394980`: `queued` at lookup. Jobs endpoint inspected once: post-qrr-test-slice queued; scaffold, rk4-crosscheck-probe, kicad, lian-regression, resistive-zero-event-mna-compare, resistive-zero-event-probe, pwr-model-validation and qrr-runtime-probe in progress.
- Content-SHA PR parser-prototype run `49196394986`: `in_progress` at lookup; its only job `tree-sitter-prototype` was `completed/success` at the one-time job inspection.
- Legacy combined status contexts: `state=pending`, `total_count=0`, `statuses=[]`. No polling. These results apply only to content SHA `c5ddb8e62e40b1f003927e57bb034a16e63dd2bc`; no full CI pass is claimed.
- Re-fetched content-SHA Blob SHAs:
  - `docs/PARSER_SOURCE_BUILD_ASSURANCE.md`: `2c514dceac26615a707fff3b95335c08766d98b0`
  - `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`: `aa578dfd6dbb045125b97e1bf5327460c1e17d03`
  - `memory/PROJECT_STATE.md`: `227681d4f7db18d319335cad6a3d1ba558c4e966`
  - `docs/RECURSIVE_IMPROVEMENT.md`: `3b1bdbec6229f3275e5037cd84a808f7f4d2fa52`
  - `docs/PROJECT_DASHBOARD.md`: `647c9bffcc5a0864f104c7d8a91043fd74bdd9e7`
  - `memory/SESSION_2026-12-14_LIVE_REFRESH_138.md` before this closeout append: `6fb133750f75eae50e044de5f521b7266bcb12a4`
  - `memory/NEXT_TASK_PROMPT_138.md`: `797e53749a2056b7655cc93704371a758791f83d`
- Other active document Blob SHAs re-fetched at the content SHA:
  - `docs/ONE_BUTTON_OPERATOR_LOOP.md`: `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`
  - `docs/SESSION_CLOSEOUT.md`: `63087c8b8f70e1a944d0e03b7bc392cc536ec63f`
  - `docs/ENGINEERING_RULES.md`: `211a6dfec3aed6041cf28fc5a19f13b983b29c59`
  - `scripts/requirements_tree_sitter_prototype.txt`: `6c624ebbe67f3b4e3c76776cc20fe604195b37b8`
  - `docs/RESEARCH_NOTES.md`: `118463c547a63517e5c7270ad94e6986e0bd69da`
- main: `d273b9be56a63566d9a2f684760cdd34ed0b7da2`. All 11 refs refreshed:
  1. `agent/ael-002-48v-modular-servo-brief` → `c5ddb8e62e40b1f003927e57bb034a16e63dd2bc`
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
- PR #3 remains Open/Draft/Unmerged at content SHA `c5ddb8e62e40b1f003927e57bb034a16e63dd2bc`, 2,511 ahead / 6 behind main, 407 changed files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 remains Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 7 behind main, 11 changed files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- A separate closeout-only commit follows this content SHA. Its exact-SHA CI must be looked up independently. No polling.
