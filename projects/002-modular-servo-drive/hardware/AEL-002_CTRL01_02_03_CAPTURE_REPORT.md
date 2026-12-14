## Exact-head validation checkpoint — 2026-12-04 — `ffcb42524d8d1f516e66a567938eabdf3cbdfe0f`

- Push #2234 / run `47253248546` and PR #2235 / run `47253256037`: both exact-SHA runs completed successfully; each inspected once, no polling.
- Scaffold 156/156 passed. CTRL-03 physical-sheet tests passed for four matched differential networks, Field/MCU ground separation, four-terminal Kelvin shunt contract, physical device/every-pin nets and root ADC hierarchy. CTRL-01 symbol-to-TI SPRSP61C Rev.C CSV: 100/100 package pins matched. Four physical pinmap tests passed (AMC1300B DWV8, AMC1311B DWV8, ISO7741F DW16, OPA320 DBV5). CTRL-02 three ISO7741 instances: all 16 pin nets each, enable/power domains separate and disabled.
- PWR-01/PWR-02 switched-model 40→80 samples/switching-period convergence passed. Limits: PWR-01 inductor peak 2%, RMS 0.5%, bus min/max 0.1%; PWR-02 phase RMS 1.5%, peak 1%.
- KiCad 9.0.8 strict netlist: 260 pin-to-net assignments / 59 components, U1 pins 1..100 complete. Schematic-to-PCB check: 70 assignments / 14 footprints match. No copper routing.
- Artifact reports: ERC 141 messages (10 documented errors, 131 warnings; 24 dangling external labels, 103 off-grid warnings); DRC one C11 local-override footprint mismatch warning and 40 unconnected pads; no hard geometry/clearance/silkscreen errors. C11 requires explicit library-vs-instance geometry review; do not silently suppress. Forty unrouted pads are expected at this placement-only stage.
- Run #7 hashes preserved and re-fetched: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- No failing test was demonstrated. Firmware target compilation remains blocked on exact C2000Ware 26.02.00.00.LTS headers/package approval; no target build or hardware claim. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.



## Final checkpoint for current code tree — 2026-12-04

- Current exact branch HEAD: `eb64f9ace04972e508a3f7ca912857597ddecaee`; current branch tree `a4b2d15b4549b8665339023fc97fdf50b70313f9`. Branch was re-fetched after the repair commit.
- Code-tree consistency repair is now present in this HEAD: shunt source test asserts the U/V/W loop templates; PWR-01/PWR-02 switched models default to 80 samples/period and include 40→80 convergence tests; CTRL-01 symbol validator compares all 100 package pin names with the TI SPRSP61C Rev.C CSV; strict KiCad netlist validator requires U1 pins 1..100 in the hierarchy; dedicated CTRL-01 pin-map regression added.
- Exact-head CI for `eb64f9ace04972e508a3f7ca912857597ddecaee`: Push #2232 / run `47253127969` pending; PR #2233 / run `47253134249` pending. Each queried once. No polling. No test or KiCad pass claimed for this SHA until jobs finish and logs/artifacts are inspected.
- Prior exact SHA `7ba85f4...`: KiCad 9.0.8 hierarchical netlist and strict validators succeeded, ERC/DRC policy accepted; scaffold had 154 tests with one source-contract failure. Four physical-symbol pin tests and three original switching tests passed. The test fix and convergence regression on current code still await exact-head CI.
- Loss/thermal/precharge/discharge sensitivities and Chapter 07 worked examples are recorded in PWR-01/PWR-02, Chapter 07, and SOURCE_REVIEW_REGISTER. They remain AEL_ASSUMPTION/MODEL_DERIVED, not part selections or sign-off.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**. No local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.

## Recovery checkpoint — code-tree consistency repair

- The latest tree audit at `92e901f6935de75849a865d41b7843d03c45c44c` found that earlier commits created from a stale base tree had not retained some code changes described in the state notes. Those changes are being re-applied on top of the actual latest branch tree in this commit. Treat earlier narrative mentions as planned/attempted until the current exact-head CI verifies the re-applied files.
- Re-applied together: CTRL-03 shunt test now matches the validator's U/V/W f-string loop; PWR-01/PWR-02 switched-model defaults use 80 samples/period and enforce 40→80 convergence; CTRL-01 100-PZ symbol pin names are checked against the CSV; strict netlist validator checks all U1 pins 1..100 are present; a dedicated CTRL-01 symbol pin-map test is added.
- Latest code CI before this repair: `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` were in_progress at one-time lookup; `9b8dea3...` Push #2228 / `47252784731` pending, PR list empty. No polling. New repair SHA must have its own exact-head checks.

## Latest continuation — CTRL-01 package-pin audit and exact-head CI — 2026-12-04

- Branch re-fetched after each commit. Latest code commit `9b8dea3eb89418056e7d1d47cb3081b143e0e34f`; previous code commit `307361b59631534fb13a5c4e2d70e37cced789be`; power/thermal docs commit `caf499dc4848c205d2d7e87642abf708c8877b61`; test/model correction commit `103c2b2cd6f646e3e709c520576145773684e19e`.
- Exact-head CI observations (each SHA/event queried once; no polling): `103c2b2...` Push/PR returned no runs; `caf499d...` Push #2224 / run `47252466381` pending and PR run list empty; `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` in progress; `9b8dea3...` Push #2228 / `47252784731` pending and PR run list empty. Do not claim these new code changes passed until their own exact-SHA evidence is inspected; no polling.
- The initial `7ba85f4...` CI pair #2220/#2221 both failed only one scaffold test (154 tests, one source-contract mismatch) while the KiCad 9.0.8 job succeeded. All four CTRL-02/03 physical-symbol pin tests and all three initial switched-model tests passed. The four-terminal shunt netlist pin contracts themselves were confirmed correct in the exported netlist.
- Added CTRL-01 audit: all 100 pin names in `TMS320F280039C_PZ.kicad_sym` were independently compared against the 100-row SPRSP61C Rev.C package CSV and matched; a CI validator now enforces all 100 unique physical symbol pins match the CSV. The strict KiCad netlist validator now also requires U1 package pins 1..100 to all appear in the hierarchical netlist, including explicit unconnected pins.
- Switched PWR-01/PWR-02 models default to 80 samples per switching period; 40→80 timestep refinement regression added. Component loss/thermal, DC-link precharge/discharge and independent protection sensitivity calculations are in PWR-01/02 and Chapter 07, all explicitly provisional.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.
## 2026-12-04 — exact physical-symbol and power-design update

- CTRL-02 native child sheet now uses three physical ISO7741F DW-16 symbols: 48/48 package pins labelled, including EN1/EN2 explicit input pins. EN1/EN2 are LOW in their respective grounds; this is not proof of external gate-driver default-OFF or safety integrity.
- CTRL-03 uses three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 physical symbols: 52/52 IC package pins labelled. Differential resistor network values remain provisional; ADC_BIAS_1V65_TBD still has no source circuit. Shunt, 100R/1nF and HV divider remain assumptions.
- CTRL-01 F280039C PZ100 map retains TI SPRSP61C Rev.C physical pin identifiers and audited GPIO/ePWM/eQEP/MCAN/ADC/JTAG allocations. GPIO10–13 are still AEL_ASSUMPTION board-level safety allocations pending generated exact target validation.
- New strict package pin-map tests: `evals/test_ael002_physical_symbol_pinmaps.py`; physical child-sheet regression: `evals/test_ael002_ctrl02_ctrl03_physical_sheets.py`. Both must pass on exact current SHA.
- Footprints remain blank for devices without verified package land patterns; no isolation geometry, creepage/clearance or board copper release is claimed. No stack/route/power activity.
- Run #7 blob IDs remain unchanged: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- New power-stage model work is documentary/simulation-only. NO STACK / NO POWER.


# AEL-002 CTRL-01/02/03 native KiCad capture — tranche 1

**Baseline:** `f4442226d1e1262b294e1202a9ecaa85a15d99c8`  
**Branch:** `agent/ael-002-48v-modular-servo-brief`  
**Status:** native schematic capture candidate; ERC/netlist/DRC validation pending exact-head CI  
**Safety:** **NO STACK / NO POWER**. No assembly, energization, motor drive, HIL or physical test.

## Native CAD changes in this tranche

- Root `AEL-002_CONTROL_BOARD.kicad_sch`: 24 placed symbols, 52 routed wire segments / global net labels, two hierarchical child-sheet references, and a schematic-only TI 20-pin JTAG header plus R3–R7 conditioning.
- `CTRL-02_PWM_TRIP.kicad_sch`: 3 logical 3-forward/1-reverse isolator symbols (36 electrical pins), 38 wires/global labels, and R201 10-kΩ candidate pull-down on isolated gate enable.
- `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`: 3 four-terminal Kelvin shunt symbols, 4 isolated AFE composite symbols (three phase-current plus one bus-voltage), 4 series resistors and 4 shunt capacitors; 56 wires/global labels.
- All candidate footprints are intentionally blank where exact orderable device/package/land pattern is not established. The logical pin numbers in the composite isolator/AFE symbols are **not vendor package pin numbers**.

