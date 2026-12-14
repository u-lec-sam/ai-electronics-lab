# Session 142 — PEP 639 per-archive candidate inventory

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief
Starting HEAD: 4f3a202e20bdb0973832845a74b2d81c3c9abcfe

## Live refresh

All 11 refs refreshed at session start:
1. agent/ael-002-48v-modular-servo-brief: 4f3a202e20bdb0973832845a74b2d81c3c9abcfe
2. agent/ael-002-ch07-regeneration-exercise-20261202: dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
3. agent/ael-002-ci-closeout-20261202: 0c50c282c03764f99cd58bf3c2481e846b3f221a
4. agent/ael-002-ci-diagnostic-20261202: 9ace4635a2d06342aae4f9f231ecd66034dc73c4
5. agent/ael-002-ci-fixes-20261202: 0dd9c49f46c0244023503c7f8b80c5c7482904b9
6. agent/ael-002-ci-fixes2-20261202: d31dccc67241b75c342a78262ec01ecf9b7d3584
7. agent/ael-002-mna-event-heartbeat-20261202: 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
8. agent/mandatory-session-closeout: e24134876728467a15a8d512511eb3c2ee1813e5
9. agent/one-button-operator-loop: 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
10. agent/recursive-evaluation-bootstrap: ec2845ae7623f53ddba8d70fa2d138dda625c9e2
11. main: d273b9be56a63566d9a2f684760cdd34ed0b7da2

PR #3 Open/Draft/Unmerged, HEAD 4f3a202e20bdb0973832845a74b2d81c3c9abcfe, 2,523 ahead / 6 behind main, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
PR #4 Open/Draft/Unmerged, HEAD e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind main, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.

## Exact-SHA CI at starting HEAD

GitHub Actions API surfaced three workflows all with head_sha 4f3a202e20bdb0973832845a74b2d81c3c9abcfe:
- Push electronics-lab-ci run 49205481477: completed/success; Jobs inspected once, 9/9 success.
- PR electronics-lab-ci run 49205486030: completed/success; Jobs inspected once, 9/9 success.
- PR parser-prototype run 49205486069: completed/success; Jobs inspected once, 1/1 success.

Combined commit status contained zero status contexts. The check-runs snapshot listed 19 entries, 18 completed success and one resistive-zero-event-mna-compare check (ID 151372787417) still in_progress even though the surfaced Push/PR workflow run summaries and their Jobs endpoints were completed/success. Do not flatten this discrepancy into an unconditional all-checks-green statement. No polling.

## Source-only review

## Session 142 — PEP 639 archive inventory reconciliation (source-only)

### Exact pinned project inputs

