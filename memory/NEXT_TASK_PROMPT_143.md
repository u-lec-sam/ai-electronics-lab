Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_143.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_143.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume the recorded HEAD remains current.

Session 143 independently reviewed the setuptools build-system compatibility boundary:
- setuptools v43.0.0 supports legacy license_files source-sdist inclusion but its metadata writer emits at most Core Metadata 2.1 and no License-File fields; it has no bundled setuptools/command/bdist_wheel.py at that tag.
- PEP 639 support was introduced in setuptools v77.0.0. The current Python Packaging User Guide lists v77.0.3 as the minimum compatible setuptools backend; recommend future setuptools>=77.0.3, not an unconditional exact 84.2.1 pin.
- v77.0.0/v77.0.3 and v84.2.1 source support project.license-files, Metadata-Version 2.4, repeated License-File serialization, sdist manifest insertion after MANIFEST.in processing, and wheel copies under .dist-info/licenses.
- The current setuptools>=43 lower bound cannot guarantee PEP 639. A future change must coordinate both the five-path project.license-files declaration and a compatible backend lower bound. Bumping the lower bound alone does not add the entries; adding the key while retaining >=43 is insufficient.
- Candidate paths remain LICENSE; tree_sitter/core/lib/LICENSE; tree_sitter/core/lib/src/unicode/LICENSE; tree_sitter/core/lib/src/portable/endian.h; tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE.
- Current project config/dependencies remain unchanged. Archive metadata and members remain NOT OBSERVED; binding/core SPDX HOLD.

Next task (Session 144): independently audit the build-interpreter compatibility of a future setuptools>=77.0.3 floor. Compare the exact py-tree-sitter v0.27.0 requires-python range and PEP 517 build environment assumptions with setuptools v77.0.3 and v84.2.1 declared Python requirements and source config parser paths. Determine whether a minimum supported Python interpreter or build frontend can prevent setuptools>=77.0.3 from being selected, and whether a separate build-constraints policy is needed. Also verify exact path normalization and glob-resolution behavior for the five candidate License-File paths in v77.0.3 vs v84.2.1 source, including explicit-list/default replacement and missing-path handling. Source-only; no package/archive downloads, installs, builds or tests; do not change production packaging or dependencies.

Update parser assurance, project state, recursive-improvement learning, dashboard, Session 144 log and next-task prompt on PR #3 branch only. Re-fetch changed files and exact Blob SHAs. Inspect exact-SHA Push and PR workflows/jobs once each if runs exist; no polling and no CI transfer across SHAs.

Do not download source archives, packages, wheels or executables; do not install/build/test, change dependencies, modify production validators/tests, integrate or expand corpus. No charge.

Preserve all engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED.

Every substantive response must emit adjacent actual Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.