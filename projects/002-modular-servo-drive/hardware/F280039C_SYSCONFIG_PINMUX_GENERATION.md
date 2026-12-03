# AEL-002 CTRL-01 — F280039C / 100PZ SysConfig pin-mux generation

**Status:** TI SysConfig CLI generation and the AEL 100-pin / 15-allocation validator passed in run #7. The generated files are preserved in the immutable workflow artifact; they have not yet been committed as repository source files. Not a firmware release.

## Target and official toolchain

- Device: TI TMS320F280039C
- Package: 100-pin PZ
- SysConfig: standalone 1.29.1.4896
- C2000Ware: 26.02.00.00 public SDK metadata
- Official target example smoke: `driverlib/f28003x/examples/epwm/epwm_ex2_updown_aq.syscfg`, generated successfully in workflow run #3 / `47028340693`.

The official smoke proves the Linux installer, CLI, SDK metadata and F280039C/100PZ generation route. It generated a real `board.c`, `board.h` and `pinmux.csv` artifact. It does not validate AEL-specific assignments.

## AEL candidate allocations

| Function | SysConfig resource | GPIO | 100PZ pin | Mux | CTRL-01 contract |
|---|---|---:|---:|---:|---|
| PWM1_A / PWM1_B | ePWM1 | 0 / 1 | 79 / 78 | 1 | PWM1_A/B |
| PWM2_A / PWM2_B | ePWM2 | 2 / 3 | 77 / 76 | 1 | PWM2_A/B |
| PWM3_A / PWM3_B | ePWM3 | 4 / 5 | 75 / 89 | 1 | PWM3_A/B |
| Encoder A / B / INDEX | eQEP1 | 6 / 7 / 9 | 97 / 84 / 90 | 5 | EQEP1_A/B/INDEX |
| MCAN TX / RX | MCANA | 60 / 61 | 44 / 91 | 3 | MCAN_TX/RX |
| Gate enable | GPIO | 10 | 93 | 0 | GATE_EN_MCU; candidate output default low |
| Gate fault B | GPIO | 11 | 52 | 0 | GATE_FAULT_B_MCU; candidate input |
| Gate fault A | GPIO | 12 | 51 | 0 | GATE_FAULT_A_MCU; candidate input |
| Trip latch clear | GPIO | 13 | 50 | 0 | TRIP_LATCH_CLEAR_MCU; candidate output default low |

All mappings above are candidates until generated Pinmux CSV comparison succeeds. GPIO10–13 board roles remain `AEL_ASSUMPTION`; the SysConfig file only requests their current candidate GPIO0 selections. Pull resistors are not forced because isolator output type, external bias, fault polarity and power-up contract are not finalized.

## Validation gate

`scripts/validate_ael002_sysconfig_pinmux.py` is run after the actual TI CLI generation. It:

1. Skips the first one-cell title preamble in TI's generated Pinmux CSV.
2. Requires exactly 100 unique numeric package rows (pins 1–100) in both the AEL package CSV and generated Pinmux CSV.
3. Compares every generated package pin name against the corresponding package CSV signal token set.
4. Verifies all 15 assigned functions against expected package pin, selected mode and owning SysConfig module.
5. Rejects unexpected selected peripheral functions on any other pin.

Only after the workflow succeeds and the artifact is inspected may generated `board.c`, `board.h` and `Pinmux.csv` be committed. The .syscfg's PWM timebase, MCAN timing/FD/BRS, external transceiver, encoder interface voltage and final GPIO electrical behavior are not approved product settings. Generated source is a configuration scaffold, not flash-ready firmware.

## Safety and unresolved contracts

- NO STACK / NO POWER. No physical board assembly, energization, motor drive or HIL.
- GPIO10–13 stay `AEL_ASSUMPTION` pending pinmux output plus board-level electrical review.
- MCAN transceiver, termination, isolation, bit rates and connector remain TBD.
- eQEP encoder supply/interface, differential receiver and cable contract remain TBD.
- PWM rate/deadtime/fault shutdown and gate-driver electrical interface remain TBD.
- Reset supervisor remains conditional: TPS389033DSET only if +3V3_MCU all-inclusive range is guaranteed 3.267–3.333 V; current R1=4.7 kΩ and C10 DNP remain unchanged.


