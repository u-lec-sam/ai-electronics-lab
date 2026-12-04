# AEL-002 exact-head CI and C11 override investigation — 2026-12-04


## Exact-head verification and engineering continuation — 2026-12-04 — `d45b85c61e2f4c1a7ab5e5fccdcf02ba7c93c172`

- Active branch `agent/ael-002-48v-modular-servo-brief`, exact HEAD `d45b85c61e2f4c1a7ab5e5fccdcf02ba7c93c172`.
- Push #2294 / run `47287910471` and PR #2295 / run `47287917977`: both SUCCESS on this exact SHA; each run inspected once, no polling or reruns.
- Both scaffold jobs: **183/183 passed**; `test_free_first_no_charge_policy_is_explicit` explicitly passed.
- All nine jobs passed on each run: scaffold, KiCad 9.0.8, PWR-01/PWR-02, Qrr runtime, post-Qrr test slice, RK4, Lian, resistive-zero-event and independent active-set MNA.
- KiCad artifacts: 3 hierarchical sheets, 59 components, 143 nets. ERC: 141 messages = **10 errors + 131 warnings**. DRC: **one C11 lib_footprint_mismatch warning**, 40 unconnected pads at placement-only checkpoint, 0 footprint errors. CI success is not ERC-clean or fabrication-ready.
- C11 static comparison: embedded instance and library footprint have matching pad centres (±0.925 mm), pad size (0.8 × 1.05 mm), fab/courtyard/silkscreen geometry and 3D model path. Warning remains. KiCad CLI is unavailable here, so actual Update Footprint from Library and disposable-copy before/after DRC were not performed. No original board/library data changed.
- PR #3: Open/Draft/Unmerged, head `d45b85c61e2f4c1a7ab5e5fccdcf02ba7c93c172`. PR #4: Open/Draft/Unmerged, head `f2c0ca7570818bd2298aad096bed03217123d9d1`.
- NO-CHARGE; **NO STACK / NO POWER**; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.

### Next
Continue native CTRL-01/02/03 design and Korean-first Academy in parallel. Trace the ten exact ERC undriven input/power-pin findings; do not blanket-add power flags or suppress rules. Continue C11 only with KiCad 9.0.8 disposable-copy update/DRC comparison. Do not modify unrelated circuit data.


## Six-diode event regression teaching evidence
- Raw zero crossings at Δt=62.5/31.25/15.625 ns: 80,467 / 160,622 / 320,002.
- Hysteretic conduction events remain 24 at all three steps.
- Medium-to-fine maximum event-time delta: 3.313 µs.
- At the finest step, six-diode and independent active-set MNA models each report 24 events; maximum event-time delta 1.793 µs.
- These are simulated/model-derived results, not hardware measurements.


## ERC error pin-to-net triage (10 findings)

The 10 ERC errors map to these physical pins and nets in the exported netlist:

| Sheet | Reference / pin | Net | ERC category | Required design evidence |
|---|---|---|---|---|
| Root CTRL-01 | U1 / 17 | TEMP_SENSE_ADC_MCU | pin_not_driven | Actual temperature-sensor/thermistor output and conditioning source; do not assume a driver |
| CTRL-02 | U201 / 2 | GND_MCU | power_pin_not_driven | MCU-side return source/domain declaration |
| CTRL-02 | U201 / 16 | +3V3_GATE_ISO_TBD | power_pin_not_driven | Isolated gate-side supply source, voltage and isolation contract |
| CTRL-02 | U201 / 11 | GATE_FAULT_A_ISO | pin_not_driven | Reverse-channel field-side fault output source and polarity |
| CTRL-02 | U201 / 9 | GND_GATE_ISO_TBD | power_pin_not_driven | Gate-side isolated return/source domain |
| CTRL-02 | U202 / 11 | GATE_FAULT_B_ISO | pin_not_driven | Second field-side fault output source and polarity |
| CTRL-03 | U3U / 1 | +3V3_FIELD_AFE_TBD | power_pin_not_driven | Field-side isolated AFE supply source |
| CTRL-03 | U3U / 4 | GND_FIELD_AFE_TBD | power_pin_not_driven | Field-side AFE return/source domain |
| CTRL-03 | U3U / 5 | AGND | power_pin_not_driven | MCU-side analog return domain and its source declaration |
| CTRL-03 | U3VBUS / 2 | VBUS_DIVIDER_HV_P_TBD | pin_not_driven | Actual bus divider input network and high-voltage sensing boundary |

These findings are not all the same problem: some are genuinely undefined external signal sources, while others are power-input pins whose rail source is intentionally still TBD. Resolve each by tracing the datasheet pin role, net, source circuit and power-domain boundary. Do not suppress ERC globally, change physical pin electrical types to force a pass, or add arbitrary PWR_FLAGs. Where a source is intentionally not yet designed, keep the interface explicitly TBD and document the remaining ERC status.


## 2026-12-04 — return-domain ERC triage and exact-head CI failure

### Exact failure cause
Push run `47290012755` and PR run `47290021574` both failed only the scaffold job. All eight other jobs, including KiCad 9.0.8, PWR model, Qrr, post-Qrr, RK4, Lian, resistive event and active-set MNA passed. Scaffold ran 183 tests; `test_free_first_no_charge_policy_is_explicit` passed. The sole failing subtest was `test_ael002_product_design_artifact_contract`: root README no longer contained the exact invariant phrase `네이티브 KiCad`. Restored the required wording; no test was weakened.

