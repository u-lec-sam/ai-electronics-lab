# AEL-002 CTRL-03 ADC SOC scheduling proposal

**Document ID:** AEL2-CTRL03-ADC-005 Rev.A0  
**Status:** source-backed timing architecture candidate; no clock/SOC/ACQPS values released  
**Scope:** F280039C 100-PZ, IA/IB/IC/VBUS acquisition  
**Safety:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. Proposed acquisition architecture

Use the candidate pin/channel allocation in `AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md`:

| Signal | ADC module/channel | Candidate SOC | Trigger class | Priority |
|---|---|---:|---|---|
| IA | ADCA / A0 | SOC0 | Common ePWM current-sample event | High-priority candidate |
| IB | ADCB / B0 | SOC0 | Same common ePWM event | High-priority candidate |
| IC | ADCC / C0 | SOC0 | Same common ePWM event | High-priority candidate |
| VBUS | ADCA / A1 | SOC1 | Slower ePWM event or same event after SOC0 | Lower-priority candidate |

SOC numbers are proposed architecture labels, not generated SysConfig. The final trigger source, event phase, SOC priority, sample windows, and VBUS rate remain TBD.

## 2. Why the three phase currents can be sampled together

TI SPRSP61C Rev.C §6.13.3 describes each ADC module as having one S/H circuit and says the ADC module is duplicated multiple times on the device, allowing simultaneous sampling or independent operation of multiple ADCs. Therefore, assigning IA/IB/IC to ADCA/ADCB/ADCC and applying the same ePWM SOC trigger to each module is a valid architecture candidate for aligned phase-current acquisition.

For alignment, the three current SOCs should use:
- the same ePWM trigger source and trigger event,
- the same ADC clock prescale,
- the same ACQPS/S+H window unless a documented per-channel constraint requires otherwise,
- no pending higher-priority SOC that delays one module's current sample.

Actual aperture alignment still requires a timing review using the TRM and generated SysConfig/driverlib configuration. Do not infer zero skew from pin mapping alone.

## 3. Why VBUS must be sequenced separately

ADCA has one S/H circuit. IA on ADC-A0 and VBUS on ADC-A1 therefore cannot be sampled simultaneously by ADCA.

Two candidates remain:
1. Trigger ADCA SOC0 (IA) and SOC1 (VBUS) from the same event. TI Figure 6-45 illustrates that same-trigger SOC0/SOC1 conversions are processed sequentially; SOC0 is first under the figure's stated no-pending-conversion and round-robin-pointer assumptions. VBUS is sampled later than IA.
2. Trigger VBUS SOC1 at a separate, slower ePWM event so that bus monitoring does not consume the current-sample conversion window every PWM cycle.

No VBUS sampling rate or trigger phase is selected. If both SOCs share a trigger, the SOC priority and round-robin state must be explicitly controlled and verified.

## 4. Priority and result-latch design

TI C2000 Driverlib API Guide for F28003x documents:
- `ADC_setupSOC(base, socNumber, trigger, channel, sampleWindow)`;
- SOC sampleWindow is expressed in SYSCLK cycles and must be at least one ADCCLK cycle;
- `ADC_setSOCPriority` supports all-round-robin, all-high-priority, or SOC0 (and ranges through SOCx) high-priority with remaining SOCs round-robin.

Candidate policy:
- On ADCA, reserve SOC0 for IA and make SOC0 high priority (`ADC_PRI_SOC0_HIPRI`) if VBUS and any background channels share the module.
- Keep VBUS on a later SOC and a lower-rate trigger unless a documented control requirement demands per-cycle VBUS sampling.
- On ADCB/ADCC, reserve SOC0 for IB/IC respectively; ensure no unrelated pending high-priority conversion can delay the current samples.
- Read result registers only after their latch timing. SPRSP61C Table 6-18 warns that reading before t_LAT returns the previous conversion result. If DMA is used, apply the SPRZ496E Rev.E DMA stale-result workaround.

This is a proposal, not an approved firmware priority configuration.

## 5. ACQPS and clock constraints

- `t_SH=(ACQPS+1)×T_SYSCLK`; ACQPS is individually configurable per SOC (SPRSP61C Rev.C Table 6-18).
- The sample window must be at least one ADCCLK cycle.
- The datasheet's 75-ns minimum sample window is conditioned on source impedance R_S≤50 Ω. CTRL-03 has a 100-Ω series placeholder before OPA320 output impedance, so 75 ns cannot be adopted without a full source-settling analysis.
- SPRZ496E Rev.E says fractional ADCCLK divider values degrade ADC performance; use even PRESCALE values for integer dividers.
- Reference mode is unresolved. SPRSP61C Table 6-12 lists up to 5 ms internal-reference power-up time and up to 500 µs external-reference power-up time. The startup delay must match the selected reference mode.
- The OPA320 closed-loop model remains unavailable, so the actual ACQPS cannot be selected from the simple charge-sharing submodel.

## 6. Required timing verification

Before selecting SOC/ACQPS:
1. Establish SYSCLK and an even ADCCTL2.PRESCALE; derive ADCCLK.
2. Establish PWM frequency, center/edge alignment, switching transitions, current-sense quiet window and ePWM trigger event.
3. Confirm same-trigger phase-current sampling on ADCA/B/C with the actual clocks and no pending SOC interference.
4. Model IA/IB/IC worst-case previous-channel steps and C_P with comparator-disabled/enabled cases.
5. Determine whether VBUS SOC1 runs every current event or on a slower event; calculate its latency relative to IA.
6. Confirm t_LAT, t_EOC, ADCINT timing, DMA read timing, ISR WCET and PWM shadow-update deadline.
7. Verify startup/reference stabilization and invalid/stale/saturated sample handling.

## 7. Current disposition

- Candidate channels: IA=A0, IB=B0, IC=C0, VBUS=A1.
- Candidate SOCs: phase currents SOC0 on ADCA/B/C; VBUS SOC1 on ADCA.
- Candidate priority: ADCA SOC0 high priority; all other priorities TBD.
- No SYSCLK, ADCCLK, PWM rate, trigger phase, ACQPS, reference mode, VBUS rate or SOC priority has been approved.
- No SysConfig, firmware, schematic, PCB or BOM changes.
- Full OPA320 + switched-capacitor ADC transient remains BLOCKED / NOT RUN until official TI SBOM437G Rev.G is obtained and inspected.

## 8. Sources

1. TI SPRSP61C Rev.C, §6.13.3 (ADC module/S+H architecture), Figure 6-45 and Tables 6-18/6-19: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
2. TI C2000 Driverlib API Guide, F28003x ADC module (`ADC_setupSOC`, `ADC_setSOCPriority`, SOC triggers): https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html
3. TI SPRZ496E Rev.E, revised August 2026, ADC fractional divider and DMA stale-result advisories: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf

**Data classification:** ADC module/SOC behavior is DATASHEET_NOMINAL / API_DOCUMENTED; proposed SOC allocation and priority are AEL_ASSUMPTION. **NO-CHARGE. NO STACK / NO POWER.**


## 9. Timing-source review and corrections — 2026-12-07

### 9.1 What the sources establish

1. SPRSP61C Rev.C §6.13.3 establishes one S+H circuit per ADC module and describes the duplicated ADC modules as capable of simultaneous sampling or independent operation. This supports the candidate IA/A0, IB/B0, IC/C0 allocation on ADCA/B/C under a common ePWM trigger. It does **not** by itself prove zero aperture skew. The actual trigger path, ADC clock phase, equal sample-window configuration and pending-SOC state must be checked against the F28003x TRM and generated SysConfig configuration.
2. ADCA has one S+H circuit. IA/A0 and VBUS/A1 therefore cannot be sampled simultaneously. If both SOCs receive one trigger, the conversions are sequential.
3. Figure 6-45's SOC0-before-SOC1 example is conditional: same trigger, no other converting/pending SOC, and round-robin pointer state that chooses SOC0 first. It must not be paraphrased as an unconditional arbitration guarantee. Driverlib's ADC_setSOCPriority() supports all-round-robin, all-high-priority, and SOC0-through-SOCx high-priority ranges with remaining SOCs round-robin. ADC_PRI_SOC0_HIPRI is a candidate policy, not an approved configuration.
4. t_SH=(ACQPS+1)×T_SYSCLK; Driverlib expresses sampleWindow in SYSCLK cycles (1–512) and requires at least one ADCCLK cycle. The 75-ns datasheet minimum is qualified by source impedance R_S≤50 Ω; it is not a valid direct setting for the 100-Ω series placeholder plus unresolved OPA output impedance.
5. The ADC result register updates at t_LAT; an earlier read returns the prior conversion. ADCINT timing and result-latch timing must be compared explicitly.

### 9.2 PRESCALE encoding clarification

SPRZ496E Rev.E's ADC fractional-divider advisory recommends **even ADCCTL2.PRESCALE register values**. The F28003x Driverlib API Guide maps the integer divider enumerators as follows: ADC_CLK_DIV_1_0=0, DIV_2_0=2, DIV_3_0=4, DIV_4_0=6, DIV_5_0=8, DIV_6_0=10, DIV_7_0=12, DIV_8_0=14. Thus the erratum's “even” refers to the register encoding; the resulting integer divide ratios include both odd and even numerical ratios. Do not describe the workaround as “choose an even divide ratio”. No SYSCLK or divider is selected.

### 9.3 DMA stale-result advisory — exact applicability

SPRZ496E Rev.E Advisory “ADC: DMA Read of Stale Result” applies to silicon revision 0 and requires the conjunction of these conditions:

- ADC late-interrupt mode;
- ADCCTL2.PRESCALE>2 and t_INT(LATE) at least three cycles before t_LAT;
- DMA triggered by ADCINT;
- immediate DMA read of the associated ADCRESULT without reading another value first;
- DMA idle when the ADCINT trigger arrives.

Only that DMA read path is identified as stale-prone. TI states that ADCINT-triggered CLA tasks, CPU ISRs and CPU polling return the expected data for this advisory. When all DMA conditions apply, the workaround is two DMA channels: the first performs a dummy transaction, and the second transfers the fresh result. Do not apply this workaround as a blanket requirement to every DMA configuration; first determine silicon revision, interrupt mode, PRESCALE, trigger topology and transfer ordering.

### 9.4 TRM retrieval and disposition

TI's F28003x product documentation lists the TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev.C. Direct PDF retrieval was unsuccessful in this session. The accessible evidence used here is the device datasheet SPRSP61C Rev.C, the F28003x Driverlib API Guide, and silicon errata SPRZ496E Rev.E. Therefore this is a source-backed datasheet/API/errata review, **not a completed TRM register-level sign-off**. ADC trigger synchronizer details, arbitration corner cases and exact clock-domain alignment remain open until the official TRM text is obtained and checked.

### 9.5 Current decision record

- Keep IA=A0 / IB=B0 / IC=C0 on ADCA/B/C as the common-trigger simultaneous-sampling candidate.
- Keep VBUS=A1 on ADCA as a sequential or slower-event candidate.
- Retain SOC0/SOC1 and SOC0-high-priority only as proposal labels; no firmware/SysConfig numbers or priority values are released.
- Keep SYSCLK, ADC prescale, ADCCLK, ACQPS, PWM timing, trigger phase, VBUS cadence, reference mode, ADCINT mode, DMA/ISR method and deadline budgets TBD.
- Full OPA320 + switched-capacitor ADC transient remains **BLOCKED / NOT RUN** until official TI OPAx320 SBOM437G Rev.G bytes are obtained and inspected. No substitute model.
- No firmware, SysConfig, schematic, PCB or BOM changes.

