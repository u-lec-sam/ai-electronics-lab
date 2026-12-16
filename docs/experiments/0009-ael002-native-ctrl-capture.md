# Experiment 0009 — native CTRL-01/02/03 KiCad capture tranche

- Date: 2026-12-02
- Branch: `agent/ael-002-48v-modular-servo-brief`
- Baseline: `f4442226d1e1262b294e1202a9ecaa85a15d99c8`
- CAD commits: initial tranche `f6774d0279a1238c950739cceac3bf301c5cf653`; corrected root wire direction `908826770cb5829aef16bf7cbd04e024424b3ff7`; JTAG TMS breakout / current CAD SHA `a599db41f1e5810330cb06572d033d2ee81d00cd`.

## Implementation

- Root `AEL-002_CONTROL_BOARD.kicad_sch`: 24 outward-routed wires/global labels and two hierarchical child-sheet references; 18 placed symbols.
- `CTRL-02_PWM_TRIP.kicad_sch`: three 3-forward/1-reverse isolator logical candidates, 36 isolator electrical pins, 38 wires/global labels including two 10-kΩ gate-enable pull-down terminals; 4 placed symbols total.
- `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`: three 4-terminal Kelvin shunt logical symbols, four isolated AFE composite logical symbols, four 100-Ω series resistor candidates and four 1-nF shunt capacitor candidates; 15 placed symbols, 56 wires/global labels.
- `AEL-002_CTRL01_02_03_CAPTURE_REPORT.md`: signal mapping, source basis, assumptions, limitations and release gates.

## MCU mapping

- TI SPRSP61C Rev. C Figure 5-1 identifies the 100-pin PZ package pinout; Table 5-1 defines muxed signal/pin attributes.
- ePWM candidate allocation: GPIO0/1 PZ79/78, GPIO2/3 PZ77/76, GPIO4/5 PZ75/89.
- eQEP1: GPIO6/7/9 PZ97/84/90. MCAN: GPIO60/61 PZ44/91.
- ADC: A0 PZ23, B0 PZ41, C0 PZ20; VBUS A1 PZ22; temperature A2 PZ17.
- JTAG: TCK/TMS/TDI/TDO PZ60/62/63/61.
- GPIO10–13 PZ93/52/51/50 for gate-enable, latch-clear and two fault returns are **AEL_ASSUMPTION** pending generated SysConfig verification.

## Correction and authoring-time audit

- Initial root-wire generation had incorrect outward direction for some MCU pin sides and could have crossed adjacent pins. It was corrected before any electrical-validation claim; use only the current root file.
- Custom coordinate audit parsed the embedded MCU symbol and matched **24/24** root wire starts to the correct MCU pin number/name and corresponding global-label endpoint; zero unmatched.
- Hierarchy global-net name audit matched **10/10 CTRL-02** and **4/4 CTRL-03** parent/child interface nets.
- These custom audits are not a KiCad-exported netlist. No KiCad CLI was available in the authoring environment.

## Candidate and safety boundaries

- CTRL-02 logical isolator pins and CTRL-03 AFE composite pins are not vendor package pin numbers. Exact MPN suffix, package, footprint, CMTI, isolation working voltage, creepage/clearance, field-side supplies and connector pinout remain TBD.
- Shunt (5 mΩ / 2 W), series resistor (100 Ω), capacitor (1 nF), and gate-enable pull-down (10 kΩ) are AEL_ASSUMPTION candidates, not approved ratings. No HV return is tied to MCU AGND.
- PCB remains placement-only, unrouted; no physical validation.

## Exact-head CI

- Push #1652 / 46856812865 and PR #1653 / 46856823205 target exact CAD SHA `a599db41f1e5810330cb06572d033d2ee81d00cd`. Both were Pending and the jobs endpoint returned an empty list at last poll.
- Earlier CI runs on superseded SHAs were cancelled when newer commits were pushed; do not transfer those outcomes to the current SHA.
- Netlist export, KiCad ERC and DRC remain unverified. Next: inspect exact-head CI/artifacts, fix actual errors, then finish CTRL-01 power/reset/boot/JTAG and 100PZ SysConfig validation.
- PR #3/#4 remain Open/Draft/Unmerged. **NO STACK / NO POWER**.


## Branch status refresh

- Latest inspected branch HEAD: `b98ca109f720e01b02971832e7d45dfe20e32a9b`.
- Exact-head Push #1654 / 46857084636 and PR #1655 / 46857095256 target this SHA; both Pending with empty jobs lists at last poll.
- CAD implementation SHA remains `a599db41f1e5810330cb06572d033d2ee81d00cd`; manual coordinate audit 24/24 and hierarchy label audit 14/14. KiCad netlist/ERC/DRC not yet verified.


