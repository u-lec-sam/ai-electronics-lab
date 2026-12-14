# AEL-002 CTRL-02 / CTRL-03 exact-part datasheet and package review

**Review date:** 2026-12-02  
**Scope:** TI official datasheets, package pin maps and exact orderable part pages.  
**Decision:** Exact orderable candidates identified; none is yet a released/approved physical part. The existing child-sheet symbols are functional abstractions and must not receive physical footprints.

## 1. Candidate comparison

| Function / logical ref | Exact orderable candidate | Package and pin count | Official evidence | Decision |
|---|---|---|---|---|
| PWM / trip digital isolation U201–U203 | `ISO7741FDWR` | DW wide-body SOIC, 16 pins | ISO774x Rev.K, SLLSEP4K; TI orderable page | Conditional candidate only |
| Phase current isolation U3U/U3V/U3W | `AMC1300BDWV` | DWV SOIC, 8 pins | AMC1300 Rev.D, SBAS895D | Conditional candidate only |
| Phase current output conditioning | `OPA320AIDBVR` | DBV SOT-23, 5 pins | OPAx320 Rev.F, SBOS513F | Conditional candidate only |
| DC-link voltage isolation U3VBUS | `AMC1311BDWV` | DWV SOIC, 8 pins | AMC1311 Rev.C, SBAS786C | Conditional candidate only |

TI's product pages marked these exact orderables ACTIVE at review time. The TI direct-buy pages showed sample/inventory restrictions or out-of-stock status for the queried parts; this is not a distributor-wide availability determination.

## 2. CTRL-02 — ISO7741FDWR

TI's ISO7741 is a 4-channel 3-forward/1-reverse digital isolator. The suffix F selects default-low outputs when input power or signal is lost. The DW package has a 5000-VRMS UL1577 isolation withstand rating; TI describes projected lifetime above 30 years at 1500-VRMS working voltage. The family supports up to 100 Mbps, 2.25–5.5-V supplies, and ±100-kV/µs typical CMTI. These device ratings do not establish the drive's required working voltage, creepage, clearance or safety certification.

**DW-16 pin map (ISO7741F):**

| Pin | Name | Direction / role |
|---:|---|---|
| 1 | VCC1 | Input-side supply |
| 2 | GND1 | Input-side ground |
| 3 | INA | Forward input A |
| 4 | INB | Forward input B |
| 5 | INC | Forward input C |
| 6 | OUTD | Reverse output D |
| 7 | EN1 | Input-side enable |
| 8 | GND1 | Input-side ground |
| 9 | GND2 | Output-side ground |
| 10 | EN2 | Output-side enable |
| 11 | IND | Reverse input D |
| 12 | OUTC | Forward output C |
| 13 | OUTB | Forward output B |
| 14 | OUTA | Forward output A |
| 15 | GND2 | Output-side ground |
| 16 | VCC2 | Output-side supply |

**Critical CAD mismatch:** current U201–U203 symbols have 12 logical pins (A1/A2/A3/B1/B2/B3/B4/A4/VCCA/GNDA/VCCB/GNDB). They are not ISO7741F package symbols. They omit EN1/EN2 and do not preserve TI's 16-pin numbers. Do not assign a DW-16 footprint or netlist map to the existing logical symbol. Replace each with a physical 16-pin symbol, explicitly allocate EN1/EN2 to safe states, map all 3F/1R channels, and then verify the actual symbol-to-footprint pad numbers.

**Functional checks before selection:** confirm the gate-driver input polarity and safe state; prove that default-low and both enable pins produce all six PWM outputs disabled through supply ramp, MCU reset, isolator-side power loss and fault conditions; allocate all reverse channels; verify propagation delay/skew against dead-time requirements; and close each side's isolated supply. The present channel allocation is not a safety proof.

## 3. CTRL-03 — phase-current chain

### AMC1300BDWV

AMC1300B provides a ±250-mV linear differential input, fixed gain 8.2, 3.0–5.5-V high-side supply, 3.0–5.5-V low-side supply, 100-kV/µs minimum CMTI, and up to 5000-VRMS UL1577 withstand. DWV is an 8-pin SOIC. Pin map: 1 VDD1, 2 INP, 3 INN, 4 GND1, 5 GND2, 6 OUTN, 7 OUTP, 8 VDD2.

