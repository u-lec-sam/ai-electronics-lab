# Experiment 0010 — exact-head CI, KiCad artifact and power-model convergence checkpoint

- Date: 2026-12-04
- Branch: `agent/ael-002-48v-modular-servo-brief`
- Exact head: `ffcb42524d8d1f516e66a567938eabdf3cbdfe0f`; tree `74bbd0f14b8758fadacde569867f7aca6a4311ef`.
- Push #2234 / run `47253248546`: completed/success.
- PR #2235 / run `47253256037`: completed/success.
- Each CI event was inspected once; no polling.

## Scaffold evidence

156/156 tests passed. CTRL-03 physical-sheet tests passed for the four matched differential networks, Field/MCU ground separation, four-terminal shunt strict-netlist contract, physical device counts/every pin net, and root ADC hierarchy. CTRL-01 symbol-to-TI SPRSP61C Rev.C CSV passed 100/100 package pin names. Four physical symbol tests passed (AMC1300B DWV8, AMC1311B DWV8, ISO7741F DW16, OPA320 DBV5). CTRL-02 verified all 16 nets on each of three ISO7741 instances and separate disabled enable/power domains.

## Switching-model regression

PWR-01 and PWR-02 40→80 samples/switching-period convergence passed. PWR-01 limits: inductor peak 2%, inductor RMS 0.5%, DC bus min/max 0.1%. PWR-02 limits: phase RMS 1.5%, phase peak 1%. These are numerical integration/refinement gates for idealized models, not physical device loss or thermal sign-off.

## KiCad 9.0.8 artifacts

Both Push and PR artifact ZIPs were downloaded and inspected. Each contains the exported hierarchical netlist, ERC report and DRC report. Strict netlist validation: 260 pin-to-net assignments / 59 components, U1 pins 1..100 complete. Schematic-to-PCB check: 70 assignments / 14 footprints match. No copper routing.

ERC: 141 messages (10 documented errors, 131 warnings); accepted by the current policy with 24 dangling external labels and 103 off-grid warnings still visible. DRC: one C11 footprint-library mismatch marked local override; 40 unconnected pads remain at this no-routing stage; no hard geometry/clearance/silkscreen errors. Do not hide the C11 discrepancy: inspect library-vs-instance geometry before changing either copy.

## Run #7 immutability

Re-fetched blob hashes match the preserved Run #7 hashes:
- board.c: `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`
- board.h: `ee5c5743f9d13f47b2c38303acd953e89f0fa819`
- pinmux.csv: `6c6428813239417ac47904b306b0a98b82a30944`

## Engineering decision

No demonstrated failing regression exists on this exact head, so no source/test code was altered. Preserve the current 40→80 convergence checks. The ideal switched models still omit device-specific Eon/Eoff/Erec/Qrr/Coss, temperature-dependent RDS(on)/VCE(sat), magnetic core loss, detailed thermal impedance, deadtime and parasitic commutation. These remain explicit model limitations; no arbitrary device rating or junction-temperature pass is claimed.

## Next work

1. Audit C11 footprint override against the local library and intended courtyard/placement constraints.
2. Add data-driven semiconductor conduction/switching-loss and thermal networks after MPN/source selection.
3. Continue CTRL-01/02/03 schematic, strict pin-to-net and firmware callback traceability; exact 26.02 LTS target compile remains gated.
4. Expand Chapter 07 with worked loss, thermal path and hardware-trip protection examples linked to PWR-01/PWR-02.

**PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.**