## CTRL-01 MCU net allocation

Physical PZ pin numbers below are the package pin identifiers from the existing 100-pin pin-map table; GPIO mux setup remains subject to pinned C2000Ware SysConfig generation and source review.

| Function | MCU pad | PZ pin | Net | Status |
|---|---:|---:|---|---|
| ePWM1A / ePWM1B | GPIO0 / GPIO1 | 79 / 78 | PWM_UH_MCU / PWM_UL_MCU | TI mux candidate |
| ePWM2A / ePWM2B | GPIO2 / GPIO3 | 77 / 76 | PWM_VH_MCU / PWM_VL_MCU | TI mux candidate |
| ePWM3A / ePWM3B | GPIO4 / GPIO5 | 75 / 89 | PWM_WH_MCU / PWM_WL_MCU | TI mux candidate |
| eQEP1 A / B / INDEX | GPIO6 / GPIO7 / GPIO9 | 97 / 84 / 90 | EQEP1_A_MCU / EQEP1_B_MCU / EQEP1_INDEX_MCU | existing allocation; mux 5 candidate |
| MCAN TX / RX | GPIO60 / GPIO61 | 44 / 91 | MCAN_TX_MCU / MCAN_RX_MCU | existing allocation; mux 3 candidate |
| Phase U/V/W current ADC | ADCINA0 / ADCINB0 / ADCINC0 | 23 / 41 / 20 | IA/IB/IC_SENSE_ADC_MCU | source mapping; analog range TBD |
| DC-link voltage ADC | ADCINA1 | 22 | VBUS_SENSE_ADC_MCU | divider/isolation TBD |
| Temperature ADC | ADCINA2 | 17 | TEMP_SENSE_ADC_MCU | sensor/bias TBD |
| JTAG TCK/TMS/TDI/TDO | TCK / TMS / GPIO35-TDI / GPIO37-TDO | 60 / 62 / 63 / 61 | JTAG_*_MCU | 20-pin TI Figure 6-26 header symbol captured; connector/footprint TBD |
| Gate enable request | GPIO10 | 93 | GATE_EN_MCU | **AEL_ASSUMPTION** |
| Fault return B | GPIO11 | 52 | GATE_FAULT_B_MCU | **AEL_ASSUMPTION**; aligned to SysConfig run #7 |
| Fault return A | GPIO12 | 51 | GATE_FAULT_A_MCU | **AEL_ASSUMPTION** |
| Trip latch clear request | GPIO13 | 50 | TRIP_LATCH_CLEAR_MCU | **AEL_ASSUMPTION**; aligned to SysConfig run #7 |

The ePWM/eQEP/MCAN assignments are grounded in the existing F280039C power/debug and connector-contract audit, and must still be generated/checked in the exact 100PZ SysConfig project before release. The four GPIO10–13 safety-control assignments are provisional board-level allocations, not a verified final mux configuration.

## CTRL-02 circuit content and limitations

- Three 3F1R logical isolator candidates allocate six PWM paths, GATE_EN, TRIP_LATCH_CLEAR, one spare forward path, two fault returns and one spare reverse path.
- R201 = 10 kΩ is an **AEL_ASSUMPTION** output-side default-OFF pull-down candidate; its value and gate-enable threshold are not validated against a selected gate-driver input.
- Field-side supply is `+3V3_GATE_ISO_TBD`; return is `GND_GATE_ISO_TBD`. No isolation working voltage, CMTI, creepage, clearance, surge category or safety rating is claimed.
- Exact isolator suffix, channel direction truth table, timing/skew, default output state and fault polarity remain to be verified against the selected datasheet.

## CTRL-03 circuit content and limitations

- Three 4-terminal Kelvin shunt symbols are marked 5 mΩ / 2 W candidate (**AEL_ASSUMPTION**); current pulse/thermal rating, Kelvin geometry and footprint remain unapproved.
- Three phase-current AFE composites represent an AMC1300B-class isolation amplifier plus OPA320-class differential-to-single-ended stage as a functional block. These are **candidate architectures**, not package pinouts.
- A fourth isolated voltage AFE composite represents an AMC1311-class bus measurement channel. The HV divider, variant scaling, voltage rating and protection network are intentionally left TBD; no HV return is connected to MCU AGND.
- Each ADC output has a 100-Ω series resistor and 1-nF shunt capacitor candidate (**AEL_ASSUMPTION**). ADC source-impedance/acquisition settling, anti-alias bandwidth, noise and sample timing are not validated.
- `+3V3_FIELD_AFE_TBD` and `GND_FIELD_AFE_TBD` are isolated-side supply placeholders, not an approved supply contract.

## CTRL-01 power/reset/boot/debug boundary

- Existing MCU power and local decoupling labels/components remain preliminary; +3V3_MCU source, +1V2_CORE decoupling implementation and AGND/VSSA/MCU-ground return strategy require review.
- VREGENZ is configured conceptually for internal VREG; no external 1.2-V source is to be connected in that mode.
- XRSn is open-drain and R1 is a 4.7-kΩ pull-up candidate; no supervisor IC has been selected or captured.
- Zero-pin Flash boot remains the provisional policy; no boot strap switches are added. USER OTP/BMSP and recovery/security policy are not finalized.
- J201 is a schematic-only 20-pin JTAG header using TI SPRSP61C Rev.C Figure 6-26 pin numbering. R2=2.2k TMS pull-up; R3/R4=10k TDI/TDO pull-ups; R5=100R PD series; R6/R7=4.7k EMU0/EMU1 header pull-ups. Pin9 RTCK loops to pin11 TCK; pin15 RESET open-drain ties to XRSn; TDIS and EMU2/3/4 are grounded; TRST and KEY are left unconnected. J201 and R3–R7 are schematic-only (on_board=no); physical connector/footprint/placement remain TBD.

## Structural checks performed in authoring

- Parent root file references both child sheet files; child `sheet_instances` paths use the corresponding root/sheet UUIDs.
- Parenthesis/string-balance check passed for all three generated KiCad S-expression files.
- Structural counts: root 24 placed symbols / 52 wires / 52 global labels / 2 child sheets; CTRL-02 4 placed symbols / 38 wires / 38 global labels; CTRL-03 15 placed symbols / 56 wires / 56 global labels.
- A post-generation pin-direction review found that the first root-sheet wire pass extended some labels inward/across adjacent MCU pins. This was corrected in the follow-up root schematic commit by routing each pin outward according to its symbol side (left/right/top/bottom); the 23 original signal wires were retained with corrected endpoints and a 24th wire exposes JTAG_TMS_MCU. The first generated root must not be used as a validation baseline.
- A source-coordinate audit matched **24/24** root MCU signal-wire starts to the intended symbol pin number/name and global-label endpoint. The JTAG header audit matched **18/18** wired J201 pins (pins 2 and 6 are intentionally no-connect); JTAG resistor audit matched **10/10** R3–R7 pin endpoints to their intended pull-up/series nets. A separate hierarchy-name audit matched all **10/10 CTRL-02** and **4/4 CTRL-03** parent/child interface nets. This is a custom authoring-time coordinate/name audit, **not** a KiCad-exported netlist.
- The first generated root-wire direction was found to point inward or across adjacent MCU pins. It was corrected by routing each pin outward according to its symbol side; the current root file is the corrected version. Do not use earlier commits as validation baselines.
- **No KiCad CLI was available in the authoring environment.** Netlist export, KiCad ERC and DRC must be established by exact-HEAD CI; no electrical validation pass is claimed in this report.

## Sources and release gates

- Texas Instruments, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, Figure 5-1 / Table 5-1 and package/pin attributes: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- Existing project pin allocation and audit: `design/TMS320F280039C_PZ_100PIN_PINMAP.csv`, `hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv`, `hardware/F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md`, `hardware/F280039C_CONNECTOR_CONTRACTS.md`.
- CTRL-02/03 design assumptions: `design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md`.

**Release is blocked** on exact 100PZ SysConfig pin/mux confirmation, selected part/package datasheets, power-source contracts, analog range/acquisition calculations, isolation/safety design, connector contracts, exact-head netlist/pin mapping/ERC/DRC, and independent review. No PCB routing or fabrication release is implied.


## Exact-head verification snapshot — a599db41f1e5810330cb06572d033d2ee81d00cd

- Root MCU coordinate audit: 24/24 expected pin endpoints and net labels matched. Four-wire JTAG TCK/TMS/TDI/TDO are all exposed; JTAG_TMS retains its existing pull-up/local net and now also has global label JTAG_TMS_MCU.
- Parent/child global-net audit: CTRL-02 10/10 MCU-side nets matched; CTRL-03 4/4 ADC-side nets matched.
- Push CI #1652 / 46856812865 and PR CI #1653 / 46856823205 target this exact SHA and were Pending with empty jobs lists at last poll. No KiCad netlist/ERC/DRC result is yet available.