The current 5-mΩ shunt placeholder reaches 250 mV at 50 A (I = V/R). This is only a range arithmetic check, not a selected current rating: actual phase peak current, overload, switching ripple, fault current, shunt pulse energy, TCR, power derating, Kelvin geometry and thermal path are unknown. Do not select the shunt or finalize gain from this nominal example.

### OPA320AIDBVR

OPA320 is an active catalog candidate in DBV 5-pin SOT-23: pin 1 OUT, 2 V−, 3 +IN, 4 −IN, 5 V+. TI specifies 1.8–5.5-V supply, 20-MHz bandwidth, 10-V/µs slew rate, 150-µV maximum offset and rail-to-rail I/O. It is a single amplifier, not a differential-output isolator. A difference-amplifier implementation needs a resistor network and must be checked for resistor ratio matching, common-mode range, output swing, noise, settling and C2000 ADC sample/hold loading. The current logical AFE block's single ADC_OUT pin does not describe this physical topology.

**Decision:** AMC1300BDWV + OPA320AIDBVR are conditional candidates only. The three phase channels require actual physical symbols, 8-pin and 5-pin footprints, a full pin-to-pad/net map and a verified single-ended ADC conversion design before schematic replacement.

## 4. CTRL-03 — DC-link voltage chain

AMC1311B is a high-impedance 2-V input isolated amplifier with gain 1, 3.0–5.5-V high-side supply, 3.0–5.5-V low-side supply, 100-kV/µs minimum CMTI, and 5000-VRMS UL1577 withstand. The exact candidate `AMC1311BDWV` is an 8-pin DWV SOIC. Pin map: 1 VDD1, 2 IN, 3 SHTDN (active high; internal pull-up), 4 GND1, 5 GND2, 6 OUTN, 7 OUTP, 8 VDD2.

The existing symbol has seven logical pins and omits the physical SHTDN pin; it also collapses differential OUTP/OUTN to one ADC_OUT. It is not a package symbol. The bus maximum, rectifier/PFC/regeneration operating envelope, divider ratio, resistor series count, individual resistor working voltage/power/pulse ratings, high-side supply and differential-output-to-ADC topology remain TBD. No divider or insulation design is released.

**Decision:** AMC1311BDWV is a conditional candidate only. Replace the logical symbol with its exact 8-pin physical symbol and design the divider, shutdown state, decoupling and output conversion from the actual DC-link envelope before selecting it.

## 5. CAD disposition

- U201–U203 and U3U/U3V/U3W/U3VBUS are functional/logical blocks, not single physical ICs. Their schematic instances are marked `in_bom=no` and `on_board=no`; no footprints are assigned.
- RSH_U/RSH_V/RSH_W are logical Kelvin-shunt placeholders, not approved MPNs or footprints; they are marked `in_bom=no` and `on_board=no`.
- No physical footprints or PCB pads are created by this review.
- Exact orderable candidates are recorded for traceability only. No purchase, fit, production or isolation suitability is implied.
- System working voltage, overvoltage category, pollution degree, altitude, CTI/material group, clearance/creepage, surge/transient and required safety standard remain TBD. Do not translate component withstand voltage into a product-level isolation approval.
- Preserve separate field-side and MCU-side supply/ground domains. No HV-to-AGND tie.

## 6. Official TI source register

1. ISO774x Rev.K, SLLSEP4K (March 2016, revised August 2026): https://www.ti.com/lit/ds/symlink/iso7741.pdf
2. ISO7741FDWR exact orderable / DW-16 package: https://www.ti.com/product/ISO7741/part-details/ISO7741FDWR
3. AMC1300 Rev.D, SBAS895D (May 2018, revised May 2022): https://www.ti.com/lit/ds/symlink/amc1300.pdf
4. AMC1300BDWV exact orderable / DWV-8 package: https://www.ti.com/product/AMC1300/part-details/AMC1300BDWV
5. AMC1311 Rev.C, SBAS786C (December 2017, revised June 2022): https://www.ti.com/lit/ds/symlink/amc1311.pdf
6. AMC1311BDWV exact orderable / DWV-8 package: https://www.ti.com/product/AMC1311/part-details/AMC1311BDWV
7. OPAx320 Rev.F, SBOS513F (August 2010, revised December 2016): https://www.ti.com/lit/ds/symlink/opa320.pdf
8. OPA320AIDBVR exact orderable / DBV-5 package: https://www.ti.com/product/OPA320/part-details/OPA320AIDBVR

**Status:** Datasheet/package review recorded; exact physical selection, footprints, isolation approval, PCB layout and power testing remain incomplete. NO STACK / NO POWER.



