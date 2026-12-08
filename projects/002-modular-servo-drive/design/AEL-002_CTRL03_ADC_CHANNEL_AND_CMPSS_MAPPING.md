# AEL-002 CTRL-03 ADC channel / CMPSS mapping candidate

**Document ID:** AEL2-CTRL03-ADC-004 Rev.A0  
**Status:** TI-source-backed mapping candidate; SysConfig and firmware allocation not released  
**Source device/package:** TMS320F280039C, 100-PZ  
**Safety:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. Decision summary

The native hierarchical netlist already maps the four CTRL-03 analog outputs to MCU package pins 23, 41, 20 and 22. TI SPRSP61C Rev.C Table 6-10 and Tables 6-14 resolve a practical ADC channel candidate without relying on the conflicting B10 capacitance alias:

| CTRL-03 net | 100-PZ pin | TI ADC channel candidate | C_P (CMPSS disabled / enabled) | Comparator mux candidate | Analog pin type |
|---|---:|---|---:|---|---|
| IA_SENSE_ADC_MCU | 23 | ADC-A0 | 9.1 / 11.6 pF | CMPSS3 HP/LP MUXSEL=2 | AIO231 |
| IB_SENSE_ADC_MCU | 41 | ADC-B0 | 4.1 / 6.6 pF | CMPSS2 HP/LP MUXSEL=4 | AIO253 |
| IC_SENSE_ADC_MCU | 20 | ADC-C0 (not ADC-B10) | 4.0 / 6.5 pF | CMPSS1 HP/HN/LP/LN MUXSEL=1 | AIO237 |
| VBUS_SENSE_ADC_MCU | 22 | ADC-A1 | 7.4 / 9.9 pF | CMPSS1 HP/LP MUXSEL=4 | AIO232 |

**Candidate phase-current allocation:** IA→ADC-A0, IB→ADC-B0, IC→ADC-C0.  
**Candidate bus-voltage allocation:** VBUS→ADC-A1. ADC-A0 and ADC-A1 share ADC-A, so their SOC scheduling is sequential/priority-dependent and must be designed explicitly. The three phase channels use ADC-A/B/C modules respectively, but exact simultaneous sampling alignment and trigger behavior still require the TRM/SysConfig timing review.

This table is a candidate pin/channel mapping, not a released SysConfig configuration. No ADC channel, SOC number, trigger, priority, ACQPS, reference mode or CMPSS enable has been committed to firmware or native CAD.

## 2. Evidence: actual schematic netlist

KiCad 9.0.8 exact-head netlist at PR #3 HEAD `01d7c18461d594cde66a1e08ea827996c1eef746` confirms:

- `IA_SENSE_ADC_MCU` → U1 package pin 23, symbol alias `A0,B15,C15,DACA_OUT`.
- `IB_SENSE_ADC_MCU` → U1 package pin 41, alias `B0,C11`.
- `IC_SENSE_ADC_MCU` → U1 package pin 20, alias `A11,B10,C0`.
- `VBUS_SENSE_ADC_MCU` → U1 package pin 22, alias `A1,B7,DACB_OUT`.

The same run's netlist validator reports 260 hierarchical pin-to-net assignments across 59 components and 70 schematic-to-PCB pad-net assignments across 14 footprints. These are connectivity checks, not electrical sign-off.

## 3. Pin-20 alias conflict: what is and is not resolved

TI SPRSP61C Rev.C Table 6-10 lists 100-PZ pin 20 as `A11/B10/C0`, with ADC-A11, ADC-B10, ADC-C0, CMPSS1 mux selection 1 and AIO237.

TI SPRSP61C Rev.C Table 6-14 instead labels the 100-PZ parasitic-capacitance row `A11/B11/C0` and gives C_P=4.0 pF with comparator disabled / 6.5 pF with comparator enabled. The same Table 6-14 separately lists B11 as its own 3.0/5.5-pF row; Table 6-10 identifies B11/GPIO21 at package pin 30. No authoritative TI correction was found during this review.