## CTRL-01 TI 20-pin JTAG header capture

J201 implements the TI SPRSP61C Rev. C Figure 6-26 standard pin-number contract. Pin1 TMS, pin3 TDI, pin7 TDO, pin9 RTCK, pin11 TCK, pin15 open-drain RESET→MCU_XRSN; pin5 PD is fed from +3V3_MCU through R5=100Ω. R2=2.2k is the TMS pull-up; R3/R4=10k are TDI/TDO pull-ups; R6/R7=4.7k pull up header-only EMU0/EMU1. TCK and RTCK share the same net. TDIS and pins8/10/12/16/17/18/19/20 are grounded; pins2 TRST and 6 KEY are intentionally unconnected. TI notes F28003x does not support MCU EMU0/EMU1, and EMU2/3/4 should be grounded. Target-to-header distance must be <6 in (15.24 cm); buffers may be required if longer or on a multi-device chain. The connector and footprint are TBD; J201 and R3–R7 are schematic-only and not yet on PCB.

**Source:** TI SPRSP61C Rev. C §6.12.6, Figures 6-25/6-26, pp.101–102: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf


## Exact JTAG tranche commit and CI snapshot

- JTAG-native CAD commit: `858e603b81a28880d3372f14f601700e325ca2e3`. Root: 24 symbols, 52 wires/global labels, two hierarchical sheets. J201/R3–R7 are schematic-only pending physical connector contract.
- Authoring-time audits: MCU 24/24, JTAG header 18/18, JTAG resistors 10/10, CTRL-02/03 hierarchy 14/14. No KiCad-exported netlist or ERC/DRC pass claimed.
- Exact-head Push #1658 / 46858267880 and PR #1659 / 46858277695 target this SHA; Pending with empty jobs lists at last poll.


## Latest branch status snapshot

- Latest inspected branch HEAD: `b3b1186d049c2c572bcc5d6e14dac8cb161fdb22`; latest CAD implementation: `858e603b81a28880d3372f14f601700e325ca2e3`.
- Exact-head Push #1660 / 46858449130 and PR #1661 / 46858461818 target b3b1186d049c2c572bcc5d6e14dac8cb161fdb22; both Pending, jobs endpoint empty.
- PR #3/#4 Open/Draft/Unmerged. No KiCad netlist/ERC/DRC pass claimed.


## Exact-head refresh — 2026-12-02 / 1a63d6ad

- Branch: `agent/ael-002-48v-modular-servo-brief`; current inspected HEAD `1a63d6ad279b95c26cd525abba0bda32d1f11877`; main `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- Live file re-fetch confirms root 24 symbols / 52 wires / 52 global labels / 2 child sheets; CTRL-02 4 symbols / 38 wires/labels; CTRL-03 15 symbols / 56 wires/labels.
- Manual authoring-time audits: 24/24 MCU signal pin endpoints, 18/18 JTAG header pins, 10/10 JTAG resistor pins, 10/10 CTRL-02 hierarchy labels, 4/4 CTRL-03 hierarchy labels. This audit is based on symbol coordinates and label names and is NOT a KiCad-exported netlist.
- Exact-head Push #1662 / `46858666930` and PR #1663 / `46858687093` both target this SHA; both are Pending and both jobs endpoints are empty. Combined commit status has no contexts. No CI pass/fail conclusion is available.
- Runtime check: `kicad-cli` and `kicad` are not installed/available. Native netlist export, KiCad pin-to-net comparison, ERC and DRC remain NOT RUN / NOT VERIFIED. Do not infer them from custom parser audits or previous SHA artifacts.
- CTRL-01 power/reset/JTAG capture is present, but exact 100PZ SysConfig mux confirmation is still outstanding. GPIO10–13 remain AEL_ASSUMPTION. Reset supervisor, USER OTP boot/recovery/security, VREF mode and capacitor DC-bias derating remain review gates. C2000Ware installer/export approval was not available at last recorded review; no generated SysConfig project or target build is claimed.
- J201 and R3–R7 are schematic-only until connector MPN/pitch/footprint approval. CTRL-02/03 composite symbol pins are logical design interfaces, not vendor pin numbers; no exact component/package selection is made without official datasheet review. No HV-to-AGND connection; isolation ratings remain TBD.
- Next verification: exact-head KiCad netlist/ERC/DRC; correct errors; pinned SysConfig pinmux audit; finish CTRL-01 release gates. **NO STACK / NO POWER**.


## 2026-12-02 — CI workflow and strict CTRL-01 netlist update

- Current exact HEAD: `058e0182f6b28593ca3f74ada3de75c80e8763b4`. Exact Push #1670 / `46863968871` and PR #1671 / `46863975747` are Pending with empty jobs at last poll; no reports/artifacts yet.
- CI workflow now targets KiCad 9 explicitly and checks CLI version. ERC and DRC loops process every discovered schematic/PCB, aggregate failures, and fail on missing reports. Previous implementation exited inside each loop after the first file; corrected.
- `validate_ael002_netlist.py` now checks 78 root CTRL-01 pin-net assignments including U1 JTAG pins, 18 connected pins on J201 and R3–R7. J201 pins 2 and 6 remain NC. Root-sheet references are explicitly scoped to avoid confusing hierarchical child components with CTRL-01.
- `validate_ael002_pcb_netlist.py` compares only components with non-empty footprint fields. This correctly keeps J201/R3–R7 schematic-only and excludes them from the 14-footprint PCB mapping.
- These scripts have not yet run in KiCad 9. No netlist/ERC/DRC pass is claimed. CTRL-02/03 manual hierarchy-label audit remains 10/10 and 4/4; child-sheet strict pin-to-net comparison remains unimplemented.
- CTRL-01 design review: VREGENZ pin 73 tied low for internal VREG; VDD 4×3.3 µF = 13.2 µF nominal is not approved until DC-bias/tolerance effective capacitance is confirmed against TI's 10-µF minimum / 26.8-µF maximum guidance. XRSn pin 2 uses 4.7-kΩ pull-up candidate; C10 100-nF is DNP and timing review pending; external open-drain supervisor remains TBD. Preserve zero-pin Flash boot; no USER OTP programming or JTAGLOCK policy is committed. VREFHI/VREFLO mode and C11 effective capacitance remain TBD. No arbitrary AGND/GND net tie.
- Repository tree contains no .syscfg project, C2000Ware package or generated pin_map.h. Exact TMS320F280039C / 100PZ SysConfig mux verification is NOT DONE; GPIO10–13 remain AEL_ASSUMPTION.
- No exact CTRL-02/03 parts are selected without closure of external logic levels, fault behavior, common-mode, bandwidth, thermal and isolation requirements. J201/R3–R7 remain schematic-only pending physical connector contract. Isolation ratings TBD; no HV-to-AGND tie.
- **NO STACK / NO POWER**. No physical assembly, energization, motor drive or HIL.


## 2026-12-02 — logical-vs-physical component review

- Official TI package review identified that CTRL-02 U201–U203 are 12-pin logical 3F/1R abstractions, not the 16-pin ISO7741F package; they omit physical EN1/EN2. CTRL-03 U3U/U3V/U3W/U3VBUS are 7-pin functional abstractions, not physical AMC1300/AMC1311/OPA320 pinouts.
- Exact orderable candidates reviewed: ISO7741FDWR (DW-16), AMC1300BDWV (DWV-8), AMC1311BDWV (DWV-8), OPA320AIDBVR (DBV-5). They remain conditional candidates, not selected/released MPNs.
- Logical composite blocks and 4-terminal shunt abstractions are now excluded from BOM/PCB (in_bom=no, on_board=no); no footprint assigned. Physical symbol replacement is a required follow-up after interface and isolation contracts close.
- Key open checks: ISO7741F EN1/EN2 safe-state wiring and channel assignment; AMC1300 differential output-to-ADC conversion; 5-mΩ shunt current/thermal/pulse rating; AMC1311 SHTDN pin and differential output conversion; DC-link divider sizing. No system isolation rating inferred from device withstand values.


## 2026-12-02 — netlist evidence, duplicate reference and exact part review

- Prior KiCad netlist export from stale SHA `644e1490...` showed the old validator omitted 20 connected MCU signal pins. It also reported TDI/TDO/PD/EMU0-related pins/nets as `+3V3_MCU` rather than the expected independent JTAG nets. This is a real unresolved discrepancy; do not make the validator accept the short. The updated contract expects 192 pin-to-net assignments across 39 refs and is not yet run on current SHA.
- The CTRL-03 bus-voltage block previously shared reference U3V with phase-V current AFE. Renamed bus block to U3VBUS; phase-V current remains U3V. Distinct refs now present.
- KiCad workflow continues ERC/DRC after netlist validator failure and uploads netlist plus ERC/DRC artifacts even on failure.
- Old Push #1666 / PR #1667 target `644e1490...`, not current HEAD; both run-level statuses In Progress, KiCad and resistive-zero-event-probe jobs failed, scaffold still In Progress. Current exact-head Push #1678 / PR #1679 target `3a27c77e...`, both Pending with empty job lists.
- Official exact-orderable candidate review is in `AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md`. ISO7741FDWR, AMC1300BDWV, AMC1311BDWV and OPA320AIDBVR remain conditional candidates; logical composite symbols are excluded from BOM/PCB and are not physical package symbols.
- Local KiCad CLI unavailable due DNS failure on package repository; no current netlist/ERC/DRC result claimed.
- Preserve NO STACK / NO POWER; no physical assembly, energization, motor drive or HIL.


## 2026-12-02 — latest snapshot base and CI closeout

- Snapshot base HEAD `2d2e509fe3a9d8b47e8dd120df6846625ae3b85d`; main `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- Exact-head Push #1680 / `46866646464` and PR #1681 / `46866655599`: Pending with empty jobs lists. No artifacts or pass/fail results yet.
- Stale Push #1666 / PR #1667 on `644e1490...`: KiCad and resistive-zero-event-probe jobs failed; scaffold job remains in progress. Do not transfer these results.
- Full-hierarchy validator specifies 192 expected pin-net assignments across 39 refs. It has not yet run on the snapshot SHA. Old netlist showed JTAG TDI/TDO/PD/EMU0 pins/nets resolving to +3V3 rather than intended distinct JTAG nets; keep as unresolved schematic defect pending exact XML review.
- CTRL-03 duplicate ref fixed: U3V is phase-V current, U3VBUS is bus voltage. Exact TI candidate review and package mismatch details are in `AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md`.
- CI now runs all ERC/DRC steps even after netlist failure and uploads netlist/reports on failure. Local KiCad CLI unavailable due DNS failure. No netlist/ERC/DRC pass claimed.
- Exact SysConfig pinmux and CTRL-01 power/reset/boot gates remain open. GPIO10–13 remain AEL_ASSUMPTION. **NO STACK / NO POWER**.


