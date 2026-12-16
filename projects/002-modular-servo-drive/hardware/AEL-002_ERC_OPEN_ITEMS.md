# AEL-002 staged ERC open-item register

**Checkpoint:** hierarchical root ERC on the CTRL-01/02/03 native schematic.  
**Status:** staged acceptance only; not a clean ERC and not a fabrication release.

## Allowed open ERC errors

The historical 2026-12-04 run listed ten pins. The later exact KiCad 9.0.8 artifact on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports the following eight current unresolved source/power pins; the table below is reconciled to that artifact. The list is evidence-bounded and must not be broadened without a design reason.

| Ref / pin | Signal / domain | Why it remains open | Closure evidence |
|---|---|---|---|
| U1.17 | TEMP_SENSE_ADC_MCU | External temperature sensor/interface source not selected | Sensor topology, connector contract and source impedance review |
| U201.9 | GND2 / GND_GATE_ISO_TBD | Isolated-side return source not designed | Approved isolated power tree and return contract |
| U201.16 | VCC2 / +3V3_GATE_ISO_TBD | Isolated-side supply not designed | Approved isolated DC/DC source and power tree |
| U201.11 | IND / GATE_FAULT_A_ISO | Gate-driver fault output is external to this capture | Exact gate-driver MPN, fault polarity/timing and connector contract |
| U202.11 | IND / GATE_FAULT_B_ISO | Gate-driver fault output is external to this capture | Exact gate-driver MPN, fault polarity/timing and connector contract |
| U3U.1 | VDD1 / +3V3_FIELD_AFE_TBD | Field-side AFE supply not designed | Approved isolated AFE power architecture |
| U3U.4 | GND1 / GND_FIELD_AFE_TBD | Field-side return source not designed | Approved isolation-domain grounding review |
| U3VBUS.2 | IN / VBUS_DIVIDER_HV_P_TBD | HV bus divider and isolation ratings intentionally unresolved | Approved DC-link range, divider, working voltage, creepage/clearance and safety review |

U203 unused inputs INC (pin 5) and IND (pin 11) are no longer open: they are tied to GND_MCU and GND_GATE_ISO_TBD respectively. This is a local input-bias decision for unused channels, not a gate-driver safe-off claim. ISO7741F EN1/EN2 remain LOW in their respective domains.

## Warning classification

- `global_label_dangling`: 24 warnings at the 2026-12-07 exact KiCad artifact; external TEMP_SENSE, encoder/eQEP and MCAN interfaces are not yet terminated in approved connector/transceiver sheets.
- `endpoint_off_grid`: 103 warnings at the same artifact; inherited symbol/wire placement coordinates require a later grid-alignment pass.
- `same_local_global_label`: 3 warnings; tracked separately from hard ERC errors and must be reconciled before release.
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


## 2026-12-07 exact artifact reconciliation

The KiCad 9.0.8 artifact `16017515627` on exact SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports **8 ERC errors / 130 warnings**. The eight open pins are U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4 and U3VBUS.2. Warning classes are 103 `endpoint_off_grid`, 24 `global_label_dangling` and 3 `same_local_global_label`. This supersedes the older ten-error / 131-warning and 18-error / 151-warning historical snapshots above; those older figures are retained only as historical run records. The 8-error allowlist is not a clean ERC. No arbitrary source, power flag, pull-up, divider or ground tie may be added to silence ERC.


## 2026-12-07 exact-head ERC/DRC reconfirmation — candidate 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7

Fresh KiCad 9.0.8 Push artifact 16017608773 and PR artifact 16018172364 both target this exact SHA and agree on 8 ERC errors / 130 warnings. This supersedes the prior artifact-specific checkpoint above for current candidate reporting; the prior SHA/run remains historical.

The exact eight open pins remain:
- U1.17 — external temperature-sense ADC source
- U201.16 — isolated gate-side VCC2 supply
- U201.11 — external gate-driver fault output A
- U201.9 — isolated gate-side GND2 return
- U202.11 — external gate-driver fault output B
- U3U.1 — field-side AFE VDD1 supply
- U3U.4 — field-side AFE GND1 return
- U3VBUS.2 — high-voltage bus divider input

Warning classes remain 103 endpoint_off_grid, 24 global_label_dangling, and 3 same_local_global_label. Exact ERC summary: 138 messages, 8 errors, 130 warnings. The allowlist is staged only; **ERC is not clean**.

Both fresh DRC reports: 0 violations / 40 unconnected pads / 0 footprint errors. The 40 pads are unrouted at the placement-only checkpoint. C11 disposable normalization has mismatch 0 and pcbnew FootprintNeedsUpdate=false; no tracked library refresh is authorized by the experiment.

