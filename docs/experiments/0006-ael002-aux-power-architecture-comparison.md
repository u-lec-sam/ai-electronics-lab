# Experiment 0006 — AEL-002 auxiliary power architecture comparison

- Date: 2026-11-30
- Baseline branch: `agent/ael-002-48v-modular-servo-brief`
- Baseline candidate HEAD: `0aebc886bccfca4ffa68a76e3581913e5a63b320`
- Exact-head Push CI: run `46381290175`, both scaffold and KiCad jobs success.
- Artifact: `15357994403` (`kicad-validation-reports-0aebc886bccfca4ffa68a76e3581913e5a63b320`), re-downloaded and inspected.
- Netlist inspection: 13 components; 43 connected pin-to-net assignments on six connected nets; 100 U1 pin entries include 57 unconnected U1 pins and are not counted as connected assignments.
- ERC: 0 errors / 0 warnings.
- DRC: 0 geometric violations; 37 unconnected pads; 0 footprint errors. The 37 unrouted pads are expected for the placement-only, no-copper PCB; they are not evidence of a routed board.
- PR-triggered CI for this exact SHA was not observed. Push CI only is claimed.

## Problem

The schematic contains `+3V3_MCU` and internal `+1V2_CORE` nets but no implemented external 3.3-V source. Candidate interface devices may require +5V_IF and/or an isolated +5V_BUS_ISO rail. The product input class (3-phase 380 VAC / single-phase 220 VAC) does not specify the control-board auxiliary source.

## Hypothesis

A source-neutral rail-partition architecture can be compared and documented without inventing a 24-V/48-V input, assuming a mains-derived rail, or selecting regulators and isolation components. Distinguishing the main-power-to-control-board isolation boundary from the controller-to-communications-bus isolation boundary prevents a false claim that one isolated auxiliary supply automatically isolates CAN.

## Work performed

- Inspected the current native KiCad netlist artifact, ERC and DRC reports rather than relying only on the PR description.
- Re-read the upstream source decision, low-voltage topology options, interface power-domain plan and TI-backed candidate supply requirements.
- Compared five source architectures: external regulated 3.3 V, external regulated 5 V, separate low-voltage DC auxiliary (range TBD), isolated auxiliary from the main power module, and mains/DC-link-derived offline isolated supply.
- Mapped mandatory `+3V3_MCU`, conditional `+5V_IF`, conditional isolated `+5V_BUS_ISO`, internal `+1V2_CORE`, and separate control/analog/bus/chassis return domains.
- Recorded protection, startup/brownout, EMI/surge, thermal and isolation review dependencies without assigning component values or ratings.

## Result

Created `design/AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md`. The recommended current action is to freeze only the functional rail partition: +3V3_MCU mandatory, +5V_IF conditional on selected 5-V interface loads, +5V_BUS_ISO conditional on an isolated bus interface. This is not a selection of upstream source architecture A–E.

## Open product input

The upstream source type, nominal/minimum/maximum voltage, continuous/peak power, isolation relationship, startup/hold-up/brownout and transient/EMI envelope remain unknown. This blocks regulator, fuse, connector, input protection and isolation-component selection. No 24-V, 48-V or mains-derived source is assumed.

## Acceptance / safety

- [x] Source alternatives and unknowns are explicit.
- [x] +3V3_MCU / +5V_IF / isolated +5V_BUS domains are distinguished.
- [x] Main-power-to-control isolation is distinguished from controller-to-CAN-bus isolation.
- [x] Internal +1V2_CORE is not treated as an external supply.
- [x] Exact-head Push CI and artifact inspected.
- [ ] PR-triggered CI for this SHA: not observed.
- [ ] Upstream source contract: user/product input still required.
- [ ] Regulator/input-protection selection: blocked until source contract is known.

NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware tests.


## 2026-12-02 continuation — native-file audit and model-scoped iX7NH reference

