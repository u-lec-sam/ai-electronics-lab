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


## Session 151 — exact B-grade orderable and stock evidence (2026-12-14)

| Exact orderable | TI package addendum 2026-02-06 | Current TI product-page snapshot |
|---|---|---|
| AMC1300BDWV | Active / Production; DWV SOIC 8-pin; –55°C…+125°C; marking AMC1300B | ACTIVE; out of stock / not available |
| AMC1311BDWV | Active / Production; DWV SOIC 8-pin; –55°C…+125°C; marking 1311B | ACTIVE; out of stock / not available |

This confirms exact B-grade suffix and package identity, not current purchasability. No substitution or BOM release. AMC1300B and non-B have materially different VDD1 range, temperature and CMTI specifications; retain the B suffix. Official sources: [AMC1300 package addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1300_oa.pdf), [AMC1311 package addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1311_oa.pdf), [AMC1300BDWV product page](https://www.ti.com/product/AMC1300/part-details/AMC1300BDWV), [AMC1311BDWV product page](https://www.ti.com/product/AMC1311/part-details/AMC1311BDWV).

## Session 152 — shunt candidate identity and terminal-geometry gate (2026-12-14)

Repository review found **no exact four-terminal shunt manufacturer, orderable MPN, manufacturer drawing, package terminal numbering, footprint or datasheet** for RSH_U/RSH_V/RSH_W. The native child sheet defines only a custom logical symbol `AEL_AFE:SHUNT_4T`: pin 1 PHASE_IN, pin 2 PHASE_OUT, pin 3 KELVIN_P, pin 4 KELVIN_N. Instances are `in_bom=no`, `on_board=no`, footprint blank, datasheet absent, and value “5 mOhm / 2W logical Kelvin shunt candidate; MPN/thermal/footprint TBD.” Therefore the pin names and symbol orientation are not evidence of a physical shunt's inner/outer lead geometry. No vendor drawing exists in the AEL-002 project tree to identify the INN-side outer force terminal. **AMC1300B GND1-to-outer-terminal mapping remains BLOCKED.**

The sheet's PHASE_IN/PHASE_OUT series path is an **inline-like logical placeholder**, not a verified inverter-phase placement: no physical shunt or inverter terminal reference is supplied. There is no captured low-side shunt between a lower switch and power return. Do not infer actual placement from the symbol alone.

Required evidence before changing the symbol/net contract: exact manufacturer + orderable suffix; manufacturer package/terminal drawing that numbers all four terminals and explicitly distinguishes inner Kelvin and outer force terminals; manufacturer power/pulse/TCR/thermal data; selected AMC1300B suffix and exact datasheet revision; phase current path and local floating GND1 supply/reference. Then explicitly map INP/INN to inner leads and a distinct GND1 trace to the INN-side outer force lead per TI SBAS895D Rev.D §10/Fig.10-1. No direct GND1–INN short at the IC and no connection to AGND, DC-link negative or PE by assumption.

The 5 mΩ / 2 W values remain AEL_ASSUMPTION only. At 5 mΩ: 13.5 Arms gives 0.911 W; 18 Arms gives 1.62 W; 20 Arms corresponds to 2 W ideal dissipation before temperature, copper, pulse-energy and derating. A 50-A instantaneous point is 250 mV differential and 12.5 W instantaneous; it is not a continuous rating. No shunt selected or BOM release. Sources: TI AMC1300 SBAS895D Rev.D https://www.ti.com/lit/ds/symlink/amc1300.pdf; TI SLYT762 ADJ 1Q 2019 https://www.ti.com/lit/an/slyt762/slyt762.pdf.
## Session 153 — AMC1300B reference geometry and current-sense acceptance matrix (2026-12-14)

**Primary-source clarification — TI AMC1300 Rev.D SBAS895D:**
- §6 / Table 6-1 (printed p.4): pin 2 = INP, pin 3 = INN, pin 4 = GND1. Either INP or INN must have a DC current path to GND1 to define input common mode.
- §7.3 (printed p.5): normal operating common-mode range is specified relative to GND1 (−0.16 V to VDD1−2.1 V). This is a steady-state input common-mode limit, not CMTI.
- §5 / Table 5 device comparison (printed p.3): AMC1300B CMTI is 100 kV/µs minimum, 150 kV/µs typical. CMTI describes transient immunity and must not be substituted for input common-mode operating range or system insulation coordination.
- §9.2.2 (printed p.24) and §10 / Fig.10-1 (printed p.27): for a four-terminal shunt, INP/INN connect to the inner leads and GND1 connects to the outer lead on the INN side. Route GND1 as a separate trace directly to the shunt; do not short GND1 to INN at the amplifier input. §11 / Fig.11-1 (printed p.28) also calls for the shunt near the inputs and symmetrical INP/INN routing.
- TI describes the relationship by signal function and side of the shunt; it does **not** number terminals of an unspecified resistor. The AEL symbol's pins 1–4 therefore cannot be mapped to a manufacturer's physical force/Kelvin terminal numbers. No shunt package or terminal drawing is present in the AEL-002 tree. The physical GND1 terminal mapping remains BLOCKED.
- §9.2.2 / Table 9-1: TI gives a 3-µs maximum signal delay for its stated 50%-input to 90%-output condition. This is one analog-path datum, not a complete overcurrent trip time or hardware protection guarantee. The gate-driver MPN, comparator/trip path, latch, shutdown propagation and switch short-circuit withstand remain separate gates.

**Current-sense comparison — keep independent acceptance dimensions:**
| Dimension | Low-side shunt | In-line phase shunt | AEL-002 status |
|---|---|---|---|
| Current observation | Phase current is observable only while the corresponding low-side switch is ON; discontinuous and PWM-state dependent | Direct, continuous phase-current signal over the PWM cycle | No modulation/minimum-pulse/dead-time/blanking/trigger contract; 16 kHz means 62.5 µs period, not a 62.5-µs low-side aperture |
| Common mode | Near power-return common mode | High switching phase common mode and transient slew | Actual voltage at AMC1300B pins, operating common-mode margin and transient waveform not calculated |
| CMTI | Not the same question as input common-mode | Transient immunity must be checked separately from input range | AMC1300B 100-kV/µs minimum is a component CMTI datum, not an AEL dv/dt limit or insulation approval |
| Fault observability | TI reports shoot-through observability; cannot detect phase-to-GND shorts | TI reports phase-to-phase and phase-to-GND short observability | Observability is not a validated protection path; independent comparator/trip/gate-disable response remains unproven |
| Analog/protection latency | Amplifier and settling must fit the actual low-side ON window | Continuous sensing avoids low-side blank intervals but still has transient recovery and signal-chain delay | AMC1300B 3-µs max signal-delay condition is not total trip latency; OPA320, filter, ADC and protection chain remain open |
| Shunt thermal / pulse / accuracy | Package and copper thermal path matter; pulse overload and TCR affect accuracy/survival | Same shunt electrical/thermal constraints, with potentially different continuous current and common-mode placement | No exact MPN, power/pulse curve, TCR, thermal impedance, tolerance or package drawing; 5 mΩ / 2 W stays AEL_ASSUMPTION |
| ADC acquisition / settling | Analog chain must settle inside the usable low-side window | Analog chain must settle to the required accuracy at the selected sample point | OPA320/filter/source impedance/ADC acquisition and SOC timing remain TBD; do not equate PWM period with ADC aperture |

TI SLYT762 Table 1 (printed p.2) supports the placement trade-offs. Its low-side discussion (printed pp.2–3) makes amplifier settling smaller than the customer-specific minimum low-side ON-time; it does not supply AEL's modulation-dependent window. Its in-line 10-kV/µs figure is illustrative, not an AEL requirement. The note's low-side cost argument assumes a non-isolated MCU referenced to power GND; it cannot be transferred directly to AEL's AMC1300B isolated-AFE concept.

**Disposition:** no placement, shunt, ground bond, protection path, filter, ADC timing or BOM value selected. RSH_U/V/W remain logical symbols, in_bom=no, on_board=no, footprint/datasheet absent. ISO7741F remains a digital-isolator candidate, not a gate driver; exact gate-driver MPN/electrical contract remains BLOCKED. No CAD/net/validator changes.



## Session 154 — parameterized current-sense timing/error worksheet

See `docs/academy/15D-current-sense-timing-and-error-budget.md`. It defines symbolic timing, shunt, AFE, ADC and protection budgets without filling unknown motor, modulation, dead-time, blanking, amplifier, ADC or fault-response values. The 16-kHz / 62.5-µs PWM period and 5-mΩ / 2-W shunt remain AEL_ASSUMPTION only.

**Strict validator boundary:** `scripts/validate_ael002_netlist.py` currently checks RSH pins 1/2 as phase-series nets and pins 3/4 as SHUNT_P/SHUNT_N; AMC1300B pins 2/3 map to those differential nets, while AMC1300B pin 4 GND1 maps only to `GND_FIELD_AFE_TBD`. This verifies the current logical pin-to-net contract, not the required physical GND1-to-INN-side outer shunt terminal. That missing physical relationship is explicitly BLOCKED. Do not change the netlist or weaken the validator before exact shunt package drawing, terminal numbering and phase placement are available. Future validator work must encode both logical and physical-terminal contracts with a source-backed mapping.


## Session 155 — source-tree recheck

- PR #3 recursive tree at HEAD 0cea7395f4e69f2ebb4d116c13e98bc1d31ac105 contains 480 entries and no shunt/RSH/current-sense manufacturer drawing or vendor-data path. RSH_U/V/W remain logical-only placeholders; no MPN, package terminal drawing, datasheet, footprint or BOM selection is supported.
- The only gate-driver-named Academy path is the general architecture lesson. It does not identify an exact orderable gate-driver MPN or a primary-source electrical contract for the AEL 380/650-V bus. ISO7741F remains a digital isolator, not a gate driver. Exact gate-driver MPN/interface stays BLOCKED.
- No physical terminal map was found; AMC1300B GND1 to the INN-side outer shunt terminal remains BLOCKED. No netlist or validator changes.


## Session 160 addendum — source-backed shunt and gate-driver candidate refresh (2026-12-15)

### Bourns CSS2H-2512 four-terminal current-sense candidate — not selected

The Bourns manufacturer datasheet for the CSS2H-2512 series (official PDF: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf) documents a four-terminal metal-strip layout: two outer current/solder pads labelled I_A/I_B and two inner sense terminals. Its part-number construction defines CSS / 2H / 2512 / material / resistance code / tolerance / packaging. The documented 5.0-mΩ family variant is CSS2H-2512K-5L00x; the datasheet's tolerance key makes CSS2H-2512K-5L00J the constructed ±5% candidate code, while the ±1% CSS2H-2512K-5L00F variant is footnoted as available upon request. Neither exact code's present orderability or stock has been independently confirmed; do not claim procurement availability.

For the 5.0-mΩ K-type variant, the datasheet specifies 2.5 W at 70°C terminal temperature, -55°C to +170°C operating range, ±75 ppm/°C including copper terminals (resistive-alloy TCR is separately stated as ±50 ppm/°C over 20–60°C), and <5 nH inductance. Its short-time-overload qualification is 5× rated power for 5 s with ΔR max 0.50%; this is a qualification condition, not a repetitive pulse-energy/SOA curve. The drawing identifies outer current pads and inner sense pads but does not assign numeric pad numbers or identify the positive/negative sense-pad polarity. The exact package dimensions and recommended pad layout are manufacturer evidence, not permission to create a footprint before the board/thermal/isolation design is approved.

This is a credible source-backed candidate family for further review, not a selected shunt. The 5-mΩ / 2-W AEL_ASSUMPTION remains unchanged; the candidate's 2.5-W rating at its stated terminal-temperature condition does not prove suitability for AEL phase RMS/ripple/fault current, PCB copper, terminal temperature, pulse duty, thermal impedance or accuracy. No RSH symbol pin, net, footprint, BOM, placement or AMC1300B ground mapping is changed. INP/INN inner-lead polarity and the separate GND1 trace to the INN-side outer current lead must be assigned from the actual selected orientation; no numeric terminal map can be inferred from this drawing.

### TI UCC21520 gate-driver candidate — not selected

TI's official UCC21520/UCC21520A datasheet SLUSCJ9F Rev.F (revised 2024-11; https://www.ti.com/lit/ds/symlink/ucc21520.pdf) and 2026-02-06 package addendum identify active DW-16 orderables UCC21520DWR (UCC21520, 8-V UVLO version) and UCC21520ADWR (UCC21520A, 5-V UVLO version). The non-reel UCC21520DW and UCC21520ADW codes are listed obsolete. TI's product pages show active status for the DWR orderables, but inventory/availability is not established by this review.

The datasheet describes a dual-channel isolated gate driver with 4-A peak source / 6-A peak sink, 3–18-V VCCI, output bias up to 25 V, 33-ns typical propagation delay, 20-ns minimum pulse width, 6-ns maximum pulse-width distortion, minimum CMTI >125 V/ns and 5.7-kVrms isolation withstand. UCC21520 and UCC21520A differ in their output UVLO operating minimum (9.2 V vs 6.5 V). The DW-16 pin map includes INA/INB, DISABLE, DT, VCCI, VDDA/VSSA and VDDB/VSSB. TI states DISABLE high disables both outputs; the datasheet also describes primary-side logic failure forcing both outputs low. These are component facts under their specified conditions, not an AEL system safe-off proof.

This closes the earlier wording gap: UCC21520/UCC21520A were already a family-level candidate in the source register, but the exact-part review had not recorded the current active DWR orderables or the 5-V/8-V UVLO distinction. UCC21520DWR and UCC21520ADWR are now documented as alternative exact-orderable candidates only. No one is selected, no gate-driver count or phase allocation is approved, and no footprint/BOM/schematic/net/firmware change is made. Final selection remains BLOCKED on exact power-switch MPN/technology and gate charge, required gate voltage/resistance, switching frequency and thermal loss, supply source/sequencing, fault and independent inhibit architecture, SCWT/short-circuit protection, bus transient envelope, insulation working voltage/overvoltage category/creepage/clearance, CMTI margin and verified safe state.

### Disposition

The shunt and gate-driver evidence is now more specific, but neither design gate is released. RSH_U/V/W remain logical-only and in_bom=no/on_board=no; AMC1300B GND1-to-INN-side outer-lead physical mapping remains BLOCKED. ISO7741F remains a digital isolator only. UCC21520 is a genuine gate-driver candidate family, but no AEL gate-driver part or safe-off contract is selected. ADC Ch16 remains OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN; AMC1311B divider/reference remains TBD. NO-CHARGE / NO STACK / NO POWER.


## Session 161 — exact-HEAD evidence confirmation and shunt tolerance arithmetic (2026-12-15)

At exact PR #3 HEAD `538082c3dd39a3786642216da9119a47ebfee141`, both Push and PR `electronics-lab-ci` workflows passed 9/9 jobs, and PR `parser-prototype` passed 1/1. Push scaffold and PR scaffold logs each report 248 tests, 14 skipped, `OK`; each log explicitly shows `test_adc_lessons_15a_to_15d_have_balanced_math_delimiters` as `ok`. This is host-side software validation only.

### CSS2H-2512 candidate tolerance arithmetic — not a selection
For the nominal 5-mΩ candidate, the purely arithmetic relation is (V=IR), (P=I^2R):
- At 13.5 Arms: 67.5 mV nominal drop and 0.91125 W nominal dissipation.
- At 18 Arms: 90 mV nominal drop and 1.62 W nominal dissipation.
- At 20 Arms: 100 mV nominal drop and 2.00 W nominal dissipation.
- At 50 A instantaneous: 250 mV and 12.5 W instantaneous dissipation; this is not a continuous rating or an approved fault pulse.

For the constructed ±5% code CSS2H-2512K-5L00J, R=4.75–5.25 mΩ gives 85.5–94.5 mV and 1.539–1.701 W at 18 Arms. For the ±1% CSS2H-2512K-5L00F variant, R=4.95–5.05 mΩ gives 89.1–90.9 mV and 1.6038–1.6362 W at 18 Arms. These are resistor-tolerance-only bounds; they exclude TCR, self-heating, AFE gain/offset, noise, ADC reference/acquisition, PCB copper and measurement uncertainty. They are not an AEL error budget or acceptance limits.

The manufacturer's 2.5-W rating is stated at 70°C terminal temperature. It must not be translated directly into a continuous phase-current rating: the actual terminal temperature, PCB land/copper heat spreading, ambient, enclosure, thermal impedance, derating, overload waveform and repetitive pulse SOA are not established. The 5× rated-power/5-s overload test remains a qualification condition, not a repetitive pulse-energy curve. The 5-mΩ/2-W AEL_ASSUMPTION is unchanged.

No shunt selected; no RSH symbol/net/footprint/BOM/placement or AMC1300B GND1 physical mapping changed. INP/INN inner-lead polarity and distinct GND1 trace to the INN-side outer force lead remain BLOCKED pending a selected orientation and numbered terminal contract.


## Session 163 — exact-head ERC coordinate triage and component-condition refinement (2026-12-15)

### Exact-head ERC warning distribution — report-only classification
The PR KiCad artifact `16824631045` from run `49420566960` has workflow metadata `head_sha=97efab67f35f7175a7c9d41f0b2c1f8086972ee9`. The extracted root ERC report SHA-256 is `358431703a73f7686fd4372e1c6aafcd7144290f68a1d6c5cadd4ea000829cf4`. The full coordinate triage and archive identity are in `docs/experiments/2026-12-15-ael002-erc-offgrid-triage.md`. All 129 off-grid warnings are under root sheet `/`; none are listed under the CTRL-02 or CTRL-03 child-sheet report sections. They comprise 71 symbol-pin endpoints and 58 wire endpoints at 111 unique coordinate pairs. This is a location/object inventory only: it does not prove which endpoints are electrically misconnected or identify the configured KiCad connection grid. No coordinates were moved and no warning was waived.

### Bourns CSS2H-2512 evidence boundary
The current manufacturer PDF explicitly places the 5.0-mΩ K-type family rating at 2.5 W with terminal temperature at 70°C; the 5L00x row gives ±75 ppm/°C including copper terminals. Its short-time-overload table specifies 5× rated power for 5 s with maximum ΔR 0.50%; it does not provide a repetitive pulse SOA or an AEL phase-current limit. The recommended pad layout identifies outer current pads I_A/I_B and two inner sense terminals, but no numeric pad IDs or sense polarity. See Bourns CSS2H-2512 datasheet, printed pp.1–2, electrical table, environmental table, ordering key and recommended pad layout: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf. No shunt selection or physical terminal mapping is authorized.

### TI UCC21520 exact-orderable operating-condition refinement
TI SLUSCJ9F Rev.F (revised November 2024), §6.3 / Table 6-3 and §6.8 UVLO tables distinguish the **5-V UVLO UCC21520A** from the **8-V UVLO UCC21520**:
- 5-V UVLO version: recommended VDDA/VDDB operating supply minimum 6.5 V; UVLO rising threshold 5.7–6.3 V (6.0 V typ), falling threshold 5.4–6.0 V (5.7 V typ).
- 8-V UVLO version: recommended VDDA/VDDB operating supply minimum 9.2 V; UVLO rising threshold 7.7–8.9 V (8.5 V typ), falling threshold 7.2–8.4 V (7.9 V typ).
- The 2026-02-06 package addendum lists UCC21520DWR and UCC21520ADWR as active production DW-16, 2000-piece large tape-and-reel orderables; non-reel UCC21520DW and UCC21520ADW are obsolete. This is status evidence, not distributor inventory.
- §8.3.1 and Tables 8-1/8-2 describe outputs held low under VCCI or VDD UVLO; §8.4.1 says DISABLE high shuts both outputs down, but DISABLE is functional only while VCCI remains above its UVLO threshold. Grounding or leaving DISABLE open permits normal operation. Therefore DISABLE alone is not an unconditional independent inhibit across loss of VCCI.
- Datasheet §8.3.1 describes an active clamp in output-side unbiased/UVLO conditions. These are IC output-stage behaviors under specified supply conditions, not proof that the selected external switch gate remains below its guaranteed OFF threshold through all supply ramps, Miller injection, faults and layout parasitics.

Primary source: https://www.ti.com/lit/ds/symlink/ucc21520.pdf (SLUSCJ9F Rev.F, Nov. 2024); package option addendum dated 2026-02-06. Both DWR variants remain candidates only. No switch MPN/Qg, gate resistance/voltage, supply sequencing, fault/latch, independent inhibit, SCWT, insulation coordination or system safe-off contract is closed.
