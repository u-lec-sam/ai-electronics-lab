# Experiment 0008 — Conversation-only persistence failure and AEL-002 circuit priority

**Date:** 2026-12-02  
**Status:** Incident recorded; corrective process committed. Native CTRL-02/03 CAD implementation remains open.

## Observation

The assistant previously acknowledged a user instruction and offered a continuation action but did not write any changes to GitHub. When asked whether the instruction had been entered, the accurate answer was no. This demonstrates that conversational acknowledgment was incorrectly treated as project continuity.

## Fresh evidence

- PR #3 head: `896461653aefe6e682d7f0f0a4039b162b2d5b02`, Open/Draft/Unmerged.
- PR #4 head: `f2c0ca7570818bd2298aad096bed03217123d9d1`, Open/Draft/Unmerged.
- Main/base SHA for PR #3: `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- Exact-head Push #1642 (`46848990834`) and PR #1643 (`46849002378`) both target the PR #3 SHA and were In Progress at inspection.
- Both runs report KiCad DRC failure and resistive-zero-event probe failure. MNA compare, RK4 probe, Lian regression, Qrr runtime probe and PWR model validation succeeded; scaffold and post-Qrr slice were still running.
- Root CTRL-01 schematic has 18 placed symbols, zero hierarchical sheets and zero wire objects. PCB has 14 footprints and is not routed. CTRL-02/03 design note is not native CAD implementation.

## Corrective action

Persist the failure and operating changes in project state, dashboard, operator loop and engineering rules. Make native CAD artifact stages the primary progress metric. Never claim persistence without a commit and re-fetch. Keep PR #3/#4 draft/unmerged and NO STACK / NO POWER.

## Acceptance for the next engineering tranche

- CTRL-01: connected power/reset/boot/debug and MCU interfaces, with pin-to-net evidence.
- CTRL-02: six PWM paths, gate-enable default-off, fault return, hardware inhibit/latch and testpoints in a native hierarchical schematic.
- CTRL-03: three phase-current AFE channels, DC-link voltage sensing variants, analog supply/reference/filter and ADC signal interfaces in a native hierarchical schematic.
- Candidate parts and provisional values must be marked `AEL_ASSUMPTION` until source-backed; abstract symbols must not be represented as package-verified pinouts.
- Export netlist; compare all intended pin-to-net assignments; run ERC and DRC; list all unresolved electrical, package and isolation constraints.

This record does not claim the native circuit tranche is complete.


## 2026-12-07 — recursive-improvement delivery regression and TI ADC source retrieval

**Problem / user feedback:** User again found the Copy for new chat button missing and questioned whether conversation-level findings were consistently persisted. User explicitly expressed serious concern about the reliability of the recursive-improvement process.

**Baseline evidence:** PR #4 already contained a Run + Copy requirement, but main's operator contract did not. The assistant still omitted the Copy control in a response despite the PR-side requirement. This demonstrates both a branch integration gap and a response-delivery execution failure. Documentation-only regression protection cannot inspect the actual hosted ChatGPT response renderer.

**Corrective change:** On the mandatory-session-closeout branch, strengthen the recursive-improvement, operator-loop, session-closeout and project-state records with a pre-send checklist: render both controls, use identical canonical prompt text, put them together at the response end, and explicitly report CONTROL UNAVAILABLE if the interface cannot render either. Existing CI can verify the written contract only; actual UI rendering remains outside CI observability.

**TI source investigation:** TI official SPRUIW9C Rev.C PDF located at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Search-indexed TOC confirms §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883 and §16.15 p.1891. Attempts to open the PDF body and page-anchored content failed; indexed results exposed no target body, Figures 16-12–16-18, or register field definitions. Direct PDF download also failed. No alternate-family or nonofficial substitute used.

**Decision:** Keep SPRUIW9C ADC body review OPEN. Preserve the prior independently verified SPRSP61C Rev.C clock/SOC/ACQPS/timing and Figure 6-45 preconditions. Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only; all requested timing/configuration selections remain TBD. OPAx320 SBOM437G Rev.G remains unavailable and transient BLOCKED / NOT RUN.

**Validation:** PR #3 baseline SHA cf9b4148f7a556dd4bb1eb6653e26cc0c46ad1ac had Push run 47775538389 success and PR run 47775543350 success before this new documentation update. PR #4 baseline SHA 6b62f195643299283d094d3685bbaa2dbac9d763 had Push run 47721468007 success and PR run 47721473264 success before this new process-document update. These prior runs do not validate the new commits. Exact-head CI must be queried after writes.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 must remain unmerged.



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
