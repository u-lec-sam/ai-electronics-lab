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