- Refreshed repository identity: default branch main at `7262e002473f1cc39924d5c803ba9ee557f6b819`; PR #3 Open/Draft/Unmerged at head `3460e3c886df0b346da03190f6936dc2daab4f0d`, 987 commits ahead / 0 behind main. PR #4 Open/Draft/Unmerged at head `f2c0ca7570818bd2298aad096bed03217123d9d1`; do not merge either PR.
- Exact PR #4 run #1474 (`46822207811`) on head `f2c0ca7570818bd2298aad096bed03217123d9d1`: scaffold job success (repository contract tests and C syntax check passed); KiCad job success with KiCad install/ERC/DRC skipped because this PR has no KiCad files. This validates the closeout candidate workflow, not AEL-002 CAD.
- Earlier PR #4 run #1469 (`46822072323`) was on prior candidate SHA `fb3807cf8f58c3f5cc686756b38aa115da9ff1ef`, not the corrected head. It failed one repository-contract assertion due to wording mismatch. The corrected head's later run #1474 passed; do not transfer the earlier failure to the corrected SHA.
- PR #3 current PR run #1459 (`46812310240`) checked out synthetic merge SHA `43f5b16668481d565375e6f5bf89362847ee900d`, merging PR head `3460e3c...` into main `7262e...`. Qrr, RK4, Lian, and independent MNA jobs succeeded. The resistive zero-event probe failed its unchanged event-key equality assertion: event-key sequence lengths differed (9,952 / 19,881 / 39,980) and the first differing event index appeared at 6 for the first timestep pair. Scaffold and post-Qrr slice were cancelled; they are not passes.
- The same PR #3 run exported and validated the schematic netlist successfully and ERC succeeded. KiCad DRC failed because the placement validator reported unexpected categories `courtyards_overlap` and `lib_footprint_mismatch`; artifact `15570694359` was uploaded. Do not claim DRC pass. The raw report also listed expected unrouted/unconnected pads for this no-copper placement board; those are distinct from the two unexpected categories.
- Re-fetched actual native files at PR #3 head: schematic blob `f63c55ba3bf5e637eb0c0ddfb3cac8558289359b` (54,472 chars) and PCB blob `662b80e693c3c0debc59aaa4768cbb97e9f2dc00` (56,386 chars). Schematic labels include `+3V3_MCU`, `+1V2_CORE`, `GND`, `AGND`, `MCU_XRSN`, `JTAG_TMS`, and `ADC_VREFHI_TBD`. PCB net table contains only `+1V2_CORE`, `+3V3_MCU`, `AGND`, `GND`, `JTAG_TMS`, `MCU_XRSN`, and `ADC_VREFHI_TBD`. `+5V_IF`, `+5V_BUS_ISO`, and an auxiliary power-entry connector are absent from the native board files. This corroborates the documented source blocker; it is not inferred from prose alone.
- Added a bounded reference finding from the official LS Mecapion iX7NH Korean manual Ver.1.1: the documented 100–400 W / 200-V block diagram shows a separate AC 200–240-V control-power path at C1/C2; AL-43 specifies C1-C2 voltage 200–240 Vac. This is a model/size-specific AC control-power input precedent only. It does not establish SELV/PELV, DC output, galvanic isolation, or an AEL-002 input requirement. Do not transfer these values to iX7M/iX700M or all iX7NH variants.
- Standardized one low-voltage topology drawing from ambiguous `+5V_BUS` to canonical `+5V_BUS_ISO` for ISO1042 VCC2. Added regression assertions for the canonical rail name and model-scoped iX7NH caveats. Test execution is pending exact-head PR CI.
- Product-level source type/range, available power, isolation relationship, startup/hold-up/brownout, transient/EMI envelope, and chosen optional interface loads remain unresolved. No regulator, fuse, connector, protection component, or isolation rating is selected.
- Safety: **NO STACK / NO POWER**. No assembly, energization, motor drive, HIL, or hardware tests.


## 2026-12-02 continuation — iX7M single-phase 230-V evidence and iX700M source gap

- Added official LS ELECTRIC technical-data evidence for iX7M: *Derating iX7M with Single Phase 230 VAC* (2025-03-11) states the multi-drive is designed for 3-phase 220/230-V operation and, for single-phase 230-V use, routes L/N to L1/L3 for main power and L/N to C1/C2 for control power. Maximum-torque derating is model-specific. This is separate AC control-power input evidence, not a low-voltage DC output or proof of galvanic isolation.
- Confirmed the official LS Mecapion manual library lists iX7M DRIVE Manual Ver1.3 and iX700M DRIVE 400[V] Manual Ver1.4. The iX700M detail page identifies `[LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf`, uploaded 2026-09-16. The official attachment endpoint returned an access-error page during this pass; no model-specific C1/C2 rating was extracted. Keep iX700M control-power voltage/frequency/tolerance/sequence/isolation TBD; do not infer from iX7NH or iX7M.
- Design implication: AEL-002's 3-phase 380-V and single-phase 220-V product variants need separate variant-specific upstream control-power contracts. Reuse of the low-voltage controller rail partition is possible only after each variant's source, isolation boundary, power budget, startup and fault behavior are specified. No C1/C2 AC input has been added to the native AEL-002 controller schematic.
- Updated `AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md` with iX7M and iX700M evidence boundaries and added contract assertions. Exact-head PR CI for the latest changes remains pending; no test pass is claimed.
- Official sources: LS ELECTRIC iX7M single-phase 230-V technical sheet https://sol.ls-electric.com/uploads/document/17416883819620/Technical%2BData%2Bfor%2BiX7%2BSeries%2Bwith%2B230VAC%2Bsingle%2BPhase%2B2025.03.11.pdf#page=3 ; LS Mecapion manual library https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo ; iX700M Ver1.4 detail https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12652.
- **NO STACK / NO POWER**. No physical assembly, energization, motor drive, HIL or hardware tests.

## 2026-12-02 continuation — official iX700M DC24V control-power presentation and CI reconciliation

