# Session 146 — pinned wasi-libc and ICU notice provenance audit

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief

## Prior-session read and live refresh

Read memory/SESSION_2026-12-14_LIVE_REFRESH_145.md including both terminal closeout sections, and memory/NEXT_TASK_PROMPT_145.md. Refreshed the live repository before source work.

Starting PR #3 work branch HEAD: 7a88623ee7228d0339cb060b91fc4b23deca9e1c.
Starting main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
PR #3: Open / Draft / Unmerged; 2,534 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
PR #4: Open / Draft / Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.

All 11 refs at start:
1. agent/ael-002-48v-modular-servo-brief — 7a88623ee7228d0339cb060b91fc4b23deca9e1c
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

Starting active Blob SHAs:
- docs/PARSER_SOURCE_BUILD_ASSURANCE.md — 2abf52354c9f70a413a1c3390cd37621f01721f2
- memory/PROJECT_STATE.md — 03e32e275ea3040002665871c8c57a4ba8b57cd0
- docs/RECURSIVE_IMPROVEMENT.md — c5003ab607fa959449a5bb893f2e3ead90b4c42e
- docs/PROJECT_DASHBOARD.md — 6d5aa006ea1d010ad79d207b6d1e8005e196c12c
- memory/SESSION_2026-12-14_LIVE_REFRESH_145.md — 56b7011175d6c0761d3a72f3e9ff9acdd432a48d
- memory/NEXT_TASK_PROMPT_145.md — 3e58581ab731cb7542d2d544bee32b871a644061
- pyproject.toml fetched and unchanged; no production config edit.

## Exact-SHA CI before source review

All surfaced runs matched starting HEAD 7a88623ee7228d0339cb060b91fc4b23deca9e1c. Each Jobs endpoint was inspected once:
- Push electronics-lab-ci run 49218481738: COMPLETED SUCCESS, 9/9 jobs.
- PR electronics-lab-ci run 49218490397: COMPLETED SUCCESS, 9/9 jobs.
- PR parser-prototype run 49218490403: COMPLETED SUCCESS, 1/1 job.
- Combined commit status contexts: 0; status endpoint state pending. No polling and no CI transfer across SHAs.

## Review method and source identities

Source-only GitHub raw/API inspection. No source archives, package archives, wheels or executables downloaded. No installation, build, test, local host operation or external contact.

Tree-sitter core is pinned at 3fb7be49145acfb07e33b61ed5689e2b6771b2e9.
- crates/xtask/src/build_wasm.rs blob 5ebfaf5ffff3ca034dbe67fb446d7785018acf4b.
- lib/src/wasm-stdlib/README.md blob c8153977b5807307079dd0f85fe7d148d8b667dd.
- lib/src/wasm-stdlib/libc/README.md blob 5724b2ef6066bfb720168ff7138c6c04c3207c9b.
- lib/src/wasm-stdlib/libc/LICENSE blob c1628e9ac84f927fe791124ec172fb61c760bb9b.
- lib/src/wasm-stdlib/libc.c blob 91834122de5c857cdd04c7da81411aa95448f7d0.
- lib/src/unicode/README.md blob 623b8e38430406db87ea955934b1e461af38a5ea.
- lib/src/unicode/LICENSE blob 2e01e368768a4b992e22f98c05ead747134492a6.
- lib/src/unicode/ICU_SHA blob 3622283ba3572c9d94c0482fd3dbc5084f2f7841.
- Unicode headers: utf8.h bb001303747efec58edf0e60c18561e225467a05; utf16.h 9fd7d5c8a7727979c172dc781a7c6a4ee3fc839a; umachine.h 9195824d5b9959a985779da9081d259b7a6e841c.

## wasi-libc findings

- Exact wasi-libc revision pinned by Tree-sitter: 161b3195fc2558d2b1ba3eb9ffae3b2b47407623; upstream commit date 2026-04-23; parent 69328751d931514564453a5351eabf5587bce97b.
- build_wasm.rs declares 29 entries in WASI_LIBC_FILES: 14 ctype and 15 string. vendor_wasm_stdlib() sets source root to libc-top-half/musl, copies those selected files, and copies source COPYRIGHT to destination libc/LICENSE.
- Upstream wasi-libc libc-top-half/README.md identifies musl revision 040c1d16b468c50c04fc94edff521f1637708328 (v1.2.0), says unused whole files are omitted and changes are wrapped by __wasilibc_unmodified_upstream.
- Current vendored LICENSE is byte-identical to upstream libc-top-half/musl/COPYRIGHT (blob c1628e9ac84f927fe791124ec172fb61c760bb9b). This is the original musl notice.
- Separate upstream wasi-libc root LICENSE blob d3e737899d93ea0794d8dd67eac9f6020bb105bf says wasi-libc as a whole is multi-licensed under Apache License v2.0 with LLVM Exceptions, Apache v2.0 and MIT. It explicitly states wasi-libc's changes to these files are multi-licensed under those choices plus original licenses. It points to LICENSE-APACHE-LLVM blob f9d81955f4bcb8f96a025e2ecc46f39ec536d465, LICENSE-APACHE blob 16fe87b06e802f094b3fbb0894b137bca2b16ef1, and LICENSE-MIT blob 31aa79387f27e730e33d871925e152e35e428031.
- Therefore copied musl COPYRIGHT is accurate for the original musl portion but alone is not demonstrated to be a complete notice set for wasi-libc-modified sources. Tree-sitter's vendor function omits wasi-libc root LICENSE and the referenced license texts. Record this as an upstream vendoring notice-completeness gap; do not silently resolve by assigning SPDX or modifying source in this session.
- Root wasi-libc LICENSE also identifies dlmalloc, emmalloc, cloudlibc, musl and musl-fts. The 29 allowlisted files are solely in musl-derived ctype/string; the other named component directories are not in the allowlist. Do not claim those other third-party code components are part of this selected subset.
- Tree-sitter Wasm README and libc README show these selected sources are part of the generated Wasm standard library and are linked for wasm32-unknown-unknown. They are outside the py-tree-sitter native extension compile closure but are used by Wasm targets. Keep those claims separate.
- Decision: existing musl notice remains candidate-only and incomplete as the sole demonstrated notice for wasi-libc-modified source. Add upstream wasi-libc root license bundle to future candidate review. No production config/source change.

