# AEL-002 exact-head KiCad 9.0.8 verification — 2026-12-07

## Candidate and CI identity

- Candidate commit: 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7
- Branch: agent/ael-002-48v-modular-servo-brief
- Push run: 47722301587, workflow run #2522, completed success.
- PR run: 47722306531, workflow run #2523, completed success.
- Both workflow-run artifact records identify head_sha 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7.
- Push KiCad artifact: 16017608773, ZIP SHA-256 08ec97ea20a77723b710e7f03cdc1932d471c820c9a88b822b17e1b992e2a693.
- PR KiCad artifact: 16018172364, ZIP SHA-256 0ca917f87ff62bba2fe1b5bf52441bfb6fcf0f3fd625eb66a1e92a55bdaf41d0.
- Both ZIPs were downloaded and inspected. Their report contents agree on all acceptance metrics below. The ZIPs differ because report/netlist metadata timestamps and serialization differ; do not compare ZIP hashes as if they should match.

## Native KiCad evidence

KiCad 9.0.8 exported the root hierarchical design:

- 3 sheets: root CTRL-01, CTRL-02_PWM_TRIP, CTRL-03_CURRENT_VOLTAGE_AFE.
- 59 components with unique references.
- 141 nets.
- Netlist SHA-256 (PR artifact): 44d9e0834539889717d170fe7907c82656decac0d2b4750de03a56f5e86292b9.

Re-fetched native source files at the candidate SHA:

| File | Git blob SHA |
|---|---|
| hardware/AEL-002_CONTROL_BOARD.kicad_sch | e5e20988baa8b3299ce3f2c768c663b5d2c270a5 |
| hardware/CTRL-02_PWM_TRIP.kicad_sch | 866e2fe0af6741bea2ddefd99115b23367d1c1bb |
| hardware/CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch | 6f7abf612f607ce4e3a7a677f1550e196cdf900b |
| hardware/AEL-002_CONTROL_BOARD.kicad_pcb | 829e1ad6262d2393179ed3f40c51d44f942d8375 |

The root links both child sheets. CTRL-02 retains three ISO7741F DW-16 package-mapped instances (48/48 physical pins documented); CTRL-03 retains three AMC1300B DWV-8, four OPA320 DBV-5, and one AMC1311B DWV-8 package-mapped instances (52/52 physical pins documented). Footprints on these new candidate interface symbols remain blank. This is symbol pin-map capture, not BOM/footprint approval.

## Exact ERC result — unchanged and not clean

Both exact-head reports state 138 messages: **8 errors / 130 warnings**.

The eight errors are:

| Ref / pin | ERC class | Unresolved contract |
|---|---|---|
| U1.17 | pin_not_driven | External temperature-sense ADC source |
| U201.16 | power_pin_not_driven | Isolated gate-side VCC2 source |
| U201.11 | pin_not_driven | External gate-driver fault output A |
| U201.9 | power_pin_not_driven | Isolated gate-side GND2 return |
| U202.11 | pin_not_driven | External gate-driver fault output B |
| U3U.1 | power_pin_not_driven | Field-side AFE VDD1 supply |
| U3U.4 | power_pin_not_driven | Field-side AFE GND1 return |
| U3VBUS.2 | pin_not_driven | High-voltage bus divider input |

Warning classes are 103 endpoint_off_grid, 24 global_label_dangling, and 3 same_local_global_label. No blanket warning suppression or arbitrary wiring is justified. The exact eight-pin set is unchanged from the earlier artifact, now independently reconfirmed on this new candidate SHA.

## Exact DRC and C11 result

Both exact-head DRC reports state:

- 0 DRC violations.
- 40 unconnected pads.
- 0 footprint errors.

The 40 unconnected pads are the existing placement-only / unrouted checkpoint; this is not a routed board or fabrication pass.

The C11 disposable-copy normalization report confirms:
- KiCad 9.0.8.
- Baseline and candidate: mismatch count 0; pcbnew FootprintNeedsUpdate=false; 40 unconnected pads.
- Original board SHA-256 before/after: b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063.
- Original library SHA-256 before/after: 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27.
- Pad-local geometry equal; all 11 graphics equal; source_mutated=false.
- A separate disposable library-refresh comparison changes mismatch 0→1, so do not refresh the tracked C11 instance from the library.

## Scope and remaining gates

This result verifies the native schematic/netlist and the reported staged ERC/DRC checks only. It does not establish electrical correctness, clean ERC, approved BOM/footprints, a validated AFE transfer function, connector safety, PCB routing, stack-up, creepage/clearance, thermal/EMC compliance, fabrication readiness, or physical operation.

Keep the following unresolved: external gate-driver fault sources and truth table; isolated gate-side and AFE supplies/returns; phase reference; ADC bias and acquisition/filter design; VBUS divider and its ratings; external connector/cable contracts; exact footprints and package suffixes; isolation working voltage, creepage and clearance. Do not add arbitrary sources, pull-ups, PWR_FLAGs, divider values, or ground ties.

**NO-CHARGE. NO STACK / NO POWER.** No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL, or hardware testing.
