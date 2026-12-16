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


# Experiment 0011 — device-loss arithmetic, C11 footprint comparison and CI #2236/#2237

- Parent HEAD: 2dd4f159c702d0211c69611a807c28e9a4fb9a74; device-loss core commit: f21e45aeb3a915cb59f69dbab0cc851a52d6b3f3.
- Push #2236 / run 47256198537 and PR #2237 / run 47256206070 completed successfully; each inspected once, no polling. Both KiCad artifact ZIPs downloaded and inspected.
- Scaffold 156 tests passed on Push and PR. Physical tests: CTRL-01 100/100 pin names; CTRL-02 three ISO7741F DW16 / 48 package pins; CTRL-03 four matched difference networks, Field/MCU ground split, Kelvin 4-terminal contract and all physical device pin nets; four symbol pinmaps. PWR-01/PWR-02 40→80 refinement passed. Lian, MNA, RK4 and Qrr jobs passed.
- KiCad 9.0.8: strict validator 260 scoped pin-to-net assignments / 59 components; U1 pins 1..100 all present. PCB check 70 schematic assignments / 14 footprints match; no copper. Raw XML 318 node assignments / 143 nets. ERC 141 messages (10 errors, 131 warnings; 24 dangling external labels, 103 off-grid). DRC one C11 library mismatch warning, 40 unconnected pads, zero other footprint errors.
- C11 geometry compare: pad positions ±0.925 mm, size 0.8×1.05 mm, layers, fab outline, courtyard, silk and 3D model path match library. Metadata/path/reference/UUID serialization differs; no land-pattern geometry mismatch demonstrated. Repository C11 placement/courtyard test passed and CI records documented pad geometry waiver. Keep warning visible; do not change footprint until a disposable-copy KiCad update/diff explains the metadata mismatch.
- New module scripts/ael002_device_loss_thermal.py computes per-device MOSFET/IGBT conduction, switching and gate losses plus single-device steady-state thermal path. Five synthetic-only tests cover equations and invalid inputs. Actual MPN, operating-point datasheet curves and per-device current/event histograms remain unselected/unimplemented.
- Added PWR-01/02 loss worksheets, protection coordination matrix, Chapter 07 synthetic worked example, firmware GPIO10–13 signal contract, source review record and session state.
- Run #7 blobs re-fetched at f21e45aeb3a915cb59f69dbab0cc851a52d6b3f3: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- Next: integrate per-device current/event histograms; use exact MPN datasheet curves; develop coupled transient heatsink network; disposable C11 update-footprint reproduction; exact C2000Ware 26.02 LTS header/toolchain approval and target compile remain gates. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.


## Final session checkpoint — 2026-12-04 — exact head 3f7c6a6a805797e70d5b6c84111f587f502acb2e

- Device-loss calculation core commit: f21e45aeb3a915cb59f69dbab0cc851a52d6b3f3. Documentation/state commit: 3f7c6a6a805797e70d5b6c84111f587f502acb2e.
- New loss/thermal host tests executed in the cloud Python environment: 5/5 passed. This local compute check supplements but does not replace exact-head GitHub Actions.
- Exact-head Push #2240 / run 47258623190 was pending; PR #2241 / run 47258628890 was queued at last inspection. No polling. Both runs target 3f7c6a6a805797e70d5b6c84111f587f502acb2e.
- All ten documentation blobs and both new code/test blobs were re-fetched at 3f7c6a6a805797e70d5b6c84111f587f502acb2e and verified present. Run #7 board.c/board.h/pinmux.csv blob hashes still match exactly.
- C11 mismatch remains a visible single warning with matching land-pattern geometry; no unverified footprint mutation. Device-specific loss API is ready for exact MPN data; per-device PWM event-current extraction and coupled thermal model remain incomplete.
- PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**. No local-device access or external contact.


## Exact-head diagnosis and engineering continuation — 2026-12-04 — code checkpoint 82c0be7