**Resolution for this candidate:** use ADC-C0 on package pin 20. C0 is explicitly present in both Table 6-10 and the Table 6-14 `A11/B11/C0` row, so the C_P value for the C0 channel is documented. Do not allocate ADC-B10 on pin 20 until TI clarifies the B10/B11 discrepancy. ADC-A11 is also present in both tables, but ADC-C0 is the candidate chosen here to place the three phase-current channels on ADC-A/B/C modules.

This does not correct TI's table alias inconsistency; it routes around it for the candidate mapping.

## 4. CMPSS / AGPIO erratum review

- SPRSP61C Rev.C Table 6-10 identifies the four selected pins as AIO inputs: AIO231, AIO253, AIO237 and AIO232.
- SPRSP61C Rev.C Table 6-11 defines AIOx as a digital input on an ADC pin; the selected pins are not the B5/GPIO20 or B11/GPIO21 AGPIO package pins called out in the analog pin notes.
- Current TI SPRZ496E Rev.E (revised August 2026), Advisory “CMPSS: A CMPSS Glitch can Occur if Comparator Input Pin has AGPIO Functionality and ADC is Sampling the Input Pin”, Table 3-2 states that AIO-type use with ADC sampling and CMPSS comparator input needs no special analysis/workaround. The up-to-50-ns sampling disturbance applies to the AGPIO path, which contains an additional 53-Ω switch.

Therefore, for the selected AIO pin candidates, the specific AGPIO shared-node glitch advisory does not force a 50-ns CMPSS filter or dummy-sample workaround. This is conditional on the actual pin configuration remaining AIO and not being changed to AGPIO. Other CMPSS errata, filtering, latch, comparator thresholds, blanking and hardware trip timing still require separate closure.

## 5. ADC acquisition and scheduling gates

The mapping does not select acquisition timing.

- SPRSP61C Rev.C Table 6-13: 3.3-V internal-reference mode input model uses R_ON=860 Ω and C_H=7.5 pF.
- Table 6-14 provides the per-channel C_P values above.
- The 75-ns sample-window minimum is specified with source impedance R_S≤50 Ω; the CTRL-03 series placeholder is 100 Ω before including OPA output impedance. Do not copy 75 ns as the acquisition setting.
- Table 6-18 defines t_SH=(ACQPS+1) SYSCLK cycles, individually configurable per SOC; the sample window must also be at least one ADCCLK cycle.
- SPRZ496E Rev.E requires even ADCCTL2.PRESCALE values for normal ADC performance; fractional divider settings are affected.
- SOC order, priority/round-robin state, ADC module synchronization, sample trigger phase, current-vs-VBUS sequencing, previous-channel voltage, acquisition window, result latch/DMA timing and PWM quiet window remain TBD.
- If CMPSS is enabled for a channel, use the comparator-enabled C_P column as the corresponding input-model case; if disabled, use the disabled column. Do not assume the comparator state.

## 6. Required next validation

1. Review the exact SPRSP61C Rev.C Table 6-10 / 6-14 mapping and SPRZ496E Rev.E advisories against the device revision once known; silicon REVID remains a bring-up gate.
2. Verify ADC-A/B/C trigger synchronization and SOC scheduling from the TI technical reference manual.
3. Define SYSCLK, integer ADCCLK divider, reference mode, SOC priorities, acquisition windows and ADC result/DMA/ISR timing from actual project requirements.
4. Build a channel-order worst-case settling model using the exact pin C_P values above, including comparator-enabled and disabled cases.
5. Acquire and inspect official OPAx320 SBOM437G Rev.G before any closed-loop OPA320/ADC transient. The TI product page lists the model, but the official download endpoint has not yielded archive bytes. Full transient remains BLOCKED / NOT RUN; no substitute model.
6. Only after these gates pass, update SysConfig/firmware mapping and native schematic notes. No physical tests or power application.

## 7. Sources

1. TI SPRSP61C Rev.C, §6.13.1 Table 6-10 (analog pins, ADC and CMPSS mux), §6.13.2 Table 6-11, §6.13.3.2.1–.3 Tables 6-13/6-14, §6.13.3.2.4 Table 6-18: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
2. TI SPRZ496E Rev.E, revised August 2026, Table 1-2, ADC divider advisory, CMPSS latch advisory and AGPIO/AIO advisory Table 3-2: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf
3. TI OPA320 product page, OPAx320 PSpice Model Rev.G, SBOM437G.ZIP (30 KB): https://www.ti.com/product/OPA320

