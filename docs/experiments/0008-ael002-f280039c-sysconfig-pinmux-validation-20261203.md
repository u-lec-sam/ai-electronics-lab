# Experiment 0008 — AEL-002 F280039C / 100PZ SysConfig pinmux generation

**Date:** 2026-12-03  
**Status:** Real AEL CLI generation succeeded; first generated-pinmux validation exposed an unwanted default eQEP strobe allocation. Explicit NO STROBE candidate correction committed; second generation is pending.  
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