See docs/experiments/2026-12-07-ael002-exact-head-kicad-3b79f9d.md for artifact IDs, ZIP SHA-256 values, native file blobs and full scope boundary. Do not add arbitrary sources, pull-ups, PWR_FLAGs, divider values or ground ties. **NO STACK / NO POWER**.


## 2026-12-15 exact-HEAD KiCad artifact reconciliation — Session 162

PR KiCad 9.0.8 artifact `16820167774` from run `49417224189` targets exact PR #3 HEAD `636538a5476b0fb657e14e123c391ffeee44f925`. The root hierarchical ERC report contains **164 messages: 8 errors / 156 warnings**. The same eight staged unresolved pins remain:
- U1.17 — external temperature-sense ADC source
- U201.16 — isolated gate-side VCC2 supply
- U201.11 — external gate-driver fault output A
- U201.9 — isolated gate-side GND2 return
- U202.11 — external gate-driver fault output B
- U3U.1 — field-side AFE VDD1 supply
- U3U.4 — field-side AFE GND1 return
- U3VBUS.2 — high-voltage bus divider input

The current 156 warnings are **129 `endpoint_off_grid`, 24 `global_label_dangling`, and 3 `same_local_global_label`**. Compared with the 2026-12-07 checkpoint (103 / 24 / 3), the increase is entirely in the off-grid category; 130 warnings is historical, not the current exact-head count. The eight-error allowlist remains staged only. **ERC is not clean.** Do not add arbitrary sources, power flags, pull-ups, divider values or ground ties merely to suppress these reports.

The same exact-head DRC report states **0 DRC violations / 40 unconnected pads / 0 footprint errors**. The 40 pads remain the placement-only unrouted checkpoint, not a completed PCB or fabrication pass.

C11 read-only diagnostics on disposable copies: `FootprintNeedsUpdate` in DRC compare mode is false; rotation-normalized pad-local geometry and all 11 graphics match; candidate DRC mismatch count is 0 and the board remains at 40 unconnected pads. Original board/library SHA-256 values are unchanged. The naive untransformed library-object replacement is diagnostic-only and produces a false mismatch; no tracked refresh or orientation edit is authorized.

Scope: exact-head host-side CAD artifact report only. No schematic, PCB, net, footprint, BOM, physical assembly, routing, stack-up, power or hardware state was changed. **NO STACK / NO POWER**.


## 2026-12-15 exact-final-HEAD artifact reconciliation — Session 163

PR KiCad artifact `16824631045` from run `49420566960` is tied by artifact workflow metadata to exact PR #3 HEAD `97efab67f35f7175a7c9d41f0b2c1f8086972ee9`. The extracted ERC report SHA-256 is `358431703a73f7686fd4372e1c6aafcd7144290f68a1d6c5cadd4ea000829cf4`; the DRC report SHA-256 is `a7c5f6c66413f827e246d835bf66c32c11dc4c28bc3c9aa17ca5398283c33c86`.

- ERC: **164 messages / 8 errors / 156 warnings**. The eight staged error pins remain U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4 and U3VBUS.2.
- Warnings: **129 `endpoint_off_grid`, 24 `global_label_dangling`, 3 `same_local_global_label`**.
- All 129 off-grid warnings are reported in root sheet `/`, not in the CTRL-02 or CTRL-03 child-sheet sections. The 129 entries comprise 71 symbol-pin endpoints and 58 wire endpoints across 111 unique coordinate pairs (18 additional repeated entries at shared coordinate pairs). Coarse 50-mm coordinate bins are recorded in `docs/experiments/2026-12-15-ael002-erc-offgrid-triage.md`; exact coordinate/object entries remain in the hashed raw report.
- This coordinate grouping is diagnostic bookkeeping, not a KiCad connection-grid definition, electrical-region map, or proof of connectivity. Do not snap symbols/wires or change symbol origins solely to reduce the count. Verify symbol pin origins, wire endpoints, active grid and actual connectivity in the native schematic before proposing any coordinate edit.
- DRC: **0 DRC violations / 40 unconnected pads / 0 footprint errors**. The 40 unconnected pads remain a placement-only unrouted checkpoint, not a fabrication pass.
- The staged 8-error allowlist is unchanged and ERC is not clean. No arbitrary power flags, supplies, pull-ups, divider values or ground ties may be added to silence the report.

No schematic, PCB, net, footprint, BOM, routing, stack-up, hardware or physical work changed. **NO STACK / NO POWER**.