## Exact current SHA checkpoint — 2026-12-02

- Current snapshot base: `64c293dbb9c6982ee7173ada6265cbc0794c77d6`; exact-head Push #1682 / `46866827415` and PR #1683 / `46866839475` both Pending with empty jobs.
- Strict full-hierarchy netlist contract: 192 expected assignments across 39 refs; not executed on this SHA. JTAG TDI/TDO/PD/EMU0 mapping discrepancy from stale netlist remains unresolved.
- CTRL-03 duplicate ref fixed: U3V phase current and U3VBUS bus voltage. Conditional TI MPN/package review recorded. Logical composites excluded from BOM/PCB.
- KiCad 9 workflow is configured to run ERC/DRC and upload reports after netlist failure. Local KiCad CLI unavailable; no current ERC/DRC/netlist pass.
- Exact SysConfig and CTRL-01 power/reset/boot gates remain open. GPIO10–13 AEL_ASSUMPTION. **NO STACK / NO POWER**.


## 2026-12-02 GPIO10–GPIO13 mux evidence

- Datasheet-only facts confirmed: GPIO10=PZ93, GPIO11=PZ52, GPIO12=PZ51, GPIO13=PZ50; relevant ePWM6/7, eQEP1 and MCAN alternatives recorded in `F280039C_GPIO10_13_PINMUX_AUDIT.md`.
- Current board allocation GATE_EN / GATE_FAULT_B / GATE_FAULT_A / TRIP_LATCH_CLEAR on GPIO mux0 remains AEL_ASSUMPTION pending generated SysConfig.
- No .syscfg export or target build; do not claim exact mux verification.


## SysConfig run #7 pin-to-net reconciliation — 2026-12-03

A direct comparison exposed a stale CTRL-01 schematic assignment: the root schematic had GPIO11/PZ52 labelled as `TRIP_LATCH_CLEAR_MCU` and GPIO13/PZ50 labelled as `GATE_FAULT_B_MCU`, while the actual run #7 generated pinmux and strict netlist contract require the reverse. The root schematic was corrected by moving the two MCU global labels to the corresponding pin endpoints:

- GPIO11 / PZ52 → `GATE_FAULT_B_MCU` (input)
- GPIO12 / PZ51 → `GATE_FAULT_A_MCU` (input; unchanged)
- GPIO13 / PZ50 → `TRIP_LATCH_CLEAR_MCU` (output)

GPIO10 / PZ93 remains `GATE_EN_MCU`. The CTRL-02 hierarchical signal names and logical isolator contracts are unchanged. The stale note and table in this report are corrected to match the run #7 pinmux allocation.

This is a logical pin-to-net reconciliation only. GPIO10–13 remain `AEL_ASSUMPTION` as electrical safety interfaces; no active polarity, pull network, isolation rating, gate-driver truth table, TZ routing or safe-state behavior is approved. Exact-head KiCad netlist export and strict validator/ ERC/DRC CI must confirm the changed schematic. **NO STACK / NO POWER.**


## Strict netlist validator correction — 2026-12-03

The package-pin contract in scripts/validate_ael002_netlist.py was also stale: it had U1.50=Fault B and U1.52=Trip Clear, reversing GPIO13 and GPIO11. It is now corrected to U1.50=TRIP_LATCH_CLEAR_MCU (GPIO13/PZ50), U1.51=GATE_FAULT_A_MCU (GPIO12/PZ51), and U1.52=GATE_FAULT_B_MCU (GPIO11/PZ52). The new regression checks these exact validator entries and the schematic global-label endpoints. The KiCad-exported netlist must still pass exact-head CI.



 
## 2026-12-04 — exact-head validation and physical-package gate

- Exact branch SHA `6d866ac990fdc41ee54a9ab7723207d7507f8d84` inherited the verified code/CAD state from Push #2153 / PR #2154 on parent SHA `3dd2f3415956c5873e74368aedc081ed52cebb35`: 192 schematic pin-to-net assignments / 39 components PASS; 70 schematic-to-PCB assignments / 14 footprints PASS; strict C99 CTRL-01 host harness PASS; Python run #7 pinmux validator PASS (100 pins / 15 allocations); 138 scaffold tests PASS.
- Run #7 generated source blobs remain immutable. The child sheets are logical functional capture only; no package-level physical mapping is implied.
- CTRL-02 exact candidate ISO7741FDWR is DW-16. Existing 12-pin 3F/1R logical symbol omits EN1/EN2 and must not receive a DW-16 footprint. Three-channel direction allocation remains 3F/1R per device; enable pins and fail-safe states must be explicitly mapped and verified.
- CTRL-03 conditional candidates are AMC1300BDWV DWV-8, OPA320AIDBVR DBV-5, AMC1311BDWV DWV-8. Existing composite AFE symbols are not physical symbols; no footprint assignment. The 5 mΩ/2 W shunt, 100 Ω series resistor, 1 nF filter and 10 kΩ gate-enable pull-down remain AEL_ASSUMPTION, not approved values.
- Still TBD: actual phase peak/overload/fault current and shunt pulse/thermal rating; AMC1300 differential input range and output conditioning; OPA320 resistor-ratio/noise/settling; C2000 ADC acquisition time; AMC1311 divider, bus envelope and SHTDN state; isolated-side supplies; system working voltage, surge category, pollution degree, altitude, creepage/clearance and required certification.
- Preserve field-side/MCU-side isolation boundaries. HV bus negative must not be tied to MCU AGND. No physical assembly, energization, motor drive or HIL. **NO STACK / NO POWER**.

## 2026-12-04 — physical package symbols and first-order AFE calculations

A reusable native KiCad symbol library has been added at hardware/kicad_lib/AEL-002_CTRL02_CTRL03.kicad_sym:
- ISO7741F_DW16: 16 pins, including EN1=7 and EN2=10, with three forward and one reverse channel pin numbers from TI ISO774x Rev. K.
- AMC1300B_DWV8: exact 8-pin pin map.
- OPA320_DBV5: exact 5-pin pin map.
- AMC1311B_DWV8: exact 8-pin pin map, including SHTDN=3.
- Regression contract: evals/test_ael002_physical_symbol_pinmaps.py asserts all four exact pin maps and the ISO enable / AMC1311 shutdown input types. The test is committed but has not yet been observed passing on an exact-head CI run.

The existing CTRL-02/03 child sheets are intentionally not yet migrated: they still contain logical composite symbols and no footprints. The new library is a source-mapped symbol tranche, not a completed connected schematic. Next CAD step is to replace the logical blocks with these physical symbols, add explicit EN1/EN2 and SHTDN networks, draw the OPA320 difference-amplifier resistor network, then export the hierarchical netlist and compare every pin. Keep footprints blank until exact land patterns and isolation geometry are reviewed.