**Data classification:** package/channel and C_P values are DATASHEET_NOMINAL; the proposed IA/IB/IC/VBUS allocation is AEL_ASSUMPTION pending SysConfig/firmware timing validation. **NO-CHARGE. NO STACK / NO POWER.**


## 8. ADC timing cross-check — 2026-12-07

The current channel map remains a pin/channel candidate only. The timing review adds the following constraints without assigning firmware values:

- **Independent S+H resources:** SPRSP61C Rev.C §6.13.3 describes one S+H circuit per ADC module and duplicated ADC modules that permit simultaneous sampling or independent operation. IA/A0, IB/B0 and IC/C0 on ADCA/B/C with a common ePWM event are therefore a valid architecture candidate, not proof of zero aperture skew. Verify trigger distribution, module clock phase/prescale, ACQPS equality and pending-SOC effects against the F28003x TRM and generated configuration before claiming alignment.
- **Shared ADCA resource:** IA/A0 and VBUS/A1 share ADCA's single S+H circuit. They cannot acquire at the same instant. A common trigger requests sequential conversions; a separate slower VBUS trigger is another candidate. Neither VBUS cadence nor trigger phase is selected.
- **SOC arbitration:** a same-trigger SOC0/SOC1 sequence is not unconditionally SOC0-first. SPRSP61C Figure 6-45 explicitly assumes no other pending/converting SOC and a round-robin pointer state that selects SOC0 first. Driverlib exposes round-robin and high-priority modes; the actual mode and pointer/pending conditions must be designed and verified.
- **Acquisition window:** t_SH=(ACQPS+1)×T_SYSCLK; the window must also be at least one ADCCLK cycle. The 75-ns datasheet minimum is conditioned on R_S≤50 Ω; it cannot be copied to the 100-Ω series placeholder plus the unresolved amplifier output impedance.
- **Divider encoding:** SPRZ496E Rev.E says to use even ADCCTL2.PRESCALE register encodings to avoid fractional-divider degradation. F28003x Driverlib maps ADC_CLK_DIV_1_0 through ADC_CLK_DIV_8_0 to encodings 0, 2, 4, …, 14. “Even” describes the register encoding; it does not mean choose an even numerical divide ratio. No divider is selected.
- **Result freshness:** do not read ADCRESULTx before t_LAT; the register then still contains the previous conversion. The DMA stale-result advisory is conditional (late ADC interrupt, PRESCALE>2, DMA triggered by ADCINT, immediate result read, and DMA idle at trigger). If all conditions apply, TI's workaround is a dummy first DMA transaction followed by the actual result transfer. The advisory says CPU ISR, CLA task and CPU polling reads are not affected by this specific stale-DMA condition.

**Source retrieval boundary:** the official F28003x TRM (SPRUIW9 Rev.C) is listed by TI, but its PDF could not be retrieved in this session. Therefore register-level synchronization details remain an open verification gate; the statements above are cross-checked against the accessible TI datasheet, Driverlib API Guide and silicon errata, and are not represented as a completed TRM review.

No SOC number, priority, SYSCLK, ADCCLK, PRESCALE, ACQPS, reference mode, trigger phase, VBUS rate, DMA/ISR strategy or native CAD/firmware setting is approved.


## 2026-12-07 — synchronization gate tightened by SPRSP61C Rev.C

TI SPRSP61C Rev.C Table 6-12 (printed p.126) says ADC clock is per module, while trigger source and acquisition-window duration are per SOC; TI warns that differing these settings between ADC modules could make them asynchronous. Therefore matching ePWM trigger labels alone does not establish matched sample apertures. For the IA/IB/IC multi-module candidate, require evidence for module clock configuration, each SOC's trigger, ACQPS, module synchronization procedure and idle/pending conditions before calling it simultaneous. The exact TRM §16.13.1/§16.13.3 body remains to be extracted; no zero-skew statement is approved.