### Pin-level source review
- ISO7741F DW-16 pin 11 is IND, the reverse-direction **input** (field/gate side to MCU side); pins 1/2/8 are VCC1/GND1; pins 9/15/16 are GND2/GND2/VCC2. TI Rev.K Figure 4-2/Table 4-1. Thus U201/U202 IND requires a real gate-driver fault output; not invented.
- AMC1300B DWV-8 pin 1 VDD1 and pin 4 GND1 are floating/high-side supply/return; pin 5 GND2 is the low-side MCU analog return; pin 8 VDD2 is low-side 3.3 V. TI Rev.D Figure 6-1/Table 6-1.
- AMC1311B DWV-8 pin 2 IN is the high-impedance bus-divider input; pin 1 VDD1 and pin 4 GND1 are high-side supply/return. TI Rev.C Figure 6-1/Table 6-1.
- U1 pin17 is ADC input A2/B6/C9 with no selected sensor/conditioning source.
- The exact exported netlist showed the root local AGND net was separate from the child global AGND; the MCU-side AMC GND2 pins were consequently floating from VSSA/AGND. The MCU-side ISO7741F GND1 net GND_MCU was also separate from the root MCU GND source.

### Implemented schematic correction (awaiting new exact-head KiCad run)
- CTRL-02: changed the ten MCU-side GND_MCU global labels to GND, joining ISO7741F GND1/EN1 return to the existing MCU GND source. The isolated GND2 remains separate as GND_GATE_ISO_TBD.
- CTRL-01 root: converted six local AGND labels to global AGND, joining child AFE GND2 to MCU VSSA/VREFLO and C11 analog return. AGND remains distinct from digital GND; no AGND-GND short was introduced.
- Removed the now-obsolete ERC exception for U201 pin2 and U3U pin5. The expected remaining open-source ERC errors are eight: U1/17, U201/9, U201/11, U201/16, U202/11, U3U/1, U3U/4 and U3VBUS/2.
- Added regression assertions for hierarchical MCU GND/AGND continuity and updated netlist pin contracts.
- CI failure on prior SHA is fixed in README wording; exact-head re-run is required. No ERC pass claimed yet.

### C11 controlled-copy experiment
KiCad CLI and pcbnew are unavailable in the current chat container. The original PCB and library remain untouched. The actual disposable-copy Update Footprint from Library + DRC comparison has **not** been executed; the prior static geometry comparison is not sufficient to clear the mismatch. Continue only in the KiCad 9.0.8 runner using a temporary copy of both board and footprint library, capture before/after DRC and byte-level original-file hashes.


## C11 disposable-copy comparison automation
Added `scripts/experiment_c11_disposable_copy.py` and a KiCad 9.0.8 workflow step. The script copies the board, local footprint library and footprint table to a temporary directory, refreshes only the temporary C11 footprint from the library definition while preserving board identity, position, pad numbers, UUIDs and net assignments, then runs KiCad DRC before/after. It hashes the tracked board/library before and after and fails if either original changes. The comparison report is emitted as a CI artifact. This is a controlled copy-only S-expression library refresh experiment, not a modification of the authoritative board. Exact result awaits CI on the new commit.

## Exact-head implementation validation — 2026-12-04 — `e4c0bdaa37544d2040e5df37592600cab8e00ecb`

- Push #2323 / run `47293160155`; PR #2324 / run `47293167730`.
- Both scaffold jobs completed SUCCESS with **184/184 test cases** (the prior 183-test baseline plus the new return-domain regression); `test_free_first_no_charge_policy_is_explicit` passed in both.
- Both KiCad 9.0.8 jobs completed SUCCESS. Exported ERC: **8 errors / 130 warnings** (previously 10/131). The two cleared findings are U201 pin 2 on MCU GND and U3U pin 5 on MCU AGND/VSSA.
- KiCad DRC remains at one C11 `lib_footprint_mismatch` warning and 40 placement-stage unconnected pads.
- Both runs' other completed jobs: Qrr runtime, post-Qrr test slice, resistive-zero-event probe, Lian regression, PWR model validation and RK4 cross-check all SUCCESS. The independent resistive-zero-event MNA comparison was still IN_PROGRESS at the last one-time status inspection; no result is claimed.
- C11 disposable-copy experiment ran on KiCad 9.0.8. DRC mismatch count before/after library refresh: **1 → 1**. Result is WARNING REMAINS / INCONCLUSIVE; this does not justify changing the original PCB or library. Reported original SHA-256 values: board `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`, library `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`. Both source files remained unchanged.
- C11 report artifact: `C11_DISPOSABLE_COPY_COMPARISON.md` from both KiCad jobs.
- PR #3/#4 remain Open/Draft/Unmerged. NO-CHARGE; NO STACK / NO POWER; no local-device access, external contact, assembly, energization, motor drive, flashing or HIL.

### Next
Investigate why the KiCad 9.0.8 library-parity check still reports C11 after the disposable refresh. Add a KiCad pcbnew `FOOTPRINT.FootprintNeedsUpdate` diagnostic on the temporary copy to identify the exact differing property; keep the original board/library byte-identical. Do not remove the DRC warning by suppression. Continue tracing the eight genuine source-contract ERC errors and continue Academy content in parallel.
