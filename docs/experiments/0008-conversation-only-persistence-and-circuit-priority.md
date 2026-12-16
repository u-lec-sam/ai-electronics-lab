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



## 2026-12-08 — TI ADC chapter retrieval attempt

**Method:** Re-opened TI's official Japan regional PDF URL for SPRUIW9C Rev.C, inspected the extracted document and its TOC, attempted a direct open at the ADC chapter pages, and attempted direct official-PDF download.

**Observed:** The extracted document has 13,456 lines but its final readable technical body is Chapter 3 through printed page 200. The official TOC places ADC Chapter 16 at p.1849; Figures 16-12–16-18 at pp.1876–1881; `ADCSOCPRICTL` Table 16-44 at p.1930; and `ADCSOC0CTL` Table 16-51 at p.1951. Direct page open and download did not succeed.

**Conclusion:** TOC metadata is confirmed, but ADC chapter body, diagrams and register field semantics are not. No non-TI source or other MCU family was substituted. TRM review stays OPEN / NOT SIGNED OFF; candidate mappings and TBD configuration constraints are unchanged.

**CI snapshot:** PR #3 recorded head `3258fe44d0a44ad8bacd5f7e7bfaa085aa22b98c` Push `47956250574` / PR `47956258141` each had the MNA comparison in progress with other jobs successful at the single inspection. PR #4 recorded head `4a6cb69fab1f0b8acf8030795042a8f65a9af8aa` Push `47956274367` / PR `47956284746` both succeeded; KiCad checks skipped due no CAD changes. No polling. Connector did not expose a fresh branch head SHA, so do not label these runs as newly confirmed current-head CI.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No physical or local-device activity.



## 2026-12-08 — exact-head CI completion and official TI delivery-route experiment

**GitHub verification:** PR #3 HEAD `da2f1730901c05f82a359281d8f0e16ad21243db`, Push `47956929278` and PR `47956936112`, both completed successfully; all nine jobs in each run passed. PR #4 results are recorded in session closeout. No polling.

**TI-only retrieval attempts:** Re-opened TI's official PDF endpoint using standard and Japan-region URLs; inspected the extracted PDF, the official product page and its PDF/HTML documentation listing; attempted the official HTML/document-viewer URLs, direct PDF opening at printed p.1876, PDF screenshot at zero-based page 1875, and direct PDF download. The product page lists SPRUIW9C Rev.C PDF and HTML (dated 2024-03-28). The PDF extraction exposes Chapter 16 TOC page locations but only early technical body through Chapter 3 / p.200. HTML viewer and direct ADC page open fail; direct download fails due to execution-environment DNS/network resolution.

**Evidence boundary:** TOC lists Figures 16-12–18 at pp.1876–1881, `ADCSOCPRICTL` Table 16-44 p.1930, and `ADCSOC0CTL` Table 16-51 p.1951. These are page locators only. Actual chapter text, diagram artwork and field definitions were not retrieved. TRM review remains OPEN / NOT SIGNED OFF; candidate-only ADC mappings and all timing/configuration TBDs remain unchanged. No other MCU family or unofficial copy was used.

**Safety:** NO-CHARGE / NO STACK / NO POWER; no local-device or physical/hardware activity.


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