## AEL SysConfig correction — 2026-12-03

- TI SysConfig run #4 / `47029222418` on SHA `de112bc11ad29c53059aeb3b87c3803fc7949854` completed FAILED in AEL config generation. Official installer, C2000Ware metadata and TI official ePWM sample generation all succeeded. The AEL script then rejected `mcan1.mcan.$assign = "MCANA"`: the F28003x SysConfig module exposes valid instance options `Any` and `MCAN`, not `MCANA`. This is a source-evidenced module selection error; it is corrected to `MCAN` in commit `657ad4b0b437b847c29dbc28e7074b1700f8ca69`.
- The Pinmux CSV parser preamble fix is in `c939d0241f49a557dc121fb993b37ab91b82f0a2`; run #4 was started before that fix and stopped at the MCAN instance assignment, so it did not validate the corrected parser. The official run #3 artifact independently confirms TI CSV format: one title preamble line, followed by 100 unique package rows.
- SysConfig smoke run #5 / `47029490388` was queued on prior SHA `8c6292b97b3dea60991820d49292dda01a7b7017` at one-time inspection. That SHA still contained the invalid `MCANA` value; do not transfer its result to the corrected config. The config correction changes a path covered by the workflow trigger and should produce a new smoke run; inspect that run once, no polling.
- Current branch HEAD before this documentation update: `657ad4b0b437b847c29dbc28e7074b1700f8ca69`. Exact-head CI for this SHA has not been inspected. No AEL-specific generated outputs have passed validation or been committed.
- All prior engineering gates remain: four-grid production convergence values unchanged; TPS389033DSET conditional only, 3V3 ±1% proposed, R1=4.7 kΩ/C10 DNP unchanged; KiCad ERC 13/178, DRC 40 unconnected items and one C11 metadata-only mismatch, no fabrication-ready claim. GPIO10–13 remain AEL_ASSUMPTION. PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.


## Session closeout — 2026-12-03; AEL SysConfig run #6 and exact-head CI

