# Session 147 — wasi-libc license completeness and source closure

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief

## Required prior-session read and live refresh

Read memory/SESSION_2026-12-14_LIVE_REFRESH_146.md including final terminal closeout, and memory/NEXT_TASK_PROMPT_146.md.

Starting PR #3 work branch HEAD: 80c6663e441e8fa5415dea92963188d9a539b8a4.
Starting main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
PR #3: Open / Draft / Unmerged; 2,536 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819; 2,536 commits / 423 changed files.
PR #4: Open / Draft / Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f; 150 commits / 11 changed files.

All 11 refs:
1. agent/ael-002-48v-modular-servo-brief — 80c6663e441e8fa5415dea92963188d9a539b8a4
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
- parser assurance b9101ca4e7c5a9e118c923e55b08133df0dc3205
- project state 221b365c7dddbfdb79b32c695f6b569b4c073a2f
- recursive improvement 214016dece1678abb591324ad4b82375965ba26b
- dashboard 220e954b2d04b9163ebc03c5d1466b4674ff9b90
- Session 146 log f0b5db6b761fb0fc7390a8243d3f2039ab8e9a3c
- next prompt 146 d43c581fb7ecbbcca10fb67004e65a2d03135d54

## Exact-SHA CI for starting HEAD

All runs match 80c6663e441e8fa5415dea92963188d9a539b8a4. Jobs endpoints inspected once each:
- Push electronics-lab-ci run 49227615366: COMPLETED SUCCESS, 9/9 jobs.
- PR electronics-lab-ci run 49227624532: COMPLETED SUCCESS, 9/9 jobs.
- PR parser-prototype run 49227624315: COMPLETED SUCCESS, 1/1 job.
- Combined commit status endpoint: PENDING, 0 contexts. Report Actions runs separately; do not reinterpret the empty status-context list as a failing job.
- No polling; no CI transferred across SHAs.

## Exact upstream identities and source blobs

Tree-sitter core commit 3fb7be49145acfb07e33b61ed5689e2b6771b2e9 (2026-11-07; parent a7fd3a50930cd3fe5bc12a82655dff8745bcbe6c):
- crates/xtask/src/build_wasm.rs 5ebfaf5ffff3ca034dbe67fb446d7785018acf4b.
- lib/src/wasm-stdlib/libc.c 91834122de5c857cdd04c7da81411aa95448f7d0.
- lib/src/wasm-stdlib/README.md c8153977b5807307079dd0f85fe7d148d8b667dd.
- lib/src/wasm-stdlib/libc/README.md 5724b2ef6066bfb720168ff7138c6c04c3207c9b.
- lib/src/wasm-stdlib/libc/LICENSE c1628e9ac84f927fe791124ec172fb61c760bb9b.

wasi-libc commit 161b3195fc2558d2b1ba3eb9ffae3b2b47407623 (2026-04-23; parent 69328751d931514564453a5351eabf5587bce97b):
- root LICENSE d3e737899d93ea0794d8dd67eac9f6020bb105bf.
- LICENSE-APACHE-LLVM f9d81955f4bcb8f96a025e2ecc46f39ec536d465.
- LICENSE-APACHE 16fe87b06e802f094b3fbb0894b137bca2b16ef1.
- LICENSE-MIT 31aa79387f27e730e33d871925e152e35e428031.
- libc-top-half/README.md c4b81b83dc9407f0ba38af76ee3f934b8f0c3447.
- libc-top-half/musl/COPYRIGHT c1628e9ac84f927fe791124ec172fb61c760bb9b.

musl v1.2.0 commit 040c1d16b468c50c04fc94edff521f1637708328 (2020-02-21; parent c9ebff4736128186121424364c1c62224b02aee3); root COPYRIGHT e6472371462f7ce7c23a2d477dbb14445aecbf77.

py-tree-sitter commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2:
- MANIFEST.in 15f6e744ec2293513f5ba3863556ad2f372baa3f.
- setup.py 4569f6b6326e2bcd902f50e8ea5f8439f05fd368.
- pyproject.toml 6d84d21363c3ec0bbf988f57779cd26b75e68205.
- .gitmodules 52382bd5f920fdb8bca89ae781253c446c546388.

## File-level provenance result