## CTRL-01 JTAG completion tranche — TI Figure 6-26

- Added a 20-pin JTAG header symbol J201 to root CTRL-01 with TI SPRSP61C Rev. C Figure 6-26 pin numbers. The connector and footprint remain TBD; J201 is schematic-only (`on_board=no`).
- Added R3/R4 10-kΩ TDI/TDO pull-up candidates, R5 100-Ω PD series candidate, and R6/R7 4.7-kΩ header-side EMU0/EMU1 pull-up candidates. Existing R2=2.2-kΩ TMS pull-up is retained.
- Wired TCK↔RTCK loopback, RESET open-drain to MCU_XRSN, TDIS and EMU2/3/4 plus header grounds to GND. TRST and KEY are intentionally no-connect.
- Custom audit: 18/18 J201 wired pins mapped to expected nets; 2/20 header pins (TRST, KEY) intentionally no-connect. R3–R7: 10/10 pin endpoints mapped to intended pull-up/series nets.
- TI notes EMU0/EMU1 are not MCU signals on F28003x; these pull-ups are header-side only. Header target distance <6 in; buffers may be needed if longer or on multi-device chain. Optional 22-Ω series resistors are only needed for high emulation speeds around 35 MHz; not included in the current typical-speed capture.
- Source: TI SPRSP61C Rev. C §6.12.6 and Figures 6-25/6-26, pp.101–102, https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf.
- Physical connector MPN, pitch, keying, footprint, board placement and final probe/cable contract remain TBD. NO STACK / NO POWER.


## JTAG CAD commit / CI snapshot

- JTAG tranche committed as `858e603b81a28880d3372f14f601700e325ca2e3`; root 24 symbols / 52 wires/global labels. J201/R3–R7 remain schematic-only pending connector and footprint contract.
- Custom audits: 24/24 MCU signal pins, 18/18 JTAG header pins, 10/10 JTAG resistor pins, 14/14 child hierarchy interface labels.
- Exact-head Push #1658 / 46858267880 and PR #1659 / 46858277695 Pending; jobs endpoint empty. KiCad netlist/ERC/DRC not yet verified.


## Latest branch status snapshot

- Latest inspected branch HEAD `b3b1186d049c2c572bcc5d6e14dac8cb161fdb22`; latest CAD implementation `858e603b81a28880d3372f14f601700e325ca2e3`.
- Exact-head Push #1660 / 46858449130 and PR #1661 / 46858461818 Pending with no jobs returned. Netlist/ERC/DRC not verified.



 
## 2026-12-04 — package-level review and validation closeout

- Exact-head validation is now available on the descendant of the CAD tranche: parent SHA `3dd2f3415956c5873e74368aedc081ed52cebb35`, Push #2153 / `47063069178` SUCCESS and PR #2154 / `47063075513` SUCCESS. Netlist: 192 schematic assignments / 39 components; PCB: 70 matching assignments / 14 footprints; staged ERC/DRC policies passed.
- CTRL-01 strict C99 host harness and Python run #7 pinmux validator passed in scaffold; full scaffold suite ran 138 tests. Run #7 generated files remain immutable.
- Exact part review confirms current CTRL-02/03 child sheets are logical abstractions, not physical pinouts. ISO7741FDWR is DW-16 (current 3F/1R symbol has 12 pins and omits EN1/EN2); AMC1300BDWV DWV-8, OPA320AIDBVR DBV-5 and AMC1311BDWV DWV-8 (current AFE composite is 7 logical pins). Do not assign physical footprints until exact symbols, pin numbers and enable/shutdown states are mapped.
- Shunt, RC and pull-down values remain AEL_ASSUMPTION; no approved current/thermal or ADC settling design. Isolation working voltage, creepage/clearance and environmental requirements remain TBD. Keep HV bus negative isolated from MCU AGND.
- NO STACK / NO POWER; no physical assembly, power application, motor drive or HIL.

## 2026-12-04 — package pin symbol tranche

