# Experiment 0005 — AEL-002 MCU-side connector boundary review

- Date: 2026-11-30
- Baseline branch: `agent/ael-002-48v-modular-servo-brief`
- Baseline KiCad validation: PR #3 code-bearing head `def82a0728414e29e9adb8adc6bd59ea92221eb8`, Push CI success, ERC 0/0, DRC 0 geometric violations / 37 unrouted pads / 0 footprint errors.
- Problem: external PWM, fault, ADC, encoder, MCAN and debug contracts are intentionally TBD. A safe circuit architecture still needs explicit MCU-side boundaries to avoid assuming 5-V tolerance, encoder standard, sensor range or gate-driver compatibility.
- Source: TI SPRSP61C Rev. C §6.4, §6.6, §6.13.3.2.3, Tables 6-13/6-14, official PDF https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf.
- Verified constraints: digital VIH min 2.0 V / VIL max 0.8 V; output-level conditions at −4 mA source / 4 mA sink; rail-relative digital and analog input bounds; ADC input model with reference-mode-dependent switch resistance and sample capacitance; channel-dependent analog pin capacitance; ADC overvoltage above VDDA+0.3 V can disturb shared CMPSS mux paths.
- Changes: extended `F280039C_CONNECTOR_CONTRACTS.md` with MCU-side boundaries and candidate block implications; added source review entry; updated project memory.
- Hypothesis: separating known MCU-side limits from unknown external-side requirements prevents unsafe direct-connect assumptions and allows useful circuit architecture work without inventing values.
- Acceptance: every interface separates MCU constraints from external source/sink requirements; no external standard, voltage, isolation, connector or termination is assumed; official source references are recorded.
- Validation: source cross-check completed. GitHub CI for latest documentation-only branch head must still be checked; no electrical sign-off or hardware test is claimed.
- Next: create block-level interface architecture options and a requirement-gap table for PWM/fault, ADC sensing, encoder and CAN-FD; keep component selection gated on external requirements.
- Safety: NO STACK / NO POWER.


## Follow-up — block architecture output

- Created `projects/002-modular-servo-drive/design/AEL-002_EXTERNAL_INTERFACE_BLOCK_ARCHITECTURE.md`.
- Added functional paths and candidate block functions for PWM/enable, trip/fault, ADC sensing, encoder/eQEP, MCAN/CAN-FD and debug.
- Added a requirement-gap table covering external voltage, output stage, bandwidth/rate, cable/connector, isolation and fault/transient behavior.
- No external part numbers or component values were selected because the external signal standards and equipment requirements remain unknown.
- Next: research source-backed interface IC candidates and compare their supply/logic ranges, data rates, protection and isolation options without selecting a final part until the external contract is defined.


## Follow-up — interface IC shortlist and power domains

- Added `design/AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md` with conditional source-backed candidates for non-isolated/isolated CAN-FD, differential encoder reception, local PWM logic buffering and shunt current sensing. No final part is selected.
- Added `design/AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md`. TI SPRSP61C confirms VREGENZ low enables internal VREG from VDDIO to generate 1.2-V VDD; current +1V2_CORE is not a general external rail. The board still has no implemented 3.3-V source, 5-V interface supply or isolated 5-V supply.
- Exact external voltage, encoder, sensor, CAN bitrate, isolation, cable and connector requirements remain TBD.


## Follow-up — low-voltage power topology options

- Created `design/AEL-002_LOW_VOLTAGE_POWER_TOPOLOGY_OPTIONS.md` comparing external regulated 3.3-V, 5-V input, higher-voltage auxiliary and isolated control/bus supply architectures.
- Confirmed `+1V2_CORE` is internal VREG output, not an external rail. `+3V3_MCU` source, +5V_IF, optional isolated +5V_BUS_ISO, all input ranges and power budgets remain unimplemented/TBD.
- No upstream 24-V, 48-V or AC/DC source was assumed; regulator selection remains blocked on the product power-entry contract.


## Follow-up — upstream power-source decision

- Added `design/AEL-002_UPSTREAM_AUX_POWER_SOURCE_DECISION.md` to compare regulated 3.3/5-V, low-voltage DC auxiliary, isolated auxiliary and mains/DC-link-derived isolated supply options.
- The known 3-phase 380-VAC / single-phase 220-VAC main input does not define the control-board auxiliary source. The actual source type, voltage range, available power and isolation relationship remain a product-level input.
- No 24-V/48-V assumption, regulator, fuse, connector or isolation component is selected. The user must identify the intended upstream source before the power-entry circuit can be finalized.


## Final exact-head validation — 2026-11-30

- Latest PR #3 head `4d69b22be3917ebfed3e0f21ea9a9cac3615253d` Push CI [46381073348](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46381073348) completed successfully.
- Both scaffold and KiCad jobs passed. KiCad netlist export/strict validators passed; ERC 0/0; DRC 0 geometry violations / 37 unconnected pads / 0 footprint errors.
- Artifact [15357584707](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46381073348/artifacts/15357584707) re-inspected and confirms 43 connected pin-to-net assignments across 13 components.
- PR-triggered CI for the exact SHA was not observed; only the Push CI pass is claimed.
- Architecture and candidate documents are persisted; regulator/input-protection selection remains blocked on the actual upstream control-board auxiliary source contract.
