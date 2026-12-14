# Session 141 — PEP 639 / Core Metadata / SPDX applicability review

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief
Starting HEAD: 7edba56a8e2ac50cfe993072a027f7a4d4eeac11
Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2
PR #3: Open / Draft / Unmerged; 2,521 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
PR #4: Open / Draft / Unmerged; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.

## Live refresh — all 11 refs

1. agent/ael-002-48v-modular-servo-brief: 7edba56a8e2ac50cfe993072a027f7a4d4eeac11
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

## Review results

## Session 141 — PEP 639 / Core Metadata / SPDX review of portable/endian.h

### PEP 639 and Core Metadata disposition

The inline header is a valid candidate for `project.license-files` and repeated Core Metadata `License-File` fields. PEP 639 §License-File explicitly covers license text, author/attribution information, and other legal notices; it does not require the file to be named LICENSE or to contain a complete standalone license instrument. The pyproject metadata specification defines paths relative to the project root and requires each matched file in all distribution archives and each path in Core Metadata. A literal relative path is a valid glob. The Core Metadata field is a path pointer, not an SPDX conclusion.

Candidate path: `tree_sitter/core/lib/src/portable/endian.h`.

Expected PEP 639 archive paths, if emitted by the configured build:
- sdist: `tree_sitter/core/lib/src/portable/endian.h` relative to the sdist project root;
- wheel: `.dist-info/licenses/tree_sitter/core/lib/src/portable/endian.h`.

The PEP requires wheel `.dist-info/licenses/` to reproduce the path relative to the project root. The file must be UTF-8 text; the exact pinned header is source text. This is a specification-level conclusion only: no sdist, wheel, PKG-INFO or METADATA was generated or inspected.

### Exact setuptools v84.2.1 source path

Pinned backend tag `v84.2.1` resolves in the Session 139 record to commit `3895f9829fc0e51882981773a823a658eb1d1636` (tag object `0bd1a74f8056b50274167982b9f1357da150afbc`). Reviewed source files:
- `setuptools/dist.py`: `Distribution._finalize_license_files` treats explicitly configured values as patterns, calls `_expand_patterns(..., enforce_match=True)`, filters to regular files, normalizes path separators to `/`, and stores resolved file paths in `metadata.license_files`. `_find_pattern` rejects absolute paths and warns on `..`; the candidate path is relative, contains no parent traversal and resolves to a regular source header.
- `setuptools/command/egg_info.py`: `manifest_maker.run` calls `add_defaults()`, then reads `MANIFEST.in` via `read_template()`, then calls `add_license_files()`, then prunes/sorts/deduplicates and writes the manifest. `add_license_files()` extends the file list with the already resolved `distribution.metadata.license_files`. Thus an explicit resolved license path is added after MANIFEST.in processing; this is source-manifest inclusion, not proof of a wheel member.
- `setuptools/command/bdist_wheel.py`: `license_paths` returns the resolved `distribution.metadata.license_files` for modern setuptools. During `egg2dist`, the command copies PKG-INFO to dist-info/METADATA and separately copies each resolved license path to `.dist-info/licenses/<same relative path>`, creating parent directories. This is the distinct wheel copy path.
- `setuptools/config/_apply_pyprojecttoml.py`: applies project table then finalizes license expression and license files; legacy `tool.setuptools.license-files` is deprecated and must not coexist with `project.license-files`.

Source links (immutable tag):
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/dist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/egg_info.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/sdist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/bdist_wheel.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/config/_apply_pyprojecttoml.py

### Exact header and SPDX disposition

Pinned Tree-sitter core header blob `70df2c874ca8d510e42a70c8a3ed922ab413482f` begins:

```c
// "License": Public Domain
// I, Mathias Panzenböck, place this file hereby into the public domain. Use it at your own risk for whatever you like.
// In case there are jurisdictions that don't support putting things in the public domain you can also consider it to
// be "dual licensed" under the BSD, MIT and Apache licenses, if you want to. This code is trivial anyway. Consider it
// an example on how to get the endian conversion functions on different platforms.
```

The notice asserts a public-domain placement and then offers a fallback described as dual-licensed under BSD, MIT and Apache. It does not name a BSD version/variant, include the corresponding complete BSD/MIT/Apache license texts, state an SPDX identifier, or define the jurisdictional trigger or exact relationship of the fallback choices with enough precision for this audit to map it to a specific SPDX expression. Do not replace this with BSD-2-Clause, BSD-3-Clause, 0BSD, MIT, Apache-2.0, CC0-1.0 or Unlicense by analogy.

SPDX permits a custom `LicenseRef-[idstring]` only as a reference to a license not on the SPDX License List, with a corresponding way for recipients to determine the license text. The header is the notice being analyzed, but it is not the full text of the alternative BSD/MIT/Apache licenses and does not identify the BSD variant. Naming a LicenseRef would label an inferred legal construct rather than resolve the source's stated ambiguity. The source evidence therefore does not justify a custom LicenseRef for the binding/core package's concluded license expression. **Binding/core SPDX expression remains HOLD.** This is a source-evidence boundary, not legal advice or a conclusion that the header's public-domain dedication is ineffective.

### Minimal notice-preservation strategy

No source edit or production packaging change is made in this review. For a future separately approved packaging change, the minimal source-backed candidate is to add the exact relative path `tree_sitter/core/lib/src/portable/endian.h` to the existing `project.license-files` array. Do not modify the vendored header, invent a duplicate license text, or add a redundant MANIFEST.in include directive: setuptools v84.2.1 resolves the explicit file path and adds it after MANIFEST.in template processing for the sdist, while the wheel command separately copies the resolved path into dist-info/licenses. Preserve the existing core MIT, Unicode and source-grafted musl notice paths as separate entries; this header does not replace them.

Before any package claim, a future approved artifact-level check must inspect both sdist PKG-INFO and members, then wheel METADATA and exact dist-info/licenses member plus RECORD hash. The present source review does not establish that a build configuration currently declares this path or that any artifact contains it.

### Evidence boundaries

- Official specifications: https://peps.python.org/pep-0639/ ; https://packaging.python.org/en/latest/specifications/core-metadata/ ; https://packaging.python.org/en/latest/specifications/pyproject-toml/ ; https://packaging.python.org/en/latest/specifications/binary-distribution-format/
- SPDX: https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/ ; https://spdx.github.io/spdx-spec/v2.3.1/using-SPDX-short-identifiers-in-source-files/
- Header: https://github.com/tree-sitter/tree-sitter/blob/v0.27.0/lib/src/portable/endian.h
- No archive/package/wheel/executable was downloaded; no install/build/test, dependency change, vendored source edit, production validator/test edit, corpus expansion or integration occurred.
- Source-level result: PEP 639 License-File candidate **GO**; actual sdist/wheel output **NOT OBSERVED**; binding/core SPDX **HOLD**; packaging adoption **NOT APPROVED**.

## Preserved gates

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

This session's documentation commit and continuation prompt are created together on PR #3 only. Exact final HEAD, changed-file Blob SHAs, PR ahead/behind, Push/PR CI runs and combined status must be re-fetched and recorded after commit. Jobs endpoints are inspected once per run; no polling. Do not transfer any CI result from the parent SHA.