- Added hardware/kicad_lib/AEL-002_CTRL02_CTRL03.kicad_sym with four package-mapped symbols: ISO7741F DW-16, AMC1300B DWV-8, OPA320 DBV-5 and AMC1311B DWV-8.
- Re-fetched library blob: 1a0e9eadd248a976fec9f68b7926181434fca00a. Pin counts verified from committed source: 16 / 8 / 5 / 8, with sequential physical pin numbers. Added evals/test_ael002_physical_symbol_pinmaps.py; the test asserts exact number/name mappings and enable/shutdown electrical input types. Python test has not yet run in CI for the final branch SHA.
- Existing child-sheet symbols remain logical and unconnected to this new library. No physical symbol placement, netlist export or KiCad ERC/DRC result is claimed for this tranche. Footprints remain blank.
- Analytical correction: 5 mΩ reaches ±250 mV at ±50 A, but a 2 W resistor at 5 mΩ is only 20 A RMS at 2 W before derating. A 50 A-peak sine dissipates 6.25 W average. Do not treat the AFE full-scale input as a shunt thermal rating.
- AMC1300B output differential magnitude is nominally ±2.05 V at full-scale (gain 8.2); conceptual 0.70 attenuation + 1.65 V bias gives 0.215–3.085 V only for an illustrative 0–3.3 V ADC. AMC1311B divider ratios for 1.8 V input are 0.004737 (assumed 380 V) and 0.002769 (assumed 650 V). All remain MODEL_DERIVED / AEL_ASSUMPTION.
- Official TI sources: ISO774x Rev.K SLLSEP4K; AMC1300 Rev.D SBAS895D; OPA320 Rev.F SBOS513F; AMC1311 Rev.C SBAS786C. URLs are listed in the CTRL-02/03 circuit design contract.
- TI C2000Ware 26.02.00.00.LTS remains unavailable without export approval; no exact headers or target compile. Generated MCAN init bypass, FD/BRS/loopback OFF, bounded waits, SW_INIT pending bus contract. No TZ actions/routes. **NO STACK / NO POWER**.

## 2026-12-04 — physical CTRL-02/03 child-sheet migration

- Replaced CTRL-02 U201–U203 with ISO7741F DW-16 package symbols. All 16 pin numbers per device have coordinate-matched net labels (48/48). EN1 pin 7 is tied to GND_MCU; EN2 pin 10 to GND_GATE_ISO_TBD. Both output domains are commanded disabled/high-impedance; external gate-driver input bias and exact truth table remain a release gate.
- Replaced CTRL-03 logical AFE blocks with 3× AMC1300B DWV-8, 4× OPA320 DBV-5 and 1× AMC1311B DWV-8. Every physical pin is labelled (52/52); field-side GND1 and MCU-side GND2/AGND remain separate. AMC1311B SHTDN pin 3 is tied LOW to field-side GND1 for measurement enable.
- Added four explicit difference-amplifier networks, each 10 kΩ / 6.98 kΩ / 10 kΩ / 6.98 kΩ. Ratio 0.698. ADC_BIAS_1V65_TBD is only a net label; no reference source has been designed. All 16 resistor footprints remain blank and values are AEL_ASSUMPTION.
- Existing 5 mΩ / 2 W shunts and 100 Ω / 1 nF ADC RC placeholders remain assumptions. No current rating, thermal rating, ADC acquisition or bus-divider design is released.
- Registered AEL-002_CTRL02_CTRL03 in project sym-lib-table and KiCad CI global symbol table; added its SVG export check.
- Added evals/test_ael002_ctrl02_ctrl03_physical_sheets.py; updated scripts/validate_ael002_netlist.py for the physical pin maps and expanded component set. The exact-head run lookup at code SHA ee7fc48402d79cf2a4640ae8d4b92516f5d05f37 returned no Push/PR runs; no Python test, KiCad netlist, ERC/DRC or CI pass is claimed.
- Authoring-time source audit confirms balanced S-expressions and coordinate labels for all 48 CTRL-02 pins and 52 CTRL-03 IC pins; resistor terminals are labelled. This is not exported netlist validation.
- TI C2000Ware 26.02.00.00.LTS headers remain export-approval gated; no target adapter. Generated init bypass, FD/BRS/loopback OFF, bounded waits, SW_INIT; no TZ routing. **NO STACK / NO POWER**.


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


## 2026-12-04 — exact-head CI evidence and correction

PR run `47243032836` at SHA `7e136ecbdff949d5fbf4f58440f5a82bd5935c1e` failed, while Push run `47242525090` was cancelled. Scaffold job `144738257559` succeeded and both requested tests passed; KiCad job `144738257397` failed.

The netlist failure was caused by missing expected pin contracts for the four-terminal RSH_U/V/W Kelvin shunts. The ERC report had 18 errors / 151 warnings: six orphan wire errors, six undriven input errors and six undriven power-pin errors. CTRL-02 source audit found two duplicate UUID values and six disconnected wire fragments. Removed the fragments and duplicate orphan label; tied U203 unused inputs to their own grounds per TI SSZT546; corrected staged ERC allowlist and the open-item register. Exact new-head CI is still required.

Correction commits: `8b47bf97eba72c563d55f2aeccb472150fbe9e6a`, `0bdf6f11585713db1ce70e735141fa67535058dd`. **NO STACK / NO POWER**.
