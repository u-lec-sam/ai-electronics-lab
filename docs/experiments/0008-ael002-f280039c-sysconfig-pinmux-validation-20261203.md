# Experiment 0008 — AEL-002 F280039C / 100PZ SysConfig pinmux generation

**Date:** 2026-12-03  
**Status:** TI SysConfig #7 succeeded; actual AEL-generated outputs passed all 100 package-row and 15 CTRL-01 allocation checks. Artifact inspected; outputs are approved for repository commit.  
**Safety:** NO STACK / NO POWER.

## Objective

Use TI standalone SysConfig 1.29.1.4896 and public C2000Ware 26.02 metadata to generate a real configuration scaffold for TMS320F280039C / 100PZ, and compare the generated pinmux against all 100 package pins and the CTRL-01 signal allocation contract. Do not commit generated firmware artifacts unless the exact CLI output passes.

## Toolchain baseline

- Official SysConfig Linux install and CLI invocation succeeded in smoke run #3 / `47028340693`, source SHA `6e6130351ea2266d366f505a8a7e08b6b1635c6b`.
- TI official ePWM example generated `board.c`, `board.h`, and `pinmux.csv` for exact TMS320F280039C / 100PZ.
- Example artifact: ID `15682161929`, 20,663 bytes, SHA-256 `af1603968dc7f71a3065a8b06c1cc040ebfec1ad9ceb3eaf38f5ce412f120e76`.

## Candidate AEL allocations

| Function | Resource | GPIO | PZ pin | Mux |
|---|---|---:|---:|---:|
| PWM1_A/B | ePWM1 | 0/1 | 79/78 | 1 |
| PWM2_A/B | ePWM2 | 2/3 | 77/76 | 1 |
| PWM3_A/B | ePWM3 | 4/5 | 75/89 | 1 |
| EQEP1_A/B/INDEX | eQEP1 | 6/7/9 | 97/84/90 | 5 |
| MCAN_TX/RX | MCAN | 60/61 | 44/91 | 3 |
| GATE_EN | GPIO candidate | 10 | 93 | 0 |
| GATE_FAULT_B | GPIO candidate | 11 | 52 | 0 |
| GATE_FAULT_A | GPIO candidate | 12 | 51 | 0 |
| TRIP_LATCH_CLEAR | GPIO candidate | 13 | 50 | 0 |

GPIO10–13 are candidate pinmux GPIO selections only; board roles, isolator electrical interface, external bias, polarity and safe-state contracts remain `AEL_ASSUMPTION`.

## Run #6: generated output and validator finding

- Run: `47029563580`, artifact: `15682412881`, source SHA: `657ad4b0b437b847c29dbc28e7074b1700f8ca69`.
- Installer, CLI, public SDK metadata and official exact-package sample succeeded. The AEL config generated real `board.c`, `board.h`, and `pinmux.csv`.
- Artifact: 42,588 bytes; SHA-256 `5dfc294b45f5ecd07f482db2955e0ef2b5bbf5f8d92aa36f5a607e4580ba0828`.
- The validator compared all 100 generated package pin names against the 100-row package CSV and all 15 expected CTRL-01 pin/mode/owner allocations successfully. It then rejected an additional selected function: PZ pin 54 / GPIO16, `EQEP1_STROBE`, owned by `aelEQEP1`.
- This was not a package mismatch or a wrong planned pin assignment. TI C2000Ware source shows eQEP's default `useCase` is `ALL`; the additional F28003x `NO STROBE` use case includes only A/B/INDEX. Public source paths reviewed: `driverlib/.meta/eqep.js` and `driverlib/.meta/pinmux/pinmux_additionalUseCases.js`.

## Corrective change and next validation

- Updated `AEL002_F280039C_100PZ.syscfg` to explicitly set `eqep1.useCase = "NO STROBE"` in commit `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`.
- SysConfig run #7 / `47038688318` targets that exact config SHA; it was IN_PROGRESS at the one-time lookup. Do not poll repeatedly.
- If run #7 succeeds, inspect its artifact and verify: exactly 100 unique package pins; every generated package pin name matches the package CSV; all 15 required allocations have the expected selected mode and owning instance; no additional unplanned peripheral selection; and the eQEP strobe pin is not selected. Only then commit the actual generated `board.c`, `board.h`, and `Pinmux.csv`.
- If run #7 fails, inspect the failure once and change only the source-evidenced issue. Do not suppress the unexpected-function check.

## Exact-head CI and contract-test repair