All 29 paths in Tree-sitter's WASI_LIBC_FILES were compared at exact wasi-libc and musl revisions. 22/29 are byte-identical to musl v1.2.0 (all 14 ctype + 8 string). Seven string files differ: memchr.c, memcmp.c, memcpy.c, memmove.c, memset.c, strchrnul.c and strlen.c. Their wasi-libc blob SHAs:
- memchr.c 2825ac80b6be9cd821055b55b230a16aebcb24b0
- memcmp.c ce313049a9e45035882d30f70095c745c8a8d969
- memcpy.c 3cc7e28f3bd38f866dfbfa8404ab47a04c11f679
- memmove.c 7376a520bbfcab411646b4d49903a127a242b4f0
- memset.c f64c9cf5ae96a7a021990276807d58825effd19a
- strchrnul.c 07e058490c529761ac1c2df432b025c3f8986ef4
- strlen.c d43853f11e1a5eaece4d28ba3f09f683e1ebbad3

The seven differences add SIMD128 or bulk-memory paths guarded by WebAssembly target-feature macros; original musl scalar paths remain. Tree-sitter destination blobs for all 29 entries equal the wasi-libc source blobs. The existing vendored LICENSE is byte-identical to musl COPYRIGHT, so it preserves the original notice but not the wasi-libc modification-license layer.

wasi-libc root LICENSE states that its changes to third-party files are multi-licensed under Apache-2.0 WITH LLVM exceptions, Apache-2.0, MIT and original third-party licenses. Candidate-only additional notice set for the seven changed files: root LICENSE plus LICENSE-APACHE-LLVM, LICENSE-APACHE and LICENSE-MIT. Do not select an alternative or make a package-wide SPDX assertion. Other root-listed components (dlmalloc, emmalloc, cloudlibc, musl-fts) are not present in the 29-file allowlist. The musl COPYRIGHT's other broad component references are not evidence those other paths are included.

## Allowlist / source closure

WASI_LIBC_FILES is 29 entries: 26 C files and alpha.h, casemap.h, punct.h. libc.c has exactly 26 direct includes, all matching the C allowlist and no extra libc include. The headers are included transitively by iswalpha.c, iswpunct.c and towctrans.c. This is the complete libc.c source closure.

Wasm stdlib README confirms separate Wasm stdlib use and wasm32-unknown-unknown linking. py-tree-sitter setup.py compiles core lib/src/lib.c and Python binding C files, not wasm-stdlib/libc.c. MANIFEST.in grafts tree_sitter/core/lib/src and prunes tree_sitter/core/lib/src/wasm; wasm-stdlib is not the pruned directory, so the source manifest includes it and its existing musl LICENSE as candidate scope. The missing wasi-libc root LICENSE and three referenced texts are absent from Tree-sitter's vendored source tree; current manifest cannot include absent files until explicit notice placement is decided. Actual sdist/wheel members NOT OBSERVED.

## Session 147 disposition

Existing musl COPYRIGHT is necessary for original code. Add wasi-libc root LICENSE and its three referenced texts as subset-scoped candidate notices for seven modified files. This candidate set can be documented independently of optional PEP 639 License-Expression; no final project.license-files list adopted, no SPDX/LicenseRef assigned, SPDX HOLD.

The 29-file allowlist is complete for libc.c. Source-manifest inclusion, native extension compile closure and separate Wasm-target use remain distinct. Session 146 ICU conclusion unchanged. No package/source archives, wheels or executables downloaded; no install/build/test; no production config/dependency/validator/test/corpus changes; no hardware or local-device actions. NO-CHARGE / NO STACK / NO POWER. L1/L2 only; L3/L4 separate; host rendering/mobile touch NOT VERIFIED.

## Engineering gates preserved

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

## Terminal closeout

Session 147 source review is complete. Documentation updates are committed on PR #3 only. Re-fetch all six changed files and exact Blob SHAs; refresh all 11 refs, main, PR #3/#4 and exact-SHA Push/PR CI. Inspect exact-SHA workflow Jobs endpoints once each if runs exist. No polling and no CI transfer across SHAs.


## Final terminal closeout — Session 147