**Sources:** TI SPRSP61C Rev.C §6.13.3, Figure 6-45, Tables 6-18/6-19; F28003x Driverlib ADC API Guide (ADC_setupSOC, ADC_setSOCPriority, ADC_setPrescaler); TI SPRZ496E Rev.E ADC fractional-divider and DMA stale-result advisories. URLs are recorded in docs/academy/SOURCE_REVIEW_REGISTER.md.

## 10. Official TI TRM retrieval — section map and remaining gate (2026-12-07)

The official TMS320F28003x Technical Reference Manual SPRUIW9C Rev.C is now located at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Its ADC Chapter 16 starts on printed page 1849. Review targets are §16.5 ADC Conversion Priority (p.1861), §16.7 EOC and Interrupt Operation (p.1866), §16.12 ADC Timings (p.1875), §16.13.1 Ensuring Synchronous Operation (p.1878), §16.13.2 Choosing an Acquisition Window Duration (p.1881), and §16.13.3 Achieving Simultaneous Sampling (p.1883).

The current retrieval path confirms document identity/revision and the table-of-contents section map. It has not yet yielded the body text of these sections in a form that supports a register-level technical sign-off. Accordingly, the previous “document not found” status is superseded, but the technical gate remains OPEN until the actual section text and figures are extracted and checked. Do not infer synchronization requirements from another C2000 family or another TI MCU's TRM.

No ADC register, SOC, clock, ACQPS, trigger or firmware decision is released by this document-discovery step.


## 11. SPRSP61C Rev.C cross-check — synchronization and timing semantics (2026-12-07)

The datasheet body was retrieved directly for §6.13.3.1 and §6.13.3.2.4. This adds an important qualification to the common-trigger proposal:

- ADC clock is configured per module; trigger source and acquisition-window duration are configured per SOC. TI explicitly warns that writing these differently across ADC modules can cause asynchronous operation (Table 6-12, printed p.126).
- Thus a common ePWM event is not sufficient evidence of synchronous aperture. The selected ADC modules' clock configuration, the trigger source of the participating SOCs, and the SOC-specific ACQPS values must be checked together against TRM §16.13.1.
- In Table 6-18, tSH=(ACQPS+1)×T_SYSCLK; tLAT is the result-register latch delay after S+H closes; tEOC is when the next S+H can begin; tINT depends on INTPULSEPOS and ADCINTCYCLE.OFFSET. A next sample may begin before the previous result is latched.
- Figure 6-45 SOC0-first is conditional on same trigger, no other active/pending SOC, a round-robin pointer selecting SOC0, and ADCINTSEL configured for SOC0 EOC. It is not a blanket arbitration guarantee.
- Table 6-19's timings are cycle counts indexed by ADCCTL2.PRESCALE encodings 0,2,…,14. No selected clock/prescale means no project-specific time budget can yet be calculated.

**Evidence status:** datasheet body cross-check is complete for these statements. Official TRM SPRUIW9C Rev.C has been located and its ADC section/page map verified, but the PDF text extraction available in this session stops before Chapter 16 body. The TRM register-level sync/arbitration sign-off remains OPEN. Do not promote this proposal to a released ADC schedule.

No SOC number, priority, clock, ACQPS, trigger phase, VBUS cadence, DMA/ISR path, or PWM deadline is selected.


## 2026-12-07 — official TRM body-retrieval status

The official TI SPRUIW9C Rev.C PDF has been located at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. TI-hosted indexed text confirms the section/page map for §16.5 (p.1861), §16.7 (p.1866), §16.12 (p.1875), §16.13.1 (p.1878), §16.13.2 (p.1881), §16.13.3 (p.1883), and §16.15 ADC Registers (p.1891). The official PDF reader and page-anchored open both failed; search indexing returned only TOC text, not the target body, timing figures or register definitions. The direct official PDF download attempt also failed. Accordingly, this proposal's SPRUIW9C body-level arbitration/synchronous-sampling review remains **OPEN**; no additional implementation conclusion is inferred.

Preserve the prior SPRSP61C Rev.C facts already documented above. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not select SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline until exact F280039C evidence and system requirements support them.



## 2026-12-07 follow-up — official TI PDF parser reach and CI recheck

### Official-source retrieval result (SPRUIW9C Rev.C only)

The official TI PDF is accessible at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF reader identifies the document as **TMS320F28003x Real-Time Microcontrollers Technical Reference Manual**, literature number **SPRUIW9C**, revised March 2024. This confirms document identity and revision.

A new full-document open through TI's own PDF URL returned a parsed document of 13,268 lines, but the extracted body stops around printed page 182. The ADC Chapter 16 body (printed pages 1849 onward) is therefore not present in the retrieved text. Searches within the opened PDF locate only table-of-contents entries, not the ADC body. Direct page-anchor opens for printed pages 1876, 1878 and 1930 still return an internal error.

The official TI PDF's indexed table of contents confirms:
- Figures 16-12 and 16-13: 12-bit ADC timing in early/late interrupt modes, printed pages 1876–1877.
- Figures 16-14 through 16-18: synchronous/asynchronous operation examples, printed pages 1878–1881.
- Table 16-44: ADCSOCPRICTL register field descriptions, printed page 1930.
- Tables 16-51 onward: ADCSOCxCTL register field descriptions, beginning printed page 1951.
- Chapter 16 register section starts at printed page 1891.

These are page/title indexes only. No waveform detail, synchronization condition, arbitration behavior, timing field semantics, register bit positions, reset values or field descriptions were extracted from those entries. Do not treat a figure title or table index as its contents.

**Disposition remains OPEN / NOT SIGNED OFF.** The retrieval limitation is the TI PDF text-delivery/parser boundary, not evidence that the manual is unavailable. No nonofficial copy, other MCU family, or API-only substitute was used to fill the gap. Next allowed attempts: official TI document endpoint variants/localized TI-hosted URL and TI official HTML document landing page/download links; if those fail, retain the explicit blocker and do not infer.

### Exact-head CI recheck (before this follow-up commit)

- PR #3 branch was identical to `67e5f95e8e0d899f55b0def11a036dbc27de6777`; exact-SHA Push run `47778793673` and PR run `47778800196` both completed **success**. Jobs scaffold, QRR runtime probe, PWR model validation, RK4 crosscheck, resistive zero-event probe, KiCad, MNA compare, Lian regression and post-QRR slice all succeeded in both runs.
- PR #4 branch was identical to `ff37669bdbb2d6b71997b4d6a8e940b89a6b1931`; exact-SHA Push run `47778812024` and PR run `47778823326` both completed **success**. Scaffold and KiCad jobs succeeded.
- The PR #4 repository contract regression `test_response_delivery_contract_documents_both_controls_and_limit` is present and checks the dual controls, shared canonical prompt, response-rendering limitation, and closeout incident.
- These CI results validate the named pre-follow-up SHAs only. They do not validate the new documentation commit created by this follow-up.

### Preserved project constraints

Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. Do not select SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline. Preserve the separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable; transient status is **BLOCKED / NOT RUN**.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 and PR #4 remain unmerged; do not merge or rebase.



## 2026-12-07 official TI retrieval follow-up — indexed PDF parse and page rendering

Official-source evidence obtained from TI's own PDF delivery URL:
- Canonical TI PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- TI PDF search/index result opened as a document: literature number SPRUIW9C, revised March 2024; extracted document contains 13,454 lines.
- The parser does not expose the ADC body. Its extracted content reaches printed page 188 (System Control and Interrupts / §3.16.3), while Chapter 16 starts at printed page 1849. Searches for ACQPS, ADCSOCxCTL, and the Chapter 16 body return no body matches; hits for ADC timing, priority, synchronization and register names are TOC/index entries only.
- The PDF's TOC directly confirms Figure 16-12 (p.1876), 16-13 (p.1877), 16-14 (p.1878), 16-15 (p.1879), 16-16 and 16-17 (p.1880), 16-18 (p.1881); §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883 and §16.15 p.1891.
- The TOC indexes Table 16-44 ADCSOCPRICTL fields at p.1930 and Table 16-51 ADCSOC0CTL fields at p.1951, with subsequent per-SOC tables. This does not reveal field widths, values, access types or semantics.
- TI's official localized Japanese PDF URL (https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf) also resolves in search to TOC excerpts only; direct open fails. https://www.ti.com/lit/pdf/spruiw9c and the TI HTML document-viewer route are not accessible through the current retrieval interface. Direct PDF page-anchor opens and PDF page screenshots at the Chapter 16 page range return internal errors.
- No actual ADC prose, Figure 16-12–18 artwork, or register field descriptions have been retrieved. The review remains **OPEN / NOT SIGNED OFF**. This is a retrieval/parser limitation; it is not evidence that TI's document itself is unavailable.

Do not infer any technical behavior from TOC titles. Preserve SPRSP61C Rev.C verified facts separately. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only; SYSCLK, PRESCALE, SOC, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR and PWM deadline remain unresolved. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.


## 2026-12-07 exact-HEAD CI and official TI retrieval follow-up

- Refreshed the actual branch ref and PR metadata: PR #3 HEAD `23b6917b543d3adceca647e64186179f2eb4164a`, main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR remains Open/Draft/Unmerged. Compare: 1,752 ahead / 2 behind. No merge or rebase.
- Exact-HEAD Push run 47782751524 and PR run 47782762626 both completed **success**. A single jobs-list inspection showed all returned jobs successful, including scaffold, KiCad, PWR-01/PWR-02 model validation, resistive-zero-event probe, independent MNA comparison, Qrr, RK4, Lian regression and post-Qrr test slice. KiCad steps included schematic netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics/orientation checks. No physical/hardware validation is implied.
- Opened the official TI SPRUIW9C Rev.C PDF route at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; the parser exposed 13,148 indexed lines but only TOC/early content, not the Chapter 16 body. Searches/finds for ACQPS and actual Table 16-44 / Table 16-51 field descriptions returned TOC index hits only or no body match. Official PDF page-anchor opens and screenshots at the Chapter 16 range still fail. The official Japanese TI PDF route also returns TOC excerpts only. No actual Figure 16-12–18 artwork or register field definitions were retrieved.
- This adds no new ADC behavior evidence. Keep the TRM review **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions independently. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline.
- OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 follow-up: refreshed final HEAD CI and TI official-PDF parser boundary