The same datasheet's Figure 6-45 SOC0→SOC1 sequence is conditional on no other pending/converting SOC and a round-robin pointer selecting SOC0. tLAT is distinct from tEOC and tINT; early result reads return stale previous data. See Academy Chapter 15 and the source register for the complete timing table and caveats.


## 2026-12-08 — SPRUIW9C Rev.C official TI delivery retry (TOC verified; Chapter 16 body still blocked)

### Official-source route evidence
- TI's official TMS320F280039C product page lists the exact TMS320F28003x Technical Reference Manual (Rev. C), dated Mar 28, 2024, with both PDF and HTML format options: https://www.ti.com/product/TMS320F280039C (retrieved page lines 285–293).
- The canonical official PDF is https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. The TI-hosted localized delivery route was also opened: https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780. Its extraction exposes the front matter/TOC and early Chapter 3 body, but the retrieved text ends at printed page 198 (10,116 extracted lines); it does not include the Chapter 16 body at printed page 1849 onward.
- TI product page establishes that an HTML rendition is offered, but the attempted exact TI viewer path https://www.ti.com/document-viewer/lit/html/SPRUIW9C returned an internal access error. No usable chapter-page URL or per-page HTML route was exposed. This is a failed access attempt, not proof that no TI HTML file exists.
- Direct PDF opens at printed pages 1876 and 1930 and screenshot at zero-based page index 1875 returned internal access errors. Do not infer or fabricate document GUIDs, split-PDF paths, asset IDs or other endpoints.

### Verified TOC metadata only (not engineering content)
- Chapter 16 ADC starts at printed p.1849. TOC sections list SOC principle, configuration, trigger operation, acquisition window, ADC input models, channel selection, conversion priority, burst mode, EOC/interrupt operation, timing, synchronous operation, acquisition duration and simultaneous sampling (TOC lines 500–568).
- Figures 16-12–16-18 captions/page locators are listed at printed pp.1876–1881: early interrupt timing, late interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbers, asynchronous trigger overflow and synchronous equivalent non-overlapping conversions (TOC lines 2173–2179). Artwork itself was not retrieved.
- Tables 16-35–16-69 titles/page locators are listed at printed pp.1916–1988 (TOC lines 4574–4608). This does not expose any register field bit, access type, reset value or description. The requested field descriptions remain NOT RETRIEVED.
- TI source: TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev. C, revised March 2024. Treat the TOC as navigation metadata only; do not derive ADC settings from it.

### Engineering disposition
- TRM remains **OPEN / NOT SIGNED OFF**. Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 assumptions/preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. All other ADC settings remain TBD; no SOC, priority, ADC clock/prescale, ACQPS, interrupt mode, trigger phase or DMA/ISR choice is promoted.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- No unofficial copies, mirrors, non-TI sources or other MCU families were used. No endpoint/GUID invented.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Next action
Continue only through verifiable TI-hosted delivery routes. Obtain actual Chapter 16 text, figures and register-field tables; review all requested material against the Rev.C source before updating the ADC proposal or approving any configuration. If access remains unavailable, retain this blocker and keep all settings TBD.


## 2026-12-09 — multichannel aperture-skew review gate

The device-independent Academy Section 15 now separates trigger time, sampling aperture and result-ready time. A common trigger is not evidence of identical sampling apertures. For phase-current channels, the timing-error model is Δi ≈ (di/dt)Δt; actual Δt and operating-point |di/dt| require source-backed bounds before an error budget can be closed.

- IA=A0, IB=B0 and IC=C0 remain candidate-only.
- VBUS=A1 remains candidate-only and shares the ADC-A candidate module with IA=A0; do not assume simultaneous aperture on that module.
- Cross-module synchronization, trigger delivery skew, SOC ordering/priority, acquisition timing and result-consumption sequence remain TBD pending actual SPRUIW9C Rev.C prose, Figures 16-12–16-18 and Tables 16-35–16-69.
- This is an analytical review addition only; no SysConfig, firmware, schematic, PCB or component value changed.
- TRM OPEN / NOT SIGNED OFF. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.