- Requested starting SHA `ed9a7c0cdde8bc6f273bfc555ade5e7205554d69` was confirmed as branch HEAD at start. Exact-head Push #1894 / run `47029643601` and PR #1895 / run `47029649104` both completed FAILED; in both, only `scaffold` failed and the other eight jobs succeeded. The failures were two stale repository-contract assertions: the operator-loop test hard-coded the old event-convergence heading instead of checking that the current active-task section contains exactly one task, and the recursive-improvement contract expected the phrase `Do not assume 24 V, 48 V` in the operator loop after that design constraint had been dropped from the current canonical section.
- Corrected `evals/test_repository_contract.py` to structurally locate the `## 활성 다음 작업` section and assert exactly one `###` task heading before `## Canonical continuation prompt`. Restored an explicit source-neutral auxiliary-power rule in `docs/ONE_BUTTON_OPERATOR_LOOP.md`: do not assume 24 V, 48 V or any separate DC auxiliary source without product evidence. These are contract-test repairs, not test suppression.
- TI SysConfig run #6 / `47029563580`, source SHA `657ad4b0b437b847c29dbc28e7074b1700f8ca69`, failed only in the AEL validation step after the official installer, SDK dependencies, official target example, and AEL CLI code generation all succeeded. The actual AEL artifact `15682412881` (42,588 bytes; SHA-256 `5dfc294b45f5ecd07f482db2955e0ef2b5bbf5f8d92aa36f5a607e4580ba0828`) was downloaded and inspected. It contains real AEL-generated `board.c`, `board.h`, and `pinmux.csv`.
- The validator passed the 100-row package-name comparison and all 15 expected CTRL-01 pin/mode/owner checks, then correctly rejected one unplanned extra assignment: PZ pin 54 / GPIO16 was selected as `EQEP1_STROBE` and owned by `aelEQEP1`. The TI public C2000Ware source `driverlib/.meta/eqep.js` sets eQEP pinmux use case default to `ALL`; public `pinmux_additionalUseCases.js` defines `NO STROBE` for F28003x with exactly A/B/INDEX interfaces. Therefore the candidate config now explicitly sets `eqep1.useCase = "NO STROBE"`, committed in `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`. This is source-backed removal of the unused strobe pin, not a pin remap.
- SysConfig run #7 / `47038688318` targets that corrected config SHA `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`; it was IN_PROGRESS at the one-time inspection. Do not repeatedly poll. If it succeeds, inspect artifact and re-run all 100-row / 15-allocation comparisons, then commit only real CLI-generated AEL `board.c`, `board.h`, and `Pinmux.csv`. If it fails, inspect once and fix only demonstrated issues.
- The current branch HEAD before this documentation closeout is `ba340d2e86a11ee6e14407e77aba6af2452d5a2c`. Its Push #1900 / `47038745226` and PR #1901 / `47038754986` were IN_PROGRESS at the one-time lookup; no repeated polling. These runs are downstream of the stale-test fixes but predate this closeout commit; do not transfer their outcomes to a later SHA.
- GPIO10–13 remain `AEL_ASSUMPTION` at board-contract level even if their candidate GPIO selections pass generated pinmux checks. Their external bias, isolator interface, polarity, safe startup behavior and hardware truth table remain unapproved. No PWM frequency/deadtime, MCAN bit timing/transceiver, encoder electrical interface or production firmware behavior is finalized.
- Preserve verified production event values: 24 events at 125/62.5/31.25/15.625 ns; 62.5→15.625 ns 9.827270 µs <15 µs; 31.25→15.625 ns 3.312963 µs <7 µs; legacy 125→31.25 ns 20.0642 µs diagnostic-only. RK2/RK4 pairing guard passed at `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`; MNA 15.625 ns max delta 1.793397 µs and upper phase-2 ON 1.419994 µs.
- TPS389033DSET remains conditional only on all-inclusive +3V3_MCU 3.267–3.333 V; R1=4.7 kΩ and C10 DNP remain unchanged. KiCad baseline remains ERC 13 errors / 178 warnings, DRC 40 unconnected items, one C11 metadata-only mismatch and zero footprint geometry errors. No fabrication-ready claim.
- PR #3/#4 remain Open/Draft/Unmerged. NO STACK / NO POWER.


## Verified generation result — 2026-12-03, run #7