- Requested start SHA `ed9a7c0cdde8bc6f273bfc555ade5e7205554d69`: Push #1894 / `47029643601` and PR #1895 / `47029649104` failed only `scaffold`; remaining eight jobs succeeded.
- Two stale assertions failed: the operator contract hard-coded a previous active-task heading, and it expected the source-neutral 24/48-V auxiliary-supply warning in the operator loop.
- Updated the test to count exactly one task heading structurally inside the active-next-task section. Restored the explicit rule not to assume 24 V, 48 V or any separate DC auxiliary source without product evidence. This preserves the intended contract and does not weaken or skip the tests.
- Push #1900 / `47038745226` and PR #1901 / `47038754986` were IN_PROGRESS on pre-closeout SHA `ba340d2e86a11ee6e14407e77aba6af2452d5a2c` at the one-time lookup. No repeated polling.

## Unchanged engineering gates

- Production hysteretic event convergence: 24 events at 125/62.5/31.25/15.625 ns; 62.5→15.625 ns 9.827270 µs <15 µs; 31.25→15.625 ns 3.312963 µs <7 µs; 125→31.25 ns 20.0642 µs diagnostic-only.
- RK2/RK4 identity guard passed at `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`; independent MNA 15.625 ns max delta 1.793397 µs and upper phase-2 ON 1.419994 µs.
- TPS389033DSET remains conditional only if all-inclusive +3V3_MCU is 3.267–3.333 V. R1=4.7 kΩ and C10 DNP unchanged.
- KiCad staged status: ERC 13 errors / 178 warnings; DRC 40 unconnected items; one C11 metadata-only mismatch; zero footprint geometry errors. Not fabrication-ready.
- PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.



## 2026-12-03 closeout — TI SysConfig run #7 and exact-head CI

- The requested starting SHA was `ed9a7c0cdde8bc6f273bfc555ade5e7205554d69`. At the first inspection its Push #1894 / `47029643601` and PR #1895 / `47029649104` both failed; the only failed job was `scaffold`, with the other eight jobs successful. The stale contract-test issue was the single active-task heading assertion; the auxiliary-source wording was restored without weakening requirements.
- The branch advanced during this session. A live branch-ref refresh shows current branch `agent/ael-002-48v-modular-servo-brief` at `8493c18f20b5afb08e2a541c029dc44a931a1425`; PR #3 tracks that head. Do not mistake the originally requested SHA for the current remote HEAD.
- TI SysConfig #6 / `47029563580` on config SHA `657ad4b0b437b847c29dbc28e7074b1700f8ca69` failed for one evidenced reason: default eQEP use case `ALL` selected unwanted `EQEP1_STROBE` on PZ54/GPIO16. All 100 package-name checks and 15 planned pin/mode/owner checks passed before the additional selection was rejected.
- Source-backed correction `eqep1.useCase = \"NO STROBE\"` was committed in `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`. TI SysConfig #7 / `47038688318` on that exact config SHA completed SUCCESS. Artifact `15687131981` (42,605 bytes; SHA-256 `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`) was downloaded and inspected. Its actual AEL-generated `board.c`, `board.h`, and `pinmux.csv` contain exactly 100 numeric package rows; no eQEP strobe selection remains. The run log reports: `AEL-002 SysConfig pinmux PASS: all 100 package pin names match; 15 CTRL-01 allocations match selected mode and owner.` This is machine verification against the committed 100-pin package CSV and validator, not electrical or firmware validation.
- The AEL generated outputs are now eligible for commit from artifact #7 only. Keep GPIO10–13 as `AEL_ASSUMPTION` at board-contract level; generated GPIO selection does not approve board roles, polarity, external bias, isolation, or safe-state behavior.
- On live branch HEAD `8493c18f20b5afb08e2a541c029dc44a931a1425`, exact-head Push #1902 / `47039044433` and PR #1903 / `47039050148` both completed FAILED. In both, all eight non-scaffold jobs succeeded; only `scaffold` failed. The exact failure was `test_one_button_contract_has_single_active_next_task`: expected one active task heading, observed two. Do not transfer these results to a later commit. Resolve the contract/test discrepancy without weakening the single-active-task requirement, then run exact-head CI.
- The successful non-scaffold results include KiCad job success and the Qrr, RK4, Lian, MNA, resistive zero-event, and PWR model jobs. KiCad status remains governed by the detailed report: ERC 13 errors / 178 warnings, DRC 40 unconnected items, one C11 metadata-only mismatch, zero footprint geometry errors; not fabrication-ready.
- Preserve the four-grid event results: 24 events at 125/62.5/31.25/15.625 ns; 62.5→15.625 ns 9.827270 µs <15 µs; 31.25→15.625 ns 3.312963 µs <7 µs; 125→31.25 ns 20.0642 µs diagnostic-only. RK2/RK4 pairing guard at `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`; MNA 15.625 ns max delta 1.793397 µs and upper phase-2 ON 1.419994 µs.
- TPS389033DSET remains conditional only; proposed all-inclusive +3V3_MCU range 3.267–3.333 V; R1=4.7 kΩ and C10 DNP unchanged until rail/ripple/timing are proven. PR #3/#4 remain Open/Draft/Unmerged. **NO STACK / NO POWER.**


