# AEL-002 staged ERC open-item register

**Checkpoint:** hierarchical root ERC on the CTRL-01/02/03 native schematic.  
**Status:** staged acceptance only; not a clean ERC and not a fabrication release.

## Allowed open ERC errors

| Ref / pin | Signal or rail | Why it remains open | Closure evidence |
|---|---|---|---|
| U1.17 | TEMP_SENSE_ADC_MCU | External temperature sensor/interface source not selected | Sensor topology, connector contract and source impedance review |
| U201.11 | +3V3_GATE_ISO_TBD | Isolated-side supply source not designed | Approved isolated DC/DC source and power tree |
| U201.10 | GND_MCU | External source marker not represented as a power-output symbol | Confirmed MCU ground source/flag at actual supply entry |
| U201.12 | GND_GATE_ISO_TBD | Isolated return source not designed | Approved isolation-domain power tree |
| U201.7 / U202.7 | GATE_FAULT_A/B_ISO | Gate-driver fault outputs are external to the current capture | Gate-driver interface connector and exact fault polarity/timing |
| U203.3 / U203.7 | spare ISO channels | Unused channel disposition and safe input bias not finalized | Tie-off/no-connect decision against selected isolator datasheet |
| U3U.3 / U3U.4 / U3U.7 | field supply/return and MCU AGND | AFE power-domain sources and return contract remain TBD | Approved isolated AFE power architecture and grounding review |
| U3VBUS.1 / U3VBUS.2 | VBUS_DIVIDER_HV_P/N_TBD | HV bus divider and isolation ratings intentionally unresolved | Approved DC-link range, divider, working voltage, creepage/clearance and safety review |

## Warning classification

- global_label_dangling: external TEMP_SENSE, encoder/eQEP and MCAN interfaces not yet terminated in approved connector/transceiver sheets.
- endpoint_off_grid: inherited symbol/wire placement coordinates require a later grid-alignment pass.
- same_local_global_label and multiple_net_names are not accepted; these must be removed.
- lib_symbol_issues is not accepted; all custom symbols must exist in the project symbol libraries.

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
