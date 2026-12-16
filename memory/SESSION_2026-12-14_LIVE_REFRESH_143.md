# Session 143 — setuptools PEP 639 minimum-version compatibility

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief
Starting HEAD: 2e56d685b757f758091cbf40519b7d4ecbbea95c

## Live refresh before work

All 11 refs refreshed:
1. agent/ael-002-48v-modular-servo-brief: 2e56d685b757f758091cbf40519b7d4ecbbea95c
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

PR #3 Open/Draft/Unmerged; head 2e56d685b757f758091cbf40519b7d4ecbbea95c; 2,526 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
PR #4 Open/Draft/Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.

## Exact-SHA CI at starting HEAD

At 2e56d685b757f758091cbf40519b7d4ecbbea95c:
- Push electronics-lab-ci run 49206496720: completed/success; Jobs inspected once, 9/9 success.
- PR electronics-lab-ci run 49206501287: completed/success; Jobs inspected once, 9/9 success.
- PR parser-prototype run 49206501237: completed/success; Jobs inspected once, 1/1 success.
- Combined commit status contexts: 0. Do not infer missing status contexts as a failure or as an extra success.

## Source-only compatibility review

### Exact source evidence

- setuptools v43.0.0 setuptools/dist.py blob 1ba262ec8b6fa43f3a42047260dac076ad0d70d3 computes legacy Core Metadata versions only through 2.1 (1.0/1.1/1.2/2.1 branches). Its writer emits legacy License metadata, not repeated License-File fields.
- setuptools v43.0.0 setuptools/command/sdist.py blob a851453f9aa9506d307e1aa7e802fdee9e943eae has check_license() to append explicitly configured legacy license_file and metadata.license_files paths to the source file list. This is not PEP 639 metadata serialization.
- setuptools v43.0.0 does not contain setuptools/command/bdist_wheel.py. The wheel implementation is separately supplied and its version is not fixed by the inspected py-tree-sitter build-system requirement. Therefore v43 cannot guarantee PEP 639 .dist-info/licenses wheel placement.
- Setuptools declarative-config documentation lists legacy setup.cfg metadata license_files support from v42.0.0. This legacy option is distinct from standardized project.license-files and Core Metadata 2.4 License-File.
- Setuptools v77.0.0 release history records initial PEP 639 support: SPDX project license expression, License-File serialization, .dist-info/licenses placement, recursive license globs, and Core Metadata 2.4 default. Its generated pyproject schema includes project.license-files as an array of strings.
- Setuptools v77.0.3 is the current Python Packaging User Guide's minimum compatible setuptools backend for standardized license fields. v77.0.1–77.0.3 contain immediate follow-up fixes; v77.0.3 includes fixes for ../ glob patterns, packaging<24.2 import errors and simultaneous legacy/new configuration. The conservative future minimum is setuptools>=77.0.3.
- v77.0.0/v77.0.3 and v84.2.1 source show Metadata-Version 2.4 default and repeated License-File serialization. v84.2.1 applies safe path normalization in the metadata writer.
- v77.0.0 and v84.2.1 egg_info manifest_maker.run process order: add_defaults(), read_template() (MANIFEST.in), add_license_files(), referenced files, prune/sort/deduplicate, write manifest. Explicit license paths are appended after template graft/prune operations.
- v77.0.0 and v84.2.1 bdist_wheel.egg2dist copy PKG-INFO to METADATA and separately copy each resolved path under .dist-info/licenses while preserving project-relative paths. v84.2.1 applies _safe_license_file to destination paths.
- PEP 639 requires License-File paths in Metadata-Version 2.4+ sdists at their respective sdist-root-relative paths; wheel paths reside below .dist-info/licenses.

### Compatibility conclusion

The current py-tree-sitter v0.27.0 build-system requirement setuptools>=43 cannot guarantee recognition of project.license-files, Metadata-Version 2.4, repeated License-File fields or the standardized wheel copy path. It can support legacy license_files source inclusion, but the current project does not declare that legacy option either.

A future approved change requires both (a) an explicit project.license-files list containing all five source-derived candidates and retaining root LICENSE, and (b) a build-system minimum of setuptools>=77.0.3. Raising only the backend floor does not create the entries; adding the key while allowing setuptools 43 does not guarantee recognition or serialization. Exact pin 84.2.1 is not necessary for PEP 639 feature availability; an exact pin/constraints lock may be used separately for reproducibility.

Five candidate paths remain unchanged: LICENSE; tree_sitter/core/lib/LICENSE; tree_sitter/core/lib/src/unicode/LICENSE; tree_sitter/core/lib/src/portable/endian.h; tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE.

### Evidence boundary

