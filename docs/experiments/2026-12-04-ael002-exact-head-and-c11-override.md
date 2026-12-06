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


## 2026-12-04 — pcbnew FootprintNeedsUpdate diagnostic and Chapter 15 AFE traceability

### Exact-head CI inspection
- Starting exact SHA: `a7d6e9ebafa47834a85d1c70957c48a5d5e6f8a3`.
- Push run `47293673094` (#2345) and PR run `47293681267` (#2346) were each inspected once. Both were in progress at the one-time inspection; no polling was performed.
- KiCad job completed SUCCESS in both runs. Other completed jobs at inspection: PWR model, Lian regression, RK4 cross-check, Qrr runtime. Scaffold, post-Qrr slice, resistive-zero-event probe and independent MNA comparison were still in progress.
- KiCad artifacts: Push `15821795918`; PR `15820957014`. Existing C11 disposable-copy refresh still reported one library mismatch before and after.

### C11 diagnostic added — no source board/library writes
- Added `scripts/diagnose_c11_pcbnew.py`; it copies the PCB, local footprint library and fp-lib-table into a temporary directory, loads those copies through KiCad 9.0.8 `pcbnew`, and calls `FOOTPRINT.FootprintNeedsUpdate(library_fp, 0x01)`. The 0x01 flag is KiCad's DRC comparison mode, matching the DRC library-parity provider.
- The report compares footprint attributes, stackup/layer sets, pad numbers and pad geometry/attributes, drawing signatures and zone signatures. It writes `C11_PCBNEW_FOOTPRINT_NEEDS_UPDATE.md` as an artifact.
- Original PCB and library SHA-256 hashes are checked after the diagnostic; the script fails if either changes. It does not save the loaded board or library.
- The script and workflow step are authored but not yet executed on their exact commit. Do not claim a C11 property diagnosis until the artifact is inspected.
- KiCad's pcbnew Python binding documents `FootprintNeedsUpdate(self, aLibFP, aCompareFlags=0, aReporter=None)`; the DRC provider uses compare flag DRC=0x01. Source: https://docs.kicad.org/doxygen-python-9.0/classpcbnew_1_1FOOTPRINT.html and https://fossies.org/linux/kicad/pcbnew/drc/drc_test_provider_library_parity.cpp

### Korean-first Engineering Academy
- Expanded Chapter 15 with section 15.1 mapping the actual CTRL-03 AMC1300B/AMC1311B pins and OPA320 differential-to-single-ended stage to the F280039C ADC.
- Added domain explanation, shunt 5 mΩ/2 W arithmetic (20 A RMS ideal limit; 50 A peak sine implies 6.25 W average), divider ratio example, sample-validity contract and AFE-01…AFE-10 verification matrix.
- All shunt, divider, bias, field-side supply and current-sensing topology assumptions remain explicitly unapproved/TBD. This is documentation/model work only.

### Safety and open design gates
- CTRL-02 MCU-side GND1 to MCU GND and CTRL-03 low-side GND2 to MCU AGND/VSSA remain the verified correction from `e4c0bdaa37544d2040e5df37592600cab8e00ecb`; 8 genuine ERC source-contract findings remain unresolved.
- No AGND-to-digital-GND short, field-side supply PWR_FLAG, guessed fault driver, or arbitrary HV divider was added.
- PR #3/#4 Open/Draft/Unmerged. NO-CHARGE; NO STACK / NO POWER; no local-device access, no external contact, no assembly or motor drive.


## 2026-12-04 — pcbnew API correction and 8-pin source-contract audit

### Exact-head execution
- Exact SHA \`ab1670a6e02f2adc1f8ab53efcc1ece851b16434\`: Push #2363 / run 47294550892 and PR #2364 / run 47294558731 were inspected once each.
- Both KiCad jobs failed only at the newly added diagnostic: KiCad 9.0.8 \`FOOTPRINT\` has no \`GetStackupMode()\` method. The previous KiCad CLI netlist export, ERC, DRC and C11 disposable refresh steps completed successfully before that failure.
- Push/PR KiCad logs both show C11 mismatch 1 before / 1 after. DRC still reports 1 library mismatch warning and 40 expected unconnected pads at the placement-only checkpoint.
- The diagnostic script was corrected to treat unavailable getters as unavailable rather than calling them directly. It now reports footprint-level clearance/zone/stackup-related getters, pad overrides/geometry getters, graphics and zone getter signatures, and source SHA-256 before/after. It only loads temporary copies.
- The duplicate diagnostic step and duplicate artifact path in the workflow were removed. No C11 property diagnosis is claimed until the next exact-head artifact is inspected.

### Eight ERC source contracts reviewed against current TI revisions
- F28003x SPRSP61C Rev. C: PZ pin 17 is external A2/B6/C9 ADC; the internal MCU temperature sensor is a separate internal C12 path (§6.13.4). Thus pin 17 does not itself represent the die sensor or a board power-stage sensor.
- ISO774x SLLSEP4K Rev. K: ISO7741F pin 11 IND is reverse-channel input; pin 6 OUTD is reverse output. U201/U202 pin 11 needs a real gate-driver fault output, not an arbitrary pull-up/flag.
- AMC1300 SBAS895D Rev. D: high-side VDD1 can operate at 3.3 V or 5 V; the TI typical application derives it from a floating gate-driver supply (§9.2.2). The topology is not transferable until actual driver/shunt phase-reference contracts exist.
- AMC1311x SBAS786C Rev. C: pin 2 is the high-impedance 2-V input and the intended source is a resistive divider (§9.2.1); the actual bus envelope and resistor string remain TBD.
- Updated CTRL-02/03 circuit design doc with exact pin meaning, source revisions and the boundary between datasheet facts and unresolved system choices. No electrical connection or PWR_FLAG was added.

### Current validation and safety
- Preserve e4c0bdaa baseline: scaffold 184/184 including free-first no-charge policy, KiCad 9.0.8 jobs succeeded, ERC 8 errors / 130 warnings, C11 disposable refresh 1→1 with originals unchanged.
- The ab1670a6 new KiCad diagnostic failure is a demonstrated API mismatch, not a circuit design failure. The corrected diagnostic awaits exact-head CI.
- NO-CHARGE; NO STACK / NO POWER; no local-device access; no external contact; PR #3/#4 Open/Draft/Unmerged.


## 2026-12-04 — regenerative-energy model and native schematic clarification

- Starting exact HEAD \`cc51ae62f1ddd9daea64b6cf24d8f9b4a355c739\`: Push #2369 / run 47295423745 was pending and no PR run was returned. At the next exact HEAD \`d0b5d89ca947a0458ea91bde18c0b73769922a24\`, Push #2371 / run 47295863818 and PR #2372 / run 47295871166 were both pending at one-time lookup; no polling.
- Added native root schematic notes for U1 PZ pin 17: external ADC A2/B6/C9, distinct from internal MCU junction temperature channel C12. Source S-expression balance and UUID uniqueness were checked after the edit; no electrical net changed.
- Added Korean Academy Chapter 07 section 07.1 on regenerative energy and DC-link capacitor headroom.
- Added PWR-02 ideal capacitor energy/headroom/balance functions and four tests. Example: 2 mF, 650→700 V gives 67.5 J headroom; 5 kW × 100 ms gives 500 J input and 432.5 J excess under the capacitor-only bound. Grid return, load, brake chopper and losses are deliberately excluded.
- Added the same MODEL_DERIVED envelope and open gates to the PWR-02 study; updated SOURCE_REVIEW_REGISTER with exact TI revisions and pin facts for the eight unresolved ERC contracts.
- New tests have not yet been executed by CI. The existing verified baseline remains e4c0bdaa: scaffold 184/184 including free-first policy, KiCad 9.0.8, ERC 8/130, C11 disposable refresh 1→1 and original source files unchanged.
- No brake chopper, resistor, gate driver, field-side supply, shunt or HV divider was selected. PR #3/#4 Open/Draft/Unmerged. NO-CHARGE; NO STACK / NO POWER; no local-device access or external contact.


## 2026-12-04 — latest verified repository state and pending exact-head CI

- Current branch HEAD before this closeout: \`3b30262d605e4299ec03a9890dad98f43ecb080b\`.
- Exact-head Push #2373 / run \`47295986450\` and PR #2374 / run \`47295994995\` were each returned as pending in a one-time lookup. No polling and no test result is claimed.
- Changed-file re-fetch at this SHA confirmed: native root schematic blob \`e5e20988baa8b3299ce3f2c768c663b5d2c270a5\`; Chapter 07 blob \`581f968046a1049c49c3afefac9de0d6e5bbabb5\`; PWR-02 design blob \`fe4592a0488472e317b834c8c9a1342b012a52ed\`; source register blob \`505ee378b72e4409581a58325acf37acf2e056e3\`; PWR-02 model blob \`575ff5f080826f7071aaa3f67c786c53a5852820\`; model tests blob \`60f5b63925c9ca89d5c5b505fadc5c87c1cd4353\); C11 diagnostic blob \`08733c07e9d16f488b0e187738d3e226d679a123\`; CI workflow blob \`b0ca6202a195332802cee5aaa363ee2f2c8033ee\`.
- Native schematic source-level checks: parenthesis balance 0, 414 UUIDs, no duplicate UUIDs, pin-17 clarification note present. This is not a KiCad CLI/ERC pass.
- New PWR-02 regression tests: four cases authored for capacitor headroom, zero regeneration, invalid bus window and negative regeneration. Not yet CI-verified. The test module's \`unittest.main()\` entry point was moved to the end so direct execution also discovers the new class.
- CI workflow now has exactly one C11 pcbnew diagnostic step and one diagnostic artifact path. The earlier KiCad 9.0.8 API error was missing \`FOOTPRINT.GetStackupMode()\`; the corrected script guards unsupported getters and still reports exact C11 property differences only after successful execution.
- C11 property mismatch remains unidentified. Do not change original board/library, do not suppress warning, and do not call the diagnostic successful before inspecting the artifact and source-hash report.
- Preserve verified e4c0bdaa baseline: 184/184 scaffold, free-first policy, KiCad 9.0.8 jobs passed, ERC 8/130, C11 disposable refresh 1→1, original PCB/library unchanged. PR #3/#4 Open/Draft/Unmerged. NO-CHARGE; NO STACK / NO POWER; no local access or external contact.


## 2026-12-04 — exact-head Push artifact diagnosis and targeted repair

### Exact run inspection
- Starting branch SHA: `edaa2b4d573422747feccfe0f0cb96f0b7e5`; Push #2375 / run `47296133083` was inspected once. No polling.
- KiCad 9.0.8 completed successfully and produced `C11_PCBNEW_FOOTPRINT_NEEDS_UPDATE.md`. The PWR-01/PWR-02 model validation, Qrr runtime, post-Qrr slice, Lian regression, RK4 cross-check, resistive zero-event probe and independent MNA comparison jobs all succeeded.
- Scaffold ran 188 tests in 86.052 s and failed five subtests, all from `test_equations_are_plain_text_and_reading_cards_are_present`: the new Chapter 07.1 content contained `\\(`, `\\)`, `\\[`, `\\]` and `\\frac` tokens. This is a documentation-format regression, not a circuit or model failure.
- The four new PWR-02 regression cases were in the executed test suite and were not among the reported failures. The overall suite still failed because of the five Chapter 07 formatting subtests; the new exact-head CI is required to confirm the repair.
- ERC artifact: 8 errors / 130 warnings. DRC artifact: one C11 `lib_footprint_mismatch` and 40 placement-stage unconnected pads. No DRC mismatch was suppressed.
- C11 disposable-copy refresh remained 1 before / 1 after. `FootprintNeedsUpdate` returned true on disposable board/library copies. Raw snapshots show board footprint orientation 90° vs library 0°, pad relative orientation -90° vs 0° on pads 1/2, and format-at-load 0 vs 20241229. Graphic coordinates are in different frames. These raw differences do not by themselves identify the causal library mismatch.
- Source hashes were identical before/after diagnosis: PCB `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`; library `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`. No original PCB or footprint library was written.
- Exact-head PR workflow lookup for the same SHA returned no run. PR #3 and #4 remain Open/Draft/Unmerged.

### Targeted repairs committed
- Chapter 07.1 formulas were converted to the repository's plain-text equation convention. The 650→700 V headroom and 5 kW × 100 ms worked example remain unchanged.
- Added a focused regression test for the two capacitor-energy equations, 500 J input and 432.5 J excess.
- Enhanced `scripts/diagnose_c11_pcbnew.py` to use `WX_STRING_REPORTER` when KiCad exposes it, so `FootprintNeedsUpdate` can emit all exact parity-check differences instead of stopping at the first difference. If the SWIG reporter is unavailable, the script records that and retains the read-only fallback. The call remains on disposable copies only.
- Commits: Chapter 07 `467624c9245073c7d9227638c510733804bb1267`; regression test `31407bda9e07fba9b2266076f97294a259df08b4`; C11 reporter diagnostic `8ca8e0fba8549eaa1a8a2e955eedb1683d2d450c`.
- The new exact-head Push #2380 / run `47298530159` was pending at one-time inspection; all nine jobs were queued. Exact-head PR workflow lookup returned no run. No polling.

### Engineering continuation
- The root KiCad sheet references native child sheets `CTRL-02_PWM_TRIP.kicad_sch` and `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`. Existing strict contracts cover CTRL-01 MCU/JTAG/power pins, CTRL-02 isolator pins and default-low enable, and CTRL-03 four-terminal Kelvin shunts, AMC1300B/AMC1311B/OPA320 pins and matched resistor networks.
- Eight genuine ERC source contracts remain unresolved: external temperature input, two gate-side isolator supply/return pins, two gate-fault source pins, AFE floating supply/return, and the VBUS divider input. Do not guess any topology or MPN.
- Preserve NO-CHARGE, NO STACK / NO POWER, no physical assembly, no energization, no motor drive, no flashing, no HIL, no local-device access and no external contact.


## 2026-12-04 — final exact-head CI lookup after documentation closeout

- Documentation parent SHA: `6cf221e37c09ea66449449a22482da2fdc030607`.
- Exact-head Push #2390 / run `47298868578` and PR #2391 / run `47298875812` were each returned as pending in one-time lookups. No polling. The functional code checkpoint remains `8ca8e0fba8549eaa1a8a2e955eedb1683d2d450c`; its Push #2380 / run `47298530159` was also pending at the prior one-time lookup.
- Re-fetched Chapter 07, its regression test and the C11 diagnostic after the code commit: blobs `3acafdabc5763545b88a1a2c55fe56f3238a8774`, `27ced0148f8869db97034366f757d5d88062a9d3`, and `9a0128e8a8f7ae574e6e46e58a88693ac5d4f778`. Re-fetched the experiment log, PROJECT_STATE, dashboard and operator loop after documentation updates.
- PR #3 remains Open/Draft/Unmerged at parent SHA `6cf221e37c09ea66449449a22482da2fdc030607`; PR #4 remains Open/Draft/Unmerged at `f2c0ca7570818bd2298aad096bed03217123d9d1`.
- This final status-only documentation commit uses `[skip ci]`; it changes no circuit, firmware, model or test implementation. The pending CI results above remain tied to the exact parent SHA, not to this documentation commit.


## 2026-12-06 — artifact inspection and exact-parent CI verification

- Inspected exact C11 KiCad artifact `15823027016` from Push run `47298868578` (code parent SHA `6cf221e37c09ea66449449a22482da2fdc030607`); artifact ZIP SHA-256: `60fbb52618d2b018e06d23a18b32d9085140f1f0521778383be274694effead1`.
- `FootprintNeedsUpdate(DRC=0x01)` is still true; disposable refresh mismatch remains 1→1. Reporter API was not exposed by the installed KiCad 9.0.8 SWIG binding, so exact parity reporter messages are unavailable. Raw getter deltas: board/library footprint orientation 90°/0°, load format 0/20241229, pad 1/2 relative orientation -90°/0°. Because the board instance is rotated 90°, these values are not sufficient to establish a real geometry defect; compare in a normalized local coordinate frame.
- Source PCB SHA-256 before/after: `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`; library SHA-256 before/after: `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`. Both unchanged. No source mutation.
- DRC: one C11 library mismatch, 40 unconnected pads expected for placement-only/no-copper stage, zero footprint errors. ERC: 8 errors / 130 warnings. Keep all 8 source-contract errors visible; no guessed connections.
- Scaffold exact-parent CI: 189 tests passed in 81.635 s. Exact Push `47298868578` and PR `47298875812` both succeeded on the same code SHA. KiCad and all model/switching/independent-MNA jobs succeeded.
- The earlier `edaa2b4d...` run `47296133083` failed five subtests from the same Chapter 07 equation-format test; later plain-text repair plus focused regression passed in the 189-test exact-parent run. The PR #3 tip `7da335f...` is status-only `[skip ci]` documentation over that tested parent; it has no separate CI run.
- Next experiment: compare C11 board/library copies after mathematically normalizing the placed footprint's 90° transform; report per-pad local positions, local orientations, shapes, dimensions, layer sets and graphics. Keep original PCB/library immutable and retain DRC mismatch until evidence proves parity.



## 2026-12-06 — KiCad source-level root cause and disposable normalization candidate

- The prior raw getter report showed board footprint rotation 90° and pads 1/2 `GetFPRelativeOrientation=-90°`, versus library pads 0°. S-expression inspection confirms both pads otherwise match the library in local position, dimensions, shape, drill, layers and pad numbering; local footprint graphics match.
- KiCad's current source explains the mismatch: `PAD::SetOrientation` stores `absolute_angle - parent_footprint_angle`; `SetFPRelativeOrientation` stores the library-frame angle and derives padstack absolute angle by adding parent rotation. `padNeedsUpdate` compares the relative orientation directly. The board's serialized pad angles 0° under a 90° parent therefore produce -90° relative orientation, while the library expects 0°. Expected board serialized angles are 90° for pads 1 and 2. This is a pad-frame serialization mismatch, not a reason to change footprint placement.
- Official source references: https://docs.kicad.org/doxygen/pad_8cpp_source.html (SetOrientation / SetFPRelativeOrientation / GetFPRelativeOrientation); https://docs.kicad.org/doxygen/drc__test__provider__library__parity_8cpp_source.html (padOrientationDiffers / padNeedsUpdate); https://docs.kicad.org/doxygen/test__fp__digest_8cpp_source.html (rotated-footprint parity regression).
- Added a disposable-only candidate experiment and four regression tests. It compares all non-angle pad geometry, converts the board's serialized world angle back to the local frame, compares graphic geometry, writes only the expected two pad-angle values into a temporary board, and checks both KiCad DRC and pcbnew FootprintNeedsUpdate before/after. Original board/library hashes are checked before/after.
- Exact candidate code SHA `8aef438cdbfb03100814afd1510f06b69fdc6f3a`; Push `47625751719` and PR `47625756412` were pending at one-time inspection. The new diagnostic report is included in CI artifacts. No result is claimed yet.
- Original PCB SHA-256: `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`; footprint library SHA-256: `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`. No tracked source mutation was made during this experiment.
- Acceptance before touching source: candidate DRC library mismatch 1→0; pcbnew FootprintNeedsUpdate true→false; local positions, sizes, shapes, drills, layers, nets, UUIDs and graphics unchanged; expected unrouted-pad count unchanged; both original hashes unchanged. Otherwise keep warning.
