# AEL-002 staged ERC open-item register

**Checkpoint:** hierarchical root ERC on the CTRL-01/02/03 native schematic.  
**Status:** staged acceptance only; not a clean ERC and not a fabrication release.

## Allowed open ERC errors

The exact-head KiCad 9.0.8 run reported these ten unresolved source/power pins. The list is evidence-bounded and must not be broadened without a design reason.

| Ref / pin | Signal / domain | Why it remains open | Closure evidence |
|---|---|---|---|
| U1.17 | TEMP_SENSE_ADC_MCU | External temperature sensor/interface source not selected | Sensor topology, connector contract and source impedance review |
| U201.2 | GND1 / GND_MCU | MCU-side ground source is not represented as an explicit power-output source | Approved MCU power-entry and ground-source contract |
| U201.9 | GND2 / GND_GATE_ISO_TBD | Isolated-side return source not designed | Approved isolated power tree and return contract |
| U201.16 | VCC2 / +3V3_GATE_ISO_TBD | Isolated-side supply not designed | Approved isolated DC/DC source and power tree |
| U201.11 | IND / GATE_FAULT_A_ISO | Gate-driver fault output is external to this capture | Exact gate-driver MPN, fault polarity/timing and connector contract |
| U202.11 | IND / GATE_FAULT_B_ISO | Gate-driver fault output is external to this capture | Exact gate-driver MPN, fault polarity/timing and connector contract |
| U3U.1 | VDD1 / +3V3_FIELD_AFE_TBD | Field-side AFE supply not designed | Approved isolated AFE power architecture |
| U3U.4 | GND1 / GND_FIELD_AFE_TBD | Field-side return source not designed | Approved isolation-domain grounding review |
| U3U.5 | GND2 / AGND | MCU-side analog return source is not explicitly driven | Approved MCU analog-ground/power-entry contract |
| U3VBUS.2 | IN / VBUS_DIVIDER_HV_P_TBD | HV bus divider and isolation ratings intentionally unresolved | Approved DC-link range, divider, working voltage, creepage/clearance and safety review |

U203 unused inputs INC (pin 5) and IND (pin 11) are no longer open: they are tied to GND_MCU and GND_GATE_ISO_TBD respectively. This is a local input-bias decision for unused channels, not a gate-driver safe-off claim. ISO7741F EN1/EN2 remain LOW in their respective domains.

## Warning classification

- global_label_dangling: external TEMP_SENSE, encoder/eQEP and MCAN interfaces not yet terminated in approved connector/transceiver sheets.
- endpoint_off_grid: inherited symbol/wire placement coordinates require a later grid-alignment pass.
- same_local_global_label warnings are tracked separately from hard ERC errors; they must be reconciled before release and must not hide a strict-netlist pin mismatch.
- multiple_net_names and lib_symbol_issues are not accepted.
- Unconnected wire endpoints and dangling-wire errors are not accepted; the six stale CTRL-02 wire fragments identified in the 2026-12-04 run are removed, and the next exact-head ERC must confirm their disappearance.

## Verification policy

The workflow runs ERC only on AEL-002_CONTROL_BOARD.kicad_sch, which includes the child sheets hierarchically. Running child sheets as standalone roots creates false pin_not_driven errors because parent-sheet MCU outputs are absent from that isolated context.

The staged ERC script accepts only the explicitly listed unresolved pins. Any new/unlisted ERC error fails CI. A staged pass does not mean ERC is clean; all listed open items remain design blockers.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive or HIL.


## 2026-12-02 DRC and staged ERC status update

- Root-only hierarchical ERC is used; the child sheets are included by the root and must not be checked as independent roots.
- The staged ERC validator permits only the documented open interfaces/power rails in this register and fails on any unlisted errors, multiple_net_names or lib_symbol_issues. A staged pass is not a clean ERC.
- The earlier DRC report had 40 expected unrouted pads and one C11 local footprint-library override warning, with zero footprint geometry errors. The C11 library file has since been modernized; exact-head DRC rerun will confirm whether the warning is gone. At most that one documented warning may be waived; no other DRC category is accepted.
- CI now uses official KiCad 9.0.8 container with root workspace permissions and branch/event concurrency grouping. Exact-head Push/PR reruns are pending; no later-SHA pass is claimed.


## 2026-12-03 exact-head KiCad report and C11 mismatch triage

At exact-head SHA `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`, both Push and PR KiCad jobs completed. The report still contains 13 documented hierarchical ERC errors / 178 warnings (27 dangling external labels and 147 off-grid warnings), 40 unconnected PCB items, one C11 local footprint-library mismatch warning, and zero footprint geometry errors. The workflow explicitly accepted the 40 unrouted pads at the placement-only checkpoint; this is not a fabrication pass.

C11 was compared directly between the embedded PCB footprint and `AEL_Passives.pretty/C_0805_2012Metric.kicad_mod`. Pad centers (±0.925 mm), pad size (0.8 × 1.05 mm), fab body outline (2.0 × 1.25 mm), courtyard (3.0 × 1.9 mm), and silk marks match. Differences are board-instance metadata (reference, UUIDs, net assignments, embedded version/generator fields), not a physical pad/outline discrepancy. Keep the single documented local-override warning rather than rewriting the board instance and risking pad-net/UUID loss. The C11 0805 reference/courtyard placement contract also passes.


## 2026-12-04 exact-head CI evidence and corrective action

PR run `47243032836` at `7e136ecbdff949d5fbf4f58440f5a82bd5935c1e` failed; Push run `47242525090` was cancelled. Scaffold job `144738257559` passed, including both requested physical-symbol and physical-sheet Python tests. KiCad job `144738257397` failed.

Strict netlist validation identified 12 legitimate but unlisted pins: four pins each on RSH_U/RSH_V/RSH_W. The `SHUNT_4T` symbol is a four-terminal Kelvin shunt; pins 1/2 are phase current path and 3/4 are Kelvin P/N. The validator now expects these mappings.

ERC reported 18 errors / 151 warnings. Six disconnected CTRL-02 wires and one orphan global label were removed; source audit found two duplicate UUID values. U203 unused inputs INC.5 and IND.11 are now tied to their respective grounds based on TI SSZT546 guidance. The exact remaining open pins are U1.17, U201.11, U202.11, U201.2/.9/.16, U3U.1/.4/.5 and U3VBUS.2. The staged allowlist and table above were corrected accordingly. Remaining warnings are 109 off-grid endpoints, 26 dangling external global labels and four same-local/global-label warnings.

Fix commits: `8b47bf97eba72c563d55f2aeccb472150fbe9e6a` and `0bdf6f11585713db1ce70e735141fa67535058dd`. The UUID uniqueness regression test was corrected in the latter. New-head CI remains unverified; no pass is inferred from the earlier scaffold run. **NO STACK / NO POWER**.
