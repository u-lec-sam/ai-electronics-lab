# Session 144 — build interpreter and License-File path compatibility

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Write target: agent/ael-002-48v-modular-servo-brief
Starting live PR #3 HEAD: ca21632a378cb374ee5fd96d9a729ec8eb58c5cc

## Live refresh and prior record

Read `memory/SESSION_2026-12-14_LIVE_REFRESH_143.md` including its terminal closeout and `memory/NEXT_TASK_PROMPT_143.md` before work. The recorded Session 143 final SHA e5225d46157474babbfdef8c8ff5a0fd1b110c18 was stale by one docs-only commit; actual branch HEAD is ca21632a378cb374ee5fd96d9a729ec8eb58c5cc.

All 11 refs at refresh:
1. agent/ael-002-48v-modular-servo-brief — ca21632a378cb374ee5fd96d9a729ec8eb58c5cc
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

PR #3 Open/Draft/Unmerged, head ca21632a378cb374ee5fd96d9a729ec8eb58c5cc, 2,529 ahead / 6 behind main, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
PR #4 Open/Draft/Unmerged, head e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind main, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
Main d273b9be56a63566d9a2f684760cdd34ed0b7da2.

Active docs at starting HEAD: parser assurance 51a014863f02d5aa68c871b50d3e22ead0ea50a6; project state a039518c236211d00e4031b6f04dd839f95dc662; recursive improvement c76c3712f6583adf15ccaaeb7b47476ec0565b3a; dashboard 9e25e54ccb5c196333a43c675c89234acd3d7b9c; Session 143 log 211f6b544229d28935f45b5ddcf12045cb782333; next prompt 143 09d0929c25dcd4d61650a1ae9e4615be7cd8bec1.

## Exact-SHA CI at starting HEAD

At ca21632a378cb374ee5fd96d9a729ec8eb58c5cc:
- Push electronics-lab-ci run 49213261895 completed SUCCESS; Jobs inspected once, 9/9 success.
- PR parser-prototype run 49213269754 completed SUCCESS; Jobs inspected once, 1/1 success.
- PR electronics-lab-ci run 49213269757 completed SUCCESS; Jobs inspected once, 9/9 success.
- Combined commit status contexts: 0. Exact SHA's surfaced workflows all pass; no additional status contexts were returned.

## Source-only review

### Interpreter and build frontend

py-tree-sitter v0.27.0 pyproject.toml blob 6d84d21363c3ec0bbf988f57779cd26b75e68205 declares `requires-python = ">=3.11"`, `build-system.requires = ["setuptools>=43"]`, backend `setuptools.build_meta`, and cibuildwheel `build-frontend = "build"`.

Setuptools v77.0.3 pyproject.toml blob b5e17f874a5c4af323c165e1441a95b786626e25 declares Python >=3.9. v84.2.1 pyproject.toml blob 47205e314df311e707c1a31ce2eed0fd2edee5f8 declares Python >=3.10. Both therefore support every Python interpreter in the py-tree-sitter >=3.11 range. Both `compat/py310.py` files use stdlib tomllib on Python >=3.11 and tomli on older supported versions.

Conclusion: interpreter floor does not block setuptools>=77.0.3. Under ordinary isolated PEP 517 resolution, frontend installs requirements from build-system.requires; a frontend does not independently select an older backend if it honors that requirement. Non-isolated builds or externally preinstalled backends are caller-managed exceptions. Keep isolation or assert backend version in non-isolated workflows. A separate build constraints policy is not needed to enforce the minimum feature floor; it is optional for exact reproducibility (e.g. 84.2.1 pin). The checked config identifies `build` frontend but does not prove exact frontend version or CI invocation.

### License path behavior

Both v77.0.3 and v84.2.1:
- map project.license-files to metadata.license_files and resolve relative to project root/current project directory;
- use root defaults only if no explicit license_files and no legacy license_file are supplied; explicit list replaces defaults;
- recursively glob each pattern, sort results, normalize separators to `/`, ignore backup suffix `~`, keep regular files, deduplicate in first-seen order;
- reject absolute patterns; patterns with `..` or invalid characters issue deprecation warnings and can be enforced with SETUPTOOLS_ENFORCE_DEPRECATION;
- apply `_safe_license_file` (normpath + forward slashes; `../` collapses to basename) to metadata License-File fields and wheel copy destination;
- copy resolved paths below `.dist-info/licenses/`.

Candidate paths are relative and have no `..`; root LICENSE must remain explicit because defaults are replaced. Explicit missing paths invoke enforce_match warning. v77.0.3 warning due date is 2026-03-20 (past); v84.2.1 warning due date is 2027-02-18 (future). The warning emitter only raises overdue warnings when SETUPTOOLS_ENFORCE_DEPRECATION is enabled; otherwise it warns. Do not treat this as actual archive validation.

### Source blob inventory

py-tree-sitter v0.27.0: pyproject.toml 6d84d21363c3ec0bbf988f57779cd26b75e68205; setup.py 4569f6b6326e2bcd902f50e8ea5f8439f05fd368; MANIFEST.in 15f6e744ec2293513f5ba3863556ad2f372baa3f.