Source-only review GO. No source archive/package/wheel/executable downloaded. No install/build/test, dependency change, production packaging change, validator/test modification, corpus integration or expansion. No archive, PKG-INFO, METADATA or RECORD was generated or inspected. Artifact claims NOT OBSERVED. Binding/core SPDX HOLD due unresolved portable/endian.h public-domain and unspecified BSD/MIT/Apache fallback. No production packaging config was modified.

Official references:
- https://setuptools.pypa.io/en/latest/history.html#v77-0-0
- https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html
- https://setuptools.pypa.io/en/latest/userguide/license_migration.html
- https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- https://packaging.python.org/en/latest/specifications/core-metadata/
- https://peps.python.org/pep-0639/
- https://github.com/pypa/setuptools/tree/v43.0.0
- https://github.com/pypa/setuptools/tree/v77.0.0
- https://github.com/pypa/setuptools/tree/v77.0.3
- https://github.com/pypa/setuptools/tree/v84.2.1

## Documentation commit A

Commit a1902ab26af79370fb9be1509e1f2c26c37e225e; parent 2e56d685b757f758091cbf40519b7d4ecbbea95c; tree 74d06cde45eed34822e8d03a4c73dbc0cb0951dd. PR #3 branch only.

Changed file Blob SHAs:
- docs/PARSER_SOURCE_BUILD_ASSURANCE.md: 51a014863f02d5aa68c871b50d3e22ead0ea50a6
- memory/PROJECT_STATE.md: a039518c236211d00e4031b6f04dd839f95dc662
- docs/RECURSIVE_IMPROVEMENT.md: c76c3712f6583adf15ccaaeb7b47476ec0565b3a
- docs/PROJECT_DASHBOARD.md: 9e25e54ccb5c196333a43c675c89234acd3d7b9c

Exact-SHA workflow lookup for commit A: Push electronics-lab-ci run 49213044343 queued; PR electronics-lab-ci run 49213051249 queued; PR parser-prototype run 49213051296 in_progress. Combined commit status contexts 0. Jobs endpoint was queried once per surfaced run, but the connector call sequence's final response formatting failed after the job calls, so per-job results were not retained in this session record. No polling; no previous-SHA CI transferred. The exact SHA status remains pending/in progress until the run summaries conclude.

## Preserved engineering and safety gates

SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Session log and next-task prompt are committed in a follow-up docs-only commit. Re-fetch the final branch head, changed files and Blob SHAs; inspect exact-SHA Push/PR workflows and each Jobs endpoint once where a run exists. No polling. Record final commit SHA and exact CI outcome in the final response; do not transfer CI from commit A or the starting SHA.

## Final terminal closeout — Session 143 final documentation SHA

- Documentation commit e5225d46157474babbfdef8c8ff5a0fd1b110c18; parent a1902ab26af79370fb9be1509e1f2c26c37e225e; PR #3 branch only.
- Final branch re-fetch matched PR #3 head e5225d46157474babbfdef8c8ff5a0fd1b110c18. PR #3 remains Open/Draft/Unmerged, 2,528 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4 remains Open/Draft/Unmerged at e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. Main d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- All 11 refs were re-fetched; final heads match the Session 143 live-refresh list except PR #3/work branch, now e5225d46157474babbfdef8c8ff5a0fd1b110c18. Other ten refs unchanged.
- Re-fetched changed-file Blob SHAs at e5225d46157474babbfdef8c8ff5a0fd1b110c18: parser assurance 51a014863f02d5aa68c871b50d3e22ead0ea50a6; project state a039518c236211d00e4031b6f04dd839f95dc662; recursive improvement c76c3712f6583adf15ccaaeb7b47476ec0565b3a; dashboard 9e25e54ccb5c196333a43c675c89234acd3d7b9c; Session 143 log 489de4c994ef180658bd411c109840a5c6132c94; next prompt 09d0929c25dcd4d61650a1ae9e4615be7cd8bec1.
- Exact-SHA Push electronics-lab-ci run 49213140963: IN_PROGRESS; Jobs inspected once, 2/9 completed success (pwr-model-validation, qrr-runtime-probe), 7/9 in progress.
- Exact-SHA PR electronics-lab-ci run 49213147621: IN_PROGRESS; Jobs inspected once, 3/9 completed success (pwr-model-validation, qrr-runtime-probe, lian-regression), 6/9 in progress.
- Exact-SHA PR parser-prototype run 49213147423: COMPLETED/SUCCESS; Jobs inspected once, 1/1 success.
- Combined commit status contexts: 0. Exact SHA CI overall PENDING; no polling, no transfer from previous SHA. Do not claim all workflows passed.
- This final closeout append is itself a new documentation-only commit. Refresh the new SHA and inspect its exact-SHA Push/PR workflows and Jobs once each; do not transfer the e5225 results.