First-order calculation correction:
- A 5 mΩ shunt reaches the AMC1300B ±250 mV input limit at 50 A instantaneous current.
- At 50 A instantaneous, shunt dissipation is 12.5 W. For a 50 A-peak sine, average dissipation is 6.25 W.
- A nominal 2 W / 5 mΩ shunt corresponds to only 20 A RMS at 2 W before temperature, PCB copper, pulse-energy and derating corrections. Therefore 5 mΩ / 2 W is not a continuous 50 A-peak sinusoidal rating.
- AMC1300B nominal gain 8.2 gives ±2.05 V differential output at ±250 mV input. A conceptual 0.70 differential attenuation around 1.65 V yields about 0.215–3.085 V only under an illustrative 0–3.3 V ADC assumption; it is not a selected resistor network or confirmed ADC range.
- For AMC1311B's 2 V input, a 1.8 V design target yields divider ratios 0.004737 at the assumed 380 V bus and 0.002769 at the assumed 650 V bus. These are separate provisional variant calculations, not released resistor values.

Datasheet provenance:
- ISO774x Rev. K SLLSEP4K, §4 Figures 4-2 / Table 4-1: https://www.ti.com/lit/ds/symlink/iso7741.pdf
- AMC1300 Rev. D SBAS895D, §6 Figure 6-1 / Table 6-1: https://www.ti.com/lit/ds/symlink/amc1300.pdf
- OPA320 Rev. F SBOS513F, §5: https://www.ti.com/lit/ds/symlink/opa320.pdf
- AMC1311x Rev. C SBAS786C, §6: https://www.ti.com/lit/ds/symlink/amc1311.pdf

All calculations retain explicit assumption/provenance status. No shunt rating, ADC range, divider resistor, isolation rating, enable polarity or physical footprint is approved. Keep MCU AGND separate from field-side GND1. **NO STACK / NO POWER**.

## 2026-12-04 — CTRL-02/03 physical child-sheet migration

### Native CAD changes

- CTRL-02 replaced the three 12-pin logical 3F/1R symbols with three ISO7741F DW-16 physical symbols. U201–U203 now expose all 48 package pins and direct pin-coordinate global labels.
- EN1 (pin 7) is tied to MCU-side GND; EN2 (pin 10) is tied to field-side GND. Both domains are commanded disabled/high-impedance. This is not a gate-driver safety proof; external bias and the selected driver's truth table remain required.
- CTRL-03 replaced four logical composites with three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 symbols. This includes an OPA320 stage for the AMC1311B differential output before the single-ended MCU ADC placeholder.
- Each of four channels (phase U/V/W and VBUS) now has a four-resistor difference network: 10 kΩ / 6.98 kΩ / 10 kΩ / 6.98 kΩ. These are AEL_ASSUMPTION values, ratio 0.698; ADC_BIAS_1V65_TBD has no source circuit yet.
- AMC1311B SHTDN pin 3 is tied LOW to field-side GND1 to keep measurement enabled. The HV divider remains TBD; no field-side ground is tied to MCU AGND.
- New physical library registration is present in hardware/sym-lib-table and in the CI global KiCad symbol table. KiCad symbol SVG export step includes the library.
- Footprints remain blank for all new physical ICs and the 16 added difference-network resistors. Existing 5 mΩ / 2 W shunts and 100 Ω / 1 nF ADC RC parts remain unapproved assumptions.

### Source-level verification

- S-expression/string-balance audit: CTRL-02, CTRL-03 and physical symbol library all balanced.
- Coordinate audit: CTRL-02 48/48 package pins have a named net label; CTRL-03 3×8 AMC1300B + 1×8 AMC1311B + 4×5 OPA320 = 52/52 physical pins have named net labels. The 16 added resistor instances have both terminals labelled.
- Added evals/test_ael002_ctrl02_ctrl03_physical_sheets.py to assert all package pin coordinates/net names, enable defaults, field/MCU ground separation, four matched resistor networks, no old logical composite and root ADC net names.
- Updated scripts/validate_ael002_netlist.py to assert the full physical package pin-to-net map and all added component references after the hierarchical KiCad netlist export.
- Updated .github/workflows/ci.yml to register and export the new symbol library in the KiCad CLI container.
- **No actual KiCad CLI export, hierarchical netlist, ERC/DRC, Python test execution or exact-head CI success is claimed.** Exact-head run lookup for the code test commit returned no Push or PR runs; do not transfer results from the previous SHA.

### Outstanding design gates

- Verify exact TI land patterns and isolation geometry before any footprint assignment.
- Obtain exact C2000Ware 26.02.00.00.LTS headers through authorized access; no epwm.h/mcan.h hashes or target compile.
- Keep generated Board_init/MCAN_SYSCFG_init bypass, FD/BRS/loopback OFF, bounded waits and SW_INIT pending bus contract.
- No TZA/TZB or TZ route until exact gate-driver MPN/truth table and hardware default-OFF proof.
- **NO STACK / NO POWER**; no assembly, energization, motor drive, flashing or HIL.

## 2026-12-04 — CTRL-02/03 physical child-sheet migration

### Native CAD changes

- CTRL-02 replaced the three 12-pin logical 3F/1R symbols with three ISO7741F DW-16 physical symbols. U201–U203 now expose all 48 package pins and direct pin-coordinate global labels.
- EN1 (pin 7) is tied to MCU-side GND; EN2 (pin 10) is tied to field-side GND. Both domains are commanded disabled/high-impedance. This is not a gate-driver safety proof; external bias and the selected driver's truth table remain required.
- CTRL-03 replaced four logical composites with three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 symbols. This includes an OPA320 stage for the AMC1311B differential output before the single-ended MCU ADC placeholder.
- Each of four channels (phase U/V/W and VBUS) now has a four-resistor difference network: 10 kΩ / 6.98 kΩ / 10 kΩ / 6.98 kΩ. These are AEL_ASSUMPTION values, ratio 0.698; ADC_BIAS_1V65_TBD has no source circuit yet.
- AMC1311B SHTDN pin 3 is tied LOW to field-side GND1 to keep measurement enabled. The HV divider remains TBD; no field-side ground is tied to MCU AGND.
- New physical library registration is present in hardware/sym-lib-table and in the CI global KiCad symbol table. KiCad symbol SVG export step includes the library.
- Footprints remain blank for all new physical ICs and the 16 added difference-network resistors. Existing 5 mΩ / 2 W shunts and 100 Ω / 1 nF ADC RC parts remain unapproved assumptions.

### Source-level verification

- S-expression/string-balance audit: CTRL-02, CTRL-03 and physical symbol library all balanced.
- Coordinate audit: CTRL-02 48/48 package pins have a named net label; CTRL-03 3×8 AMC1300B + 1×8 AMC1311B + 4×5 OPA320 = 52/52 physical pins have named net labels. The 16 added resistor instances have both terminals labelled.
- Added evals/test_ael002_ctrl02_ctrl03_physical_sheets.py to assert all package pin coordinates/net names, enable defaults, field/MCU ground separation, four matched resistor networks, no old logical composite and root ADC net names.
- Updated scripts/validate_ael002_netlist.py to assert the full physical package pin-to-net map and all added component references after the hierarchical KiCad netlist export.
- Updated .github/workflows/ci.yml to register and export the new symbol library in the KiCad CLI container.
- **No actual KiCad CLI export, hierarchical netlist, ERC/DRC, Python test execution or exact-head CI success is claimed.** Exact-head run lookup for the code test commit returned no Push or PR runs; do not transfer results from the previous SHA.

### Outstanding design gates

- Verify exact TI land patterns and isolation geometry before any footprint assignment.
- Obtain exact C2000Ware 26.02.00.00.LTS headers through authorized access; no epwm.h/mcan.h hashes or target compile.
- Keep generated Board_init/MCAN_SYSCFG_init bypass, FD/BRS/loopback OFF, bounded waits and SW_INIT pending bus contract.
- No TZA/TZB or TZ route until exact gate-driver MPN/truth table and hardware default-OFF proof.
- **NO STACK / NO POWER**; no assembly, energization, motor drive, flashing or HIL.


## 2026-12-04 — exact-head verification attempt from 2900fdc

