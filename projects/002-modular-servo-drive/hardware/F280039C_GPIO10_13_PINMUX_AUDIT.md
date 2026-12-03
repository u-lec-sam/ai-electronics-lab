# F280039C / 100-PZ GPIO10–GPIO13 pin-mux audit

**Device:** TMS320F280039C, 100-pin PZ  
**Source:** TI SPRSP61C Rev.C, §5.4.1, Table 5-6 (GPIO mux table), plus §5.1 Figure 5-1 package pin map  
**Status:** Datasheet pin/package facts verified; selected board functions remain `AEL_ASSUMPTION` pending generated SysConfig output for F280039C / 100PZ.

## 1. Package pin and mux facts

| GPIO | 100-PZ package pin | GPIO function mux positions | Relevant alternate functions (mux position) |
|---|---:|---|---|
| GPIO10 | 93 | 0, 4, 8, 12 | ePWM6_A (1), ADCSOCB0 (3), eQEP1_A (5), SCIB_TX (6) |
| GPIO11 | 52 | 0, 4, 8, 12 | ePWM6_B (1), OUTPUTXBAR7 (3), eQEP1_B (5), SCIB_RX (6) |
| GPIO12 | 51 | 0, 4, 8, 12 | ePWM7_A (1), MCAN_RX (3), eQEP1_STROBE (5), SCIB_TX (6) |
| GPIO13 | 50 | 0, 4, 8, 12 | ePWM7_B (1), MCAN_TX (3), eQEP1_INDEX (5), SCIB_RX (6) |

The table establishes package pin numbers and available mux alternatives only. It does not prove the board's final allocation or SysConfig-generated configuration.

## 2. Current schematic candidate allocation

| GPIO | PZ pin | Current CTRL-01 net | Intended direction | Current decision |
|---|---:|---|---|---|
| GPIO10 | 93 | GATE_EN_MCU | Output | AEL_ASSUMPTION |
| GPIO11 | 52 | GATE_FAULT_B_MCU | Input | AEL_ASSUMPTION |
| GPIO12 | 51 | GATE_FAULT_A_MCU | Input | AEL_ASSUMPTION |
| GPIO13 | 50 | TRIP_LATCH_CLEAR_MCU | Output | AEL_ASSUMPTION |

All four are proposed as GPIO mux 0. The external gate interface polarity, isolator output default state, input pulls, boot/reset behavior and trip-latch semantics must be confirmed before treating these as selected. Do not move any signal to an alternate peripheral function merely because the mux exists.

## 3. Verification boundary

Verified from the official datasheet:
- GPIO10–GPIO13 are present on the 100-PZ package at pins 93, 52, 51 and 50.
- Their GPIO and listed alternate-function mux positions are as shown above.

Not verified:
- Actual selected part/package in a generated SysConfig project.
- Generated `.syscfg`, `pin_map.h`, DriverLib `GPIO_setPinConfig()` constants, direction, pad configuration and qualification.
- Pin conflict analysis against the full project, including boot straps, JTAG/cJTAG, ePWM, eQEP, MCAN and board-level fault routing.

The pinned target remains TMS320F280039C / F28003x_100PZ and C2000Ware 26.02.00.00.LTS. No SysConfig installer/export was obtained and no target build is claimed. Keep GPIO10–13 as `AEL_ASSUMPTION` until the generated output is committed and compared against this audit.

## 4. Official source

TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev.C:
- §5.1 Figure 5-1, 100-pin PZ pin assignment (GPIO10=93, GPIO11=52, GPIO12=51, GPIO13=50).
- §5.4.1 Table 5-6, GPIO mux functions and positions (GPIO10–GPIO13 groups).
- https://www.ti.com/lit/ds/symlink/tms320f280039.pdf

**Disposition:** datasheet facts verified; mux selection remains provisional. NO STACK / NO POWER.


## 2026-12-03 package CSV allocation guard

`scripts/validate_f280039c_100pz_pinmap.py` checks all 100 package rows for unique contiguous pin numbering and asserts each CTRL-01 package-pin assignment against the CSV: power/reference, XRSn/VREGENZ, JTAG, six PWM outputs, three eQEP1 inputs, MCAN TX/RX and five ADC channels. It also asserts GPIO10–13 notes retain `AEL_ASSUMPTION`. The script is part of the scaffold CI. This verifies allocation-to-CSV consistency only; it does not claim exact SysConfig output.


## SysConfig Linux smoke attempt — 2026-12-03

- The dedicated Linux workflow successfully discovered TI's official 1.29.1.4896 download link, downloaded the 173,744,941-byte installer, installed it unattended, located `dist/cli.js`, and printed the real CLI help. The public C2000Ware 26.02.00.00 metadata and official sample were also fetched.
- Exact embedded target arguments were present in TI's sample: `--device TMS320F280039C --package 100PZ --context system`.
- First generation attempt failed for a specific environment setup issue, not because the TI installer or package target was rejected: sparse checkout included only `.metadata` and `driverlib/f28003x`, omitting required SysConfig components such as `driverlib/PeripheralComponents.js`, `driverlib/epwm.js`, `utilities/clb_tool/.../CLBToolComponents.js`, and `libraries/C2000WARELibraryComponents.js`. CLI then reported `No such resource: /driverlib/clb.js`.
- Corrected the workflow to sparse-checkout the required `.metadata`, `boards`, `driverlib`, `libraries`, `utilities`, and `kernel` trees and added explicit component-presence checks. The corrected workflow rerun is not yet inspected. No AEL .syscfg, board.c, board.h or pinmux.csv is claimed or committed.
- This probe is still only an official example smoke test; a successful run must be followed by a project-specific configuration and machine comparison of every selected pin allocation against the 100PZ CSV before GPIO10–13 can leave AEL_ASSUMPTION.

## 2026-12-03 Rev.C table correction and selected CTRL-01 mux review

The prior note incorrectly labeled the GPIO mux source as Table 5-1. In SPRSP61C Rev.C it is **§5.4.1 / Table 5-6**. Table 5-6 confirms the current candidate allocations below (all are mux positions, not GPIO numbers): ePWM1A/B = GPIO0/1 mux1; ePWM2A/B = GPIO2/3 mux1; ePWM3A/B = GPIO4/5 mux1; eQEP1 A/B/INDEX = GPIO6/7/9 mux5; MCAN_TX/RX = GPIO60/61 mux3. Package pins are GPIO6=97, GPIO7=84, GPIO9=90, GPIO60=44, GPIO61=91 in 100PZ. These assignments are now recorded in the CSV notes and enforced by the package-allocation validator. GPIO10–13 are documented as GPIO mux0 candidate allocations but remain `AEL_ASSUMPTION` until SysConfig output confirms the complete configuration.