- Workflow run: `47038688318` (TI SysConfig workflow #7), corrected config commit `10778f5a7fe685c6bc84b482ae5ca0a9020f13c0`; conclusion SUCCESS.
- Artifact: `15687131981`, `ael002-sysconfig-run7.zip`, 42,605 bytes, SHA-256 `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`.
- Inspected AEL-specific outputs under `_temp/ael-sysconfig-generated/`: `board.c` (23,998 bytes; SHA-256 `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489`), `board.h` (8,269 bytes; SHA-256 `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02`), and `pinmux.csv` (9,256 bytes; SHA-256 `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e`). These are distinct from the official TI example output under `_temp/sysconfig-generated/`.
- Independent archive inspection confirmed exactly 100 unique numeric package rows (pins 1–100) and zero selected `EQEP1_STROBE` assignments. CI's validator reports all 100 package pin names and all 15 CTRL-01 mode/owner assignments match.
- Scope: this verifies generation and package pinmux mapping only. It does not approve electrical characteristics, external circuitry, PWM timing, MCAN bit timing, encoder electrical interface, GPIO10–13 board roles, firmware safety behavior, or hardware readiness. **NO STACK / NO POWER.**
- Repository integration status: the immutable artifact and per-file hashes are recorded here, but the three generated source files are not yet present in the repository tree. Do not describe them as committed until their exact bytes are added and re-fetched from GitHub.

## Repository contract test correction — 2026-12-03

- Exact-head PR CI run `47044836293` on `0f3ec94161dc4690c1a9069c85c565526d29da34` failed only in `scaffold`; the other eight jobs succeeded.
- The test lowercases the entire operator-loop document, then attempted to split on the mixed-case delimiter `## Canonical continuation prompt`. That split could never match the lowercased document, so the active-task count incorrectly included headings later in the file. Corrected the delimiter to `## canonical continuation prompt` in commit `ffe116b94f46e6eccfc29cf9acb91a1598c395fa`. The assertion still requires exactly one active task heading; no requirement was weakened.


## Run #7 generated-code review and integration status — 2026-12-03

Artifact `15687131981` was re-downloaded during this session. ZIP SHA-256: `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`. The AEL-specific outputs match all prior byte-level records: `board.c` 23,998 bytes / `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489`; `board.h` 8,269 bytes / `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02`; `pinmux.csv` 9,256 bytes / `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e`.

A direct binary artifact-to-Git blob transfer is not exposed by the available GitHub file actions. A temporary Actions-based transfer was attempted and then fully removed: the first run `47047448580` completed failure with no jobs; a retry trigger produced no workflow run. Temporary workflow and trigger files were removed from both the feature branch and main. No temporary workflow remains. The three generated files are **still not committed**; do not mark integration complete.

The artifact itself was reviewed beyond the pinmux table. `board.c` has ePWM period 0, STOP_FREEZE and NO_CHANGE action-qualifier defaults; it has no Trip Zone setup calls. It sets MCAN FD/BRS true, uses generated nominal/data timing numbers, enables external loopback, and has unbounded waits around MCAN initialization. These are not approved product/firmware settings. Treat the file as generator output evidence only; before runtime integration, a separate reviewed layer must configure safe ePWM trip behavior, selected MCAN clock/rates/transceiver and bounded fault handling. GPIO10–13 remain board-level AEL_ASSUMPTION.

The 100-pin / 15-allocation validator was not rerun in this session because the generated CSV could not be transferred into the repository/validator execution environment through the available binary file actions. Run #7 CI's prior validator log remains the authoritative 100/15 pass; the new archive/file hash checks were independently repeated locally. Next integration attempt must use a supported binary Git upload path or an authorized Actions workflow already installed on the default branch. No fabrication or runtime approval is implied.


## Run #7 source files committed — 2026-12-03

Artifact `15687131981` is no longer artifact-only. The exact AEL-generated outputs are committed at:

- `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.c`
- `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.h`
- `projects/002-modular-servo-drive/firmware/sysconfig/generated/pinmux.csv`

Integration commit: `3965c12112aa4beaa6c77d59189c15f45bfe8de4`.

| File | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| board.c | 23,998 | `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489` | `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5` |
| board.h | 8,269 | `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02` | `ee5c5743f9d13f47b2c38303acd953e89f0fa819` |
| pinmux.csv | 9,256 | `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e` | `6c6428813239417ac47904b306b0a98b82a30944` |

All files were fetched back from the live branch. Git blob IDs match the Git object IDs computed from the original artifact files. A committed-path validator pass confirmed all 100 package pin names and all 15 CTRL-01 mode/owner assignments.

### Runtime integration remains separate

The generated `board.c` is immutable and is not release-ready runtime firmware:
- ePWM period 0 / STOP_FREEZE; no Trip Zone setup calls.
- MCAN FD=true, BRS=true, external loopback=true.
- MCAN nominal timing 7/4/3/3 and data timing 3/4/3/3; no approved rate until the clock, transceiver and network are fixed.
- Three unbounded MCAN waits.

Use a separately reviewed runtime layer to force hardware-default-OFF gate disable, establish ePWM one-shot trips, maintain independent fault latch, disable FD/BRS/loopback by default, and bound every wait. The actual gate-driver TZA/TZB truth table remains TBD until the selected gate-driver part and schematic are frozen. **NO STACK / NO POWER.**