- Refreshed active branch `agent/ael-002-48v-modular-servo-brief`: starting HEAD `2900fdcfee57d1d5ef5c8180c4b8e88df95c4416`.
- PR #3 is Open/Draft/Unmerged and its head matches this branch/SHA. PR #4 is Open/Draft/Unmerged on `agent/mandatory-session-closeout` at `f2c0ca7570818bd2298aad096bed03217123d9d1`. Neither was merged.
- One-time exact-SHA Push and `pull_request` workflow-run lookups for `2900fdcfee57d1d5ef5c8180c4b8e88df95c4416` returned no runs. No polling; no earlier-SHA CI evidence is transferred.
- Confirmed `.github/workflows/ci.yml` has `push`, `pull_request` and `workflow_dispatch` triggers. The GitHub connector exposes no workflow-dispatch action, but a normal commit pushed to this PR branch is a valid automatic Push/PR CI trigger. The scaffold runner discovers `evals/test_*.py`, including `test_ael002_physical_symbol_pinmaps.py` and `test_ael002_ctrl02_ctrl03_physical_sheets.py`. The KiCad 9.0.8 job exports the hierarchical root schematic netlist and runs `scripts/validate_ael002_netlist.py` plus the PCB netlist validator.
- Therefore the two requested Python tests and KiCad 9.0.8 hierarchical netlist/strict-validator execution are queued to be exercised by the next pushed documentation checkpoint commit; **no execution or pass is claimed until a run for that exact resulting SHA is observed**. If the post-commit run lookup returns no run, record that as an execution blocker and do not poll.
- Re-fetched immutable SysConfig run #7 outputs and confirmed exact Git blob IDs unchanged: `board.c` `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; `board.h` `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; `pinmux.csv` `6c6428813239417ac47904b306b0a98b82a30944`.
- No speculative schematic edits made. CTRL-02 EN1/EN2 remain LOW to their respective grounds; this is not proof of gate-driver safe-off. CTRL-03 10k/6.98k matched networks, `ADC_BIAS_1V65_TBD`, shunts, 100R/1nF RC and bus-divider assumptions remain provisional. Footprints remain blocked pending verified package land patterns and isolation geometry.
- Firmware/toolchain gates unchanged: exact C2000Ware 26.02.00.00.LTS headers are export-approval gated; no 26.00 STS substitution or target adapter. Bypass generated `Board_init()`/`MCAN_SYSCFG_init()`; FD/BRS/loopback OFF; bounded waits; remain `SW_INIT` pending bus contract. No TZA/TZB or TZ routing before exact gate-driver MPN, truth table and hardware default-OFF proof.
- Continue Chapter 07 and source traceability in parallel with CAD verification. **NO STACK / NO POWER**; no assembly, energization, motor drive, flash or HIL.


## 2026-12-04 — final checkpoint after Chapter 07 traceability update

- Latest verified branch HEAD: `051b0a3455033ff53dcaf194267648233bbf0ebb` on `agent/ael-002-48v-modular-servo-brief`. The previous docs-only state checkpoint is `301c8d8cdf57c19bf0a8d07aaf81960316218b9c`.
- PR #3 is Open/Draft/Unmerged and head matches `051b0a3...`; PR #4 is Open/Draft/Unmerged at `f2c0ca7570818bd2298aad096bed03217123d9d1`. Neither merged.
- One-time exact-head Push and pull_request run lookups for `051b0a3455033ff53dcaf194267648233bbf0ebb` both returned no runs. No polling and no transfer of older SHA results. The workflow is configured for push/pull_request, but the connector exposes no workflow-dispatch action; a push-triggered run is not observable in the current lookup.
- Chapter 07 companion §19 now includes the OPA320 differential-to-single-ended worked example: assumed VREF 1.65 V, ratio 0.698 and differential input ±0.50 V produce ideal MODEL_DERIVED outputs 1.999 V / 1.301 V. Common-mode rejection depends on resistor-ratio matching; CMRR, source impedance and ADC settling remain unverified.
- Chapter 00–07 traceability maps companion §§14–19 to CTRL-02/03 packages, shunt/AFE, divider, difference stage, isolation and tests. SOURCE_REVIEW_REGISTER now records exact TI document/revision/section locators for ISO774x SLLSEP4K Rev.K, AMC1300 SBAS895D Rev.D, OPA320 SBOS513F Rev.F and AMC1311x SBAS786C Rev.C with claim limitations.
- Runtime limitation remains: Python 3.13.5 is available, but no repository checkout is mounted and `kicad-cli` is absent. Therefore neither requested Python test nor KiCad 9.0.8 hierarchical netlist export/strict validator has been executed here. Exact-head CI has no run records. **No test or CI pass is claimed.**
- Run #7 immutable generated outputs remain the exact blobs previously re-fetched: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- CTRL-02 EN1/EN2 remain LOW to their respective grounds, without claiming gate-driver safety. CTRL-03 10k/6.98k networks, ADC_BIAS_1V65_TBD, shunts, 100R/1nF RC and divider assumptions remain provisional. No footprints until package land patterns and isolation geometry are verified.
- TI C2000Ware 26.02.00.00.LTS headers remain export-approval gated; no 26.00 STS substitution or target adapter before exact header hashes and compile-only validation. Bypass generated Board_init/MCAN_SYSCFG_init; FD/BRS/loopback OFF; bounded waits; remain SW_INIT pending bus contract. No TZA/TZB or TZ routing without exact gate-driver MPN/truth table/default-OFF proof. **NO STACK / NO POWER**.


## 2026-12-04 — exact-head KiCad CI triage and correction

- At SHA `7e136ecbdff949d5fbf4f58440f5a82bd5935c1e`, Push run `47242525090` was cancelled and PR run `47243032836` failed. Scaffold job `144738257559` passed; both requested physical-symbol and physical-sheet Python tests passed. KiCad job `144738257397` failed.
- Strict netlist failure: RSH_U/V/W four-terminal Kelvin shunt pins 1–4 were absent from expected contract. Added all 12 phase-current/Kelvin P/N pin assignments.
- ERC: 18 errors / 151 warnings. Removed six disconnected CTRL-02 wire fragments and one duplicate-UUID orphan label; source audit found two duplicate UUID values. Tied U203 unused INC.5 and IND.11 inputs to their own ground domains per TI SSZT546. Updated staged ERC allowlist and open-item register to exact remaining external inputs and unresolved power pins.
- Fix commits: `8b47bf97eba72c563d55f2aeccb472150fbe9e6a`, `0bdf6f11585713db1ce70e735141fa67535058dd`. The UUID uniqueness regression test's regex was corrected in the second commit. No later-SHA test/netlist/ERC/CI pass is claimed.
- Remaining warnings at the failed SHA: 109 off-grid endpoints, 26 dangling external global labels, four same-local/global-label warnings. 40 PCB pads remain unrouted at the placement-only checkpoint.
- Run #7 immutable blobs unchanged: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`. **NO STACK / NO POWER**.


## 2026-12-04 — exact-head CI diagnosis and Kelvin-shunt contract correction

- Starting exact HEAD `e21fc134c38cbb37eef664ae1aa003e8546b13ff` was confirmed live on `agent/ael-002-48v-modular-servo-brief`. Push run #2208 / `47247735789` and PR run #2209 / `47247746277` were each inspected once; both failed only in the `scaffold` job. PR #3 and #4 remain Open/Draft/Unmerged; neither was merged.
- Both scaffold logs report 151 tests with exactly one failure: `test_four_terminal_shunt_pin_contract_is_in_strict_netlist_validator`. The validator implemented correct U/V/W four-terminal mapping through an f-string loop, while the source-contract test searched for twelve literal calls. This was an implementation/test representation mismatch, not a measured netlist pin-map defect.
- Corrected the validator to express all 12 RSH_U/V/W pin-to-net contracts explicitly, preserving strict mapping semantics. Fix commit: `1950a64ac59d63d1dbcfe8a48a14258850513342`. Branch HEAD was re-fetched and confirmed at this SHA after the commit.
- On starting SHA `e21fc134...`, both exact-head KiCad jobs succeeded: hierarchical netlist export, strict netlist validation, ERC policy and placement-stage DRC policy. DRC reports 40 expected unrouted pads, one documented C11 local library override, and zero hard geometry/clearance/silkscreen errors. ERC policy remains 13 documented errors / 178 warnings; these are not zero-error electrical sign-off. Scaffold did not pass, so the overall workflows failed.
- The independent Qrr runtime probe, RK4 cross-check, post-Qrr test slice, LIAN regression, resistive zero-event probe, MNA comparison and power-model validation jobs all succeeded on both exact starting-SHA runs.
- New commit requires its own exact-head Push and PR CI evidence; no result from `e21fc134...` transfers to `1950a64...`. Inspect each once, do not poll.
- Preserve run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- CTRL-02 EN1/EN2 remain LOW in their respective domains; this is not gate-driver safety proof. U201/U202 fault polarity and gate-driver MPN remain unresolved. CTRL-03 10k/6.98k, ADC_BIAS_1V65_TBD, shunts, 100R/1nF RC and divider values remain provisional. No footprints until package land-pattern and isolation geometry are verified.
- TI C2000Ware 26.02.00.00.LTS headers remain export-approval gated; no 26.00 STS substitution or target adapter. Bypass generated Board_init/MCAN_SYSCFG_init; FD/BRS/loopback OFF; bounded waits; remain SW_INIT pending bus contract. No TZA/TZB or TZ routing without exact gate-driver MPN, truth table and hardware default-OFF proof.
- Safety boundary remains **NO STACK / NO POWER**: no physical assembly, energization, motor drive, flashing, HIL or external contact. Continue documentary power design, KiCad capture, firmware, simulations and education.