Reviewed py-tree-sitter tag `v0.27.0` and its core gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`.

- `pyproject.toml` blob `6d84d21363c3ec0bbf988f57779cd26b75e68205`: no `project.license` or `project.license-files` key. The classifiers include the legacy OSI MIT classifier, which is not a PEP 639 SPDX License-Expression.
- `MANIFEST.in` blob `15f6e744ec2293513f5ba3863556ad2f372baa3f`:
  ```text
  include tree_sitter/binding/types.h

  prune tree_sitter/core
  graft tree_sitter/core/lib/src
  graft tree_sitter/core/lib/include/tree_sitter
  prune tree_sitter/core/lib/src/wasm
  ```
- Exact-tag `setup.py` declares the 13 binding/core extension translation units and `include_dirs` for binding, core public include and core source. It sets `include_package_data=False` and package data only to `tree_sitter/py.typed` and `*.pyi`; there is no `license_files` argument. It uses `setuptools>=43` in `pyproject.toml`, not a pinned 84.2.1 backend. The 84.2.1 source trace below is therefore conditional on that backend version being selected; this audit does not claim the project pins it.
- Binding root `LICENSE` blob `fd49b6ecaf742f1252c3f83b93d2b1651ae31411` is the binding's MIT notice.
- Core `tree_sitter/core/LICENSE` and `tree_sitter/core/lib/LICENSE` are byte-identical blob `971b81f9a86c0c91827e225aeac9159a13bfd3c1`; candidate path selected is the more precise `tree_sitter/core/lib/LICENSE`.
- Unicode notice `tree_sitter/core/lib/src/unicode/LICENSE` blob `2e01e368768a4b992e22f98c05ead747134492a6`.
- Inline portable notice `tree_sitter/core/lib/src/portable/endian.h` blob `70df2c874ca8d510e42a70c8a3ed922ab413482f`.
- musl notice `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE` blob `c1628e9ac84f927fe791124ec172fb61c760bb9b`.

### Source-sdist manifest versus native wheel closure

The MANIFEST template first prunes the entire core submodule, then grafts `tree_sitter/core/lib/src` and `tree_sitter/core/lib/include/tree_sitter`. Therefore:

- Binding root `LICENSE` is found by setuptools' root default license glob and also added to the source manifest through resolved license files.
- Core `tree_sitter/core/lib/LICENSE` is outside the grafted `lib/src` and `lib/include/tree_sitter` directories, so MANIFEST.in does not restore it. It requires an explicit license-file candidate (or an equivalent source-manifest rule); the backend's resolved explicit license list is appended after MANIFEST.in template actions.
- Unicode `LICENSE` is inside grafted `lib/src`, so it is in the source-sdist source manifest even without a license-files declaration. Its notice remains a distinct candidate because ICU-derived Unicode headers are in the native include closure. The extra third-party dictionary/TZ/V8 headings in that notice do not prove those payloads are compiled.
- `portable/endian.h` is inside grafted `lib/src` and hence the source manifest; it is also in the native include closure. Its inline notice should be listed as a license-related path candidate, without changing the vendored header or inventing an SPDX expression.
- musl `wasm-stdlib/libc/LICENSE` is inside grafted `lib/src`. The template prunes `lib/src/wasm`, not the separate `lib/src/wasm-stdlib` path, so the musl subtree and notice are source-sdist candidates. Session 140's declared native macro/extension closure did not enable that WASM libc subtree; its notice is not required by the native wheel compile closure.

The native extension wheel carries the compiled extension, not the C source/header tree as package data (`include_package_data=False`, package_data only Python typing files). The license paths are copied separately into wheel dist-info. The compile-closure-relevant notice candidates are binding `LICENSE`, core `lib/LICENSE`, Unicode `unicode/LICENSE`, and inline `portable/endian.h`. The musl notice is source-sdist preservation only from the compile-closure perspective.

### Unified PEP 639 candidate list and per-archive consequence

PEP 639 project-level `project.license-files` is a single project source-tree list, not a per-wheel/per-sdist selector. Build tools MUST include all matched files in all distribution archives and list each path as a repeated Core Metadata `License-File` field. Consequently the source-only candidate list is:

1. `LICENSE` — binding MIT; retain explicitly because declaring `project.license-files` replaces setuptools' default auto-discovery patterns.
2. `tree_sitter/core/lib/LICENSE` — core MIT; explicit because the MANIFEST template prunes core and does not graft this path.
3. `tree_sitter/core/lib/src/unicode/LICENSE` — ICU/Unicode notice; source-sdist graft plus native include-closure notice.
4. `tree_sitter/core/lib/src/portable/endian.h` — included inline legal notice; source-sdist graft plus native include-closure notice; SPDX remains HOLD.
5. `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE` — source-grafted musl notice; included in a unified project license-files list and therefore carried into the wheel as conservative notice preservation, despite not being in the native compile closure.

Expected PEP 639 paths if a future approved project configuration declares this exact list and emits Metadata-Version 2.4+:
- sdist: the five paths above, relative to the sdist project root;
- wheel: `.dist-info/licenses/<same project-root-relative path>` for each of the five files.

The distinction is intentional: musl is required to preserve the source-sdist notice because its source subtree is grafted; it is not a native extension compile dependency. A unified PEP 639 list cannot include it in the sdist while excluding it from the wheel. Carrying it into the wheel is the conservative consequence of using one project-level list, not proof musl code is compiled into the wheel.

### Current v0.27.0 config versus proposed inventory

The pinned project currently has no `project.license-files`, no `setup.py license_files`, and no `project.license` SPDX expression. Setuptools v84.2.1's `Distribution._finalize_license_files` falls back to root-only patterns `LICEN[CS]E*`, `COPYING*`, `NOTICE*`, `AUTHORS*` only when neither `license_files` nor legacy `license_file` is configured. Those patterns find root `LICENSE`; they are not recursive and do not discover the nested core, Unicode, portable or musl paths. If a future explicit array is added, setuptools uses that list instead of defaults, so root `LICENSE` must remain in it.

Therefore, conditional on setuptools v84.2.1, the source-derived current default metadata candidate is root `LICENSE` only. The MANIFEST may still carry Unicode, portable and musl source files by graft, but that does not automatically make each a Core Metadata License-File entry. Core `lib/LICENSE` is outside the MANIFEST graft and is not restored by the current template. This is a source/config analysis, not observed PKG-INFO, METADATA or archive output. Since `setuptools>=43` is unbounded, behavior at the project's minimum/other backend versions is not established by the v84.2.1 review.

### Exact setuptools v84.2.1 source flow

- `setuptools/dist.py`: `_finalize_license_files` uses root defaults only if neither explicit license_files nor legacy license_file is set. Explicit patterns are resolved to regular files; explicit unmatched patterns are enforced. The configured array therefore must include root `LICENSE` if it replaces defaults.
- `setuptools/command/egg_info.py`: `manifest_maker.run` order is `add_defaults()`, `read_template()` (which processes MANIFEST.in graft/prune actions), `add_license_files()`, `_add_referenced_files()`, generic pruning/sorting/deduplication and manifest write. Thus resolved explicit license paths are appended after MANIFEST.in template prune/graft actions; they are not equivalent to adding an include line before a later `prune tree_sitter/core` directive.
- `setuptools/_core_metadata.py`: `get_metadata_version()` defaults to 2.4. `write_pkg_file()` serializes every resolved path as a repeated `License-File` field after safe path normalization.
- `setuptools/command/bdist_wheel.py`: `license_paths` returns resolved metadata.license_files. `egg2dist()` copies PKG-INFO to METADATA and each resolved path to `.dist-info/licenses/<same relative path>`, creating parent directories. This is a distinct wheel copy path.

Immutable source links:
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/pyproject.toml
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/setup.py
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/MANIFEST.in
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/LICENSE
- https://github.com/tree-sitter/tree-sitter/tree/3fb7be49145acfb07e33b61ed5689e2b6771b2e9/lib
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/dist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/egg_info.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_core_metadata.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/bdist_wheel.py

### License expression and disposition

Core Metadata 2.4 defines `License-File` as a multi-use path field and `License-Expression` as an SPDX expression applying to the specific distribution archive whose metadata contains it. The py-tree-sitter source has only the legacy MIT classifier; no `project.license` or SPDX expression was found. The candidate license-file inventory is a notice-preservation list, not an expression. The portable/endian.h inline public-domain plus unspecified BSD/MIT/Apache fallback ambiguity remains unresolved, so do not infer MIT-only or any composite SPDX expression for binding/core. **Binding/core SPDX remains HOLD.**

### Evidence boundary and prohibited work

No source archives, packages, wheels or executables were downloaded. No install/build/test, dependency change, production packaging/validator/test modification, vendored upstream source edit, corpus expansion or integration occurred. No artifact metadata or archive member is claimed as observed. This is a source-only candidate inventory and exact backend implementation review. All electrical and provenance gates remain unchanged.

## Preserved gates

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

The documentation-only commit and next-task prompt are created on PR #3 branch only. Final HEAD, PR state/ahead-behind, changed-file Blob SHAs, exact-SHA Push/PR workflow runs, Jobs and combined status must be refreshed after commit. Jobs endpoints are inspected once per run, with no polling and no CI transfer from the starting SHA.


## Terminal closeout — Session 142 final documentation SHA

- Final documentation commit: `2edd78b136a69c22b3a721d5e2d4ebb801506086`; parent `4f3a202e20bdb0973832845a74b2d81c3c9abcfe`; tree `c85b16e44cffb816120a695a2ed99b3dd8846ec7`.
- Branch ref re-fetched and matched final commit. PR #3 head matched final SHA; Open/Draft/Unmerged; 2,524 ahead / 6 behind main; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remained Open/Draft/Unmerged; head `e24134876728467a15a8d512511eb3c2ee1813e5`; 150 ahead / 7 behind; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`. Main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- Re-fetched changed-file Blob SHAs at final documentation SHA:
  - `docs/PARSER_SOURCE_BUILD_ASSURANCE.md`: `8dcb005faf12b46e180aee8469f0d2ded37ef64b`
  - `memory/PROJECT_STATE.md`: `36178546b5e74781b362a7f937dbb2dc700d0da9`
  - `docs/RECURSIVE_IMPROVEMENT.md`: `e57ddde8898a3c642bb9fc4486bf8974ded69810`
  - `docs/PROJECT_DASHBOARD.md`: `2798d20012a10246eaed09aa39224b7aef73b664`
  - `memory/SESSION_2026-12-14_LIVE_REFRESH_142.md`: `d60891fde1cb6d275d176ba58553a89a5f2ab4b8`
  - `memory/NEXT_TASK_PROMPT_142.md`: `c6a8da059fff13b3e4070c0e6fa3fa4d80590bf6`