- Documentation commit: 5a3fcc8152bd0c3cb4035bcc198d9019c04da2b0; parent 80c6663e441e8fa5415dea92963188d9a539b8a4; tree ebb44e03339d4abd594456bafe8d0e6c853d6649. Six files changed on PR #3 branch only.
- Re-fetched all six changed files at 5a3fcc8152bd0c3cb4035bcc198d9019c04da2b0. Blob SHAs: parser assurance e56f47a3f37f28de5307724cd0aff8edd7f8225b; project state 2aa3a71ff876fe57eb2d90a07ccec02917f9d361; recursive improvement 6158491be8fa56b3a510c5da477742f9b347828b; dashboard cc11140b3531aba0b127a90da6e10ba9b61e5a6a; Session 147 log c7ba8f5aa42e021bef85ae9879f7ab064d2a6dd9; next prompt 147 c8e49325b567793cb343c7f05efbd5511ed416be.
- At this documentation commit: main d273b9be56a63566d9a2f684760cdd34ed0b7da2. PR #3 Open/Draft/Unmerged, 2,537 ahead / 6 behind, 425 changed files, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind, 11 changed files, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. All 11 refs refreshed; only PR #3 work branch advanced.
- Exact-SHA Push electronics-lab-ci run 49230944162: IN_PROGRESS at one-time inspection; 7 jobs IN_PROGRESS and 2 SUCCESS.
- Exact-SHA PR electronics-lab-ci run 49230950351: IN_PROGRESS; 7 jobs IN_PROGRESS and 2 SUCCESS.
- Exact-SHA PR parser-prototype run 49230950344: IN_PROGRESS at workflow level; its single tree-sitter-prototype job COMPLETED SUCCESS.
- Combined commit status endpoint: PENDING, 0 contexts. Workflow and job results above are the authoritative Actions evidence; no polling and no CI transfer across SHAs. This terminal closeout commit creates a new SHA; its exact-SHA workflows must be inspected once separately.
- Engineering gates remain unchanged. SPDX HOLD; archive/package metadata NOT OBSERVED. L1/L2 only; L3/L4 host rendering/mobile touch NOT VERIFIED.


## Final final terminal closeout — Session 147

- Prior documentation closeout commit: 9eb226a2f5f26a3532cefd447bed07adc5d67f1c (parent 5a3fcc8152bd0c3cb4035bcc198d9019c04da2b0; tree df66c4b3d296e9c1b732cddfec724e029ba4ed94). This record is a second closeout-only documentation commit on PR #3 branch.
- At 9eb226a2f5f26a3532cefd447bed07adc5d67f1c, re-fetched all six changed files. Blob SHAs: parser assurance e56f47a3f37f28de5307724cd0aff8edd7f8225b; project state 2aa3a71ff876fe57eb2d90a07ccec02917f9d361; recursive improvement 6158491be8fa56b3a510c5da477742f9b347828b; dashboard ca24a7f35bf691ca0d8d8935d012c77aa1c1eb5a; Session 147 log 61c46e5bbfa4b8621b59b7e969366d9694d7fe79; next prompt 147 c8e49325b567793cb343c7f05efbd5511ed416be.
- At 9eb226a2f5f26a3532cefd447bed07adc5d67f1c: main d273b9be56a63566d9a2f684760cdd34ed0b7da2; PR #3 Open/Draft/Unmerged, 2,538 ahead / 6 behind, 425 changed files, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819; PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind, 11 files, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. All 11 refs refreshed.
- Exact-SHA Push electronics-lab-ci run 49231108629: PENDING; Jobs inspected once, 9/9 IN_PROGRESS.
- Exact-SHA PR electronics-lab-ci run 49231116725: PENDING; Jobs inspected once, 0 jobs returned at inspection.
- Exact-SHA PR parser-prototype run 49231116718: IN_PROGRESS; Jobs inspected once, tree-sitter-prototype IN_PROGRESS.
- Combined status: PENDING, 0 contexts. No polling and no CI transfer across SHAs. This final closeout commit creates a new SHA; inspect its own exact-SHA Push/PR runs and jobs once, and report any absent run or queued/no-job state explicitly.
- No engineering gate changed. SPDX HOLD; actual archives/metadata NOT OBSERVED; L1/L2 only; L3/L4 host rendering/mobile touch NOT VERIFIED.