- Retrieved an inspectable official LS Mecapion presentation, *서보 드라이브 신제품 소개(iX7M, iX700M)* (presentation metadata 2024-04-01), hosted on the LS ELECTRIC document domain. The iX700M connection-view labels separate control-power terminals DC24V/DC24G; the Converter Unit text says 3-phase AC 380–480 V is rectified to a DC535–675 V bus and separate DC24V control power is passed through the bus-bar to Drive Units. The Drive Unit text says it uses that DC24V bus. This is a model-family benchmark for nominal DC24V control power only; the slide does not specify allowable DC input tolerance/current/power, startup/hold-up/brownout, transient/EMI, ambient limits or isolation. It does not identify C1/C2 as the iX700M control-power terminals.
- The official iX700M Ver.1.4 manual detail page still identifies the 2026-09-16 attachment, but the attachment endpoint returns “잘못된 접근입니다”. Ver.1.4 body-level C1/C2 or DC24V tolerance, startup and isolation details remain inaccessible/TBD. Do not transfer the presentation's nominal DC24V to AEL-002 or other iX7 variants.
- Official source URLs and exact scope are recorded in AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md and docs/academy/SOURCE_REVIEW_REGISTER.md. AEL-002 source type/range/power/isolation/startup/transient/ambient contract remains unresolved; mandatory +3V3_MCU, conditional +5V_IF, conditional isolated +5V_BUS_ISO, and internal +1V2_CORE remain unchanged. Native KiCad files still do not implement an auxiliary source or +5-V rails.
- CI reconciliation: Push run #46797207876 on SHA 90239a99d285682dd902854e7bc18c0dba54d8ba completed Qrr success, Lian success, KiCad success, resistive-zero-event failure, scaffold cancelled. KiCad job log confirms netlist export/validation, ERC and DRC all completed; DRC reported 0 geometry/clearance/silkscreen violations, 37 expected unrouted pads at the no-copper placement checkpoint, and 0 footprint errors; artifact 15565502614. Therefore the prior PR CI #1459 DRC validator failure (courtyards_overlap, lib_footprint_mismatch) belongs to its older synthetic merge SHA 43f5b166... / PR head 3460e3..., not to this later Push SHA.
- The resistive probe on SHA 90239a99... ran the three timestep simulations in 1.524 / 3.172 / 6.441 s, produced 9,952 / 19,881 / 39,980 raw current-zero events, and failed the unchanged ordered event-key equality assertion. This is raw phase-current sign-crossing chatter/over-counting evidence, not proof of a diode commutation topology change or a 30-minute runtime cause. Scaffold was cancelled at its 30-minute cap after the Qrr test printed OK; no later unittest start or summary was logged, so the active stalled test remains unconfirmed.
- Latest branch candidate identified from the active conversation and commit metadata: 12f5b7daeede73df211d4d37847434f9c5d81762 (docs: close out Chapter 07 operator task). Exact-head PR workflow lookup and combined status for 12f5b7... returned no PR runs/status contexts; Push CI cannot be enumerated by the connected workflow-run wrapper. Exact Push/PR CI for that SHA is therefore unverified. A pending PR run #1504 (46823251444) is associated with the prior SHA 9a2335528f75ae1e9418a80474dfb090c175d782; jobs endpoint returned empty. Do not transfer it to 12f5b7....
- NO STACK / NO POWER; PR #3/#4 remain Open/Draft/Unmerged; no physical assembly, energization, motor drive, HIL or hardware tests.



## 2026-12-02 — correction: latest PR DRC categories traced to C11 placement and library metadata

- Complete KiCad job log for PR run #1459 / run ID 46812310240 confirms netlist export, 47/47 schematic pin-to-net assignments, 47/47 PCB pad-net assignments and ERC all passed. DRC failed on exactly two categories: `courtyards_overlap` between U1 (100,100) and C11 (91,108), and `lib_footprint_mismatch` for C11's AEL_Passives 0805 footprint. It also listed 40 unconnected pads, expected at the no-copper placement checkpoint.
- The overlap was geometric: U1 courtyard left edge is x=91.7 mm; C11's 3.0×1.9 mm courtyard centered at (91,108), 180°, overlaps U1's lower-left courtyard corner. The mismatch was a metadata divergence: embedded C11 footprint had a TDK-specific description/tags while the library copy still had generic metadata; nominal pad geometry and numbering matched.
- Corrective candidate now committed: align library description/tags with the embedded C11 candidate; move C11 to (90.5,107), rotate 90°. The rotated courtyard's right edge is x=91.45 mm, giving 0.25 mm clearance to U1's x=91.7 mm courtyard edge. Pad 1 remains ADC_VREFHI_TBD toward U1. Regression test added for this clearance and metadata match.
- No validator categories, thresholds or expected unconnected-pad counts were weakened. Exact-head DRC and regression test remain pending; no fix is claimed until the new exact SHA completes KiCad CI.
- Historical Push #46797207876 on SHA 90239a99... had KiCad success with 0 geometry violations / 37 expected unconnected pads / 0 footprint errors, but that result predates the current 0805 C11 placement. It does not validate the current C11 corrective candidate.