## 2026-12-07 native sheet supersession and remaining gates

The earlier “Critical CAD mismatch” and “existing logical AFE block” statements above describe the 2026-12-02 pre-capture state and are **superseded for symbol pin mapping** by the native child-sheet update. Re-fetched files at PR #3 HEAD `8d7a79fb90267f8f6c748c33c97d9efb9d5647be`:

- `CTRL-02_PWM_TRIP.kicad_sch` (blob `866e2fe0af6741bea2ddefd99115b23367d1c1bb`): three `ISO7741F_DW16` physical package-mapped instances U201–U203; the native capture record documents 48/48 pin coordinates/net labels. EN1 pin 7 is tied to MCU GND and EN2 pin 10 to `GND_GATE_ISO_TBD`. The gate-driver-side power, external input bias, fault truth table, timing, and safe-off proof remain open. Footprints are intentionally blank.
- `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch` (blob `6f7abf612f607ce4e3a7a677f1550e196cdf900b`): three `AMC1300B_DWV8`, four `OPA320_DBV5`, and one `AMC1311B_DWV8` physical package-mapped instances. The native capture record documents 52/52 pin coordinates/net labels. This supersedes the old seven-pin/one-output composite-symbol warning; it does **not** validate the analog transfer function or approve the resistor/shunt assumptions. Footprints remain blank.
- Root `AEL-002_CONTROL_BOARD.kicad_sch` (blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`) links both child sheets hierarchically.

The exact KiCad artifact `16017515627` on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports 3 sheets / 59 components / 141 nets; DRC 0 violations / 40 unrouted pads / 0 footprint errors; C11 mismatch 0 / `FootprintNeedsUpdate=false`; ERC 8 errors / 130 warnings. The artifact predates the latest helper/Academy documentation commits and does not validate their exact-head CI. Exact suffixes, footprint land patterns, isolation working voltage/creepage/clearance, isolated supplies/returns, external fault sources, phase reference, ADC bias, VBUS divider and connector/cable contracts remain TBD. No footprint, BOM or product safety approval is implied. **NO STACK / NO POWER**.


## 2026-12-07 — exact-head artifact reconfirmation

The physical package-mapped symbol capture described above was re-fetched at candidate SHA 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7. The exact-head Push and PR KiCad 9.0.8 artifacts both pass the workflow's staged checks and agree on 3 sheets / 59 components / 141 nets, ERC 8 errors / 130 warnings, and DRC 0 violations / 40 unconnected pads / 0 footprint errors. The eight ERC pins and warning classes are documented in AEL-002_ERC_OPEN_ITEMS.md and the experiment record. This does not convert candidate symbols into approved orderable parts or footprints. All supply/return, external fault, phase reference, bias/acquisition, divider, connector, land-pattern and isolation-geometry gates remain open. **NO STACK / NO POWER**.


## 2026-12-07 exact-head artifact and C11 diagnostic

- Exact-head Push run 47728084234 artifact 16020442848, ZIP SHA-256 884718b387dc50393eafb62b150a42d80eaa3c7db6f60bb9a76218f44d313b45.
- KiCad 9.0.8 netlist: 3 sheets / 59 components / 141 nets. ERC: 8 errors / 130 warnings. DRC: 0 geometry violations / 40 unconnected pads / 0 footprint errors.
- C11_PCBNEW_FOOTPRINT_NEEDS_UPDATE.md: FootprintNeedsUpdate in DRC compare mode is false; reporter API unavailable; board/library pad numbers match 1,2 and pad_differences empty. Snapshot reports GetFileFormatVersionAtLoad board 0 vs library 20241229 and orientation board 90° vs library 0°; not sufficient to claim refresh is safe. Disposable-copy refresh still reports mismatch 0→1 and remains INCONCLUSIVE. Orientation normalization experiment reports geometry equal, FootprintNeedsUpdate=false, DRC mismatch 0, 40 unconnected pads; original board SHA-256 b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063 and library SHA-256 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27 unchanged. Do not refresh tracked C11 or change orientation.
- No native CAD edits. Artifact is for exact HEAD 8bcee7a7fcbaf584741ca2362a0fbe648f099f1b.


## 2026-12-07 exact-head KiCad artifact — HEAD 1957308ee8c53e9caed448506e397735879cda29

- Push run: 47728950627, success 9/9; PR run: 47728956804, success 9/9. The KiCad job completed successfully in both workflows.
- Push artifact: 16019714710, kicad-validation-reports-1957308ee8c53e9caed448506e397735879cda29; ZIP SHA-256 7d5663c551da6f1ae5ce102c78f1188e60374c9d8ab2f0812e2179135a975df6.
- KiCad 9.0.8 netlist: 3 sheets / 59 components / 141 nets. ERC: 8 errors / 130 warnings. DRC: 0 geometry violations / 40 unconnected pads / 0 footprint errors.
- ERC error pins: U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4, U3VBUS.2. Warning classes: 103 endpoint_off_grid, 24 global_label_dangling, 3 same_local_global_label. No arbitrary PWR_FLAG, bias or ground tie was introduced.
- Netlist confirms U201–U203 EN1 pin 7 -> GND and EN2 pin 10 -> GND_GATE_ISO_TBD; the latter shares the gate-side local-reference net with GND2 pins 9/15. VCC2 pin 16 is +3V3_GATE_ISO_TBD. This confirms net labels only; no gate-driver safe-off proof.
- C11 diagnostic: FootprintNeedsUpdate in DRC compare mode false; pads 1/2 and relative pad angles agree; orientation-normalization disposable copy preserves pad geometry and 11 graphics, mismatch 0, and 40 unconnected pads. Separate disposable library refresh changes mismatch 0 -> 1 and remains INCONCLUSIVE. Original board SHA-256 b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063 and library SHA-256 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27 are unchanged. No tracked C11 refresh/orientation edit.
- Native CAD blob SHAs re-fetched at this HEAD: root schematic e5e20988baa8b3299ce3f2c768c663b5d2c270a5; CTRL-02 866e2fe0af6741bea2ddefd99115b23367d1c1bb; CTRL-03 6f7abf612f607ce4e3a7a677f1550e196cdf900b; PCB 829e1ad6262d2393179ed3f40c51d44f942d8375. All unchanged.
- Artifact is exact to this docs-only HEAD. The metrics above are not evidence of completed routing, physical assembly, or electrical safety.


## 2026-12-11 — ISO7741FDWR bypass-capacitor requirement

TI ISO774x Rev.K (SLLSEP4K, August 2026), §8.2.1 Table 8-1 specifies a 0.1-µF bypass capacitor between VCC1/GND1 and another 0.1-µF bypass capacitor between VCC2/GND2. Figure 8-2 specifies each capacitor within 2 mm maximum of its corresponding VCC pin. Official source: https://www.ti.com/lit/ds/symlink/iso7741.pdf.

The CTRL-02 native sheet now contains six generic 100-nF schematic-only instances, two per ISO7741F (C201–C206). MCU-side capacitors return to GND; isolated-side capacitors return only to GND_GATE_ISO_TBD. No footprints or physical placement are approved. Supply rails remain TBD; this requirement does not select an isolated power source or prove isolation/safety compliance.


## 2026-12-11 — CTRL-03 exact-part supply bypass requirements

| Device | Official source | Source requirement | Schematic-only capture |
|---|---|---|---|
| AMC1300B U3U/U3V/U3W | AMC1300 Rev.D SBAS895D §10 / Fig.10-1 | Per VDD1 and VDD2: low-ESR 100 nF in parallel with low-ESR 1 µF; place all four close to device | C401–C412 |
| AMC1311B U3VBUS | AMC1311 Rev.C SBAS786C §10 / Fig.10-1 | Per VDD1 and VDD2: low-ESR 100 nF in parallel with low-ESR 1 µF; place all four close to device | C413–C416 |
| OPA320 U4U/U4V/U4W/U4VBUS | OPA320 Rev.F SBOS513F §9, §10.1 / Fig.49 | 0.1-µF bypass close to supply pins; single-supply circuit uses +3V3_MCU-to-AGND bypass | C417–C420 |

All capacitors remain generic schematic-only parts without MPN, voltage rating or footprint. AMC1300/AMC1311 data sheets warn to account for MLCC DC-bias derating when selecting effective capacitance.

**AMC1300 reference warning:** Rev.D §10 / Figure 10-1 requires GND1 to use a separate trace to the shunt's INN-side outer lead while INN uses the inner Kelvin lead. AEL-002 currently keeps GND_FIELD_AFE_TBD distinct from PHASE_x_OUT_TBD and SHUNT_x_N; do not merge these nets until the exact four-terminal shunt outer-lead topology and high-side supply/reference are explicitly resolved. The VBUS high-side divider reference is likewise TBD. No isolation-domain or AGND tie is approved.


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