setuptools v77.0.3: pyproject.toml b5e17f874a5c4af323c165e1441a95b786626e25; dist.py 8f00cf0189ea1dbd27a74119a1cd6c7c63f0fcc1; config/pyprojecttoml.py fd6c5968c820435a0a8a82ecfacbe94abd7e8d3d; config/_apply_pyprojecttoml.py f6fd1e3d1e7be6ae5851556311e45f53568aa335; _core_metadata.py a52d5cf755cdd6a502e752c2f7a3afa3b25897d5; command/bdist_wheel.py 1e3f637bcc31e6b49f2f9415934f553e9cf55c4a; glob.py 1dfff2cd50ff87b8cef9d936f1fc9d4a2478b136; compat/py310.py b3912f8e02a57a5b9ba738673a21a596e94c1122; warnings.py 96467787c237846bfbacf2d44eb833be0a88b633.

setuptools v84.2.1: pyproject.toml 47205e314df311e707c1a31ce2eed0fd2edee5f8; dist.py a9eda67e54f3d72004778e8bce623a11c33f964c; config/pyprojecttoml.py 8b62227b90cedfe346999a49d4db26aa4723919d; config/_apply_pyprojecttoml.py 286ed43cb8f5207f12eca4eec6315e3a8c08c11a; _core_metadata.py a52d5cf755cdd6a502e752c2f7a3afa3b25897d5; command/bdist_wheel.py 298fc40dbdcbbde8d776a132766eaef8eb58b813; glob.py c8b53d4f3b30d1486f1572709d324e3fcec0f192; compat/py310.py 58a4d9f36606d3be8c288418568b0f2e1ef8bcf2; warnings.py e677460a8482b7e944ecfe9cb19402f21339bcc4.

### Status and restrictions

Source-only review GO. No package/archive/wheel/executable downloads, installation, builds, tests, dependency changes, production packaging changes, validator/test modifications or corpus work. No archive members, PKG-INFO, METADATA or RECORD generated/observed. Five candidate paths remain candidate-only. Artifact claims NOT OBSERVED. Binding/core SPDX HOLD. No claim about actual CI frontend version or host environment.

Preserve engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

Documentation-only Session 144 updates are committed to PR #3 only. Final closeout must re-fetch branch head, all six changed files and Blob SHAs, PR #3/#4, main, all 11 refs, and exact-SHA Push/PR workflows. Inspect each surfaced Jobs endpoint once; no polling and no CI transfer.

## Final terminal closeout — Session 144

- Documentation commit before closeout: 2cb2b41b798b1e6874ea4968def1396a8757a4d4; parent ca21632a378cb374ee5fd96d9a729ec8eb58c5cc; tree bb40f321cd73d1ad4824da4a32b1d67963a7831b. PR #3 branch only.
- Final branch was re-fetched and matched PR #3 head 2cb2b41b798b1e6874ea4968def1396a8757a4d4. PR #3 Open/Draft/Unmerged, 2,530 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4 Open/Draft/Unmerged at e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f. Main d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- All 11 refs re-fetched. Work branch is now 2cb2b41b798b1e6874ea4968def1396a8757a4d4; the other ten refs remain: dc72d8c1d3f626fb28b303845f7c8e6355bc22f1; 0c50c282c03764f99cd58bf3c2481e846b3f221a; 9ace4635a2d06342aae4f9f231ecd66034dc73c4; 0dd9c49f46c0244023503c7f8b80c5c7482904b9; d31dccc67241b75c342a78262ec01ecf9b7d3584; 72c7e217c896f919fbdaca9e10bdfae1e4e8acad; e24134876728467a15a8d512511eb3c2ee1813e5; 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d; ec2845ae7623f53ddba8d70fa2d138dda625c9e2; d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- Re-fetched active Blob SHAs at 2cb2b41b798b1e6874ea4968def1396a8757a4d4: parser assurance 6cc1de98f6a093b1be9f3a015dcd9c0077320918; project state 0b16223bfa73ddce5897620c51b6589740564f15; recursive improvement 583885181f254946b6870a48f54328cb1cc6c6a4; dashboard 420e5b508fa6e35c63a39a50d4aef8a41d098818; Session 144 log 4ea6ea97a06b734d0c49b4cdc1df62c165760bd4; next prompt 144 396074373b36cad0f18c24b391503c0f278851b2.
- Exact-SHA Push electronics-lab-ci run 49215912201: IN_PROGRESS at one-time lookup; Jobs inspected once: 5/9 completed SUCCESS (qrr-runtime-probe, rk4-crosscheck-probe, kicad, pwr-model-validation, lian-regression), 4/9 IN_PROGRESS (resistive-zero-event-probe, scaffold, post-qrr-test-slice, resistive-zero-event-mna-compare).
- Exact-SHA PR electronics-lab-ci run 49215918269: IN_PROGRESS; Jobs inspected once: 3/9 completed SUCCESS (qrr-runtime-probe, pwr-model-validation, kicad), 6/9 IN_PROGRESS (post-qrr-test-slice, scaffold, resistive-zero-event-probe, rk4-crosscheck-probe, resistive-zero-event-mna-compare, lian-regression).
- Exact-SHA PR parser-prototype run 49215918279: COMPLETED/SUCCESS; Jobs inspected once, 1/1 success.
- Combined commit status contexts: 0. Overall CI at 2cb2b41b798b1e6874ea4968def1396a8757a4d4 remains PENDING. No polling; no CI transferred from prior SHA. Jobs were inspected once each.
- This terminal closeout is a further docs-only commit; final exact-SHA CI must be inspected on its resulting new HEAD, without polling.