- Starting exact branch HEAD b2b50e824ab01689de791590dc65539fc16b7542 was re-fetched. Push #2242 / run 47258818041 and PR #2243 / run 47258825090 were each inspected once; both failed overall. No polling.
- Both scaffold jobs ran 161 tests and failed two Chapter 07 plain-text equation subtests because new §§0.5–0.6 contained escaped math delimiters. The failure was documentation formatting, not a numerical calculation. The sections were rewritten using plain-text/Unicode equations.
- Device-loss/thermal unit tests passed 5/5. PWR-01/PWR-02 switched-model validation, Qrr/RK4/Lian/MNA and resistive-zero-event probes passed.
- KiCad 9.0.8 jobs succeeded for hierarchical netlist export, strict pin-to-net validation, ERC policy and placement DRC policy. Strict netlist / physical pin mapping remains the current evidence boundary; DRC reports one visible C11 library mismatch warning and 40 unrouted pads. ERC findings remain documented; neither report is board sign-off.
- Both artifact ZIPs were downloaded and inspected. Push artifact 15804318697 SHA-256 b82efcbab500c43b4d3568631704674c3fee1c7a5486cae03b7cf0b91296ec7f; PR artifact 15804493658 SHA-256 5e9ca2b69cf456a0ae8516d45ba14a1807d33deeaa3a67f429273008e60479a1. Both contain only the hierarchical netlist, ERC report and DRC report; they do not contain the board/library pair needed for an interactive update-from-library experiment. No disposable-copy KiCad update experiment is claimed.
- Added scripts/ael002_switching_event_thermal.py and evals/test_ael002_switching_event_thermal.py. The new trace module separates PWR-01 boost switch/diode RMS and gate-edge current; PWR-02 U/V/W upper/lower transistor and antiparallel diode current; rejects complementary gate overlap; and computes a one-pole N×N coupled transient thermal response. Synthetic tests cover six branch allocations, events and thermal coupling. Exact device energies and thermal matrices remain unsourced/TBD.
- Chapter 07 §§0.5–0.8, PWR-01/02 loss worksheets, CTRL-01 fail-closed architecture and SOURCE_REVIEW_REGISTER were updated. Offline trace analytics cannot arm PWM or clear OST. GPIO10–13 polarities, gate-driver MPN/truth table, comparator thresholds, blanking and TZ route remain TBD. C2000Ware 26.02.00.00.LTS headers remain export-approval gated.
- Run #7 hashes remain immutable: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- Commits: trace model 0cab7fdf5202553dec39fb147eb91a924aa40203; Academy/PWR documents e2acfa6e9a48a1c74a18b96b5edb7d8120c53f83; firmware/source/state 82c0be7d69af5448aad1eaab56888ba3a4ec89fa. Each branch update used expected-head protection and was re-fetched.
- Next: inspect exact-head Push/PR for the current branch once each; no polling. If scaffold fails, fix only demonstrated test/runtime defects. Then extend device-specific datasheet curve interpolation and multi-pole Ztheta only when exact MPN and source data exist; reproduce C11 update-from-library only with disposable board/library copies. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.


## Exact-head closeout after trace/thermal extension — 2026-12-04

- Starting code checkpoint b44027fa55d86f12ccdbf7fdcc7c515f0f073cba has exact-head Push #2250 / run 47260936343 and PR #2251 / run 47260943827 IN_PROGRESS at one-time lookup. No polling and no test result claimed.
- Branch state docs commit 739cc84bcfb0cf9b8cc6f224a218574d753f29e5 records that observation. Branch must be re-fetched before the next task; this experiment record is then committed as a follow-up documentation checkpoint.
- The earlier #2242/#2243 pair failed only two Chapter 07 escaped-math readability subtests (161 tests, 2 failures) while all dedicated PWR/physical/KiCad jobs succeeded. New sections were rewritten to plain-text/Unicode formulas. The new trace/thermal tests await their own exact-head CI result.
- Push and PR KiCad 9.0.8 artifact ZIPs both contain only the hierarchical netlist, ERC and DRC reports. DRC: one visible C11 lib_footprint_mismatch warning, 40 unrouted pads, zero other footprint errors/hard geometry errors. The interactive C11 update-from-library experiment remains NOT RUN because no board/library pair was present in the artifact and no GUI operation was performed.
- Trace model provides PWR-01 boost switch/diode RMS and edge current; PWR-02 U/V/W upper/lower transistor/diode sign partition and 12 device branch metrics; one-pole N×N coupled thermal response. Six synthetic tests added. No exact device energy or thermal constants supplied.
- Run #7 generated hashes re-fetched at b44027fa55d86f12ccdbf7fdcc7c515f0f073cba and unchanged: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.


## Final exact-head observation — 2026-12-04 — ef559ac1323bdd866c1bf393061631ef9ee543c2