## CTRL-01 package pin audit — 2026-12-04

- Compared all 100 KiCad F280039C PZ symbol pin names with the 100-row SPRSP61C Rev.C package CSV; 100/100 matched, no missing/duplicate package pin numbers.
- Added `validate_f280039c_100pz_pinmap.py` enforcement for all 100 symbol pin names and added full U1 pin-number coverage 1..100 to the strict hierarchical netlist validator. New regression: `evals/test_ael002_ctrl01_symbol_pinmap.py`.
- Existing KiCad 9.0.8 artifact at SHA `7ba85f4...` contained all 100 U1 package pin nodes; the new stricter validator is awaiting exact-new-SHA CI.
- Physical footprint remains provisional pending TI package land-pattern verification. No board routing/stackup or power execution.


## 2026-12-04 — C11 DRC mismatch and exact-head pin-map confirmation

- Push #2236 run 47256198537 and PR #2237 run 47256206070 completed successfully on requested head 2dd4f159c702d0211c69611a807c28e9a4fb9a74; both job logs and both KiCad artifact ZIPs were inspected.
- KiCad 9.0.8 strict validator: 260 full-hierarchy pin-to-net contract assignments / 59 components; U1 package pins 1..100 all present. Schematic-to-PCB: 70 assignments / 14 footprints match; no copper.
- Exported XML contains 318 node pin assignments across 143 nets and 59 components. This broader raw count is not the validator's narrower 260 assignment contract.
- DRC: one lib_footprint_mismatch warning for C11 and 40 unconnected pads; 0 other footprint errors. Direct comparison of the C11 instance against AEL_Passives.pretty/C_0805_2012Metric.kicad_mod found matching pad numbers, centers (±0.925 mm), pad size (0.8 × 1.05 mm), pad layers, F.Fab body (2.0 × 1.25 mm), F.CrtYd (3.0 × 1.9 mm), F.SilkS marks and 3D model path. Remaining differences include library root version/generator metadata and instance path/reference/UUID serialization; no land-pattern geometry mismatch was demonstrated. Repository contract test test_ael002_c11_0805_placement_and_reference_clear_u1_courtyard passes and KiCad job records a one-warning C11 pad-geometry review waiver. Keep warning visible; do not silently suppress or replace footprint. Next: reproduce update-footprint-from-library on a disposable copy and diff normalized S-expressions before deciding whether library refresh is appropriate.
- ERC remains 141 messages (10 documented errors, 131 warnings; 24 dangling external labels, 103 off-grid warnings). DRC 40 unconnected pads are expected placement-only/no-stack state.
- Run #7 generated blobs re-fetched at head f21e45aeb3a915cb59f69dbab0cc851a52d6b3f3 and match: board.c 3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5; board.h ee5c5743f9d13f47b2c38303acd953e89f0fa819; pinmux.csv 6c6428813239417ac47904b306b0a98b82a30944.
- CTRL-01/02/03 physical mapping: U1 100-PZ pins 1..100; CTRL-02 three ISO7741F DW16 instances / 48 package pins; CTRL-03 AMC1300B/AMC1311B/OPA320 52 physical package pins. GPIO10–13 remain AEL_ASSUMPTION safety interfaces, not approved electrical polarity or trip route.
- **NO STACK / NO POWER.**



## 2026-12-07 — C11 tracked-board result and exact-head regression diagnosis

Exact-head Push run `47719914837` and PR run `47719919303` target `5990230b6925f4bf32b029b8278b3170f4d97453`; both concluded **failure**. Scaffold ran 194 tests and failed exactly two C11 tests: (1) tracked-board net assertion compared the raw quoted KiCad S-expression string `"ADC_VREFHI_TBD"` against an unquoted expected name; (2) the zero-degree synthetic fixture intentionally contained one pad while the helper hard-required pads 1 and 2. KiCad job also failed because the disposable experiment required the baseline to reproduce the historical mismatch even though the tracked board was already corrected and clean.

The exact KiCad artifact ZIP `16017515627` (SHA-256 `11080b780bbbf6c58ebf24e0601f2fcea0f2c63086d575ef8258e8609cd74647`) was downloaded and inspected:
- Hierarchical netlist: 3 sheets, 59 components, 141 nets.
- DRC: 0 violations, 40 unconnected pads, 0 footprint errors.
- C11: mismatch 0; `FootprintNeedsUpdate=false`.
- ERC: 8 errors / 130 warnings. Keep ERC separate from DRC.
- Disposable normalization report: baseline and candidate both have mismatch 0 and `FootprintNeedsUpdate=false`; C11 pad-local geometry matches, all 11 graphics match, 40 unconnected pads remain unchanged, and original board/library SHA-256 hashes are unchanged.
- Disposable library-refresh comparison: refreshing the instance from the library changes mismatch 0→1; do not refresh/overwrite the tracked instance.

Corrected the helper to accept any nonempty matching board/library pad-number set (the production tracked-board test still requires exactly pads 1 and 2) and to accept either the historical one-mismatch baseline or the already-corrected clean baseline, while requiring the disposable candidate to finish clean. Corrected the test to unquote net names with `value()` and validate the net code/name separately. Commits: `b129b6d1c6758a459dd03740e67bb24e44d933b4` and `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`.

Exact-head Push run `47720810756` and PR run `47720817876` for `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0` were pending at one-time inspection; do not poll those events or transfer results from the prior SHA. **NO STACK / NO POWER**.



## 2026-12-07 — current physical-symbol capture and ERC reconciliation