## ICU findings

- ICU_SHA exact content matches commit 552b01f61127d30d6589aa4bf99468224979b661; upstream commit date 2019-08-28; parent 1573018e5e2af9a6973287fa1e4b7930ea595f32.
- README states three header files utf8.h, utf16.h and umachine.h come from icu4c/source/common/unicode at that commit, and LICENSE is copied from icu4c/LICENSE. It separately lists empty ptypes.h, urename.h and utf.h stubs.
- Local unicode/LICENSE is byte-identical to upstream icu4c/LICENSE (21,000 characters). Pairing is confirmed.
- Header comparison against exact upstream source: utf16.h byte-identical; utf8.h differs only by blank-line whitespace; umachine.h differs only at three formatting locations (two trailing-space differences and a comment line-continuation backslash). No substantive token changes observed.
- Full ICU LICENSE explicitly contains a broad Third-Party Software Licenses catalogue. The README directs copying the full icu4c/LICENSE, so preserving those sections is intentional. However, those sections describe components included within ICU libraries and do not prove cjdict/IPADIC or older ICU components exist in this three-header subset. Keep full notice conservatively without claiming those named components are present or compiled.

## Session 146 conclusion

- wasi-libc: source revision and vendor copy operation are identified. musl COPYRIGHT alone is not proven to be the complete notice for modified wasi-libc selected sources; root wasi-libc license bundle is missing from vendor copy. Candidate notice set remains unresolved.
- ICU: README/LICENSE pairing confirmed; full broad license intentionally preserved; its third-party catalogue is broader than the three-header subset and is not evidence of those other components.
- PEP 639 candidate inventory not adopted. No SPDX expression or LicenseRef assigned; SPDX HOLD.
- Archives, wheels, PKG-INFO, METADATA and RECORD NOT OBSERVED.
- No package/archive/wheel/executable download; no install/build/test; no production config/dependency/validator/test/corpus changes. No hardware or local-device actions. NO-CHARGE / NO STACK / NO POWER.
- L1/L2 repository/source evidence only. L3/L4 host evidence separate. Host rendering and mobile touch NOT VERIFIED.

## Engineering gates preserved

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

## Terminal closeout

Session 146 source review is complete. Documentation updates are committed on PR #3 only. Re-fetch changed files and exact Blob SHAs; refresh all refs, main, PR #3/#4 and exact-SHA CI. Inspect each exact-SHA Push/PR workflow Jobs endpoint once if a run exists. No polling and no CI transfer across SHAs.


## Final terminal closeout — Session 146

- Documentation commit: 1fa2a0c9066928db7f799c6d059118c69529d524; parent 7a88623ee7228d0339cb060b91fc4b23deca9e1c; tree 46ce96a854d2cf5392d1f3cde965886035c21deb. PR #3 work branch only. Six files changed: parser assurance, project state, recursive improvement, dashboard, Session 146 log and next-task prompt.
- Re-fetched all six files at documentation commit. Blob SHAs: parser assurance b9101ca4e7c5a9e118c923e55b08133df0dc3205; project state 221b365c7dddbfdb79b32c695f6b569b4c073a2f; recursive improvement 214016dece1678abb591324ad4b82375965ba26b; dashboard 99f63a91f3d76c566fdbb548e214d75dc2bfd8b1; Session 146 log 56a8ef4f8e1b26c8acd1ac0fb4598020a2ea3417; next prompt 146 d43c581fb7ecbbcca10fb67004e65a2d03135d54.
- At documentation commit, PR #3 Open/Draft/Unmerged, 2,535 ahead / 6 behind main, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4 Open/Draft/Unmerged, head e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. Main d273b9be56a63566d9a2f684760cdd34ed0b7da2. All 11 refs refreshed; only PR #3 work branch advanced.
- Exact-SHA Push electronics-lab-ci run 49227427932: IN_PROGRESS at one-time lookup; Jobs inspected once, 9/9 IN_PROGRESS.
- Exact-SHA PR electronics-lab-ci run 49227433183: QUEUED at one-time lookup; Jobs inspected once, 8/9 IN_PROGRESS and post-qrr-test-slice QUEUED.
- Exact-SHA PR parser-prototype run 49227433174: IN_PROGRESS at one-time lookup; Jobs inspected once, 1/1 tree-sitter-prototype IN_PROGRESS.
- No polling; no CI transferred from parent or another SHA. CI for this documentation commit was not complete at one-time inspection. This final closeout commit creates a new SHA; its exact-SHA workflows must be inspected once and reported separately.
- All engineering and safety gates remain unchanged. SPDX HOLD; archive/package metadata NOT OBSERVED. L1/L2 only; L3/L4 host rendering/mobile touch NOT VERIFIED.