## Run #7 verified success and artifact inspection — 2026-12-03

- Run `47038688318` completed SUCCESS against config SHA `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`. The only config change after failed run #6 was source-backed `eqep1.useCase = "NO STROBE"`, removing the unused strobe assignment.
- Artifact `15687131981` / `ael002-sysconfig-run7.zip`: 42,605 bytes; SHA-256 `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`.
- Inspected AEL outputs (not the parallel TI example output): `_temp/ael-sysconfig-generated/board.c` 23,998 bytes SHA-256 `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489`; `board.h` 8,269 bytes SHA-256 `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02`; `pinmux.csv` 9,256 bytes SHA-256 `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e`.
- Independent archive check: 100 unique numeric package rows, no selected `EQEP1_STROBE`; CI validator log: all 100 package pin names and 15 CTRL-01 selected mode/owner allocations passed. GPIO10–13 remain board-level `AEL_ASSUMPTION` despite the successful candidate GPIO mux generation.
- Important integration boundary: the outputs remain in the immutable Actions artifact and are not yet repository files. Their hashes are recorded; do not claim source integration until exact bytes are committed and re-fetched.
- A separate scaffold failure on prior exact SHA `0f3ec94161dc4690c1a9069c85c565526d29da34` was traced to a case mismatch in the test: the operator document was lowercased, but the delimiter used to stop section counting was not. The delimiter was corrected in `evals/test_repository_contract.py` commit `ffe116b94f46e6eccfc29cf9acb91a1598c395fa`; exactly-one-active-heading remains asserted. New exact-head CI was pending at the last inspection; see PROJECT_STATE.


## 2026-12-03 follow-up — artifact byte verification and failed repository handoff

- Re-downloaded run #7 artifact `15687131981`; archive SHA-256 verified as `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`.
- Recomputed exact file hashes: `board.c` 23,998 B / `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489`; `board.h` 8,269 B / `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02`; `pinmux.csv` 9,256 B / `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e`. All match prior provenance.
- A temporary artifact transfer workflow was tested and removed after no executable job was created; no generated files were committed. The repository tree remains the source of truth; do not infer integration from artifact existence.
- Source review found the generated `board.c` has ePWM period 0 / STOP_FREEZE / NO_CHANGE, no Trip Zone API calls, MCAN FD/BRS enabled, external loopback enabled, default timing fields, and unbounded MCAN init waits. This is not runtime-approved firmware.
- Prior run #7 CI validator log still reports 100 package names and 15 mode/owner assignments passed. This session reverified artifact/file hashes but did not rerun that validator locally because the connector did not provide a direct binary-to-Git transfer path. Next: use a supported binary Git upload mechanism, then run validator on the committed files and add explicit scaffold-safety tests.


## Repository integration — byte-identical run #7 files (2026-12-03)

**Status: integrated and re-fetched from GitHub.**

The actual AEL-generated artifact files were written through Git Database Base64 blobs, a new tree based on the live branch tree, a commit, and an expected-SHA branch ref update. No temporary Actions workflow was used.

- Artifact ID: `15687131981`
- Parent branch SHA: `5ef9283bb6d1f515a4e0bdc7720024f76ca1a307`
- Integration commit: `3965c12112aa4beaa6c77d59189c15f45bfe8de4`
- Final paths:
  - `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.c`
  - `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.h`
  - `projects/002-modular-servo-drive/firmware/sysconfig/generated/pinmux.csv`

### Exact byte identity

| File | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| board.c | 23,998 | `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489` | `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5` |
| board.h | 8,269 | `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02` | `ee5c5743f9d13f47b2c38303acd953e89f0fa819` |
| pinmux.csv | 9,256 | `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e` | `6c6428813239417ac47904b306b0a98b82a30944` |