- Refreshed GitHub repository, PR metadata, and actual branch refs. main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 remains Open/Draft/Unmerged at `ac05ac739d47e6f6ef2b4bc973da6b9d6d450a6d` (1,756 ahead / 2 behind); PR #4 remains Open/Draft/Unmerged at `217a04296101f5f8fdaaca6c9e701ba6e47d977f` (48 ahead / 3 behind). No merge or rebase.
- Exact final-HEAD CI inspected once per event: PR #3 Push run 47792311243 and PR run 47792325928 both completed success; all nine returned jobs passed in each run (scaffold, KiCad, PWR model validation, resistive-zero-event probe, independent MNA compare, QRR runtime, post-QRR test slice, RK4 crosscheck, Lian regression). PR #4 Push run 47792339215 and PR run 47792354209 both completed success; scaffold and KiCad jobs passed. PR #4 KiCad install/ERC/DRC substeps were skipped because no KiCad files changed. No polling.
- Further official-TI-only acquisition attempt: the TI product page for TMS320F280039 lists the SPRUIW9C Rev.C TRM as both PDF and HTML documentation (TI product page: https://www.ti.com/product/TMS320F280039). The direct official PDF URL was indexed/opened through two TI-delivered PDF variants: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf and the TI Japan path https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf. The 13,451-line extraction exposes the TOC and body only through printed page 177; the alternate 10,116-line extraction reaches printed page 200. Both stop far before ADC Chapter 16 (begins at printed page 1849). The TOC index does list §16.12 and Figures 16-12 through 16-18, and Table 16-44 / Table 16-51 page locations, but this is index evidence only.
- Official TI HTML document-viewer URL https://www.ti.com/document-viewer/lit/html/SPRUIW9C remains inaccessible; official PDF page screenshots at document pages 1875, 1876 and 1890 return internal errors; direct TI PDF download attempt also failed. Searching exact table/field names on TI's own PDF indexed route returns TOC only; ACQPS has no match in the extracted body. No Chapter 16 prose, timing figure artwork, register bitfield diagrams, or Table 16-44 / 16-51 field descriptions have been retrieved. No other MCU family, E2E copy, or nonofficial copy was used as evidence.
- No new ADC technical conclusion is authorized. TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate mappings only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary unchanged: **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and official TI retrieval attempt

### GitHub verification

- Refreshed main and both PRs from GitHub. Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `16a06c79dbf172913a7f8179abfeceaa22a5bd0c`, Open/Draft/Unmerged, 1,760 ahead / 2 behind. PR #4 branch `agent/mandatory-session-closeout`: HEAD `1b09084973306629b78894ed73e7c77f9a1c71a3`, Open/Draft/Unmerged, 51 ahead / 3 behind. Branch refs match PR metadata. No merge or rebase.
- Exact-head CI (each workflow run and its job list inspected once; no polling): PR #3 Push run `47793947356` and PR run `47793955611` both completed success; all nine jobs passed in each. PR #4 Push run `47793970377` and PR run `47793983077` both completed success; scaffold and KiCad jobs passed in each. These results apply only to the SHAs above, before this documentation update.

### Official TI SPRUIW9C Rev.C retrieval

- TI-hosted PDF indexed result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` returned its Table of Contents only. It confirms the index titles/pages for Figures 16-12 through 16-18 (printed pp.1876–1881), Table 16-44 ADCSOCPRICTL (p.1930), and Table 16-57 ADCSOC0CTL (p.1951). This is navigation/index evidence, not the figure artwork or register-field content.
- Retried the official TI HTML document viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and direct TI PDF page access around printed p.1876. The viewer and PDF page route remain inaccessible through the available reader. No Chapter 16 body, requested figure artwork, or ADC register field definitions were retrieved. No nonofficial copy or other MCU family was used as a substitute.
- Therefore TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC scheduling or hardware design decision is authorized by this retrieval attempt.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 follow-up — second exact-head CI inspection and TI PDF route

- Refreshed repository refs and PR metadata again. Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. Before this note was committed, PR #3 HEAD was `6d4fac344d60eb7cc27e681cd60e1646893ee55c` (Open/Draft/Unmerged; 1,764 ahead / 2 behind); PR #4 HEAD was `587516f0756896bab01383ca9da9f76f2993d695` (Open/Draft/Unmerged; 54 ahead / 3 behind). No merge/rebase.
- Exact-head CI was inspected once, with each job list inspected once and no polling. PR #3 Push `47946563441` and PR `47946567951`: eight of nine jobs completed successfully; `resistive-zero-event-mna-compare` remained in progress in both. PR #4 PR run `47946602618` completed successfully (scaffold and KiCad). PR #4 Push run `47946589685` was pending and exposed no jobs at inspection. These are the observed pre-update states only.
- Official TI PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` exposed the TOC entries: Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14 through 16-18 (synchronous/asynchronous examples), Table 16-50 ADCSOCPRICTL and Table 16-57 ADCSOC0CTL page locations. This remains TOC/index metadata, not actual figure artwork or register field descriptions. A direct open at the Figure 16-12 printed page anchor (1876) returned an internal error. No ADC Chapter 16 body, figure image or field definition was obtained.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary: **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


### TOC figure/table numbering correction (2026-12-08)

The official TI TOC distinguishes register diagrams from field-description tables: **Figure 16-50** is the `ADCSOCPRICTL` register diagram (p.1930), and **Table 16-44** is its field-description table. **Figure 16-57** is the `ADCSOC0CTL` register diagram (p.1951), and **Table 16-51** is its field-description table. Earlier notes that described Table 16-50 or Table 16-57 as the field-description tables conflated Figure and Table numbering and are superseded by this correction. This remains TOC/index metadata only; the actual register field definitions and bitfield semantics have not yet been retrieved. The TRM remains **OPEN / NOT SIGNED OFF**.


## 2026-12-08 — exact-head refresh and TI SPRUIW9C index/body-extraction correction

### GitHub state before this documentation-only update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`, HEAD `2d35241c436aa3cbcdc7121ee32f3f1ba31db675`, Open/Draft/Unmerged, 1,772 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`, HEAD `e0cc53b000863f47a847dc1a57b7200ca3f57f98`, Open/Draft/Unmerged, 60 ahead / 3 behind.
- PR metadata head SHAs matched the corresponding branch refs. No merge or rebase.
- Exact-head Push and PR runs were each inspected once, and each run's job list was inspected once; no polling. PR #3 Push `47947191763` and PR `47947203006` completed success with all nine jobs successful in each, including KiCad, scaffold, PWR model, Lian, RK4, Qrr, resistive zero-event and MNA comparison jobs. PR #4 Push `47947216787` and PR `47947226393` completed success; scaffold passed in both, while KiCad install/ERC/DRC steps were skipped because this PR has no KiCad changes. PR #4 success is not a KiCad validation claim.

### Official TI SPRUIW9C Rev.C evidence and correction

- The official TI PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` is now openable as a PDF text extraction. However, the extracted body ends around printed page 194 (parser total 13,451 lines); Chapter 16 starts at printed page 1849. Thus this route exposes early document body plus the Table of Contents, but not the requested ADC Chapter 16 body, Figures 16-12 through 16-18 artwork, or register field tables. Direct access to printed page 1876 still returns an internal error. No unofficial source or other MCU family was substituted.
- **Corrected Figure/Table numbering from the official TI TOC:** Figure 16-50 is the `ADCSOCPRICTL` register diagram (p.1930), while Table 16-44 is its register-field description. Figure 16-57 is the `ADCSOC0CTL` register diagram (p.1951), while Table 16-51 is its register-field description. Prior notes that called Table 16-50 or Table 16-57 the field-description tables incorrectly conflated figure numbers with table numbers. This correction is TOC/index metadata only; no bit positions, access types, reset values or field semantics have been read from the actual Chapter 16 tables.
- The TOC confirms Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14–18 (synchronous/asynchronous trigger and conversion examples), printed pp.1876–1881. Figure artwork remains unavailable.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, and `VBUS=A1` remain candidates only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC schedule, register setting or hardware design decision is authorized by the TOC-only findings.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation gate

These are documentation-only updates. They create new branch HEADs; the pre-update CI results above do not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once, without polling. Record pending or missing runs honestly.


## 2026-12-08 — subsequent exact-head CI refresh and official TI PDF extraction

### Current repository state (before this documentation update)

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `2365e4896aad7e8d78e4cf19c2627d974cfc33bc`, Open/Draft/Unmerged, 1,776 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `7fa44774a0ded10d1174f0240983ee6321a07350`, Open/Draft/Unmerged, 63 ahead / 3 behind.
- PR metadata HEADs matched branch refs. No merge or rebase.
- Exact-head CI inspected once per event and each job list inspected once; no polling. PR #3 Push run `47949533331`: 8/9 jobs success; `resistive-zero-event-mna-compare` still in progress. PR #3 PR run `47949536885`: 9/9 jobs success. PR #4 Push run `47949554147`: scaffold success; KiCad job completed with install/ERC/DRC steps skipped (no KiCad changes). PR #4 PR run `47949563646`: scaffold success; KiCad install/ERC/DRC steps skipped. Do not interpret skipped KiCad steps as KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route findings

- Official source remains `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The TI-hosted PDF now opens through text extraction with 13,287 lines; however extraction ends around printed page 191 (lines around 12,600), far before ADC Chapter 16 begins at printed page 1849. Direct opens anchored at printed pp.1876 and 1930 return Internal Error. Thus actual ADC Chapter 16 narrative, Figures 16-12–16-18 artwork and field-description tables remain unretrieved.
- Official TI TOC confirms Figures 16-12 and 16-13 are early/late interrupt timing diagrams (pp.1876–1877), and Figures 16-14 through 16-18 are synchronous/asynchronous conversion/trigger examples (pp.1878–1881). This is index metadata only, not diagram content.
- Official TI TOC separately distinguishes register figures from field tables: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = ADCSOCPRICTL field descriptions. Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = ADCSOC0CTL field descriptions. Table 16-57 instead describes ADCSOC6CTL (p.1963). Do not conflate figure numbers and table numbers. These TOC labels do not reveal bitfield definitions, field encodings, reset values or operational semantics.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.
- No ADC schedule or register configuration is approved by TOC-only evidence. No nonofficial copy or other MCU family was used as a substitute.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation

This is a documentation-only update. Previous exact-head CI does not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once without polling; report pending runs honestly.


## 2026-12-08 — latest GitHub/CI refresh and official TI route recheck (09:05 KST)

### Repository state before this documentation update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b` (confirmed as latest main commit in repository commit listing).
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `e015756272b36b4392e1027ed504ac437b73670d`, Open/Draft/Unmerged; compare to main: 1,780 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`: HEAD `51c2138bbf22a34025b52e81fa409c6f3a02de3d`, Open/Draft/Unmerged; compare to main: 66 ahead / 3 behind.
- PR metadata and branch names were refreshed; PR metadata reports the exact HEAD SHAs above. No merge or rebase.

### Exact-head CI (one run lookup and one job-list lookup per run; no polling)

- PR #3 Push run `47950159492`: eight of nine jobs succeeded; `resistive-zero-event-mna-compare` remained in progress. KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparison/diagnostics, scaffold, PWR model, Lian, Qrr, RK4, resistive event probe and post-Qrr slice jobs reported success except the still-running MNA comparison.
- PR #3 PR run `47950168987`: PWR model, Lian, KiCad (including netlist/ERC/DRC and C11 disposable-copy checks), post-Qrr, RK4 and Qrr jobs succeeded; scaffold, resistive-zero-event probe and MNA comparison were still in progress. Do not claim final workflow success.
- PR #4 Push run `47950182786`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR run `47950187650`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. These skips are not KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route recheck

- Official TI product page for TMS320F280039C lists SPRUIW9C Rev.C as a Technical Reference Manual and advertises both PDF and HTML format options (document date 2024-03-28): https://www.ti.com/product/TMS320F280039C
- Official TI PDF TOC search route confirms Figures 16-12 and 16-13 are 12-bit early/late interrupt timing diagrams (printed pp.1876–1877), and Figures 16-14 through 16-18 are basic synchronous, multiple-trigger synchronous, uneven-SOC synchronous, asynchronous trigger-overflow, and non-overlapping synchronous-equivalent examples (pp.1878–1881): https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- The same official TOC confirms the correct diagram/table distinction: Figure 16-50 is the ADCSOCPRICTL register diagram; Table 16-44 is its field-description table (p.1930). Figure 16-57 is the ADCSOC0CTL register diagram; Table 16-51 is its field-description table (p.1951). Table 16-57 instead describes ADCSOC6CTL (p.1963). This is index metadata only.
- Tried the official product-page HTML option, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, and the direct TI HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; both remain inaccessible through the available reader. The official PDF parser exposes TOC/early pages only and direct Chapter 16 page access fails. **No actual Chapter 16 narrative, Figures 16-12–16-18 artwork, or register field definitions/bit semantics were retrieved.** No nonofficial copy or other MCU family was used.
- The official SPRSP61C Rev.C datasheet remains a separate source for already verified device-specific facts and Figure 6-45 preconditions; its timing diagram is not substituted for the requested TRM material. Preserve its preconditions and independently verified facts.
- TRM review remains **OPEN / NOT SIGNED OFF**. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**. No ADC schedule/register decision is authorized by TOC metadata.

### Safety and validation gate

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. These documentation updates create new HEADs; the CI runs above validate only the pre-update SHAs. Inspect new exact-head Push/PR runs once each and their job lists once; do not poll.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh (current session)

### GitHub state at session start

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fba8676651ee12919225b30c1c8b5de470a38de6`, Open/Draft/Unmerged, 1,784 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `902751266363c0775ab5d2a1893f3cb21613e073`, Open/Draft/Unmerged, 69 ahead / 3 behind.
- PR metadata and compare endpoint confirmed both branch refs and ahead/behind counts. No merge/rebase.

### Exact-head CI at session start (each run and its job list inspected once; no polling)

- PR #3 Push `47950707515`: completed success; all nine jobs succeeded, including KiCad.
- PR #3 PR `47950715854`: completed success; all nine jobs succeeded, including KiCad.
- PR #4 Push `47950732944`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR `47950740855`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. Do not represent these skips as KiCad validation.

### New official TI SPRUIW9C Rev.C extraction finding

- Opened the official TI PDF through its indexed result URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf . The accessible extraction contains 13,148 lines and exposes the full TOC through Chapter 16, but the extracted body stops at printed page 197 (Chapter 3), far before ADC Chapter 16 printed pages 1849–2024. This is a materially more precise parser boundary than earlier estimates of approximately p.191.
- Official extracted TOC confirms Chapter 16 starts p.1849; subsections include clock configuration p.1853, SOC principle/trigger/acquisition/channel selection pp.1856–1858, SOC examples pp.1859–1861, conversion priority p.1861, burst mode pp.1864–1865, EOC/interrupt pp.1866–1867, and ADC timings pp.1875–1877. This is TOC metadata only, not chapter-body evidence.
- Figures 16-12 through 16-18 are listed at pp.1876–1881: early/late 12-bit interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and synchronous-equivalent non-overlapping conversions.
- Official TOC register distinction is confirmed: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = its field descriptions (p.1930). Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = its field descriptions (p.1951). Table 16-57 describes ADCSOC6CTL (p.1963), not ADCSOC0CTL.
- Tried direct official PDF page 1876 and official TI HTML document viewer again; both returned an internal/access error. The PDF text extraction still stops at page 197. Therefore **no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions/bit semantics have been retrieved**. No unofficial sources or other MCU families were substituted.
- Keep TRM review **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate-only mapping remains IA=A0, IB=B0, IC=C0, VBUS=A1. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Any commits made for this note require new exact-head Push/PR CI inspection once each, with job lists once and no polling.


## 2026-12-08 — exact-head refresh, TI regional-PDF route and ADC evidence boundary (current session)

### GitHub state at session start
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fa1a60d2dde4bfa481264e39adb34a3d5826d642`, Open/Draft/Unmerged, 1,788 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `8f699cd83ed73d601fb0ae3fbcb50f27559a1957`, Open/Draft/Unmerged, 72 ahead / 3 behind.
- PR metadata and compare counts were refreshed. No merge or rebase.

### Exact-head CI at session start
Each run and its job list were inspected once; no polling.
- PR #3 Push `47953054444`: completed success; all nine jobs passed, including KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparisons/diagnostics, scaffold, PWR models, Lian, Qrr, RK4, resistive-zero-event and MNA comparison.
- PR #3 PR `47953063284`: completed success; all nine jobs passed, including KiCad and the same regression/model families.
- PR #4 Push `47953085006`: completed success; scaffold passed. KiCad job succeeded but Install KiCad CLI, ERC and DRC were skipped because no KiCad files changed.
- PR #4 PR `47953092367`: completed success; scaffold passed. KiCad install/ERC/DRC were skipped because no KiCad files changed. These PR #4 results are not KiCad validation claims.
- Combined commit-status contexts were empty for both heads; workflow-run conclusions above are the exact-head CI evidence.

### Official TI SPRUIW9C Rev.C regional delivery-route recheck
- In addition to the standard official PDF URL `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, the official TI Japan regional URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf` was indexed and opened. It identifies the same TI document: TMS320F28003x Real-Time Microcontrollers TRM, SPRUIW9C, revised March 2024.
- This regional route exposes a 12,865-line PDF extraction and full table of contents. It does not expose the requested ADC chapter body: the readable document body reaches only printed page 188 (System Control and Interrupts, Chapter 3), while ADC Chapter 16 begins at printed page 1849. Searches within this extracted document for `SOC0` and `ACQPS` returned no matching text. The extracted TOC remains navigational metadata only.
- Official TOC evidence confirms Figures 16-12/13 (12-bit early/late interrupt timing) at pp.1876–1877 and Figures 16-14–18 (basic synchronous, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and non-overlapping synchronous-equivalent operation) at pp.1878–1881.
- The TOC separately identifies Figure 16-50 as the `ADCSOCPRICTL` register diagram and Table 16-44 as its field-description table (p.1930); Figure 16-57 as the `ADCSOC0CTL` diagram and Table 16-51 as its field-description table (p.1951). Table 16-57 describes `ADCSOC6CTL` (p.1963). No field semantics, bit positions, access types or reset values were retrieved.
- Direct standard and regional PDF page opens at printed p.1876, official PDF short route `https://www.ti.com/lit/pdf/SPRUIW9C`, and official TI HTML viewer route remain inaccessible through the available reader. The container's direct official-PDF download attempt also failed. No unofficial copy or other MCU family was used.
- **No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions have been retrieved.** TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. No ADC schedule or register-setting decision is authorized by TOC-only evidence.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — refreshed GitHub CI and official TI product-folder route attempt

### Live repository and CI refresh
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `68087309c6fcb6946e287314e9114750a0aecbee`, Open/Draft/Unmerged, 1,792 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `64fa69e63240418999a22b836902fcb251751a68`, Open/Draft/Unmerged, 77 ahead / 3 behind.
- No merge or rebase.
- PR #3 Push `47955543050` and PR `47955553612`: each queried once; 8/9 jobs succeeded and `resistive-zero-event-mna-compare` remained in progress. No failure was reported at inspection.
- PR #4 Push `47955665560`: pending with no jobs yet returned. PR #4 PR `47955671076`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad files changed. This is not an ERC/DRC validation pass.
- No polling.

### Additional official TI route investigation
- Opened the TI TMS320F280037 product folder. Its official documentation index explicitly lists the TMS320F28003x Technical Reference Manual (Rev.C), PDF and HTML, dated March 28, 2024.
- TI product-folder route: `https://www.ti.com/product/TMS320F280037`. The indexed page provides the document listing, but the available link extraction did not yield a usable HTML chapter target.
- Re-opened the official TI PDF with a cache timestamp query. The extraction has 13,148 lines and exposes a substantial TOC, including Chapter 16 and table/figure indices. However, the readable technical body remains limited to early chapters (the latest inspected body section was still Chapter 3, printed p.190); the Chapter 16 body itself is not exposed by this route.
- Official TI HTML document-viewer paths at `/document-viewer/lit/html/SPRUIW9C` and the Japan regional equivalent returned internal errors. Direct page opens for pp.1876 and the official short PDF route also returned internal errors.
- Therefore this attempt still did not retrieve ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or actual register field definitions. TOC titles and page numbers are not treated as technical evidence. TRM review remains **OPEN / NOT SIGNED OFF**.
- No unofficial copy or other MCU family used. Maintain all previous ADC candidate-only and TBD constraints; OPAx320 `SBOM437G Rev.G` remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — latest exact-head CI after documentation writes; precise TI PDF extraction boundary

- After the seven-file documentation update, exact current PR #3 HEAD was `2e7ec56e4665c1399804d582da7eb0b6d62ff78e` (1,796 ahead / 2 behind main). Push run `47956125112` was queued and PR run `47956127739` in progress when inspected once each. Their job lists were also inspected once: Push had only PWR model validation completed successfully and eight jobs in progress; PR run had PWR model validation successful and eight jobs in progress. No failure reported; no polling.
- Exact current PR #4 HEAD was `5e4bb87f37ea332cd2ff376fb6715155f402f213` (80 ahead / 3 behind main). Push run `47956146512` was pending with no jobs returned; PR run `47956156033` was queued with KiCad and scaffold jobs in progress. No failure reported; no polling.
- A fresh open of the official TI PDF extraction at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794210538823#page=70` confirms the extraction contains 13,148 lines, but the final readable technical content ends at printed page 200, still within Chapter 3. The PDF TOC points to ADC Chapter 16 beginning at printed page 1849. Thus the extraction is incomplete by roughly 1,649 printed pages relative to the requested chapter; the chapter's actual text, figures, and field tables are absent from the extracted body.
- The TI product-folder index confirms that the Rev.C TRM has PDF and HTML formats, but the available reader did not expose a usable HTML chapter URL. This is an access/extraction limitation, not evidence that TI does not publish the HTML version.
- TRM review remains **OPEN / NOT SIGNED OFF**. No actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field semantics have been reviewed. Candidate channel mappings and all unresolved configuration constraints remain unchanged.



## 2026-12-08 — official TI TOC check (no scheduling sign-off)

Official SPRUIW9C Rev.C TOC metadata locates Figures 16-12/13 at pp.1876/1877 and Figures 16-14–18 at pp.1878–1881. It locates `ADCSOCPRICTL` field descriptions in Table 16-44 at p.1930 and `ADCSOC0CTL` field descriptions in Table 16-51 at p.1951. The accessible TI PDF extraction still ends at printed p.200 (Chapter 3); the ADC body and requested diagrams/tables remain inaccessible. No SOC schedule, priority, acquisition window, trigger, clock, cadence, DMA/ISR or deadline decision is made from TOC metadata. Keep `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` as candidate mappings only. **OPEN / NOT SIGNED OFF.**



## 2026-12-08 — TI official route retry; no ADC schedule sign-off

The current PR #3 exact HEAD is `da2f1730901c05f82a359281d8f0e16ad21243db`; exact-head Push `47956929278` and PR `47956936112` both completed successfully with all nine jobs passing.

TI's official SPRUIW9C Rev.C TOC confirms the requested figure and table page locations: Figures 16-12/13 at pp.1876/1877, Figures 16-14–18 at pp.1878–1881, `ADCSOCPRICTL` Table 16-44 at p.1930, and `ADCSOC0CTL` Table 16-51 at p.1951. The PDF text extraction exposes the TOC but the technical body stops at Chapter 3 / p.200. The TI HTML viewer and direct PDF ADC-page access fail in this environment; a direct official download also fails at network/DNS resolution. Therefore the actual diagrams and field semantics remain unavailable.

Do not derive register semantics or scheduling decisions from TOC metadata. Keep `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` candidate-only; SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline TBD. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions. **TRM review OPEN / NOT SIGNED OFF.**


## 2026-12-08 — exact-head CI refresh and TI-only ADC retrieval retry

- Live GitHub refs before this note: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `3c08b7e15b1b448fcdb69f0729c9e4fc135d5d00` (Open/Draft/Unmerged, 1,808 ahead / 2 behind); PR #4 HEAD `ff75cface95fa8d1851eef65b00a266346f2208f` (Open/Draft/Unmerged, 89 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 PR run `47960574824`: completed success; all 9 jobs passed. The KiCad job explicitly completed Verify KiCad CLI, custom symbol/footprint library checks, schematic netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy library refresh, FootprintNeedsUpdate diagnosis, pad-orientation normalization, and report upload. The separate regression, PWR model, Lian, Qrr, RK4, resistive zero-event and MNA jobs also passed.
- Exact-head PR #3 Push run `47960563669`: still pending at its single inspection; all 9 jobs were queued. Do not claim Push CI success.
- Official TI route retry: the official TMS320F280039 product page explicitly lists the Rev.C Technical Reference Manual with PDF and HTML formats, dated 2024-03-28: `https://www.ti.com/product/TMS320F280039`. Direct official PDF open, `/lit/ug/spruiw9c/spruiw9c.html`, and `/document-viewer/lit/html/SPRUIW9C` returned access/internal errors. TI-hosted search-indexed PDF results exposed only Chapter 16 TOC entries, not the Chapter 16 body. The TOC confirms figure/table page locators only: Figures 16-12–18 pp.1876–1881; Figure 16-50 / Table 16-44 (`ADCSOCPRICTL`) p.1930; Figure 16-57 / Table 16-51 (`ADCSOC0CTL`) p.1951. No requested figure artwork or field semantics were obtained.
- Search results pointing to other MCU families or unofficial TI-community mirrors were deliberately excluded. No substitute source was used. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- No ADC schedule or register-setting decision is authorized by TOC metadata. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI completion and renewed TI official-route inspection

- Refreshed live refs: `main` `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `24d733aa16aa970daf23c131fbc4840c0a124d33`, Open/Draft/Unmerged, 1,812 ahead / 2 behind; PR #4 HEAD `0fc70d232a320e55b3155b92e7a4bcfbe6d1933f`, Open/Draft/Unmerged, 92 ahead / 3 behind. Branch names verified. No merge/rebase.
- Exact-head PR #3 Push run `47961547234` and PR run `47961554503`: both now completed success, 9/9 jobs each. Both KiCad jobs explicitly passed KiCad CLI verification, AEL-002 schematic netlist export, hierarchical ERC, DRC-if-board, controlled C11 disposable-copy library refresh, pcbnew `FootprintNeedsUpdate` diagnosis, pad-orientation normalization and report upload. Scaffold, PWR model, Lian, Qrr, post-Qrr, RK4, resistive zero-event and independent MNA jobs also passed.
- Exact-head PR #4 Push `47961572305` and PR `47961581129`: both completed success. Scaffold passed; KiCad install/ERC/DRC steps were skipped because this PR contained no KiCad file changes. Do not treat PR #4 as AEL-002 CAD validation.
- Renewed TI official route: opened the official product page and the TI-hosted SPRUIW9C PDF endpoint. The PDF extraction reports 13,287 lines but its technical body still ends at printed p.200 / Chapter 3. ADC Chapter 16 appears in the TOC only (starts p.1849; §16.2–16.7 topics and figure/table page locators). Figures 16-12–16-18 artwork and actual Chapter 16 body/field semantics are not exposed by this delivery response. Direct TI HTML viewer, direct `.html` path, and TI China PDF route all returned access/internal errors. Official product page lists Rev.C PDF and HTML dated 2024-03-28.
- TI evidence URLs: product page `https://www.ti.com/product/TMS320F280039`; official PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; attempted HTML `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`. Search-indexed TI PDF entries only expose the TOC. No unofficial document or different MCU family used.
- Therefore ADC technical evidence is still insufficient: no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field definitions retrieved. TRM review remains **OPEN / NOT SIGNED OFF**. TOC is not technical evidence for register semantics or timing.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh

- Live refs unchanged at inspection: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `01be20a0a40899c00a79b6c1743a1444f6a73cc6` (Open/Draft/Unmerged, 1,816 ahead / 2 behind); PR #4 HEAD `ee7929d074fa84fa2d453c02fe6ed47fd4fe8a0c` (Open/Draft/Unmerged, 95 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 Push `47964189789`: pending at one inspection; jobs endpoint empty. PR run `47964198547`: in progress; Qrr, RK4, Lian, KiCad and PWR-model jobs passed; scaffold, post-Qrr, resistive-zero-event and MNA jobs in progress. KiCad steps passed CLI verification, AEL-002 netlist export, hierarchical ERC, DRC-if-board and disposable-copy C11 diagnostics. No failure observed. No polling.
- Exact-head PR #4 Push `47964214922`: pending; jobs endpoint empty. PR run `47964219166`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad file changes. Not AEL-002 CAD validation.
- New official TI retrieval result: TI-hosted PDF endpoint `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` opens as an indexed PDF result (`SPRUIW9C`, Rev.C, revised March 2024), but the accessible extracted document has 10,116 lines and only reaches printed page 173 / Chapter 3. A direct page-open attempt for PDF page 1876 returned an internal/access error. TI search-indexed results expose the ADC Chapter 16 TOC only: Figure 16-12 p.1876; 16-13 p.1877; 16-14 p.1878; 16-15 p.1879; 16-16/17 p.1880; 16-18 p.1881; Table 16-44 p.1930; Table 16-51 p.1951. This is location metadata, not the artwork or field descriptions.
- Official TI-only targeted queries for `ADCSOC0CTL`/field terms did not surface Rev.C field descriptions. Search hits from other C2000 families, old documents, TI community mirrors and other MCU families were excluded. Do not transfer their register fields or ADC timing to F280039C.
- Therefore actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork and ADC register field semantics remain unavailable. TRM review **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate mappings only: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — correction to PDF extraction endpoint pagination note

- Correction: the preceding session note says the accessible PDF extraction ends at printed p.173. That page number was incorrect. Reopening the tail of the same official TI PDF extraction shows its last parsed content is Chapter 3, Section 3.16.3.11 / Table 3-53, with printed page footer **p.200** (TI PDF extraction lines 10110–10114). The document is still truncated before Chapter 4 and far before ADC Chapter 16 (p.1849). This correction changes no ADC evidence status: no Chapter 16 body, Figures 16-12–16-18 artwork or ADC register field descriptions are available. TRM remains OPEN / NOT SIGNED OFF.
- Source is the official TI SPRUIW9C Rev.C PDF endpoint only. Do not infer any ADC semantics from the TOC. No nonofficial or other-MCU source used.


## 2026-12-08 — exact-head CI completion check and TI official-route retry

- At session refresh, main remained `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `8d571de99281f1c81c96338a68bdd2efe1b25ce8` (Open/Draft/Unmerged, 1,824 ahead / 2 behind); PR #4 HEAD at refresh `c92264d7cc4c81c3e9918e7b217ff975907406ec` (Open/Draft/Unmerged, 101 ahead / 3 behind). No merge/rebase.
- PR #3 exact-head PR run `47964716803` completed success; all listed jobs passed, including Qrr, PWR model, Lian, RK4, post-Qrr, resistive zero-event, MNA and KiCad. KiCad CLI, custom symbol/footprint library configuration, AEL-002 netlist export, hierarchical ERC, DRC-if-board and C11 disposable-copy diagnostics all passed. Exact-head Push run `47964713645` was still in progress at one inspection; all listed jobs passed except MNA compare remained in progress. No polling.
- TI-only retrieval retried via official document-viewer URL, direct HTML URL, direct PDF page 1876 and a PDF query-string URL; all four page opens returned access/internal errors. Targeted TI-domain searches for SPRUIW9C, Figures 16-12–16-18, ADCSOC0CTL and ADCSOCPRICTL did not return target Chapter 16 body, artwork or register-field descriptions. Search hits for F2837xD, F280013x, F28035 or E2E/community mirrors were explicitly excluded; no cross-family substitution.
- Official TI PDF extraction endpoint remains truncated at Chapter 3 / printed p.200. TOC page locators alone do not establish ADC semantics. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C / Figure 6-45 preconditions; candidate-only `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`; SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI SPRUIW9C Rev.C ADC retrieval checkpoint

- Official source identity verified: Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, literature number **SPRUIW9C**, October 2021 / revised March 2024. Official TI PDF endpoint: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official TI PDF extraction and TI-indexed TOC expose Chapter 16, **Analog-to-Digital Converter (ADC)**, starting at printed p.1849; §16.5 ADC Conversion Priority p.1861; §16.7 EOC and Interrupt Operation p.1866; §16.12 ADC Timings p.1875; §16.13.1 Ensuring Synchronous Operation p.1878; §16.13.2 Choosing an Acquisition Window Duration p.1881; §16.13.3 ADC Timing Calculations p.1883.
- TI's figure index confirms: Figure 16-12 early-interrupt 12-bit timing p.1876; Figure 16-13 late-interrupt 12-bit timing p.1877; Figure 16-14 basic synchronous operation p.1878; Figure 16-15 multiple trigger sources p.1879; Figures 16-16 and 16-17 uneven SOC-number cases p.1880; Figure 16-18 synchronous-equivalent non-overlapping conversions p.1881. Register field tables are indexed, including Table 16-44 ADCSOCPRICTL p.1930 and Table 16-51 ADCSOC0CTL p.1951.
- **Retrieval limitation (not a design conclusion):** the official TI PDF text extraction available in this session stops at Chapter 3 / printed p.200; direct official PDF download attempts failed, and direct page retrieval for the ADC body/artwork was inaccessible. The TOC and figure/table page locators are verified metadata only. They do not reveal the Chapter 16 prose, diagram waveforms, or register-field definitions. Thus the requested body, Figures 16-12–16-18 artwork and register semantics remain **NOT RETRIEVED / NOT REVIEWED**. TRM review stays **OPEN**.
- No nonofficial copy, other MCU family, or cross-family register/timing material was used to fill the gap. No guessed ADC semantics are added.
- Preserve separately verified TI SPRSP61C Rev.C facts and Figure 6-45 preconditions: per-module ADC clock; per-SOC trigger and ACQPS; differing module settings may cause asynchronous operation; Figure 6-45's SOC0-first example is conditional on no other SOC converting/pending and the round-robin pointer selecting SOC0. A common ePWM trigger alone does not establish aligned apertures.
- Keep candidate mappings only: **IA=A0, IB=B0, IC=C0, VBUS=A1**. Do not assign SYSCLK, PRESCALE, SOC numbers, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path, or PWM deadline. OPAx320 **SBOM437G Rev.G unavailable; transient BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — second official TI SPRUIW9C Rev.C retrieval checkpoint

- Additional TI-hosted indexing evidence was retrieved from the official SPRUIW9C PDF endpoint (TI-hosted indexed pages). The official TOC identifies Figures 16-12 through 16-18 by exact titles and printed pages: 16-12 early-interrupt 12-bit timing (1876); 16-13 late-interrupt 12-bit timing (1877); 16-14 basic synchronous operation (1878); 16-15 synchronous operation with multiple trigger sources (1879); 16-16 synchronous operation with uneven SOC numbers (1880); 16-17 asynchronous operation with uneven SOC numbers — trigger overflow (1880); 16-18 synchronous-equivalent operation with non-overlapping conversions (1881).
- The TI-hosted TOC also confirms ADC register field-description table locations: Table 16-35 ADCCTL1 (1916); 16-36 ADCCTL2 (1918); 16-37 ADCBURSTCTL (1919); 16-38 ADCINTFLG (1921); 16-39 ADCINTFLGCLR (1923); 16-40 ADCINTOVF (1924); 16-41 ADCINTOVFCLR (1925); 16-42 ADCINTSEL1N2 (1926); 16-43 ADCINTSEL3N4 (1928); 16-44 ADCSOCPRICTL (1930); 16-45/46 ADCINTSOCSEL1/2 (1932/1934); 16-47 ADCSOCFLG1 (1936); 16-48 ADCSOCFRC1 (1940); 16-49/50 ADCSOCOVF1/CLR1 (1945/1948); 16-51 through 16-66 ADCSOC0CTL through ADCSOC15CTL (1951–1981, each table's page individually indexed); 16-67 ADCEVTSTAT (1983); 16-68 ADCEVTCLR (1986); 16-69 ADCEVTSEL (1988).
- These are **TI-hosted table-of-contents/index facts only**. They do not constitute retrieval of the Chapter 16 body, figure artwork/waveforms, or any register field bit/encoding/reset/semantics. Direct opening of the TI PDF at printed pages 1876, 1881, 1930 and 1951 returned an access error. Exact searches for the register field contents and timing text did not return the requested Rev.C page bodies. Therefore no ADC register field definition or timing rule is newly approved; TRM review remains **OPEN**.
- Official TI C2000 F28003x DriverLib API guide was discoverable, but it is not a substitute for SPRUIW9C register tables or figure review; it is not used to fill unresolved TRM evidence. No other MCU family or nonofficial source was used.
- Preserve the existing SPRSP61C Rev.C / Figure 6-45 preconditions and all candidate-only channel mappings. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 SBOM437G Rev.G remains unavailable; transient BLOCKED / NOT RUN.
- CI snapshot at this session's single inspection: exact HEAD d60ba924f6659195855abf76ee37b432ecea40d9 Push run 47966017055 jobs all reported completed/success; exact-head PR run 47966023193 had eight jobs completed/success and resistive-zero-event-mna-compare still in_progress. Do not poll. PR #4 exact HEAD 0d6990b0b9e3a92f5b1094215d821e745b9f943b Push run 47965447343 and PR run 47965454111 jobs were completed/success. This snapshot does not claim the overall PR #3 PR run completed.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, physical or hardware work.


## 2026-12-08 — official TI ADC evidence boundary and exact-head CI refresh

- Refreshed repository state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 remains Open/Draft/Unmerged at the branch HEAD recorded for this checkpoint; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase performed.
- PR #3 exact HEAD before this documentation-only checkpoint: `e677a81957a2c952dc433398f67476bf73478c0b`. Exact-head Push run `47966583714` and PR run `47966591240` were both still in progress at the single jobs inspection. Push jobs completed successfully: KiCad, Lian regression, RK4 crosscheck, PWR model validation, Qrr runtime probe. Push jobs still running: post-Qrr test slice, resistive-zero-event probe, scaffold, resistive-zero-event MNA comparison. PR jobs completed successfully: PWR model validation, Lian regression, Qrr runtime probe, RK4 crosscheck, KiCad. PR jobs still running: resistive-zero-event probe, scaffold, post-Qrr test slice, MNA comparison. No failed job was present in the one-time inspection. Do not poll; this is not a completed overall CI result.
- PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push run `47965447343` and PR run `47965454111` completed successfully; scaffold and KiCad jobs successful.
- Official TI source reviewed: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (SPRUIW9C Rev.C, revised March 2024). Official TI-indexed PDF content again exposes only TOC pages in the retrievable search results. It confirms figure captions/pages 16-12 through 16-18 (pp.1876–1881) and field-description table index Table 16-35 through 16-69 (pp.1916–1988). These are index locators, not actual chapter body, figure artwork or field definitions.
- Official TI PDF direct open is inaccessible in the available retrieval channel; direct PDF download from the official TI URL failed. Searches restricted to ti.com did not yield the requested Rev.C chapter body, diagram artwork or field-definition table contents. No nonofficial copies, alternate MCU families, unrelated TI SDKs, or inferred register details were used to fill the gap. Therefore **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; ADC register field definitions NOT RETRIEVED; TRM review remains OPEN**.
- Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions exactly as previously recorded. Candidate-only signal map remains IA=A0, IB=B0, IC=C0, VBUS=A1. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable; transient **BLOCKED / NOT RUN**. No model approval implied.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — alternate official TI delivery-route attempt and exact-head CI result

- Session resumed from the actual GitHub branch HEAD `a1373fa80fa8379e7c2be11e284e0b3657a713c8`; refreshed main `3d9c08d701631d4adb2892d56fb4308d08659c0b`, PR #3 and PR #4, and all listed repository branches. PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase was performed.
- Exact-head PR #3 CI was rechecked once: Push run `47966850077` = completed/success; PR run `47966856601` = completed/success. Each jobs list was inspected once; all nine jobs in each run completed successfully: KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe and resistive-zero-event MNA comparison. No polling.
- TI official delivery-route attempts: canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI alternate regional PDF routes on `ti.com.cn` and `ti.com/jp`; TI short document route `https://www.ti.com/lit/pdf/SPRUIW9C`; attempted HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; and TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C`. PDF opens and alternate routes are not exposing the chapter body through the available retrieval interface; short-link, HTML and document-viewer opens are inaccessible. The regional official search-indexed results still expose TOC only.
- Official TI index confirms only locators: Figures 16-12–16-18 at printed pages 1876–1881; Table 16-35 through Table 16-69 at printed pages 1916–1988. No actual figure artwork, chapter paragraphs, register bit-field rows, field encodings, reset values or descriptions were obtained. **TOC metadata is not accepted as evidence of content.** TRM review remains **OPEN**; requested body/figures/field definitions remain **NOT RETRIEVED**.
- A search result from a nonofficial file-hosting/community source appeared during broad indexing; it was deliberately excluded. No nonofficial copy or other MCU family was used to fill gaps. TI C2000 DriverLib or other collateral is not substituted for the requested SPRUIW9C Rev.C source.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI regional PDF route verified; Chapter 16 extraction still blocked

- Refreshed actual GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `afde9455f890f0d03e945e29a0c9c8773a4221dc`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All listed branch refs were refreshed. No merge or rebase.
- Exact-head CI for PR #3 HEAD `afde9455f890f0d03e945e29a0c9c8773a4221dc`: Push run `47967823397` completed success; PR run `47967830883` completed success. Each run's jobs inspected once; all nine jobs passed in both (KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe, resistive-zero-event MNA comparison). No polling.
- **New official-route finding:** the TI Japan regional document delivery URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780` is an official TI-hosted SPRUIW9C Rev.C PDF and the PDF text service opened it successfully. The extracted PDF text is truncated at the early part of the manual (through printed page 177 / around lines 10,116); it does not expose the requested Chapter 16 pages. Attempted direct opening at page 1876 and screenshot extraction at zero-based page 1875 failed. This is a verified improvement in route discovery, not successful retrieval of Chapter 16 content.
- The official PDF extraction verifies title/revision (SPRUIW9C, October 2021–revised March 2024), and its TOC index locates Figures 16-12 through 16-18 at printed pp.1876–1881 and Tables 16-35 through 16-69 at pp.1916–1988. This remains locator metadata only. No Chapter 16 prose, actual figure artwork, register bit positions/field descriptions/reset values/access types/encodings have been retrieved. **TRM review remains OPEN; requested body/figures/field descriptions NOT RETRIEVED.**
- A broad index surfaced a Scribd-hosted copy and old/unrelated TI-family material; excluded. No unofficial document or other MCU family was used. Do not borrow their descriptions. Official TI DriverLib is not a substitute for this TRM request.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF route and page-range extraction investigation

- Refreshed GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All repository branch refs were enumerated/refreshed. No merge or rebase.
- Exact-head CI snapshot for PR #3 `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`: Push `47969630733` and PR `47969639312` were both In Progress at this turn's run lookup. Each jobs list was inspected once: Push completed-success jobs Qrr runtime, PWR model validation, RK4 crosscheck, KiCad and Lian regression; scaffold, resistive-zero-event MNA compare, post-Qrr slice and resistive-zero-event probe were still in progress. PR completed-success jobs Qrr runtime, RK4 crosscheck, PWR model validation, Lian regression and KiCad; resistive-zero-event probe, MNA compare, scaffold and post-Qrr slice were still in progress. No failures observed. No polling. PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push `47965447343` and PR `47965454111` completed successfully; scaffold and KiCad passed in both.
- Official TI delivery investigation used only TI-hosted SPRUIW9C Rev.C paths and official TI technical-document search/viewer routes: Japan regional PDF `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780`; canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI short literature URL `https://www.ti.com/lit/pdf/SPRUIW9C`; TI technical-doc search portal `https://www.ti.com/technical-documents/techdoc`; document-viewer URL `https://www.ti.com/document-viewer/SPRUIW9C`; and official regional China PDF path. Web-indexed official PDF opens yield extracted text only from early pages/TOC; page-fragment opens for pp.1876+ are inaccessible. Direct PDF downloads of both Japan and canonical US URLs failed in the available container downloader. TI short URL and document-viewer direct open also inaccessible. No official page-range endpoint or separately served Chapter 16 asset could be verified from these routes.
- Official TI search indexing confirms Figure captions: 16-12 early-interrupt 12-bit ADC timing (p.1876), 16-13 late-interrupt 12-bit ADC timing (p.1877), 16-14 basic synchronous operation (p.1878), 16-15 multiple trigger sources (p.1879), 16-16 uneven SOC numbers (p.1880), 16-17 asynchronous uneven SOC/trigger overflow (p.1880), 16-18 synchronous-equivalent non-overlapping conversions (p.1881). It also confirms TOC labels for Tables 16-35 through 16-69 and their page locations. These are **TOC captions/locators only**, not figure graphics or register field contents.
- Searches for the requested exact Chapter 16 body, figure captions plus context, and register field descriptions through TI-only domains returned only TOC/index fragments, not actual page bodies. A TI F28003x DriverLib API page was discoverable but deliberately not used as a substitute for the TRM. Non-TI indexed results and unrelated MCU-family manuals were excluded. **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field definitions NOT RETRIEVED; TRM review remains OPEN.**
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF extraction boundary and delivery-path checkpoint

- Refreshed refs at session start: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `1b7075481a95bd20253fd474ba277364ae202b2e`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. Enumerated all branch refs. No merge/rebase.
- Exact-head CI for PR #3 HEAD `1b7075481a95bd20253fd474ba277364ae202b2e`: Push run `47969948544`, PR run `47969958085`; both In Progress at run lookup. Jobs inspected once each, no polling. Push completed-success: kicad, rk4-crosscheck-probe, lian-regression, pwr-model-validation, qrr-runtime-probe; in progress: resistive-zero-event-probe, scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice. PR completed-success: kicad, lian-regression, pwr-model-validation, rk4-crosscheck-probe, scaffold, qrr-runtime-probe, resistive-zero-event-probe; in progress: post-qrr-test-slice, resistive-zero-event-mna-compare. No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` both completed successfully; scaffold and KiCad succeeded in both.
- Official TI PDF opened through `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=35` and alternate regional official Japan route `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf`. TI PDF metadata confirms SPRUIW9C, October 2021–Revised March 2024. The web PDF extractor now exposes 13,172 lines and reaches printed page 179 in the actual body (line 12009–12017); this is still before Chapter 16, which starts at printed page 1849. Earlier extraction ending around page 177 is consistent with this cutoff; neither reaches Chapter 16.
- TI PDF extraction confirms only TOC entries for Chapter 16: section 16.1–16.12 and figure/table titles/printed page locations. Official indexed TOC page 34/35 and page 70 results confirm figure captions and Table 16-35 through 16-69 titles/locations. These are navigation metadata, not ADC prose, diagram artwork or field descriptions.
- Delivery mechanisms tested: (1) official PDF URL with #page=1876 opened as inaccessible; (2) screenshot request for zero-based page 1875 failed; (3) official TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C` inaccessible in web retrieval; (4) TI technical-document portal `https://www.ti.com/technical-documents/techdoc` opens a search form but provides no verified Chapter 16 page-range or individual-page endpoint; (5) TI short literature URL had previously been inaccessible; (6) direct HTTP Range request `bytes=0-1023` to TI PDF could not be attempted to completion because runtime DNS resolution for www.ti.com failed. No guessed endpoint is treated as real.
- New official TI search attempts targeting ADC SOC text, Figure 16-12, ADCCTL1 field descriptions and ADCSOC0CTL returned only Chapter 16 TOC/figure-index material, not requested actual content. Non-TI sources and other MCU families were excluded.
- Status: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Do not change ADC design decisions based on TOC labels.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official viewer route check and exact-head CI completion

- Refreshed repository refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `27e132a0da6ff6cb8699578ae4eac6c43b236422`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 HEAD `27e132a0da6ff6cb8699578ae4eac6c43b236422`: Push run `47970477232` and PR run `47970483258` now both completed successfully. Each jobs list inspected once: all 9/9 jobs successful in each run (qrr-runtime-probe, resistive-zero-event-mna-compare, pwr-model-validation, post-qrr-test-slice, lian-regression, rk4-crosscheck-probe, kicad, resistive-zero-event-probe, scaffold). PR #4 exact-head Push `47965447343` and PR `47965454111` also completed successfully, 2/2 jobs each (scaffold, kicad). No polling.
- New official TI delivery-path test: TI's own search index surfaced an official HTML document-viewer URL pattern on another TI document, `https://www.ti.com/document-viewer/lit/html/SPRUIC8` (TI result `https://www.ti.com/document-viewer/lit/html/SPRUIC8E/GUID-752188AA-2D98-4F6E-8162-17738D0780F2`). Applying the same documented URL shape to the requested manual, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, returned inaccessible. This does not establish that SPRUIW9C has an HTML rendition or per-page GUID endpoints; do not invent GUIDs or assume an HTML edition exists.
- Official SPRUIW9C PDF search/index pages continue to expose TOC metadata only for Chapter 16. The official PDF opened as `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=10`; extractor reports 13,172 lines but extracted content ends around printed page 179, while Chapter 16 starts at printed page 1849. Search results for official TI URLs with #page=35/#page=70 expose only TOC captions and page numbers. Figure 16-12–16-18 actual artwork and Tables 16-35–16-69 field rows are still absent. No official page-range API, downloadable page image, Chapter 16 split asset or verified direct page link has been found.
- TI technical-doc search page remains a search form. The HTML viewer route pattern is now tested and rejected for SPRUIW9C; document-specific page delivery remains unverified. No non-TI source, unofficial mirror, or other MCU family used.
- Status unchanged: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review OPEN. TOC metadata is not evidence for register field definitions.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official page-delivery search and prior-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `70a8a89d207efe78c1889800a624f5e21a747a12`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI recheck for PR #3 `70a8a89d207efe78c1889800a624f5e21a747a12`: Push `47971072397` and PR `47971081034` remained In Progress at one-time inspection. Jobs were inspected once: Push had 6 successful and 3 in progress (scaffold, post-qrr-test-slice, resistive-zero-event-mna-compare); PR had 6 successful and 3 in progress (scaffold, resistive-zero-event-probe, resistive-zero-event-mna-compare). No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` completed successfully, 2/2 jobs each. No polling.
- Official TI-only searches targeted SPRUIW9C Chapter 16 ADC SOC prose, Figure 16-12, ADCSOC0CTL/ACQPS and ADCCTL1/ADCCTL2 fields. Results for the exact SPRUIW9C PDF continued to return only TOC metadata. Official TI result confirms Figure 16-12–16-18 captions and Table 16-35–16-69 titles/page positions, but no field rows or diagram artwork. The TI-hosted PDF direct open for page 1876 failed as inaccessible. No Chapter 16 page-range endpoint, split-page PDF, downloadable figure asset, or verified HTML page GUID was found.
- TI official HTML viewer pattern was previously tested with SPRUIW9C and remained inaccessible. Search result for a different TI document showed a TI-hosted HTML viewer example, but this is not evidence SPRUIW9C has an HTML rendition. Do not infer or fabricate GUIDs/endpoints. TI API portal documents product/store APIs; no public technical-reference-manual page API was identified there. Do not use unrelated TI APIs as an undocumented PDF delivery mechanism.
- Official PDF extractor still reports 13,172 lines ending around printed page 179; Chapter 16 begins at printed page 1849. TOC metadata remains insufficient. Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Non-TI sources and other MCU families excluded.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI Chapter 16 access retry and exact-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `9b03a393de50f53e92f395637f880e90f311fe34`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 `9b03a393de50f53e92f395637f880e90f311fe34` completed: Push run `47971432464` SUCCESS, 9/9 jobs; PR run `47971444104` SUCCESS, 9/9 jobs. Every job list inspected once; no failed jobs. PR #4 exact-head Push `47965447343` SUCCESS, 2/2; PR `47965454111` SUCCESS, 2/2. No polling.
- Official TI search results again exposed SPRUIW9C Rev.C TOC only for the requested material: Figures 16-12–16-18 titles/pages 1876–1881; Tables 16-35–16-69 titles/pages 1916–1988. These are navigation metadata, not figure artwork or register-field definitions. Exact TI-only searches for early/late interrupt timing and ADCCTL/ADCSOC field descriptions returned TOC matches only.
- Opened official TI PDF at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The current web extraction reports 13,092 lines and its last visible content is printed page 200 (Chapter 3); this differs from an earlier extraction count of 13,172/approximately page 179, but both stop far before Chapter 16, which begins printed page 1849. Direct open of printed page 1876 and screenshot page index 1875 failed as inaccessible. TI technical-document portal remains a search form; no verified official page-range endpoint, PDF split asset, image route, or HTML page GUID was found. Do not invent GUIDs/endpoints or infer access routes from other TI documents.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. No technical conclusions or ADC settings derived from TOC.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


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


## 2026-12-08 — source access recheck; no scheduling settings promoted

The TI product page again confirms the exact SPRUIW9C Rev.C document is listed with PDF and HTML formats. The official PDF/index yields Chapter 16 TOC locations only: Chapter 16 p.1849; Figures 16-12–16-18 pp.1876–1881; Tables 16-35–16-69 pp.1916–1988. Direct TI PDF page opens at pp.1876 and 1916 failed; the attempted TI HTML viewer route also failed. No actual Chapter 16 prose, figure artwork or register-field rows were retrieved. TOC labels are not a basis for selecting register values.

**Disposition remains unchanged:** TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions (SOC0 and SOC1 same trigger; no other SOC pending/converting at trigger; round-robin pointer state causes SOC0 first; ADCINTSEL sets ADCINT flag on SOC0 EOC, with CPU propagation dependent on PIE configuration). Candidate channel map only: IA=A0, IB=B0, IC=C0, VBUS=A1. All other ADC settings remain TBD: ADC clock/source/prescale, resolution/signal mode, SOC numbers, trigger source/phase, priority/arbitration, ACQPS, interrupt mode/selection, overflow handling, DMA/ISR ownership, VBUS sampling cadence and PWM deadline. No schedule or timing is signed off. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.

No unofficial source, mirror or other MCU family used. **NO-CHARGE / NO STACK / NO POWER**; no local-device or hardware action.


## 2026-12-08 — official TI PDF index retry; ADC remains unscheduled

The official TI product page confirms the SPRUIW9C Rev.C PDF and HTML format options. A TI-hosted PDF search-indexed TOC page now returns the exact register-table titles and printed-page locators for Tables 16-35–16-69 (pp.1916–1988) and Figure 16-12–16-18 captions/page locators (pp.1876–1881). These are navigation/index text only. Exact searches for ADCCTL1, ADCINTSEL1N2, ADCSOCPRICTL and ADCSOC0CTL returned TOC listings, not the actual table rows or register field definitions. No actual Chapter 16 prose or figure artwork was retrieved.

Direct TI PDF page opens at #page=1876, #page=1881 and #page=1916 failed; the localized TI PDF open also failed; cloud download of the canonical TI PDF failed. No verified alternate HTML chapter/GUID endpoint was found. No guessed endpoints, unofficial copies or other MCU families used.

**Disposition unchanged:** SPRUIW9C Rev.C ADC review **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C / Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets ADCINT flag on SOC0 EOC (CPU propagation depends on PIE configuration). Candidate channel map only: IA=A0, IB=B0, IC=C0, VBUS=A1. All remaining ADC settings stay TBD: SOC numbers, priority/arbitration, ADC clock/prescale, resolution/signal mode, ACQPS, trigger source/phase, interrupt mode/selection, overflow handling, DMA/ISR ownership, VBUS cadence and PWM deadline. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**. No configuration is signed off from TOC data.

**NO-CHARGE / NO STACK / NO POWER**. No local-device or hardware activity.


## 2026-12-08 — TI source retry #3: no ADC scheduling promotion

Official TI PDF search/index retrieval for the requested ADC register descriptions again returned only TOC page 70. It identifies Table 16-35 ADCCTL1 (p.1916), 16-36 ADCCTL2 (p.1918), 16-37 ADCBURSTCTL (p.1919), 16-38–16-43 interrupt registers (pp.1921–1928), 16-44 ADCSOCPRICTL (p.1930), 16-45–16-50 SOC control/status (pp.1932–1948), 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL (pp.1951–1981), and 16-67–16-69 event registers (pp.1983–1988). Exact searches for ADCCTL1, ADCINTSEL1N2, ADCSOCPRICTL and ADCSOC0CTL returned index/TOC text only. Figure 16-12–16-18 search results were captions/page locators, not artwork. Actual Chapter 16 prose, diagrams and register field rows remain unavailable. Direct TI PDF page opens at 1876/1916 and the official HTML viewer failed; no verified alternate TI endpoint/GUID found.

**No engineering setting is inferred from TOC metadata.** Keep SPRUIW9C Rev.C **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 conditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets flag on SOC0 EOC (CPU propagation depends on PIE configuration). IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All other ADC configuration remains TBD, including SOC numbers, priority, SYSCLK, PRESCALE, ACQPS, trigger source/phase, interrupt pulse/selection/overflow, DMA/ISR ownership and PWM deadline. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.

**NO-CHARGE / NO STACK / NO POWER.** No local-device access or hardware activity.
## 2026-12-08 — Rev.C source access retry #4; no ADC configuration promoted

Official TI search-index results for SPRUIW9C Rev.C again expose only TOC metadata: Figure 16-12–16-18 captions and printed pages 1876–1881; Table 16-35–16-69 titles and printed pages 1916–1988. Exact TI-domain searches for ADCCTL1/ADCPWDNZ/ADCSOC0CTL did not return the actual field rows. Direct TI PDF opens at pp.1876, 1916, 1930 and 1951 returned internal errors. No verified alternate TI delivery route/GUID was found.

**Disposition unchanged:** TRM **OPEN / NOT SIGNED OFF**. No SOC allocation, ADC clock/prescale, resolution/signal mode, ACQPS, trigger source/phase, priority/arbitration, interrupt pulse/selection/overflow, DMA/ISR ownership, VBUS cadence or PWM deadline is approved. Preserve SPRSP61C Rev.C Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets flag at SOC0 EOC (CPU propagation depends on PIE). IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.

No unofficial source or other MCU family used. **NO-CHARGE / NO STACK / NO POWER**; no physical or local-device action.
## 2026-12-08 — live refresh #5: exact-head CI completed; TI source still blocked

Exact PR #3 HEAD `735737a331e6853cc4e8d482bfe05541634ab700` now has completed Push CI `47978969883` and PR CI `47978973616`, both **success 9/9**. Both include KiCad netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics. These results validate CI jobs only; they do not approve ADC configuration or hardware readiness.

TI official PDF TOC page 35 lists Figure 16-12–16-18 captions/pages (1876–1881); TOC page 70 lists Table 16-35–16-69 names/pages (1916–1988). Actual prose, figure artwork and register field rows remain unavailable. Direct TI PDF page opens and download failed; no alternate verified TI route. TRM remains **OPEN / NOT SIGNED OFF**.

No ADC settings promoted: IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SOC assignment, ADC clock/prescale, resolution/signal mode, ACQPS, trigger source/phase, priority/arbitration, interrupt pulse/selection/overflow, DMA/ISR ownership, VBUS cadence and PWM deadline remain TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — official TRM delivery check (no configuration promotion)

- The official TI SPRUIW9C Rev.C PDF search/open route exposes TOC metadata but its extracted content ends at printed p.196 (Chapter 3). Chapter 16 pages are not present in the retrieved body. TOC locators only: Chapter 16 p.1849; Figures 16-12–16-18 pp.1876–1881; Tables 16-35–16-69 pp.1916–1988.
- Therefore no Chapter 16 prose, requested figure artwork, or Table 16-35–16-69 bit/access/reset/description rows have been reviewed. Do not treat TOC captions or page numbers as register evidence. TRM review remains **OPEN / NOT SIGNED OFF**.
- No ADC configuration is promoted: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` are candidate mappings only; SOC assignment, priority, ADC clock/prescale, ACQPS, trigger source/phase, interrupt behavior, DMA/ISR and timing budget remain TBD.
- Preserve the SPRSP61C Rev.C Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer selects SOC0 first; ADCINTSEL flags on SOC0 EOC (CPU interrupt delivery still depends on PIE configuration).
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**; no hardware test or physical action.


## 2026-12-08 — live continuation: exact-head CI and official TI index recheck

- Live refs re-fetched: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bbe868ca6dba568e42646447903f03bcfa1bf348` (Open/Draft/Unmerged); PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b` (Open/Draft/Unmerged). All 10 repository branches enumerated; no merge/rebase.
- Exact-head CI: PR #3 Push `47985395945` SUCCESS (9/9 jobs); PR #3 PR `47985401360` SUCCESS (9/9); PR #4 Push `47985440667` SUCCESS (2/2); PR #4 PR `47985447504` SUCCESS (2/2). Each run's jobs list inspected exactly once; no polling. PR #3 KiCad CLI, netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics all succeeded. PR #4 KiCad install/ERC/DRC steps were skipped, so this is not KiCad validation for PR #4.
- Official TI-only recheck: TI-hosted SPRUIW9C Rev.C PDF search result exposes TOC/index metadata. Figure 16-12–16-18 captions and printed-page locators are visible; the indexed register-table sequence begins at Table 16-35 (p.1916) and continues through the listed Chapter 16 register tables. Direct official PDF page opens for printed pp.1849, 1876 and 1916 remain inaccessible. No Chapter 16 body, actual figure artwork or register field rows were retrieved. No alternate endpoint/GUID was guessed; no unofficial source or other MCU family used.
- Evidence boundary: TOC captions/page numbers are locators only, not ADC behavior or register definitions. SPRUIW9C Rev.C remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings remain TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — continuation checkpoint: PDF index inspection and CI completion

- Reopened the official TI-hosted SPRUIW9C Rev.C PDF via TI search result and inspected its extracted text. The extraction has 13,041 lines, but the Chapter 16 matches are TOC/index entries only: Chapter 16 p.1849; subsections 16.1–16.x locators; Figure 16-12–16-18 captions/pages; Table 16-35–16-69 names/pages. Searching the extracted document for "ADCCTL1 Register Field Descriptions" and "Figure 16-12" returns TOC lines only, not field rows or artwork. The extracted body remains truncated before Chapter 16. Actual prose, figures and requested register field rows remain NOT RETRIEVED. This is an official TI PDF extraction limitation, not evidence that the material is absent from the full manual.
- No alternate official page image, chapter split, verified HTML chapter/GUID, or page-range delivery route surfaced. No guessed endpoint/GUID, unofficial source or other MCU family used. TRM remains **OPEN / NOT SIGNED OFF**.
- Exact PR #3 HEAD `cd37713f82eaa0982866f76a80ebde9b73e412db`: Push run `47986115415` **SUCCESS 9/9 jobs**; PR run `47986121445` **SUCCESS 9/9 jobs**. Every surfaced run and job list was inspected once; no polling. KiCad job completed successfully; see job artifacts for actual netlist/ERC/DRC scope and any conditional skips. These CI results do not sign off ADC settings or physical hardware.
- PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged at `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`; main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. No merge/rebase.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live TI Rev.C retrieval boundary and CI checkpoint

Official TI search index now confirms the Figure 16-12–16-18 captions/page locations and Table 16-35–16-69 names/page locations. It does not expose the actual waveforms or field rows. Direct TI PDF page opens fail, and the available PDF extraction ends at printed p.200 / Chapter 3, before Chapter 16 (p.1849). Exact TI-only searches for ADCCTL1/ADCPWDNZ, ADCSOC0CTL and acquisition-window terms did not return Rev.C Chapter 16 body text. No alternative verified page endpoint/GUID exists; no guessed route or cross-family substitution was used.

**No design parameter is promoted by this search.** Preserve the current evidence boundary:
- TRM OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1 are candidate mappings only.
- SOC allocation, module clock/prescale, resolution/signal mode, ACQPS, trigger source/phase, priority/arbitration, interrupt/overflow handling, DMA/ISR ownership, VBUS cadence and PWM deadline remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions exactly.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER; no physical/hardware action.


## 2026-12-08 — refreshed evidence gate and CI checkpoint
- Official TI-only Chapter 16 retry returned TOC/index metadata only. The actual SPRUIW9C Rev.C ADC Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field descriptions remain NOT RETRIEVED. TRM remains OPEN / NOT SIGNED OFF.
- No ADC setting is promoted by this retrieval attempt. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. SOC allocation, ADC clock/prescale, resolution/signal mode, ACQPS, trigger source/phase, priority/arbitration, interrupt/overflow behavior, DMA/ISR ownership, VBUS cadence and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN. No SysConfig, firmware, schematic, PCB or BOM changes.
- Live exact-head CI on PR #3 HEAD `3c63c18aea5a6c4e517eb870ea759e357ecf7121`: Push `47989609232` SUCCESS 9/9; pull_request `47989617538` SUCCESS 9/9. These workflow passes do not constitute ADC or physical-hardware sign-off.
- NO-CHARGE / NO STACK / NO POWER. No physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — current exact-head refresh and education link
- At PR #3 HEAD `7d5b3b828a3bfc0a16cbca4daaafd3620b6c9ce0`, Push `47990655098` is SUCCESS 9/9; PR `47990662933` is IN PROGRESS (8/9 jobs completed success; MNA compare in progress at one-time inspection). This is workflow status only, not ADC/hardware sign-off.
- Official TI-only retry did not retrieve actual SPRUIW9C Rev.C Chapter 16 prose, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field rows. TRM remains OPEN / NOT SIGNED OFF.
- A new Korean general-principles teaching companion `docs/academy/15A-adc-sampling-and-conversion-foundations.md` explains sampling, quantization, S/H settling, aliasing and timing without asserting F28003x-specific register semantics. All device-specific ADC settings remain TBD.
- Preserve Figure 6-45 preconditions, candidate-only IA/IB/IC/VBUS mapping, OPAx320 BLOCKED / NOT RUN, and NO-CHARGE / NO STACK / NO POWER.


## 2026-12-11/12 — alternate official TI endpoint retrieval boundary

A second official delivery route was examined: TI's Japanese-locale PDF endpoint for the same SPRUIW9C Rev.C document. It identifies the same document revision and exposes a more extensive Chapter 16 table-of-contents index, including ADC configurability, SOC operation, conversion examples, priority, burst mode, EOC/interrupt, PPB, timing examples, and the register-table inventory. This is additional **index/locator evidence only**; it does not provide the body of those sections.

The regional PDF extraction still terminates at printed page 200 in Chapter 3. Direct page access at the ADC chapter start fails, and a direct PDF download attempt did not succeed. No Chapter 16 prose, Figure 16-12–16-18 artwork, ADC register field descriptions, or software examples were retrieved. See `docs/TI_SPRUIW9C_CH16_RETRIEVAL_STATUS.md` for the exact endpoint observations and retrieval references.

**Decision impact: none.** This endpoint attempt does not authorize any new ADC design choice. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate mappings only. No SOC number, priority, trigger, acquisition window, clock/prescale, interrupt/DMA path, aperture timing, VBUS cadence or PWM deadline is selected. The SPRUIW9C Rev.C register-level review remains **OPEN / NOT SIGNED OFF**. Do not treat the TOC as register or timing evidence, and do not substitute another MCU-family TRM or a DriverLib API description for the missing manual body.


## 12. Official TRM retrieval status clarification — 2026-12-11

Earlier historical paragraphs in this proposal that say the SPRUIW9C manual was “located” or list Chapter 16 section/page locators refer to document identity and table-of-contents/index metadata only. They must not be read as evidence that the Chapter 16 technical body, timing-figure artwork, or register-field tables were retrieved.

Current evidence boundary:
- SPRUIW9C Rev.C document identity and TI-hosted entry routes are confirmed.
- The accessible PDF/HTML extraction provides TOC/index metadata, not the Chapter 16 technical body.
- Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED.
- TRM remains OPEN / NOT SIGNED OFF. No register semantics, reset/access values, ADC settings or timing may be inferred from TOC captions or page locators.
- IA=A0, IB=B0, IC=C0, VBUS=A1 and any SOC/priority policy remain candidates only. SYSCLK, ADCCLK/prescaler, trigger phase, ACQPS, interrupt/DMA, aperture, VBUS cadence and PWM deadline remain TBD.
- SPRSP61C Rev.C architecture and Figure 6-45 preconditions remain separate datasheet evidence, not a substitute for TRM register-level review.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.

This clarification supersedes any ambiguous implication in older discovery notes without deleting their retrieval history or changing an engineering decision.
