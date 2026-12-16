# F280039C PZ native KiCad checkpoint — 2026-11-29

**Preliminary capture only. NO STACK / NO POWER. Not for fabrication.**

The custom symbol has 100 pin numbers generated from the repository pin-map CSV. The provisional footprint has 100 pads at 0.50 mm pitch. Its 1.50 × 0.30 mm pad dimensions are placeholders, not a TI-approved recommended land pattern. The current native schematic contains U1, C1–C10, R1/R2 and ERC-only PWR_FLAG markers; MCU supply/ground/reset/JTAG nets and passive connections are captured. The PCB contains 13 footprints with net assignments but no copper segments or zones. External PWM/ADC/eQEP/MCAN I/O remains unwired.

TI SPRSP61C Rev. C §5.1 Figure 5-1 confirms 100-pin PZ top-view numbering; its package table gives 16 × 16 mm nominal envelope and 14 × 14 mm body. TI mechanical drawing PZ (S-PQFP-G100), 4040149/B, gives 0.50 mm pitch, lead width 0.17–0.27 mm, lead length 0.45–0.75 mm, body 13.80–14.20 mm and overall span 15.80–16.20 mm. This is a package outline, not a recommended PCB land pattern. Final land geometry requires IPC-7351 land-pattern goals, assembly process capability and current supplier drawing review.

Candidate pin muxes: ePWM1A/B GPIO0/1 PZ79/78; ePWM2A/B GPIO2/3 PZ77/76; ePWM3A/B GPIO4/5 PZ75/89; ADCINA0/B0/C0 PZ23/41/20; ADCINA1/A2 PZ22/17; eQEP1 A/B/INDEX GPIO20/21/23 PZ48/49/81; MCAN_TX/RX GPIO50/51 PZ9/10; JTAG TCK/TMS/TDI/TDO PZ60/62/63/61. Verify exact C2000Ware/SysConfig, silicon revision/errata and board resource conflicts.

Connector contracts remain TBD: PWM/fault logic levels, polarity, fail-safe state, timing and isolation; ADC range/source impedance/bandwidth/protection/reference; encoder electrical standard/supply/common-mode/termination/frequency/cable; MCAN transceiver/VIO/bitrate/termination/common-mode; JTAG header/target reference/adapter/isolation; external 3.3-V source tolerance/current/sequencing/isolation. No voltage or isolation is guessed.

Next: complete the external PWM/ADC/eQEP/MCAN interface contracts and associated circuits, resolve external supply and AGND/GND tie strategy, then review final land-pattern geometry and placement. Do not add copper until stack-up, return-path and isolation domains are explicitly approved.


## 2026-11-30 electrical/mux/errata update

- Added 100-row pin electrical audit CSV based on SPRSP61C Rev. C Tables 5-1, 5-4 and 5-5.
- Corrected eQEP1 A/B/INDEX to GPIO6/7/9 PZ97/84/90 mux 5. Selected MCAN GPIO60/61 PZ44/91 mux 3.
- GPIO50/51 PZ9/10 are valid MCAN mux5 but overlap eQEP1 A/B mux1; they cannot be assigned to both simultaneously. Earlier GPIO20/21/23 eQEP candidate withdrawn.
- Added power/reset/boot/debug design basis and explicit connector contracts. No circuits have yet been wired in native schematic; no board nets/copper.
- SPRZ496E Rev. E (2026-08) silicon revision 0 advisories tracked: BOR/XRSn, CMPSS/AGPIO/ADC, ePWM trip/blanking, eQEP index/direction and MCAN same-ID Tx order.
- cJTAG is supported with TMS/TCK; TDI/TDO can be repurposed as GPIO in cJTAG.


## 2026-11-30 native schematic netlist and PCB pad-net checkpoint

Exact PR #3 HEAD at validation: `1ba0771332ce6810efce295c2c03c4203e3bbece`.

- KiCad CLI exported the committed schematic to XML netlist in GitHub Actions run [46341931762](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46341931762).
- `scripts/validate_ael002_netlist.py` passed: 43 pin-to-net assignments across 13 components (U1, C1–C10, R1, R2).
- `scripts/validate_ael002_pcb_netlist.py` passed in the same CI job. Direct inspection of the committed PCB confirms the same pad-net map and 13 footprints.
- ERC report: 0 errors, 0 warnings.
- DRC report: 0 geometry/clearance/silkscreen violations, 37 unconnected pads, 0 footprint errors. The 37 unconnected pads are expected because this is a placement-only, no-copper checkpoint.
- [Netlist and ERC/DRC reports](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46341931762/artifacts/15342745449).

### Symbol electrical-type correction

The custom symbol's 100 pin types are now checked against the audit CSV by `scripts/validate_ael002_symbol_pin_types.py`. TI SPRSP61C Rev. C Table 5-1 and §6.13 support the following corrections:

- Pin 16 B3/VDAC and analog-only pins 35–42 are input-only; the symbol types were changed from bidirectional to input.
- Pins 22/23 support ADC input and buffered DAC output mux alternatives; the audit records them as bidirectional.
- Pins 61/63 remain bidirectional in the generic symbol because GPIO37/GPIO35 are GPIO I/O defaults; TDO/TDI JTAG mux directions are separately documented as output/input.

The 100-pin type match is a symbol/audit consistency check, not proof that every alternate mux is selected or that the external circuit is complete. Exact-HEAD CI must rerun after these changes. **NO STACK / NO POWER**.


## Exact-head revalidation after symbol synchronization — 2026-11-30

- Candidate HEAD: `def82a0728414e29e9adb8adc6bd59ea92221eb8`.
- Push CI [46379606437](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46379606437) passed the scaffold and KiCad jobs. The symbol validator confirms the external 100-pin symbol, embedded schematic copy and CSV audit agree.
- Netlist export and strengthened netlist validator passed. ERC: 0 errors / 0 warnings. DRC: 0 geometric violations, 37 unconnected pads, 0 footprint errors. Artifact: [15357942377](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46379606437/artifacts/15357942377).
- The 37 unconnected pads are the expected ratsnest at the placement-only stage. No copper or zones exist; no routing/fabrication claim is made.
- PR-triggered CI for this exact SHA was not observed. Push CI is the only confirmed exact-head run.