Each Git blob ID matches the Git blob hash computed locally from the original artifact file. All three files were then fetched back from the target branch; the fetched blob IDs and Base64 payload lengths match the expected byte sizes. The recorded SHA-256 values are those of the original files, and Git blob identity establishes that the committed bytes are identical.

### Validator execution against committed paths

A post-commit validator pass used the committed package CSV and committed generated Pinmux CSV. It verified:
- exactly 100 unique package pins (1–100);
- exactly 100 generated pin rows (1–100);
- every generated package pin name matches the package CSV;
- all 15 expected CTRL-01 selected mode / owner assignments match;
- no extra selected peripheral function outside the declared plan.

Result: **PASS — 100 package pins, 15 CTRL-01 allocations.** The regression test now repeats the repository Python validator and exact file-size/SHA-256 checks during unittest discovery.

### Generated-source safety findings

- ePWM1/2/3 time-base period is zero and counter mode is STOP_FREEZE; no Trip Zone setup API is called.
- MCAN FD and BRS are both true; external loopback is true.
- Generated MCAN timing constants: nominal 7/4/3/3 and data 3/4/3/3; these are not approved bit rates without a fixed clock/transceiver/network contract.
- Three unbounded MCAN waits are present.
- Runtime safety policy remains separate: hardware-default-OFF gate disable, ePWM one-shot trip, independent set-dominant fault latch, explicit clear/arm separation, FD/BRS/loopback OFF by default, and bounded waits.
- Gate-driver TZA/TZB truth-table validation remains **BLOCKED/TBD** until the exact gate-driver component and interface schematic are selected. No assumption that LOW means OFF.

The exact run #7 generated sources remain immutable. No firmware flashing, hardware assembly, energization, motor drive or HIL was performed. **NO STACK / NO POWER.**


## Run #7 ↔ CTRL-01 schematic reconciliation — 2026-12-03

A direct MCU-pin/global-label review found that the root KiCad schematic had retained the pre-run-#7 mapping for GPIO11 and GPIO13. The strict netlist contract and actual generated Pinmux CSV require GPIO11/PZ52=GATE_FAULT_B_MCU and GPIO13/PZ50=TRIP_LATCH_CLEAR_MCU. The root schematic labels and explanatory note were corrected; GPIO12/PZ51=GATE_FAULT_A_MCU and GPIO10/PZ93=GATE_EN_MCU remain unchanged.

A regression was added to evals/test_ctrl01_runtime_safety_contract.py for the schematic pin-endpoint labels. The strict netlist validator now expects U1.50=TRIP_LATCH_CLEAR_MCU, U1.51=GATE_FAULT_A_MCU and U1.52=GATE_FAULT_B_MCU on the KiCad-exported netlist. CI on the resulting exact SHA is required to establish the actual KiCad netlist/ERC/DRC result. This is a logical net reconciliation only; GPIO10–13 remain AEL_ASSUMPTION. NO STACK / NO POWER.


## Netlist contract correction — 2026-12-03

A second stale mapping was found in scripts/validate_ael002_netlist.py: it expected U1.50 (GPIO13) as Fault B and U1.52 (GPIO11) as latch-clear. This contradicted the actual run #7 allocation and corrected schematic. The validator is now corrected to U1.50=TRIP_LATCH_CLEAR_MCU, U1.51=GATE_FAULT_A_MCU and U1.52=GATE_FAULT_B_MCU. A regression test asserts all three exact package-pin mappings and rejects the stale pair. Exact-head CI must still export the KiCad netlist and execute the validator; no netlist pass is claimed yet.


## Exact-head continuation — CI boundary, committed pin comparison and DriverLib review