- Exact-final-SHA workflows all surfaced with head_sha equal to final SHA: Push `electronics-lab-ci` run `49206304632` IN_PROGRESS; PR `electronics-lab-ci` run `49206311447` IN_PROGRESS; PR `parser-prototype` run `49206311476` COMPLETED/SUCCESS. Each Jobs endpoint inspected once: Push 3/9 completed success and 6/9 in progress; PR electronics 2/9 completed success and 7/9 in progress; parser prototype 1/1 success. No polling.
- Combined commit status has zero contexts. Check-runs snapshot showed in-progress jobs and some completed success; no blanket CI pass. Exact-SHA status is **PENDING**. No prior SHA result transferred.
- This terminal closeout is written as a separate docs-only commit, so its new SHA requires its own exact-SHA CI inspection; do not reuse the CI status above for that following SHA.


## Supplemental terminal check — Session 142 SHA d204edd

- Documentation SHA `d204edd6d4e930e6f7b79fa10c24c2ea03f722cf` was re-fetched as the PR #3 branch HEAD; parent `2edd78b136a69c22b3a721d5e2d4ebb801506086`; tree `178dae495389a2d1d7243ede780f0f243e1cc53a`.
- PR #3 Open/Draft/Unmerged, 2,525 ahead / 6 behind main; PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind. Main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- Exact SHA runs: Push `electronics-lab-ci` `49206411894` PENDING (Jobs 0); PR `electronics-lab-ci` `49206418062` PENDING (Jobs 0); PR `parser-prototype` `49206418053` IN_PROGRESS (Jobs endpoint inspected once; tree-sitter-prototype job completed SUCCESS). Combined commit status contexts 0. Check-runs endpoint returned one tree-sitter-prototype check IN_PROGRESS. No polling; no pass claimed for this SHA.
- Changed-file Blob SHAs at SHA d204edd: parser assurance `8dcb005faf12b46e180aee8469f0d2ded37ef64b`; project state `36178546b5e74781b362a7f937dbb2dc700d0da9`; recursive improvement `e57ddde8898a3c642bb9fc4486bf8974ded69810`; dashboard `c1efcc4441ba1b864d7514ab1ff9a7d29019870c`; Session 142 `08ae6fc891834dbd625a64190d67c45ef1b3cad0`; next prompt `c6a8da059fff13b3e4070c0e6fa3fa4d80590bf6`.
- This supplemental record is a new documentation-only commit; its own SHA must receive an independent exact-SHA CI check and cannot inherit the d204edd status.