- Latest verified branch HEAD before this state-only commit: ef559ac1323bdd866c1bf393061631ef9ee543c2.
- Exact-head Push #2254 / run 47261169336: IN_PROGRESS at one-time inspection. Exact-head PR #2255 / run 47261179814: QUEUED at one-time inspection. No polling and no completion claim.
- Prior code checkpoint b44027fa55d86f12ccdbf7fdcc7c515f0f073cba had Push #2250 / run 47260936343 and PR #2251 / run 47260943827 both IN_PROGRESS at one-time inspection. No polling.
- PR #3 remains Open/Draft/Unmerged with head ef559ac1323bdd866c1bf393061631ef9ee543c2. PR #4 remains Open/Draft/Unmerged with head f2c0ca7570818bd2298aad096bed03217123d9d1.
- Four changed implementation/documentation commits are 0cab7fdf5202553dec39fb147eb91a924aa40203, e2acfa6e9a48a1c74a18b96b5edb7d8120c53f83, 82c0be7d69af5448aad1eaab56888ba3a4ec89fa, and b44027fa55d86f12ccdbf7fdcc7c515f0f073cba; experiment closeout commit ef559ac1323bdd866c1bf393061631ef9ee543c2.
- Chapter 07 escaped-math test defect on starting SHA b2b50e8 was corrected. The new PWR-01/PWR-02 switching-event and coupled thermal model tests are awaiting exact-head Actions evidence. Do not claim a pass until #2254/#2255 complete.
- Run #7 generated blobs remain exactly unchanged: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- C11 library mismatch remains a visible warning; the two CI artifact archives contained no board/library pair, so the interactive disposable-copy update-from-library experiment remains not run.
- Device MPN, Eon/Eoff/Qrr/Coss, sourced coupled multi-pole Ztheta, detailed diode recovery, exact gate-driver truth table and C2000Ware 26.02 LTS target compile remain open. NO STACK / NO POWER; no local device, physical work, flash, HIL or external contact.


## Exact-head CI and datasheet/thermal continuation — 2026-12-04 — b1a321f

- Starting exact branch HEAD a5cd6c86b88e434576a5419ee198d9d55f6ad00e was confirmed. Push #2256 / run 47261291663 and PR #2257 / run 47261296743 were each inspected once, no polling; both completed successfully.
- Both scaffold jobs ran 167 tests / 167 passed. The six PWR-01/PWR-02 switching-event and one-pole coupled thermal tests all passed on both runs; existing device-loss tests passed 5/5. Chapter07 plain-text equation contract passed. C parameter_store and parameter_payload_v1 host tests passed.
- CTRL physical tests passed: F280039C PZ100 100/100 symbol pin names match datasheet CSV; three ISO7741F instances have all 16 pin nets; CTRL-03 four matched difference networks, ground separation, Kelvin shunt and every physical device pin-net check passed.
- KiCad 9.0.8: 260 full-hierarchy pin-to-net assignments across 59 components; U1 pins 1–100 present; 70 schematic-to-PCB pad-net assignments across 14 footprints; no copper. ERC=141 messages (10 documented open-interface/power errors, 131 warnings; 24 dangling labels and 103 off-grid warnings). DRC=one C11 lib_footprint_mismatch warning and 40 unconnected pads; no hard geometry/clearance/silkscreen errors. Not fabrication readiness or electrical sign-off.
- Push artifact 15807430442 SHA-256 a03d8284dad15852b17810cd6dc6803e8e95b7bbe5849fdf3449003370af58cf; PR artifact 15806168843 SHA-256 5bcf18347617fd562c33e8837e9af5b64ffde4b075180fb035638962fa6f84c8. Each archive has only netlist/ERC/DRC reports, no board/library pair. The source board and C11 library files exist in the repo, but the cloud container has no KiCad CLI/GUI, so disposable-copy Update Footprint from Library was NOT run.
- Added exact-MPN reference dataset and bounded temperature interpolation: C3M0025065D + C3D16065A for PWR-01, C3M0032120K1 + C4D40120D for PWR-02. These are reference pairs, not BOM selections. Exact test conditions, typical values, Qg, RθJC and diode forward-voltage references are recorded in PWR docs and SOURCE_REVIEW_REGISTER. 25°C switching energy points are chart-digitized estimates with ±10% engineering reading uncertainty; 175°C points are tabulated typical values. Current mismatch/extrapolation is rejected. New test module has not yet run in CI at the new code SHA.
- Added a generic multi-pole N×N Foster source-to-junction simulator and tests. Manufacturer ZθJC plots identified for the four reference MPNs, but no Foster coefficients have yet been digitized/fitted. Shared-heatsink cross-transfer coefficients are also unsourced. No thermal pass claim.
- Commits: MPN bounded reference model ab68339412bce584625dd4775a12a5b3bf4f4f17; multi-pole thermal transfer a0137fc746dcdb5caedd23ca592309cc0897a47e; PWR/Academy/source review b1a321f5d984423e1085a01d0c8779e92a24b473. Each branch update used expected-head protection and was re-fetched.
- Run #7 immutable hashes: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.


## Latest branch checkpoint — 2026-12-04 — 9ce9b6f