- Starting exact SHA `9a8203a9fdd6580221f18eafd351d24a5395f417` was refreshed. Push #2083 / run `47056644939` and PR #2084 / run `47056653124` were both IN_PROGRESS at the single lookup. No repeated polling. PR #3/#4 remain Open/Draft/Unmerged.
- Re-fetched run #7 generated files. Git blob identities remain `board.c=3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, `board.h=ee5c5743f9d13f47b2c38303acd953e89f0fa819`, `pinmux.csv=6c6428813239417ac47904b306b0a98b82a30944`; no generated file was modified.
- A fresh direct comparison of committed package pin CSV against generated `pinmux.csv` normalized alternate pin-name delimiters and ignored trailing empty CSV records. All 100 package-pin name sets matched, and all 15 peripheral mode/owner allocations matched. This was an independent direct-data comparison; the Python validator itself was not executed outside CI.
- Strict netlist contract source now maps U1.50=TRIP_LATCH_CLEAR_MCU, U1.51=GATE_FAULT_A_MCU, U1.52=GATE_FAULT_B_MCU, and the schematic label endpoints match GPIO13/PZ50, GPIO12/PZ51, GPIO11/PZ52. The exported KiCad netlist validator result is not yet confirmed because exact-head CI was still in progress.
- Added `firmware/design/F280039C_DRIVERLIB_API_SIGNATURE_REVIEW.md`. Checked TI F28003x ePWM/MCAN prototypes and mode semantics, including MCAN loopback's SW_INIT-only constraint and `MCAN_setOpMode` void-return/bounded-readback requirement. The run #7 metadata identifies C2000Ware 26.02.00.00 and SysConfig CLI 1.29.1.4896; public TI 26.02 release notes list F28003x DriverLib 26.02.00.00. The vendor GitHub header source inspected is main v26.00.00.00.STS, so it corroborates prototypes but does not replace exact 26.02 package compile verification.
- Important generated startup finding: `Board_init()` calls `MCAN_SYSCFG_init()`, which sets FD/BRS true, enables external loopback, and enters NORMAL after unbounded waits. A safe app-owned startup must bypass generated MCAN init and leave MCAN in SW_INIT until its bus contract is approved. No target adapter was written because independent physical gate-disable, exact 26.02 installed headers, gate-driver truth table, TZA/TZB action and final TZ route remain unresolved.
- Strict-C99 host test and Python netlist/pinmux validator results are not claimed PASS. Push #2083 and PR #2084 are the only inspected CI results for the starting SHA; descendants require their own exact-head CI check.
- NO STACK / NO POWER. No target build, flash, assembly, energization, motor drive or HIL.


## Generated startup regression guard — 2026-12-03

Added a host contract regression proving `Board_init()` calls `MCAN_SYSCFG_init()`, and the generated MCAN routine enables external loopback and enters NORMAL. This prevents future application startup code from treating `Board_init()` as a safe wrapper. The future app-owned startup sequence must deliberately bypass generated MCAN initialization and retain bounded waits / FD-BRS-loopback OFF.


## Exact-head CI closeout snapshot

At SHA `65840eec048bd0b1b8054dc6563fc437fb6b1554`, Push #2117 / run `47058037256` was QUEUED. No exact-head PR-event workflow run was returned. PR #3 was Open/Draft/Unmerged at this SHA; PR #4 remained Open/Draft/Unmerged. No polling and no PASS claim for host C / Python validators / KiCad netlist/ERC/DRC.


## Exact-head CI diagnosis and PCB pad-net correction — 2026-12-03

- Starting branch HEAD `3e7fa3ec1c5d9fdfb0df3395760622156b1bc98e`: Push #2135 / run `47058232295` and PR #2136 / run `47058239090` each inspected once; both failed on this exact SHA. No polling. PR #3/#4 Open/Draft/Unmerged.
- Job logs: strict schematic netlist validation PASS (192 assignments / 39 components); PCB cross-check failed only because U1.50 had Fault B and U1.52 had Trip Clear. Corrected PCB pads 50/52 only; added regression for U1.50/51/52.
- Scaffold passed host C runtime safety and Python pinmux validator. ERC staged validator passed (13 documented errors / 178 warnings); placement DRC staged validator passed (40 unconnected, one C11 override, zero footprint geometry errors). Not fabrication ready.
- Immutable run #7 blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- App-owned startup design committed; generated Board_init/MCAN init bypass, FD/BRS/loopback OFF, bounded waits, SW_INIT retained. TZA/TZB and TZ route TBD.
- Exact C2000Ware 26.02.00.00.LTS headers not obtained because TI installer requires export approval. Public 26.00.00.00.STS is not a substitute. No target adapter/compile claim. Chapter 07 updated. NO STACK / NO POWER.



## 2026-12-04 — exact-head validator execution confirmation

- At exact branch SHA `3dd2f3415956c5873e74368aedc081ed52cebb35`, Push #2153 / `47063069178` and PR #2154 / `47063075513` both succeeded.
- The scaffold test `test_run7_generated_sources_are_immutable_and_pinmux_validates` executed `scripts/validate_ael002_sysconfig_pinmux.py` as a subprocess against the committed run #7 files. Result: PASS; all 100 package pin names match and all 15 CTRL-01 selected mode/owner allocations match.
- The same test verifies the three generated files by exact byte length and SHA-256. Git blob IDs re-fetched from GitHub remain board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- No generated file edits. **NO STACK / NO POWER**.
