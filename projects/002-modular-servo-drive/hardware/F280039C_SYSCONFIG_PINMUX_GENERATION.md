# AEL-002 CTRL-01 — F280039C / 100PZ SysConfig pin-mux generation

**Status:** AEL project-specific SysConfig candidate committed; exact CLI generation and full 100-pin comparison are pending the dedicated smoke workflow. Not a firmware release.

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