- Latest verified implementation/documentation head: 9ce9b6f67cfd6ab86e1e8f7b81917df1556ae4b1.
- Exact-head Push #2264 / run 47269511998 and PR #2265 / run 47269517035 were each inspected once and are PENDING. No polling; no pass/fail claim for this SHA.
- The preceding exact-head Push #2256 / run 47261291663 and PR #2257 / run 47261296743 both completed SUCCESS on SHA a5cd6c86b88e434576a5419ee198d9d55f6ad00e. Both scaffold jobs were 167/167; new trace tests, prior loss/thermal tests, physical pin-map tests and Chapter 07 text-format checks passed. KiCad 9.0.8 mapping and artifact details are recorded above.
- Implementation commits: bounded MPN reference model ab68339412bce584625dd4775a12a5b3bf4f4f17; multi-pole thermal simulator a0137fc746dcdb5caedd23ca592309cc0897a47e; PWR/Academy/source review b1a321f5d984423e1085a01d0c8779e92a24b473.
- New bounded datasheet reference tests and multi-pole thermal tests are committed but await exact-head CI. Do not claim their pass until #2264/#2265 complete.
- Run #7 hashes re-fetched at 9ce9b6f and unchanged: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- PR #3 and #4 remain Open/Draft/Unmerged. C11 Update Footprint from Library remains not run: KiCad CLI/GUI unavailable in the cloud container; no original board changed. NO STACK / NO POWER.


## PWR-01 bridge diode trace extension — 2026-12-04

- Added `accumulate_single_phase_bridge_diode_trace`: four branch currents D_A_POS, D_B_NEG, D_B_POS, D_A_NEG are selected by V(A)-V(B) polarity and signed line current. Nonzero current opposite to passive bridge polarity is rejected.
- Added explicit-edge current histogram helper with underflow/overflow counts; boost switch/diode extractor optionally emits histograms with caller-supplied edges.
- Added two tests: expected four-diode branch RMS and histogram counts; invalid bridge-current polarity rejection. These tests are committed but not yet executed by exact-head GitHub Actions.
- Limits: ideal bridge allocation only; no line-inductor/source impedance, commutation overlap, reverse recovery, surge or MPN-specific bridge Vf/Zθ. Do not reuse the C3D16065A boost reference as an assumed bridge device.


## Latest engineering checkpoint — 2026-12-04 — b481926

- Current verified branch HEAD: b4819267aa101e4ead81c58706fc81ac93a66863.
- One-time exact-SHA Push/PR workflow lookup for b481926 returned no runs for either event. No polling; no CI result is available for the new MPN-reference, multi-pole thermal or PWR-01 bridge-histogram code yet.
- Starting requested CI SHA a5cd6c86b88e434576a5419ee198d9d55f6ad00e: Push #2256 / run 47261291663 and PR #2257 / run 47261296743 each inspected once, both SUCCESS; both scaffold jobs 167/167. Prior trace and thermal tests, physical pin maps and Chapter 07 equation contract passed. KiCad 9.0.8 netlist/physical mapping jobs passed with the previously recorded ERC/DRC open findings.
- New MPN reference module contains exact manufacturer test-point conditions for study pairs C3M0025065D/C3D16065A (PWR-01) and C3M0032120K1/C4D40120D (PWR-02). These are not final BOM selections. It uses bounded temperature interpolation, fixed test-current enforcement and manufacturer C3D16065A diode VT/RT model. 25°C switching energy values are graph-digitized ±10% reading estimates; 175°C values are tabulated typicals. No current extrapolation.
- New N×N multi-pole Foster source-to-junction simulator is implemented; no manufacturer Foster coefficients have been fitted yet. Datasheet ZθJC curves are identified, but curve digitization and shared-heatsink cross-transfer remain open.
- PWR-01 bridge trace extension separates D_A_POS/D_B_NEG on positive line polarity and D_B_POS/D_A_NEG on negative polarity, validates passive bridge current sign, and returns per-device RMS/average/peak/conduction fraction plus explicit-bin histograms. Boost switch/diode extractor can also return caller-binned histograms. New tests cover branch RMS, bins and invalid sign; exact-head CI not yet available.
- Relevant commits: bounded MPN reference ab68339412bce584625dd4775a12a5b3bf4f4f17; multipole thermal a0137fc746dcdb5caedd23ca592309cc0897a47e; manufacturer/Academy docs b1a321f5d984423e1085a01d0c8779e92a24b473; bridge trace code a1ae2a4bec6d0732860be469068217322966bbe5; bridge import corrections 36a11d0c54891d2a4ef9e4c36ae9ace5f280e8eb and 365a8879a72c3a6166d0b2e538430b48b3e888db; bridge docs b4819267aa101e4ead81c58706fc81ac93a66863.
- Final bridge test import was re-fetched and verified to contain a real newline, not a literal escaped sequence. Six changed code/doc files were re-fetched and confirmed at b481926.
- Run #7 immutable hashes re-fetched at b481926: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- PR #3/#4 Open/Draft/Unmerged. C11 Update Footprint from Library remains not run: KiCad CLI/GUI unavailable in cloud container; original board unchanged. NO STACK / NO POWER; no local device, external contact, physical assembly, energization, motor drive, flashing or HIL.