The current root project hierarchically links CTRL-02 and CTRL-03. Re-fetched native files at the PR #3 branch head used for this review:
- Root `AEL-002_CONTROL_BOARD.kicad_sch`: blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`, links `CTRL-02_PWM_TRIP.kicad_sch` and `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`.
- CTRL-02 child: blob `866e2fe0af6741bea2ddefd99115b23367d1c1bb`, three ISO7741F DW-16 package-mapped symbol instances U201–U203. Native capture experiment documents 48/48 physical pin labels mapped. EN1/EN2 are tied LOW in their respective domains; external gate-driver bias, supply, fault polarity/timing and safe-off proof remain TBD. Footprints blank.
- CTRL-03 child: blob `6f7abf612f607ce4e3a7a677f1550e196cdf900b`, three AMC1300B DWV-8, four OPA320 DBV-5 and one AMC1311B DWV-8 package-mapped instances. Native capture experiment documents 52/52 physical pin labels mapped. Shunt/resistor/bias values remain assumptions; supply/return, ADC, phase reference, divider and connector contracts remain TBD. Footprints blank.

The exact KiCad artifact `16017515627` on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports 3 sheets / 59 components / 141 nets; DRC 0 violations / 40 unconnected pads / 0 footprint errors; C11 mismatch 0 and `FootprintNeedsUpdate=false`; ERC 8 errors / 130 warnings. The eight ERC pins are U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4 and U3VBUS.2. Warning classes are 103 endpoint_off_grid / 24 global_label_dangling / 3 same_local_global_label. This supersedes older ERC counts in earlier dated records but does not make ERC clean.

No approved BOM/footprints, validated AFE transfer function, external safety interface, copper routing, stack-up, fabrication or hardware test is implied. **NO STACK / NO POWER**.


## 2026-12-07 — fresh exact-head Push/PR KiCad artifact verification

Candidate SHA 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7 completed both exact-head workflows: Push 47722301587 and PR 47722306531, both success. KiCad 9.0.8 artifacts were downloaded independently and inspected: Push artifact 16017608773 (ZIP SHA-256 08ec97ea20a77723b710e7f03cdc1932d471c820c9a88b822b17e1b992e2a693) and PR artifact 16018172364 (ZIP SHA-256 0ca917f87ff62bba2fe1b5bf52441bfb6fcf0f3fd625eb66a1e92a55bdaf41d0).

Both artifacts agree:
- Hierarchical netlist: 3 sheets / 59 unique components / 141 nets.
- ERC: 8 errors / 130 warnings; exact pins U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4, U3VBUS.2.
- Warnings: 103 endpoint_off_grid / 24 global_label_dangling / 3 same_local_global_label.
- DRC: 0 violations / 40 unconnected pads / 0 footprint errors.
- C11 disposable normalization: mismatch 0, FootprintNeedsUpdate=false; original board/library hashes unchanged, local pad geometry and all 11 graphics equal. Library refresh on a disposable copy worsens mismatch 0→1, so no tracked refresh.

Native source blobs re-fetched at the same candidate: root schematic e5e20988baa8b3299ce3f2c768c663b5d2c270a5; CTRL-02 866e2fe0af6741bea2ddefd99115b23367d1c1bb; CTRL-03 6f7abf612f607ce4e3a7a677f1550e196cdf900b; PCB 829e1ad6262d2393179ed3f40c51d44f942d8375. This is a candidate schematic and placement-only board, not a completed electrical interface or fabrication release. The 40 pads remain unrouted. **NO STACK / NO POWER**.


## 2026-12-11 — source-backed CTRL-02 bypass-capacitor capture

- Added six 100-nF schematic-only capacitors to the three ISO7741F devices, one from VCC1 to GND1 and one from VCC2 to GND2 per device, following TI ISO774x Rev.K §8.2.1 Table 8-1.
- TI Figure 8-2 requires each bypass capacitor within 2 mm maximum of its corresponding VCC pin. That physical placement is not yet implemented or verified; all six footprints remain blank and instances remain not-on-board.
- Exact source and mapping are recorded in AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md and AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md. The strict netlist validator and physical-sheet regression now require all six capacitors and their separate supply/return domains.
- This is schematic capture only. It does not approve capacitor MPN/package/voltage rating, isolated supply, creepage/clearance, gate-driver interface, PCB placement, fabrication, or hardware operation. **NO STACK / NO POWER**.


## 2026-12-11 — source-backed CTRL-03 decoupling capture and reference blocker

- Added 16 generic schematic-only capacitors C401–C416 for three AMC1300B and one AMC1311B: 100 nF || 1 µF on each VDD1/GND1 and VDD2/GND2 domain per TI AMC1300 Rev.D §10 / Figure 10-1 and AMC1311 Rev.C §10 / Figure 10-1.
- Added four generic 100-nF capacitors C417–C420 for four OPA320 stages across +3V3_MCU and AGND per TI OPA320 Rev.F §9–10 / Figure 49.
- Strict netlist validation and physical-sheet regression now check all 20 capacitor refs, values and local supply/return nets. All are schematic-only, footprint blank and on_board=no.
- AMC1300 Rev.D also requires GND1 to reference the shunt's INN-side outer lead using a separate trace, while INN connects to the inner Kelvin lead. The present field reference remains TBD; do not connect it to AGND or to the inner Kelvin net by assumption. AMC1311 high-side divider reference is also TBD.
- Effective capacitance under DC bias, exact MPN/package/voltage rating, ESR, PCB placement and local reference routing remain open. No PCB routing or hardware operation. **NO STACK / NO POWER**.


## Session 151 — native CTRL-02/03 contract reconciliation and shunt-placement evidence (2026-12-14)

### Native capture review — source contract drift, no CAD edits

Re-fetched native child sheets at PR #3 HEAD `3de900a18e65c8369554eea654b9a26a3aef1aab`:
- `hardware/CTRL-02_PWM_TRIP.kicad_sch` Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`.
- `hardware/CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch` Blob `587145e424de7bc4075516bf0af03cb3151755d8`.
- Root hierarchical sheet `hardware/AEL-002_CONTROL_BOARD.kicad_sch` Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`.

CTRL-02: U201–U203 are three ISO7741F DW-16 candidate symbols, each with explicit pin labels; channel labels allocate PWM, fault returns, gate-enable and trip-latch-clear candidates. EN1 pin 7 is on MCU GND; EN2 pin 10 is on GND_GATE_ISO_TBD. This matches the package pin map and declared disabled/Hi-Z command, but does not prove gate-driver input bias, gate-driver truth table, or safe-off behavior. The gate-driver MPN and electrical interface remain BLOCKED. No physical footprints.

CTRL-03: native sheet contains three AMC1300B DWV-8 candidates (U3U/U3V/U3W), one AMC1311B DWV-8 candidate (U3VBUS), four OPA320 DBV-5 stages, and three four-terminal Kelvin shunt placeholders. Source contract in `scripts/validate_ael002_netlist.py` maps each shunt pins 1/2 to PHASE_x_IN/OUT_TBD and pins 3/4 to SHUNT_x_P/N; AMC1300B pins 2/3 to SHUNT_x_P/N; pin 4 GND1 to GND_FIELD_AFE_TBD; pin 5 GND2 to AGND. This verifies named pin contracts, not the physical Kelvin terminal geometry or correct phase common-mode.

**Material capture/documentation gap:** TI AMC1300 Rev.D SBAS895D §9.2.2 and §10 / Fig.10-1 require the four-terminal shunt's INP/INN to connect to inner sense leads, with GND1 brought by a separate trace to the outer lead on the INN side. The current net contract leaves GND1 as the independent `GND_FIELD_AFE_TBD` net and does not identify or connect that net to the INN-side outer force terminal. The generic `SHUNT_x_N` label does not prove outer-lead mapping. Do not short GND1 to INN at the IC, merge it to AGND/DC-link negative/PE, or infer a phase bond. Keep each phase unresolved until the exact shunt drawing, terminal orientation, phase placement and high-side supply/reference are defined. No schematic, validator, pin/net, ground or PCB changes in this session.

AMC1311B: pin 3 SHTDN is explicitly tied LOW to GND_FIELD_AFE_TBD in the native sheet, matching the documented measurement-enable state for this capture. This is not a safety shutdown; the high-side divider reference, supply and bus transient envelope remain unresolved.

### Exact B-grade orderable evidence — source status vs stock

TI official package-option addenda dated 2026-02-06 list:
- `AMC1300BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking AMC1300B.
- `AMC1311BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking 1311B.

Official records: [AMC1300 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1300_oa.pdf) and [AMC1311 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1311_oa.pdf). TI product detail pages currently identify the exact orderables as ACTIVE and DWV/8-pin, but report out-of-stock/not available at this inspection: [AMC1300BDWV](https://www.ti.com/product/AMC1300/part-details/AMC1300BDWV), [AMC1311BDWV](https://www.ti.com/product/AMC1311/part-details/AMC1311BDWV). Therefore exact B-grade suffix/package identity and production status are source-supported; immediate purchase availability is NOT established. “Active / Production” is not equivalent to inventory available. No substitution or BOM release.

The grade distinction is material: AMC1300B supports VDD1 3.0–5.5 V, –55°C to +125°C and minimum 100 kV/µs CMTI; non-B AMC1300 has a 4.5–5.5-V VDD1 requirement, –40°C to +125°C and 15-kV/µs minimum CMTI (SBAS895D Rev.D, device comparison table). AMC1311B has its own B-grade accuracy, 3.3-V high-side operation and 100-kV/µs minimum CMTI distinctions in SBAS786C Rev.C. Keep B suffix explicit; no family-name-only substitution.

### Low-side versus in-line phase shunt — authoritative comparison, no topology selection

TI Analog Design Journal SLYT762, “Selecting amplifiers for shunt-based current sensing in 3-phase motor drives” (2019), Figure 1 and Table 1, distinguishes shunts between each bottom switch and GND from in-line motor phase shunts:
- **Low-side:** near-zero common-mode makes a non-isolated amplifier easier/cheaper; can detect shoot-through. The phase-current observation is indirect/discontinuous and available only while the low-side switch is ON; it cannot detect phase-to-GND shorts and cannot average phase current across the entire PWM period for twice-per-PWM current-loop updates.
- **In-line:** direct continuous phase current; supports averaging across the PWM period and detection of phase-to-phase and phase-to-GND shorts. It requires high common-mode input range and high CMRR; TI notes AC-line-fed inverters typically use an isolated approach.
- SLYT762 describes isolated amplifier/delta-sigma approaches for AC-line-fed inverters with 300–1200 VDC links (pp.4–5), while its low-side cost argument assumes the MCU is non-isolated and connected to power GND. These are architecture trade-offs, not a direct approval for this AEL design.

Source: [TI SLYT762 Rev. 1Q 2019](https://www.ti.com/lit/an/slyt762/slyt762.pdf). The AMC1300B datasheet independently specifies ±250-mV differential input, 100-kV/µs minimum CMTI for B grade, and the GND1/INN-side Kelvin-reference arrangement (SBAS895D Rev.D §§6, 9.2.2, 10–11). This makes an isolated in-line arrangement a credible study candidate, not a selected topology or proof that the AEL transient/common-mode envelope is met. Low-side remains a comparison candidate only. No phase shunt placement, DC-link tie, phase-to-ground tie or isolated supply selected.

### Preserved open gates

No gate driver, shunt MPN/rating, divider resistor, resistor ratio, analog bias, ADC schedule, ADC register, footprint, PCB copper or isolation geometry is released. SPRUIW9C Rev.C Chapter 16 remains OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 field/MCU reference boundaries unresolved; CTRL-02 GND expected count 13; malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b` preserved. L1/L2 source/repository evidence is not L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED. NO-CHARGE / NO STACK / NO POWER.
