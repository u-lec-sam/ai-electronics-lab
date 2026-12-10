# 2026-12-08 — SPRUIW9C Rev.C ADC Chapter 16 delivery audit

## Objective
Retrieve and review the actual official TI SPRUIW9C Rev.C ADC Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field descriptions without using unofficial sources, other MCU families or guessed endpoints.

## Official TI evidence inspected
1. TI product page for TMS320F280039C lists the exact F28003x Technical Reference Manual Rev.C with PDF and HTML options, dated 2024-03-28: https://www.ti.com/product/TMS320F280039C.
2. Canonical official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.
3. TI-hosted localized PDF retrieval opened successfully: https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780. Its current extraction contains 10,116 lines and reaches early Chapter 3 / printed p.198; the Chapter 16 body is not present in extracted content.
4. TI product page's HTML option was followed up by attempting https://www.ti.com/document-viewer/lit/html/SPRUIW9C; the exact page was inaccessible through the current retrieval route. Do not assume another GUID or alternate endpoint.
5. Direct opens at printed pp.1876 and 1930 and PDF screenshot at zero-based pageno 1875 failed with internal access errors.

## What was retrieved (TOC metadata only)
- Chapter 16 begins at printed p.1849. The TOC lists its ADC configuration, SOC, priority, burst, EOC/interrupt, PPB, OSDETECT, power-up, calibration, timing and synchronous operation sections.
- Figures 16-12–16-18 are indexed at printed pp.1876–1881. Captions cover 12-bit early/late interrupt timing and synchronous/asynchronous operation cases. No actual figure artwork was retrieved.
- Tables 16-35–16-69 are indexed at printed pp.1916–1988. No register bit/field rows, access types, reset values or descriptions were retrieved.

## Result
**BLOCKED — NOT SIGNED OFF.** Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED. TOC locators are not evidence for ADC configuration.

## Engineering hold points
- Preserve SPRSP61C Rev.C facts and Figure 6-45 assumptions: SOC0/SOC1 same trigger, no other pending/converting SOC, round-robin pointer selects SOC0 first, ADCINTSEL sets the flag at SOC0 EOC. These preconditions must not be generalized.
- IA=A0, IB=B0, IC=C0 and VBUS=A1 are candidate-only. Every other ADC setting remains TBD.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local device, physical work, assembly, routing, power, motor drive, flashing, HIL or hardware test.

## Next step
Continue official TI-only acquisition through verified product/document delivery. If a TI-hosted HTML or page-specific delivery link becomes verifiably available, retrieve the actual source pages and review them. Otherwise preserve the blocker and do not approve SOC, clock, prescale, ACQPS, trigger, priority, interrupt or DMA settings.


## 2026-12-08 — post-update exact-head CI snapshot (single inspection; no polling)

- ADC documentation update HEAD: `5553465a479895798a9612b6076cd543ea663d51`; PR #3 remains Open / Draft / Unmerged.
- Push run `47976389710`: run pending; job list returned empty at the one-time inspection. No job result can be inferred.
- PR run `47976400790`: run in progress. Job inspection: pwr-model-validation success; qrr-runtime-probe success; post-qrr-test-slice, resistive-zero-event-probe, KiCad, scaffold, Lian, resistive-zero-event-MNA compare and RK4 jobs in progress. No failures observed at this snapshot; do not call the run successful.
- Combined status contexts empty. No polling. This status applies only to this exact SHA.


## 2026-12-08 — second official TI delivery retry and branch-wide CI snapshot

### GitHub baseline and exact-head CI (one-shot; no polling)
- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3: `089b5cecf777a001058428d4c6bc4b617dc12090`; PR #4: `b97aa5a2ff3a3c5241dcc20d60777e8a06fe9437`. Both PRs Open/Draft/Unmerged. Ten branches enumerated. No merge/rebase.
- PR #3 Push `47976521294` pending with no jobs returned; PR `47976524414` in progress with 8 successful jobs and MNA comparison in progress. Do not claim complete.
- PR #4 Push `47976543867` and PR `47976552747` both success, 2/2 jobs. KiCad CLI install/ERC/DRC steps skipped because no KiCad file changes.
- Main Push `47047728894` success, 2/2; KiCad install/ERC/DRC skipped. Auxiliary branch runs and job lists were each inspected once; historical failures/cancellations are summarized in SOURCE_REVIEW_REGISTER. No polling.

### TI-only delivery findings
- Re-opened TI product page: exact SPRUIW9C Rev.C is listed as User Guide with PDF and HTML formats, dated 2024-03-28. The product page confirms availability of format options but did not expose a working chapter URL.
- Official TI PDF search/index confirms Chapter 16 begins at printed p.1849. Figure locators: 16-12 p.1876, 16-13 p.1877, 16-14 p.1878, 16-15 p.1879, 16-16 and 16-17 p.1880, 16-18 p.1881. Table 16-35 through 16-69 titles locate pp.1916–1988.
- These results contain TOC/caption/page metadata only. They do not include the body paragraphs, artwork, register bit positions, field names, access codes, reset values or descriptions.
- Direct official PDF open attempts at printed pp.1876 and 1916 failed with internal access errors. The official TI viewer route `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` also failed. No per-page HTML GUID, split PDF or page asset URL was verified; no endpoint was guessed.
- Excluded all non-TI copies, community mirrors, unrelated TI document families and other MCU families.

### Engineering disposition
- Actual Chapter 16 prose: NOT RETRIEVED. Figures 16-12–16-18 artwork: NOT RETRIEVED. Tables 16-35–16-69 field descriptions: NOT RETRIEVED. TRM remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets ADCINT flag on SOC0 EOC (CPU delivery depends on PIE configuration).
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; every other ADC setting remains TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

This is the pre-write snapshot. The documentation commits created after this note need their own exact-head CI inspection; no polling and no inherited CI claims.


## 2026-12-08 — TI index retry and refreshed exact-head CI (one-shot)

### TI official sources
- TI product page: `https://www.ti.com/product/TMS320F280039C`, retrieved lines 285–293; confirms SPRUIW9C Rev.C as a User Guide with PDF and HTML options (dated 2024-03-28).
- Official PDF index: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. Search-indexed page 70 exposes TOC only. It lists Tables 16-35–16-69 names and page numbers: ADCCTL1 p.1916; ADCCTL2 p.1918; ADCBURSTCTL p.1919; ADC interrupt registers pp.1921–1928; ADCSOCPRICTL p.1930; ADC SOC interrupt/status/overflow registers pp.1932–1948; ADCSOC0CTL–ADCSOC15CTL pp.1951–1981; ADC event registers pp.1983–1988. This is not the register field body.
- TI PDF TOC search index also lists Figures 16-12–16-18 captions and pages 1876–1881. Actual artwork not retrieved. Actual Chapter 16 narrative prose not retrieved. Table field rows/bit fields/access codes/reset values/descriptions not retrieved.
- Targeted TI-hosted PDF searches for ADCCTL1, ADCINTSEL1N2, ADCSOCPRICTL, ADCSOC0CTL and Figure 16-12 returned TOC/index text only. Direct canonical PDF opens at page anchors 1876, 1881 and 1916 failed. Localized TI PDF open failed; canonical PDF cloud download failed. No verified TI HTML chapter route or GUID was found. No guessed endpoint, unofficial source, mirror or other MCU family used.
- Result: TRM remains **OPEN / NOT SIGNED OFF**.

### Refreshed GitHub/CI baseline
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `e9a444befa60a400a893b2a8eb479b8c70d6d6db`; PR #4 `fa1b14895af60f9eb7db62fdd91e0bb40847989b`. Both PRs Open/Draft/Unmerged. Ten branches enumerated; no merge/rebase.
- PR #3 Push `47977214127`: run-list status In Progress; one-time jobs: 8 success, MNA compare In Progress. PR `47977217665`: run-list In Progress; one-time jobs: 8 success, scaffold In Progress.
- PR #4 Push `47977236486` and PR `47977245247`: run-list status In Progress; one-time jobs subsequently showed 2/2 jobs success. KiCad CLI install/ERC/DRC skipped on both. Run status not re-queried.
- Main Push `47047728894`: success 2/2, KiCad install/ERC/DRC skipped. One-button and recursive-bootstrap Push/PR pairs success 2/2; KiCad CLI/ERC/DRC skipped.
- Historical auxiliary failures/cancellations and unavailable jobs are itemized in SOURCE_REVIEW_REGISTER. Every surfaced run and jobs list inspected once; no polling.

### Engineering and safety state
- Preserve SPRSP61C Rev.C / Figure 6-45 assumptions: SOC0/SOC1 same trigger; no other SOC pending/converting at trigger; round-robin pointer selects SOC0 first; ADCINTSEL sets flag at SOC0 EOC (CPU propagation depends on PIE).
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This record is pre-write. Re-fetch updated docs and verify Blob SHAs/branch HEADs; inspect exact-head Push/PR CI once after last writes. No polling.


## 2026-12-08 — live refresh #3: TI delivery attempts and branch-wide CI

### TI-only retrieval evidence
- Official TI PDF search result `turn719169search12` / `turn719169search13` resolves to TI-hosted `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, TOC page 70. It lists the exact table names and printed page positions for Tables 16-35–16-69 (pp.1916–1988), but no field-row data.
- TI-hosted exact-term searches for ADCCTL1, ADCINTSEL1N2, ADCSOCPRICTL and ADCSOC0CTL returned TOC/index text only. Figure 16-12–16-18 searches surfaced captions/locators only, not artwork. No Chapter 16 body text retrieved.
- Official TI PDF direct opens at #page=1876 and #page=1916 failed (refs `turn633672view0`, `turn633672view1`). Official HTML viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` failed (ref `turn633672view2`). No verified alternate endpoint or GUID found; none invented. Excluded all unofficial sources and other MCU families.
- Result: actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows/descriptions NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**.

### Live GitHub and one-shot CI
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bc63321026b83eef3d356126654bd7431626b5a1`; PR #4 `d3b2a484a3cf0e1f62fa3048d9f05662ba300ce5`. Both PRs Open/Draft/Unmerged. Eleven branches enumerated; no merge/rebase.
- main Push `47047728894`: success 2/2, but KiCad CLI/ERC/DRC skipped.
- PR #3 Push `47977834704`: run In Progress; 8 jobs success, MNA compare in progress. PR `47977839179`: run In Progress; 7 jobs success, MNA compare and scaffold in progress.
- PR #4 Push `47977855733` and PR `47977863095`: completed success 2/2 each; KiCad CLI/ERC/DRC skipped.
- one-button Push/PR `45949196745`/`45949202860` and recursive-bootstrap Push/PR `45942875998`/`45942880235`: completed success 2/2 each; KiCad CLI/ERC/DRC skipped.
- Historical auxiliary failures/cancellations are itemized in SOURCE_REVIEW_REGISTER. Each surfaced run and job list was inspected once. No polling. Empty jobs on cancelled runs are unavailable, not successful. This CI snapshot predates the present documentation writes.

### Engineering and safety
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
## 2026-12-08 — live refresh #4: TI-only retry and exact-head CI

### Official TI retrieval
- TI search result `turn537002search12` / `turn999431search12`: official SPRUIW9C PDF TOC page 70; lists Table 16-35–16-69 names/page locators, but no field rows.
- TI search result `turn537002search13` / `turn999431search13`: official TOC page 35; lists Figure 16-12–16-18 captions/page locators, but no artwork.
- Exact TI-domain searches for `ADCPWDNZ`, `ADCCTL1`, `Figure 16-12`, `Table 16-51`, and `ADCSOC0CTL` did not expose Chapter 16 content. Direct PDF page opens at 1876, 1916, 1930 and 1951 returned internal errors.
- No actual Chapter 16 prose, figure artwork or table field rows retrieved. No guessed endpoint/GUID, unofficial source or other MCU family used. TRM **OPEN / NOT SIGNED OFF**.

### Exact-head CI, before this documentation write
- main Push `47047728894`: success 2/2; KiCad steps skipped.
- PR #3 Push `47978315012`: success 9/9, including KiCad netlist/ERC/DRC and disposable C11 diagnostics.
- PR #3 PR `47978321950`: In Progress, 8/9 jobs success; MNA comparison still running at the single inspection.
- PR #4 Push `47978336114` and PR `47978344273`: success 2/2 each; KiCad install/ERC/DRC skipped because no KiCad files changed.
- All 11 branch refs refreshed. Historical auxiliary failures/cancellations and no-job runs are itemized in SOURCE_REVIEW_REGISTER. Every surfaced run and job list inspected once; no polling.

### Engineering / safety
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This entry is pre-write; the resulting PR #3 HEAD requires a fresh exact-head Push/PR run lookup and one-time job inspection.
## 2026-12-08 — live refresh #5: exact-head CI completion and TI retrieval attempt

### TI official-only evidence
- Official TI SPRUIW9C Rev.C search result `turn411508search12`: TOC page 35 lists Figure 16-12–16-18 captions and printed pages 1876–1881.
- Official TI result `turn411508search13`: TOC page 70 lists Table 16-35–16-69 titles and printed pages 1916–1988.
- These are index/TOC pages, not the referenced figures or table contents. Direct official PDF opens at pp.1876/1916/1951 returned internal errors; direct TI PDF download failed. Exact searches did not retrieve actual Chapter 16 text/field rows. No verified alternate TI HTML route or GUID.
- Actual Chapter 16 prose, figure artwork and register field rows remain NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**. No unofficial sources or other MCU families used.

### Current exact-head CI
- PR #3 Push `47978969883`: success 9/9; includes KiCad netlist/ERC/DRC and C11 disposable-copy diagnostics.
- PR #3 PR `47978973616`: success 9/9; same.
- PR #4 Push `47978988817` and PR `47978998321`: success 2/2 each; KiCad install/ERC/DRC skipped.
- main Push `47047728894`: success 2/2; KiCad install/ERC/DRC skipped.
- Every surfaced run/job list inspected once; no polling. Historical auxiliary failures/cancellations remain recorded in SOURCE_REVIEW_REGISTER.

### Engineering / safety
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — follow-up: official PDF extraction boundary and live CI

### TI retrieval result
- Official TI-hosted PDF URL opened from TI search result: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`.
- The PDF extraction reports 13,287 lines but only includes document body through printed p.196 (Chapter 3). It does not contain the ADC Chapter 16 pages. This explains why the PDF object is technically accessible while requested pages are not.
- Official TOC metadata confirms: Chapter 16 begins p.1849; Figures 16-12–16-18 are pp.1876–1881; Tables 16-35–16-69 are pp.1916–1988. Captions, table titles and page locators are not substitutes for the actual graphics or table rows.
- Direct page-anchored opens at pp.1876/1916/1930/1951 and the official HTML viewer remain inaccessible. No endpoint/GUID was guessed. No non-TI mirror or other MCU family was used.
- Outcome: Chapter 16 prose **NOT RETRIEVED**; Figures 16-12–16-18 artwork **NOT RETRIEVED**; Tables 16-35–16-69 field rows **NOT RETRIEVED**. TRM **OPEN / NOT SIGNED OFF**.

### Live exact-head CI snapshot before this documentation append
- PR #3 HEAD `1812c72d47a110b9ef43de4ad3361bdadb4b12ca`: Push `47979659072` and PR `47979668178` completed success. Push job list inspected once; all nine jobs successful, including netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics. PR run also completed success.
- PR #4 HEAD `3c21e1f12f9c70c317e3e4421483803a3b1a9fac`: Push `47979678673` and PR `47979685890` completed success, 2 jobs each. KiCad CLI install/ERC/DRC steps skipped; not CAD validation.
- main Push `47047728894` success, 2 jobs; KiCad install/ERC/DRC skipped.
- Each surfaced run and job list was inspected once; no polling. Historical auxiliary branch failures/cancellations are documented in the session closeout; they do not alter current PR-head status.

### Engineering constraints retained
- IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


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


## 2026-12-08 — official TI index retry and live CI snapshot

### Verified TI index metadata
- TI-hosted SPRUIW9C Rev.C PDF search result identifies Figures 16-12–16-18: early/late 12-bit interrupt timing (pp.1876–1877); basic synchronous operation (p.1878); multiple trigger sources (p.1879); uneven SOC numbering and asynchronous trigger overflow (p.1880); synchronous-equivalent non-overlapping conversions (p.1881).
- TI index lists Table 16-35 ADCCTL1 (p.1916), 16-36 ADCCTL2 (p.1918), 16-37 ADCBURSTCTL (p.1919), 16-38–16-43 interrupt flags/selection (pp.1921–1928), 16-44 ADCSOCPRICTL (p.1930), 16-45/46 ADCINTSOCSEL1/2 (pp.1932/1934), 16-47–16-50 SOC flags/force/overflow (pp.1936–1948), 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL (pp.1951–1981), and 16-67–16-69 ADC event registers (pp.1983–1988).
- These are TOC/index captions and page locators only. Targeted TI-only search did not return the actual Chapter 16 prose, figure artwork or field-description rows. Direct page-open attempts returned internal/access errors; official PDF extraction ends at printed p.200 / Chapter 3. Direct PDF download failed. No endpoint/GUID guessed.
- Disposition: prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF.

### Live GitHub / CI snapshot
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `40777f45e1f802245615f020ae0edd83c8a08c13` Open/Draft/Unmerged; PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b` Open/Draft/Unmerged; 11 branches enumerated.
- PR #3 exact-head PR CI `47988864212` SUCCESS 9/9. Push `47988857391` was in progress with 8/9 completed jobs successful and one MNA compare job still in progress. No polling.
- PR #4 exact-head Push `47985440667` and PR `47985447504` SUCCESS 2/2; main Push `47047728894` SUCCESS 2/2.
- Other branch CI was inspected once; historical auxiliary failures/cancellations remain on six older branches, while one-button and recursive-bootstrap branches passed 2/2 Push and PR. No merge/rebase.
- Retain SPRSP61C Figure 6-45 preconditions, candidate-only IA/IB/IC/VBUS mapping, TBD schedule and OPAx320 BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — third TI-only retrieval retry and final exact-head CI refresh

### TI retrieval
- Repeated official-domain search for the exact SPRUIW9C Rev.C ADCCTL1 / ADCSOC0CTL / Chapter 16 terms and the TI HTML viewer route. The only relevant Rev.C result again exposed TOC/register-figure captions and page locators, not the chapter body.
- Results from other TI MCU families were explicitly excluded. No nonofficial copy, guessed GUID or unverified endpoint was used.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

### Current exact-head CI
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `3c63c18aea5a6c4e517eb870ea759e357ecf7121`; PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`. Both PRs Open/Draft/Unmerged; 11 branches refreshed; no merge/rebase.
- PR #3 Push `47989609232` and PR `47989617538`: SUCCESS 9/9 jobs each. PR #4 Push `47985440667` and PR `47985447504`: SUCCESS 2/2 each. main Push `47047728894`: SUCCESS 2/2.
- All returned auxiliary runs and jobs were inspected once; historical failure/cancelled states are itemized in `docs/SESSION_CLOSEOUT.md`. No polling.
- Preserve Figure 6-45 preconditions, candidate-only IA/IB/IC/VBUS mapping, all other ADC settings TBD, OPAx320 BLOCKED / NOT RUN, and NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — official TI retry and latest PR #3 run state
- TI-only targeted searches for exact Rev.C ADC Chapter 16 terms again returned only the official PDF TOC/index. Direct official PDF opens at page anchors 1849 and 1916 returned access errors. No actual chapter body, figure artwork or register field rows retrieved. Excluded results from other MCU families; no endpoint/GUID guess.
- PR #3 HEAD `7d5b3b828a3bfc0a16cbca4daaafd3620b6c9ce0`: Push run `47990655098` SUCCESS 9/9; PR run `47990662933` IN PROGRESS, 8/9 jobs completed successfully and MNA compare in progress. Inspected once; no polling.
- PR #4 Push/PR `47985440667`/`47985447504` SUCCESS 2/2 each; main Push `47047728894` SUCCESS 2/2.
- TRM OPEN / NOT SIGNED OFF; candidate-only IA/IB/IC/VBUS; all other ADC settings TBD; OPAx320 BLOCKED / NOT RUN; NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — fourth official TI delivery attempt and refreshed live state

- Re-opened the TI-hosted SPRUIW9C Rev.C PDF through the official TI Japan product-linked route. The PDF extractor exposes 10,102 lines but the extracted body ends in early Chapter 3 / printed p.200; Chapter 16 begins at printed p.1849. Opening the canonical ti.com PDF at the requested p.1916 anchor and the localized TI-hosted PDF at the same anchor returned access/internal errors. A direct download of the canonical TI PDF also failed in the available retrieval environment.
- TI PDF search/index confirms Chapter 16 structure and locators only: Figures 16-12–16-18 at pp.1876–1881; Tables 16-35–16-69 at pp.1916–1988. Exact queries for ADCCTL1, ADCCTL2, ADCSOC0CTL and synchronous-operation figures did not expose the actual register field rows or artwork. The official index does not establish register semantics.
- Disposition unchanged: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED. No alternate MCU family, nonofficial copy, guessed URL/GUID or inferred semantics used. TRM OPEN / NOT SIGNED OFF.

### Live repository and exact-head CI — 2026-12-08
- main 3d9c08d701631d4adb2892d56fb4308d08659c0b; PR #3 1cce278df151c5b67ce871ddc76740125aad023b Open/Draft/Unmerged; PR #4 4ba1d340052c6d4ca6127b98cf149ac85bd57a4b Open/Draft/Unmerged; all 11 branches refreshed.
- PR #3 exact-head pull_request run 47991598351 SUCCESS, 9/9 jobs. Exact-head Push run 47991591743 IN_PROGRESS at one-time inspection: eight jobs SUCCESS, resistive-zero-event-mna-compare IN_PROGRESS. No polling.
- PR #4 exact-head Push 47985440667 and PR 47985447504: SUCCESS, 2/2 jobs each. main Push 47047728894: SUCCESS, 2/2 jobs. main pull_request lookup returned no run.
- No merge/rebase. Keep Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; every other ADC configuration TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — official product-page HTML route identified, target URL not exposed

- TI product page https://www.ti.com/product/TMS320F280039C explicitly lists the exact TMS320F28003x Technical Reference Manual Rev.C as a User guide and the document table lists PDF | HTML (page lines 289–293 in the retrieved TI page).
- The page extraction did not expose the HTML anchor href or document-viewer target. Exact TI-domain searches for SPRUIW9C HTML did not surface a Chapter 16 HTML page; only the PDF and unrelated/early-page results appeared. Do not synthesize a document-viewer URL from another TI document pattern. The HTML option is now a concrete official route to resolve by extracting its actual product-page link target, but its target remains NOT LOCATED.
- Current retrieval status therefore remains: Rev.C Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.


## 2026-12-08 — official HTML-link extraction retry and CI completion

- Re-opened the official product page https://www.ti.com/product/TMS320F280039C. The extracted page explicitly lists the exact SPRUIW9C Rev.C User guide and PDF | HTML options at lines 289–293. Search-index rendering exposes the format labels but not the HTML anchor href or document-viewer target. TI-domain searches for SPRUIW9C + document-viewer/lit/html did not return a verified HTML target. No URL/GUID was guessed.
- Official TI-hosted PDF search can expose the manual's Chapter 16 table-of-contents entries and page locators (including sections 16.2–16.15) and register/figure index captions, but these are navigation metadata only. The actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field layouts/content remain NOT RETRIEVED. A search hit for a TOC or index page is not a substitute for register field definitions or timing semantics.
- The HTML route is therefore confirmed to be offered by TI but its destination is not exposed by the available retrieval interface. Next official-only action: recover the actual HTML href from the TI product page's document-format link target, or obtain the exact manual through a TI-provided downloadable/reader route. Continue to reject inferred viewer paths.
- Exact-head CI for preceding HEAD fdb57531d58597ab4c684bb9e207be0d802bd777 subsequently completed: Push run 47992796611 SUCCESS 9/9; PR run 47992806548 SUCCESS 9/9. Every job succeeded in both runs, including kicad, scaffold, resistive-zero-event-mna-compare, pwr-model-validation, qrr-runtime-probe, post-qrr-test-slice, lian-regression and rk4-crosscheck-probe. This is workflow validation only, not hardware/ADC sign-off.
- Keep TRM OPEN / NOT SIGNED OFF; preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — fifth TI-only retrieval attempt: PDF opens, extraction boundary confirmed

### New verified retrieval observation
- Opened the official TI-hosted PDF through TI's indexed result: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The document identity is confirmed in the PDF header as **SPRUIW9C — OCTOBER 2021 – REVISED MARCH 2024**.
- The opened PDF extraction exposes 13,041 lines, including the complete Table of Contents through Chapter 16 and the register/figure index. The extracted body itself reaches only early Chapter 3 / printed p.198; it does not contain Chapter 16's body pages. Thus the PDF URL is accessible, but this retrieval interface truncates the extracted content before the requested chapter. This corrects the earlier shorthand that the PDF itself was wholly inaccessible.
- The extracted Chapter 16 TOC confirms: 16.1 Introduction p.1850; 16.2 ADC Configurability p.1853; 16.3 SOC Principle of Operation p.1856; 16.4 SOC Configuration Examples p.1859; 16.5 Conversion Priority p.1861; 16.6 Burst Mode p.1864; 16.7 EOC/Interrupt p.1866; 16.8 PPB p.1868; 16.9 OSDETECT p.1872; 16.10 Power-Up p.1874; 16.11 Calibration p.1874; 16.12 ADC Timings p.1875; 16.13 Additional Information p.1878; 16.14 Software p.1886; 16.15 ADC Registers p.1891.
- TI index still locates Figures 16-12–16-18 at pp.1876–1881 and Tables 16-35–16-69 at pp.1916–1988. These entries remain captions/names and page locators, not actual figures or field rows.
- Exact Chapter 16 body, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 bit/field/access/reset/description rows remain **NOT RETRIEVED**. Direct page-anchor retrieval at the target pages remains unresolved. No alternate MCU family, non-TI copy, guessed viewer URL or GUID used.

### HTML route status
- The official TMS320F280039 product page lists the exact SPRUIW9C Rev.C User Guide and PDF | HTML format choices: `https://www.ti.com/product/TMS320F280039`.
- The extracted page does not expose the HTML anchor href. TI-domain searches for the exact SPRUIW9C document-viewer HTML target did not reveal a verified destination. Do not synthesize a viewer URL/GUID from unrelated TI documents.

### Engineering disposition unchanged
- TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer selects SOC0 first; ADCINTSEL flag at SOC0 EOC (CPU delivery depends on PIE configuration).
- IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. All other ADC settings remain TBD.
- OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Live state before this documentation commit
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `828f0b86304aaf3c643d8d8acd256cdc4d04015a`; PR #4 `e8ffd3e00d33e9dc2f19937aaaa3329e0dff1bcf`. Both PRs Open/Draft/Unmerged; ten branches enumerated. No merge/rebase.
- main Push `47047728894` SUCCESS 2/2; PR #3 Push `47994660822` and PR `47994667680` SUCCESS 9/9 each; PR #4 Push `48000287355` and PR `48000296043` SUCCESS 2/2 each. Each run's jobs inspected once; no polling.
- PR #3 ran KiCad netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics. PR #4 and main KiCad install/ERC/DRC steps were skipped because no KiCad files changed.
- The current documentation commit requires its own exact-head Push/PR lookup and one-time job inspection; no CI result is inherited.


## 2026-12-08 — exact-head refresh #7 and additional official TI retrieval attempts

- Live main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD before this record: `4f68239070418df720bb3aa97a2d65c374e9599b`; PR #4 HEAD before its parallel governance refresh: `6a5964340a3d62d5c65d98637aa4b35251c0f910`. PR #3/#4 Open/Draft/Unmerged. Eleven branches were enumerated; all report `protected: false`. No merge/rebase.
- Live compare: PR #3 diverged 1,905 ahead / 2 behind / 199 changed files; PR #4 diverged 148 ahead / 3 behind / 11 changed files. The branches remain independent; PR-only files are not in main.
- Exact-head CI, each run and jobs inspected once; no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48000951256` and PR `48000962031` SUCCESS 9/9 each; PR #4 Push `48002060420` and PR `48002069854` SUCCESS 2/2 each. PR #3 netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics passed. PR #4/main KiCad steps were skipped because no KiCad files changed. GitHub combined commit-status API separately returned `pending`, zero contexts for all three SHAs; Actions workflow-run conclusions are the CI evidence, and this API discrepancy must not be misreported as failed or running Actions jobs.
- Additional official TI-only searches were run against TI-hosted SPRUIW9C Rev.C PDF/index and TI product/document-viewer routes. Search results reconfirm the Chapter 16 TOC (section 16.3.3 ADC Acquisition Window p.1857), Figure 16-12–16-18 captions/page locators (pp.1876–1881), and Table 16-35–16-69 names/page locators (pp.1916–1988). These remain index/navigation metadata only. Searches for ADCCTL1/ADCCTL2/ADCSOC0CTL field strings did not return the target register rows. Direct PDF open at pp.1876/1916 still returns inaccessible; exact HTML href/GUID remains undisclosed. Do not infer or invent a viewer URL.
- Actual Chapter 16 prose, actual Figure 16-12–16-18 artwork, and Tables 16-35–16-69 field/bit/access/reset descriptions remain **NOT RETRIEVED**. No non-TI copy or other MCU family substituted. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official HTML link target recovered; chapter body still not exposed

- Opened TI product page `https://www.ti.com/product/TMS320F280039` and followed its actual HTML link for the SPRUIW9C Rev.C Technical Reference Manual. Verified destination: `https://www.ti.com/document-viewer/lit/html/SPRUIW9`. This is a TI-hosted document-viewer URL discovered by following the page's link, not a guessed GUID or route.
- The viewer header identifies `SPRUIW9C`, October 2021–March 2024, and the TMS320F28003x family including TMS320F280039C. Its extracted 1,775-line content exposes the manual's complete table of contents, including ADC Chapter 16 and detailed subsections (16.1–16.15; acquisition window; input models; synchronous operation; choosing acquisition duration; simultaneous sampling; result-register mapping; software examples; ADC registers). It does **not** expose the Chapter 16 prose, figure artwork or register tables in the current extraction; the page is currently parsed as the manual TOC.
- Official source route and viewer identity are now VERIFIED; actual Chapter 16 technical content remains **NOT RETRIEVED**. Continue navigating from the verified HTML entry without synthesizing undocumented subpaths or GUIDs. Do not treat the newly recovered HTML link as sign-off.
- TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — TI official PDF extraction boundary rechecked

- Official TI-hosted PDF opened: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; PDF metadata confirms SPRUIW9C, October 2021–Revised March 2024. Official HTML viewer entry remains `https://www.ti.com/document-viewer/lit/html/SPRUIW9`.
- The extracted PDF exposes the TOC and substantial early manual body, but the latest full extraction has 13,041 lines and reaches only printed page 186 (Chapter 3). Chapter 16 begins at printed page 1850. The requested Chapter 16 pages are therefore outside the current extracted body; direct screenshot/page extraction requests at target PDF page indices returned inaccessible. This is a parser/delivery limitation, not evidence that TI's PDF is missing.
- The TI PDF TOC/index confirms Figure 16-12 and 16-13 (pp.1876–1877), Figure 16-14 through 16-18 (pp.1878–1881), Table 16-35 through 16-69 (pp.1916–1988). These are navigation metadata only. The HTML viewer extraction exposes Chapter 16's TOC entries (16.1–16.15) but no target body/table rows.
- Exact searches for `ADCCTL1 Register Field Descriptions`, `ADCSOC0CTL Register Field Descriptions`, and Table 16-35 on the HTML viewer resolve only to the PDF TOC/index. No actual ADC register field/bit/access/reset rows were obtained. Figure captions are known; figure artwork is not retrieved.
- **Status:** official source identity/entry links verified; actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 rows remain **NOT RETRIEVED**. Do not infer a GUID, page endpoint, bitfield or ADC configuration from the index. Continue only through documented TI routes or a verifiable official downloadable artifact.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. TRM **OPEN / NOT SIGNED OFF**. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — official TI PDF index extraction route refined

- A TI-indexed search result for the exact official PDF was opened successfully: `https://www.ti.com/lit/ug/spruiw9c/spruiw9.pdf` (TI-hosted SPRUIW9C, Oct 2021–Rev. Mar 2024). The opened PDF extraction exposes 10,116 lines, including the complete TOC and body material through printed page 186. This is a better verified route than opening the bare PDF URL directly, which returned an internal access error.
- In the extracted PDF, `find("ADCCTL1 Register Field Descriptions")` resolves to TOC entries only (Table 16-35, printed p.1916); `find("ADC Control 1 Register")` resolves to unrelated early material. `find("SOC Acquisition (Sample and Hold) Window")` resolves to TOC at printed p.1857. Thus the target Chapter 16 body still is not in the extracted 10,116-line range.
- Verified TOC details from this official PDF extraction: Figure 16-12/16-13 at pp.1876/1877; Figure 16-14 through 16-18 at pp.1878–1881; Table 16-35 through 16-69 at pp.1916–1988. These remain navigation metadata, not the actual figure artwork or register field rows.
- Direct bare-PDF open and direct `#page=1876` / `#page=1916` opens remain inaccessible. No undocumented URL path or GUID was inferred. Official HTML viewer still exposes TOC only.
- **Conclusion unchanged:** actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/bit/access/reset rows remain **NOT RETRIEVED**. Continue investigating official TI-supported document navigation/download; do not use other MCU families or nonofficial copies to fill gaps.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. TRM **OPEN / NOT SIGNED OFF**. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — live refresh, exact-head CI completion, and closeout

- Live GitHub API refresh: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` HEAD `68080eb846cfb425b8ca4177e01040ff87187b9c`; PR #4 branch `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs remain Open/Draft/Unmerged. No merge or rebase.
- All 11 branch refs enumerated with current HEADs; all report `protected=false`. PR #3 compare: 1,909 ahead / 2 behind / 199 files. PR #4 compare: 150 ahead / 3 behind / 11 files.
- Exact-head GitHub Actions, each surfaced run and job list inspected once only: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48012132595` SUCCESS 9/9 and PR `48012138894` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2 and PR `48004204452` SUCCESS 2/2. No polling. PR #3 KiCad-related workflow tasks completed successfully. PR #4 KiCad install/ERC/DRC tasks were skipped; its workflow success is not KiCad validation.
- GitHub combined commit-status API returned zero contexts for main, PR #3 and PR #4. This is recorded separately and does not override the Actions run/job conclusions.
- Official TI-only retrieval boundary unchanged: SPRUIW9C Rev.C PDF and HTML viewer are verified official entry routes, but Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/bit/access/reset rows remain NOT RETRIEVED. Do not infer undocumented endpoints/GUIDs or substitute other MCU families/nonofficial copies.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; every other ADC setting TBD. TRM OPEN / NOT SIGNED OFF. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Next action: continue official TI-supported navigation/delivery only; if no verifiable chapter artifact is exposed, retain the explicit retrieval blocker and proceed with Korean-first general ADC fundamentals without claiming device-specific register semantics.
- Safety: NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — additional official TI search and post-write CI visibility

- Additional searches were restricted to TI-owned domains. The SPRUIW9C Rev.C search results again expose the ADC Chapter 16 TOC, Figure 16-12–16-18 captions and Table 16-35–16-69 names/page locators only; no actual Chapter 16 prose, figure artwork or ADC register field/bit/access/reset rows were surfaced. Do not substitute the older F2802x/F2803x guide or other MCU-family documents returned by broad indexing.
- A separate TI-hosted SPRSP61C Rev.C datasheet search result exposes Table 6-18: the S+H duration is (ACQPS + 1) SYSCLK cycles, individually configurable per SOC, and the sample capacitor value is captured approximately 5 ns before the end of the S+H window. This is a datasheet timing cross-check only, not retrieval of the SPRUIW9C Chapter 16 text or register table; it does not select ACQPS or authorize any ADC configuration.
- Post-write one-time exact-head Actions lookup for documentation commit `af6f9cd836a7f54fe85f103c166d56fe36034c6f` returned no Push or PR workflow runs; combined status returned zero contexts. No polling was performed. Do not claim CI success for that documentation commit.
- Source routes checked: official TI product page `https://www.ti.com/product/TMS320F280039`, official SPRUIW9C PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, official HTML viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9`, and official SPRSP61C datasheet search results. Search snippets are not a substitute for page-level extraction.
- Status remains TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — live refresh and official TI PDF extraction audit (current session)

### GitHub state and exact-head validation
- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `agent/ael-002-48v-modular-servo-brief` HEAD `4d2455b69ddafdfc968b2e1e47aa07735756c236`; PR #4 `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open/Draft/Unmerged; no merge/rebase.
- Enumerated all 11 branch refs; all report `protected=false`.
- Latest compare: PR #3 1,911 ahead / 2 behind / 199 files; PR #4 150 ahead / 3 behind / 11 files.
- Exact-head Actions runs and jobs each inspected once, no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48013978883` SUCCESS 9/9; PR #3 PR `48013988743` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. All listed jobs completed successfully, including KiCad jobs for both PR #3 and PR #4.
- Combined commit-status API has zero contexts for all three exact SHAs; record separately from Actions results.

### Official TI-only SPRUIW9C Rev.C investigation
- Opened TI-hosted PDF through two official indexed variants: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` and `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ts=1781643365273`. The latter extraction reports 13,456 lines, but visible body still reaches only Chapter 3 / printed page approximately 150; the Chapter 16 content is not included in extracted body. Earlier extraction variant reported 10,116 lines and likewise stopped far before Chapter 16.
- Confirmed Chapter 16 TOC metadata: starts printed p.1849; 16.1 p.1850; 16.2 p.1853; 16.3 p.1856–1858; SOC examples 16.4 pp.1859–1861; ADC timing 16.12 pp.1875–1877; register tables begin 16-35 at p.1916 and continue through Table 16-69 p.1988. Figure 16-12 and 16-13 captions are at pp.1876–1877. These are TOC/caption locators only.
- PDF find operations on the 13,456-line extraction return Chapter 16 headings and register-table names only; `ACQPS` and target body phrases do not occur in extracted text. Thus no Chapter 16 prose or register field rows were extracted.
- Screenshot requests for PDF page indices 1875 and 1915 returned inaccessible/internal errors. Do not treat page indices as evidence of page artwork. No guessed URL/GUID/page endpoint and no nonofficial/other-MCU substitution.
- Official TI Driverlib F28003x ADC module guide search result states the `sampleWindow` parameter is in SYSCLK cycles, with 1–512 cycle range, at least one ADCCLK cycle and a datasheet minimum-ns requirement. This is official supporting collateral but does not replace SPRUIW9C Chapter 16 text or authorize a selected ACQPS. Record as collateral only, not as TRM table content.
- TI SPRSP61C Rev.C Table 6-18 remains a separate datasheet cross-check for tSH=(ACQPS+1) SYSCLK cycles and approximately 5 ns pre-end sample-capacitor capture; not TRM evidence and not configuration approval.
- Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual fields/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

### Academy and design boundary
- Updated this evidence note in the Korean-first ADC foundations lesson 15A as an explicit source-status update; general sampling theory remains distinct from device-specific facts.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only. All other ADC settings TBD, including SOC, clock/prescale, resolution/mode, ACQPS, trigger/phase, priority, interrupt and DMA/ISR.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.

### Next action
Continue only with verifiable TI-hosted Chapter 16 delivery routes or page-level content. If the official artifact remains inaccessible, keep the blocker explicit and proceed only with Korean general ADC fundamentals, never device-specific bitfields or settings inferred from TOC or adjacent MCU documents.


## 2026-12-08 live refresh and official TI delivery re-audit

- Live repository snapshot: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` parent HEAD `d4b7131f67a0533731be9559b8e8d5d8e5e01593`; PR #4 branch `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs remain Open / Draft / Unmerged. No merge or rebase was performed.
- Branch inventory: 11 branches; none reports branch protection enabled. PR #3 compare against main: 1,912 ahead / 2 behind. PR #4 compare against main: 150 ahead / 3 behind.
- Exact-head Actions snapshot before this documentation commit: main Push run 47047728894 SUCCESS (kicad, scaffold); PR #3 Push 48016463377 SUCCESS (9/9 jobs) and PR 48016471156 SUCCESS (9/9 jobs); PR #4 Push 48004195004 SUCCESS (2/2) and PR 48004204452 SUCCESS (2/2). Each run was inspected once; no polling. Combined commit-status contexts were empty for all three SHAs; this is separate from Actions.
- Official TI source route rechecked: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (SPRUIW9C, October 2021, revised March 2024). TI-hosted PDF indexing exposes a 13,287-line parsed document view and its complete table of contents. The TOC confirms Chapter 16 starts at printed p.1849; Figure 16-12/16-13 captions at pp.1876/1877 and Figures 16-14–16-18 at pp.1878–1881; Table 16-35 ADCCTL1 at p.1916, Table 16-36 ADCCTL2 at p.1918, and Table 16-69 ADCEVTSEL at p.1988. This is TOC/caption metadata only, not body or register field data.
- TI PDF extraction still does not expose Chapter 16 body prose or register field tables. Search for `ACQPS` in the indexed PDF returned no match. Direct TI PDF page opens at pages 1849, 1876 and 1916 and PDF screenshots for zero-based pages 1875 and 1915 failed as inaccessible. No endpoint/GUID was guessed and no non-TI or other-MCU source was substituted.
- Therefore Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. Official Driverlib `sampleWindow` SYSCLK-cycle guidance remains collateral only; it is not the TRM table and does not authorize an ADC configuration. TRM OPEN / NOT SIGNED OFF.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Safety: NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: continue official TI-hosted page-level retrieval if a verifiable delivery route becomes available; otherwise develop only Korean general ADC fundamentals while retaining the device-specific evidence blocker.


## 2026-12-08 official TI HTML viewer route discovered; content still blocked

- Live refresh: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `517865ac5c9182ac69377db99b73fa10bda59237` on `agent/ael-002-48v-modular-servo-brief`; PR #4 `e24134876728467a15a8d512511eb3c2ee1813e5` on `agent/mandatory-session-closeout`. PR #3/#4 remain Open / Draft / Unmerged. 11 branches enumerated, all report protected=false. Compare: PR #3 1,913 ahead / 2 behind; PR #4 150 ahead / 3 behind.
- Exact-head Actions for those SHAs: main Push run 47047728894 SUCCESS (2/2); PR #3 Push 48017481648 SUCCESS (9/9) and PR 48017493214 SUCCESS (9/9); PR #4 Push 48004195004 SUCCESS (2/2) and PR 48004204452 SUCCESS (2/2). Each surfaced run and its job list was inspected once; no polling. Combined commit-status contexts empty for all three SHAs.
- New official TI path discovered from TI product page: the product page explicitly lists SPRUIW9C Rev.C as both PDF and HTML. The HTML link resolves to https://www.ti.com/document-viewer/lit/html/SPRUIW9. The viewer's section link resolves to the observed GUID route https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1. This is an observed TI-generated URL, not a guessed endpoint.
- The official HTML viewer extraction returns the full outline/TOC (Chapter 16 at lines 706–789 in the fetched page), including sections 16.1–16.15 and subsection names such as 16.3.3 ADC Acquisition (Sample and Hold) Window, 16.12 ADC Timings, and 16.15 ADC Registers. But the response remains outline-only: searching the opened GUID route for `ADCCTL1` returns no match and no chapter body text. The HTML viewer route is therefore a confirmed official delivery path, but actual Chapter 16 prose/register rows have NOT yet been retrieved through the accessible extraction.
- The outline confirms ADC content organization, not the body itself. The previously established printed-page TOC references remain only metadata: Figures 16-12–16-18 are not retrieved as artwork; Tables 16-35–16-69 field/access/reset rows remain unavailable. No other MCU document or nonofficial copy was used.
- Status: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 fields/access/reset rows NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF. Driverlib sampleWindow guidance remains collateral only and cannot approve configuration.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Safety remains NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: pursue the TI HTML viewer's actual section-body delivery via only observed/official links and page navigation; if the viewer continues returning outline only, record the limitation and retain the configuration hold.


## 2026-12-08 live refresh — exact-head CI and TI HTML recheck

- Live refs: `main` = `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` = `717169dd3e801cf5797b95a1b8bb22fa88be8088`; PR #4 branch `agent/mandatory-session-closeout` = `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open / Draft / Unmerged. No merge or rebase. Branch inventory: 11; all report `protected=false`. Compare to main: PR #3 1,914 ahead / 2 behind; PR #4 150 ahead / 3 behind.
- Exact-head Actions: main Push `47047728894` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no applicable files); PR #3 Push `48019459357` SUCCESS (9/9) and PR `48019467911` SUCCESS (9/9); PR #4 Push `48004195004` SUCCESS (2/2) and PR `48004204452` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no KiCad changes). Each surfaced run and job list inspected once; no polling. PR #3 KiCad job includes netlist export, hierarchical ERC and C11 disposable-copy checks. This is software/document validation, not physical hardware testing. Combined commit-status contexts are empty and separate from Actions.
- TI official HTML pages reopened: `https://www.ti.com/document-viewer/lit/html/SPRUIW9` and observed `https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1`. Both accessible extractions still render the document outline/TOC, not Chapter 16 body content. The outline lists 16.1–16.15, including SOC/sample-and-hold, timing, calibration and ADC registers, but is not technical prose or register data. Searching the opened document for `ADCCTL1` returns no match. No additional section-body URL/GUID was observed or guessed.
- Retrieval remains: SPRUIW9C Rev.C Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. Official HTML route confirmed, but output remains outline-only. TRM OPEN / NOT SIGNED OFF. No other MCU family or nonofficial source substituted.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: continue TI-hosted HTML navigation only when an actual section link/body response is observable; otherwise maintain the evidence blocker and work only on device-independent Korean ADC fundamentals. Re-fetch changed blobs and inspect exact-head CI before claiming persistence.


## 2026-12-08 — live GitHub refresh and exact-head validation

- Verified refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `f3172067392c349d6bb63160259d32f8ec3640c9` on `agent/ael-002-48v-modular-servo-brief`; PR #4 `e24134876728467a15a8d512511eb3c2ee1813e5` on `agent/mandatory-session-closeout`. Both PRs Open / Draft / Unmerged. Branch count 11; all `protected=false`. Compare: PR #3 1,915 ahead / 2 behind; PR #4 150 ahead / 3 behind. No merge/rebase.
- Exact-head Actions: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48020446871` SUCCESS 9/9; PR #3 PR `48020456249` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. Every surfaced run's jobs inspected once; no polling. PR #3 KiCad job passed CLI setup, custom symbol/footprint checks, netlist export, hierarchical ERC and disposable-copy C11 checks. main and PR #4 KiCad install/ERC/DRC skipped because no applicable KiCad changes. Combined commit-status contexts empty; separate from Actions.
- TI official HTML output remains outline-only; actual Chapter 16 prose, Figures 16-12–16-18 and Tables 16-35–16-69 remain NOT RETRIEVED. No nonofficial or other-MCU substitution.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; TRM OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 refresh #10

Official TI HTML navigation exposes the full Chapter 16 table of contents, including 16.1–16.15 subsections. It does not expose the chapter prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset rows. These remain NOT RETRIEVED. No GUID or alternate source was invented. TRM OPEN / NOT SIGNED OFF.

## 2026-12-08 live refresh #11 — official HTML route result

- TI 공식 HTML 뷰어를 다시 열어 Chapter 16 목차를 확인했다. 실제 목차 범위는 16.1 Introduction부터 16.15 ADC Registers까지이며, 16.3.3 ADC Acquisition (Sample and Hold) Window, 16.3.4 ADC Input Models, 16.13.2 Choosing an Acquisition Window Duration, 16.13.3 Achieving Simultaneous Sampling 등의 제목이 확인된다.
- 공식 뷰어의 목차에서 실제 클릭 가능한 항목을 따라가도 관찰된 URL은 이전과 동일한 https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 로 돌아왔으며, 결과는 문서 목차 전체였다. 새 section GUID나 본문 페이지는 노출되지 않았다.
- 따라서 이번 재탐색에서도 Chapter 16 prose NOT RETRIEVED, Figures 16-12–16-18 artwork NOT RETRIEVED, Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. 목차 제목만으로 본문 내용이나 register field를 추론하지 않는다. TRM OPEN / NOT SIGNED OFF.
- TI 공식 출처: https://www.ti.com/document-viewer/lit/html/SPRUIW9 ; 관찰된 section route: https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 .
## 2026-12-08 live refresh #12 — official TI route recheck

- Reopened the official TI SPRUIW9 landing page and the previously observed official route GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1. Both render the complete table of contents rather than Chapter 16 body content.
- TI HTML outline confirms Chapter 16 heading structure: 16.3.3 ADC Acquisition (Sample and Hold) Window; 16.3.4 ADC Input Models; 16.13.2 Choosing an Acquisition Window Duration; 16.13.3 Achieving Simultaneous Sampling; 16.15.2 ADC_RESULT_REGS Registers; 16.15.3 ADC_REGS Registers. This is TOC evidence only, not register field content.
- Clicking the surfaced TOC link id 162 returned the same observed official GUID route and same TOC. No new section GUID or body route was exposed. No speculative URL was constructed.
- Official TI references observed in this refresh: https://www.ti.com/document-viewer/lit/html/SPRUIW9 ; https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 .
- Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF. No ADC configuration inferred.

## 2026-12-08 live refresh #13 — official PDF extraction boundary rechecked

- The exact official TI canonical PDF URL was surfaced by TI-domain search and opened successfully as a PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fko-kr%252FTMS320F280039C&ts=1780282951894#page=70 .
- The PDF extraction available from that official response contains 13,041 lines but reaches only printed page 198 (Chapter 3, System Control and Interrupts). It does not expose Chapter 16 body text. This is a retrieval/extraction boundary, not evidence that the manual lacks Chapter 16.
- The official PDF TOC is now confirmed directly from the opened PDF: Chapter 16 starts at printed p.1849; 16.3.3 ADC Acquisition (Sample and Hold) Window and 16.3.4 ADC Input Models are listed at p.1857; Figures 16-12–16-18 are listed at pp.1876–1881; Tables 16-35–16-69 are listed at pp.1916–1988. These are locator/caption metadata only.
- Find operations against the opened PDF matched the Chapter 16 TOC and figure/table index entries, not the actual body. Screenshot attempts at PDF zero-based pages 1875 and 1915 returned internal access errors. No artwork or field rows were extracted.
- The official HTML viewer root and observed GUID routes still render the TOC. No page-specific Chapter 16 HTML route or asset link was observed. No GUID or URL was guessed.
- Current status remains: actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.
- Next retrieval route: continue only from a TI product/document link or a verified TI-hosted page/asset surfaced by the official product page or document itself. Do not treat search-indexed TOC excerpts as source body.


## 2026-12-08 live refresh #14 — TI PDF index and delivery recheck

### Official TI source path and newly verified TOC metadata
- Re-opened the official canonical TI PDF URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=10 . TI identifies the document as SPRUIW9C, revised March 2024. The PDF text extraction exposes 13,172 lines but the available extracted body still terminates around printed p.198 / Chapter 3; opening the PDF directly at printed p.1876 returned an internal access error.
- Official TI product page remains https://www.ti.com/product/TMS320F280039C and lists SPRUIW9C Rev.C as the device Technical Reference Manual.
- TI PDF's official figure index now confirms exact captions and locators (TOC only):
  - Figure 16-12: ADC Timings for 12-bit Mode in Early Interrupt Mode — p.1876.
  - Figure 16-13: ADC Timings for 12-bit Mode in Late Interrupt Mode — p.1877.
  - Figure 16-14: Example: Basic Synchronous Operation — p.1878.
  - Figure 16-15: Example: Synchronous Operation with Multiple Trigger Sources — p.1879.
  - Figure 16-16: Example: Synchronous Operation with Uneven SOC Numbers — p.1880.
  - Figure 16-17: Example: Asynchronous Operation with Uneven SOC Numbers – Trigger Overflow — p.1880.
  - Figure 16-18: Example: Synchronous Equivalent Operation with Non-Overlapping Conversions — p.1881.
- The official table index confirms Table 16-35 ADCCTL1, 16-36 ADCCTL2, 16-37 ADCBURSTCTL, 16-38..43 ADC interrupt flags/selectors, 16-44 ADCSOCPRICTL, 16-45..50 ADCINTSOCSEL/SOC flags and overflow, 16-51..66 ADCSOC0CTL..ADCSOC15CTL, and 16-67..69 ADCEVTSTAT/ADCEVTCLR/ADCEVTSEL. These are table names and page locators only, not register field content.
- The official PDF TOC/table index remains the only new content surfaced. Actual Chapter 16 body prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset rows remain NOT RETRIEVED. No GUID, split-PDF URL, image asset or page endpoint was guessed. No non-TI or other-MCU source used to fill the gap.
- Exact evidence refs from the current research pass: official TI PDF turn921347view0; figure index turn898445view0; register section locator turn898445view1; Table 16-35..69 index turn898445view2; TI product page turn470762search0. All index evidence is explicitly TOC-only.

### Retrieval status
**TRM OPEN / NOT SIGNED OFF.** Next retrieval attempt must use a newly surfaced, verifiable TI-owned page or asset; otherwise preserve the blocker. Do not infer field semantics, reset values or bit access codes from table titles.


## 2026-12-08 live refresh #15 — official TI-only retrieval checkpoint

- Refreshed the canonical TI-hosted SPRUIW9C Rev.C PDF route: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf . The official PDF extraction still exposes the document front matter/TOC and table/figure indexes, not the actual Chapter 16 prose or register field rows.
- TI-hosted PDF TOC independently confirms Table 16-35 ADCCTL1, 16-36 ADCCTL2, 16-37 ADCBURSTCTL, 16-38..50 interrupt/SOC control tables, 16-51..66 ADCSOC0CTL..ADCSOC15CTL, and 16-67..69 ADC event tables with printed page locators. This is index metadata only; no field descriptions, access codes or reset values were exposed.
- Official PDF figure index locates Figure 16-12..16-18 around printed pages 1876–1881, but the artwork itself was not returned. A direct TI PDF open at the printed-page anchor failed as inaccessible through the available retrieval interface. No split-file URL, GUID or alternate endpoint was guessed.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual field/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF. No other MCU family or nonofficial source substituted.
- The new official TI TOC result corroborates the printed-page index, not device configuration. Do not infer ADC clock, mode, resolution, acquisition window, trigger, SOC order/priority, interrupt, DMA or ISR settings from it.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Next: continue only with TI-hosted observed document routes and actual returned section-body content; otherwise keep the blocker explicit and continue device-independent Korean ADC education.


## 2026-12-08 live refresh #16 — TI-only retrieval retry

- Re-opened the official TI-hosted SPRUIW9C Rev.C PDF. It is identified as SPRUIW9C, October 2021, revised March 2024. The currently exposed PDF extraction has 13,148 lines and includes the TOC/index.
- Official TI extraction confirms Table 16-35 ADCCTL1 (p.1916), 16-36 ADCCTL2 (p.1918), 16-37 ADCBURSTCTL (p.1919), 16-38..50 interrupt/SOC tables, 16-51..66 ADCSOC0CTL..ADCSOC15CTL, and 16-67..69 ADC event register field-description tables (p.1983..1988). These are table titles and page numbers only, not field rows, access types or reset values.
- Official figure index confirms Figures 16-12 through 16-18 captions and printed pages 1876..1881. This does not expose their artwork.
- Searches within the extracted TI PDF for “ADCCTL1 Register Field Descriptions”, “16.15.3 ADC_REGS” and the early-interrupt figure caption return only TOC/index content. Direct opens of the TI-hosted PDF at printed pp.1876, 1881 and 1916 returned inaccessible/internal-error responses. No page artwork, body section or table field row was obtained.
- No guessed split PDF, asset URL, GUID, or non-TI copy used. No other MCU family substituted. Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual field/access/reset rows NOT RETRIEVED. TRM remains OPEN / NOT SIGNED OFF.
- Official evidence: TI PDF extraction ref turn884463view0; TOC table locator ref turn609083search24; figure-index locator ref turn609083search25. These support document identity and index locators only.
- Do not infer ADC configuration from these indexes. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-08 live refresh #17 — official TI PDF and HTML recheck

- Reopened the exact official TI-hosted PDF through search result turn732078search24; the opened PDF extraction (turn303023view0) identifies SPRUIW9C, October 2021 / revised March 2024, and exposes 10,361 extracted lines. Its searchable content includes the full document TOC and table/figure indexes, not the Chapter 16 body at the requested printed pages.
- Official TI PDF search locates Chapter 16 headings and the ADC acquisition-window section (turn451048view0), Table 16-35..69 titles/page locators (turn451048view1), and Figure 16-12..18 captions/page locators (turn451048view2). These are index records only.
- The exact official HTML viewer route already observed in prior work was reopened: https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 (turn995993view0). It now returns 1,774 lines, but the ADC chapter portion at lines 706..789 is still a table-of-contents outline, not section body prose or register-field tables (turn137860view0).
- Fresh official TI searches for the exact acquisition-window heading and register-table titles returned PDF TOC/index snippets only (turn196762search0, turn196762search1, turn196762search2, turn196762search3). Direct PDF page opens at printed pp.1876 and 1916 remain inaccessible (turn303023view1, turn303023view2).
- No newly observed section-body link, asset URL, split PDF or GUID was exposed. No URL/GUID was guessed. No non-TI copy or other MCU family was used.
- Result unchanged: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual field/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF. Do not infer ADC register semantics or settings from the TOC.
- Continue preserving IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-08 — official TI PDF index breakthrough and extraction boundary

- A TI-hosted regional product document route returned the exact title and literature number SPRUIW9C, Revision C, revised March 2024: `https://www.ti.com.cn/lit/ug/spruiw9c/spruiw9c.pdf`. This is an official TI domain and the document identity matches the canonical TI product page.
- The opened PDF text index exposes the complete table-of-contents metadata for Chapter 16. Chapter 16 starts at printed p.1849; Figures 16-12–16-18 are indexed at pp.1876–1881; Tables 16-35–16-69 are indexed as ADCCTL1, ADCCTL2, ADCBURSTCTL, ADC interrupt/priority/status/overflow registers, ADCSOC0CTL–ADCSOC15CTL and ADCEVTSTAT/CLR/SEL. This confirms locators and titles only.
- **Extraction boundary:** the opened regional PDF text extraction ends at printed page 181 (line stream ends before Chapter 16). It does not contain the requested Chapter 16 body or register tables. PDF screenshots for zero-based pages 1875, 1876 and 1915 return internal access errors. Canonical ti.com and ti.com/jp direct PDF opens also return access errors.
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field rows/access/reset/description were retrieved. Do not claim otherwise; no GUIDs, asset URLs or page-specific endpoints were guessed. No nonofficial sources or other MCU families used.
- Official index evidence: https://www.ti.com.cn/lit/ug/spruiw9c/spruiw9c.pdf ; TI product page: https://www.ti.com/product/TMS320F280039C.
- Disposition remains **OPEN / NOT SIGNED OFF**. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.


## 2026-12-08 — verified official HTML viewer route

- The official TI TMS320F280039C product page exposes the SPRUIW9C Rev.C Technical Reference Manual as PDF and HTML (product-page lines 289–293). Following the actual HTML link opened TI's official document viewer: `https://www.ti.com/document-viewer/lit/html/SPRUIW9`.
- The viewer identifies the document as **SPRUIW9C October 2021 – March 2024** and its TOC includes Chapter 16 sections 16.1–16.15, including SOC operation, acquisition window, priority, EOC/interrupt, timing, synchronous operation, simultaneous sampling and ADC registers.
- The viewer response currently exposes the TOC/navigation text (1775 lines) but not the requested Chapter 16 prose, timing figure artwork or register field-description tables. Searching this viewer for “ADCCTL1 Register Field Descriptions” and “Table 16-35” returns no match. A surfaced link ID was ambiguous/reused across TOC entries and resolved only to another TOC page; it was not treated as a verified Chapter 16 section locator.
- This is a newly verified official HTML delivery route, but the target body is still **NOT RETRIEVED**. Do not guess a GUID or page asset URL. Continue only by following a uniquely surfaced TI link that demonstrably resolves to the requested Chapter 16 section.
- Current official sources: product page https://www.ti.com/product/TMS320F280039C ; HTML viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9 ; canonical PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.


## 2026-12-09 — repeat official TI HTML viewer inspection

- Re-opened the verified TI HTML viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9 on 2026-12-09. The document banner explicitly identifies SPRUIW9C, October 2021–March 2024, and includes TMS320F280039C in its covered-device list.
- The official product page lists the Rev.C Technical Reference Manual as PDF and HTML dated March 28, 2024. Its viewer route opens an outline containing Chapter 16 sections 16.1–16.15. The outline specifically names SOC trigger operation, ADC acquisition (sample-and-hold) window, ADC input models, conversion priority, burst mode, EOC/interrupt operation, ADC timings, synchronous operation, choosing acquisition window duration and ADC registers.
- The same viewer response has 1,775 lines, but it is an outline/navigation response. Exact searches for “ADCCTL1 Register Field Descriptions” and “Table 16-35” return no match. A “Figure 16-12” search only returns a coincidental occurrence in another chapter's TOC text, not the ADC artwork.
- The official product page confirms the HTML and PDF document entries, but the viewer has not delivered the Chapter 16 body or image assets. Previously surfaced GUID route GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 remains inaccessible on this attempt; no new GUID or asset URL was guessed.
- Result unchanged: Chapter 16 actual prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. No nonofficial source or other MCU family substituted. Keep TRM OPEN / NOT SIGNED OFF.
- Next permissible route: only a uniquely surfaced TI viewer navigation target that resolves to the required section or a successfully opened official HTML/PDF page. If TI's viewer continues to expose only outline text, retain the blocker rather than infer values.


## 2026-12-09 — official TI search-index evidence, content still blocked

- TI-only search results for the canonical SPRUIW9C PDF expose additional TOC rows: Chapter 16 starts at printed p.1849; section 16.3.3 “ADC Acquisition (Sample and Hold) Window” is listed at p.1857; Table 16-35 “ADCCTL1 Register Field Descriptions” at p.1916; Tables 16-36 through 16-69 are listed through p.1988. The TOC includes Table 16-34 “ADC_REGS Access Type Codes” at p.1914. These are index locators, not the requested field data.
- Official TI search results include a PDF TOC excerpt listing all Table 16-35–16-69 names/pages, but the underlying PDF cannot be opened by the current retrieval path. Direct opens for printed pages 1857, 1876 and 1916 fail. No PDF screenshot/artwork is available.
- A separate TI search result for SPRSP61C Rev.C (device datasheet) surfaced ADC timing descriptions, but it is not SPRUIW9C Chapter 16. It is not used as a substitute for the requested TRM material or to infer ADC settings.
- A TI search result from SPRUI33H is another device-family manual and is explicitly excluded. No other MCU family was used to fill the requested evidence gap.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. Keep TRM OPEN / NOT SIGNED OFF.
- Official TI evidence paths: product page https://www.ti.com/product/TMS320F280039C ; HTML viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9 ; official PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.

## 2026-12-09 — official TI Chapter 16 delivery retry

- Re-opened the verified official HTML viewer and official Rev.C PDF only. HTML viewer confirms SPRUIW9C Rev.C / March 2024 and the device-family list, but the accessible viewer body is a navigation outline.
- Official PDF text extraction exposes Chapter 16 TOC: Chapter 16 p.1849; 16.3.3 p.1857; Figures 16-12–16-18 captions and printed-page locators; Tables 16-35–16-69 titles and page locators. Search for ADCCTL1 and Figure 16-12 returns TOC/index entries only.
- Direct official PDF opens at printed pages 1857, 1876 and 1916 fail with access errors. The previously observed HTML chapter GUID route also fails. No guessed endpoint/GUID, unofficial mirror or other MCU family used.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED. TRM remains OPEN / NOT SIGNED OFF.
- Keep IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; every other ADC setting TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.

## 2026-12-09 — official PDF extraction retry #2

- The exact official Rev.C PDF URL now opens through the web document reader as a TI-hosted PDF, confirming literature number SPRUIW9C and revision history October 2021–March 2024. The reader exposes 13,148 extracted lines, but its accessible body currently reaches only printed page 147 (Chapter 3); it does not expose Chapter 16 pages 1849–2026.
- TI PDF index extraction confirms Figure 16-12 Early Interrupt 1876; Figure 16-13 Late Interrupt 1877; Figure 16-14 Basic Synchronous Operation 1878; Figure 16-15 Multiple Trigger Sources 1879; Figure 16-16 Uneven SOC Numbers 1880; Figure 16-17 Trigger Overflow 1880; Figure 16-18 Non-Overlapping Conversions 1881. These are index captions/page locators, not figure artwork.
- The TI index confirms Tables 16-35–16-69 names and pages 1916–1988, but searching the actual field-table title resolves only to the index. No field/access/reset/description row content surfaced. ACQPS string search also returned no match in the exposed PDF body.
- The official HTML viewer remains a navigation outline. The TI product page confirms the Rev.C TRM listing. No nonofficial source, guessed GUID or other MCU family used.
- Status remains actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF.


## 2026-12-09 — official TI PDF TOC re-open and no-body confirmation

- Reopened the official TI-hosted SPRUIW9C Rev.C PDF at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. The reader confirms literature number SPRUIW9C and October 2021–Revised March 2024 (official PDF reader lines 0–8).
- The newly visible Chapter 16 TOC lines locate Chapter 16 at printed p.1849, §16.3.3 ADC Acquisition (Sample and Hold) Window at p.1857, and §§16.12–16.15 timing/additional information/registers at pp.1875–2026 (official PDF reader lines 573–649).
- TI-hosted PDF search/index continues to list Tables 16-35–16-69 by title and printed page only. It does not return their bit/field/access/reset/description rows. The figure index lists Figure 16-12–16-18 captions and pages but not artwork.
- The opened PDF's available text remains front matter/TOC/index material; this attempt did not expose Chapter 16 body prose, the requested timing artwork, or register-field rows. No section GUID, split-PDF URL, page-image URL or other endpoint was guessed.
- Official evidence URLs: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf and https://www.ti.com/product/TMS320F280039C. Current web evidence refs for this inspection: turn484704view0 (document identity), turn755226view0 (Chapter 16 TOC), turn867876search0 (Table 16-35..69 index).
- Disposition unchanged: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual field/access/reset/description rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

## 2026-12-09 — device-independent multichannel sampling-skew education

- Academy Section 15 distinguishes trigger time, sample aperture and result-ready time. A shared trigger is not proof of simultaneous aperture.
- Added the first-order timing-error relation Δi ≈ (di/dt)Δt and a clearly hypothetical numerical example, plus a checklist for cross-module skew, same-module sequential conversions and result-consumption timing.
- AEL-002 mapping review retains IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. ADC-A0 and ADC-A1 are not assumed simultaneous because they share the ADC-A candidate module. All SOC/trigger/priority/aperture settings remain TBD.
- No device-specific ADC values inferred and no CAD/firmware/SysConfig changes.


## 2026-12-09 — exact-head CI completion and official PDF reader boundary

### Exact HEAD and CI
- At the beginning of this refresh, PR #3 branch HEAD was 6b0cdc052e79b2c95b24d874c26e27f855ef47d2; it matched the supplied previous final commit. PR #3 was Open/Draft/Unmerged.
- Exact-head Push run 48192688617 and pull_request run 48192697912 both subsequently reported completed SUCCESS. Each jobs endpoint was inspected once; both runs had all 9/9 jobs successful. The 18 check-runs all reference the exact SHA and all concluded success. Combined status contexts remained empty.
- The successful KiCad job includes netlist export, hierarchical ERC, conditional DRC when boards exist, disposable-copy C11 library/metadata diagnostics and report upload. Job success is not a claim of physical board validation or zero unconnected pads; use the uploaded reports for those scoped details.
- No polling; no parent-SHA results inherited.

### Further official TI-only retrieval
- Reopened the canonical TI PDF in the official document reader: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. The reader now exposes 13,148 extracted lines. Inspection near its end reaches printed pages 177–186 (Chapter 3), not Chapter 16 page 1849. This corrects the older observation that the available extraction stopped around printed page 147; the retrieval boundary moved forward, but still remains far before Chapter 16.
- Official PDF TOC lines confirm Chapter 16 starts at printed p.1849; §16.3.3 is indexed at p.1857; §16.13.1–16.13.3 at pp.1878–1883; §16.15 ADC registers at p.1891. Official TOC lists Figures 16-12–16-18 at pp.1876–1881 and Tables 16-35–16-69 at pp.1916–1988.
- TI-only exact searches for ADCCTL1 field rows, ADCSOC0CTL/ACQPS, simultaneous sampling and acquisition-window duration returned TOC/index material, not actual prose or field tables.
- Screenshot attempts at zero-based PDF pages 1848, 1875 and 1915 returned access errors. Direct page opens at printed pp.1850, 1876 and 1916 likewise failed. No guessed URL/GUID, non-TI source or other MCU family used.
- Chapter 16 prose, Figure 16-12–16-18 artwork and Table 16-35–16-69 actual field/access/reset/description rows remain NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

### Device-independent Academy and AEL-002 review
- Academy 15A already includes trigger/aperture/result-ready distinctions, Δi ≈ (di/dt)Δt, sequential versus multi-module sampling, and candidate-specific hold points. Added a further explicitly hypothetical timing table and worked example: common trigger receipt at 0 ns, illustrative apertures 40/55/60 ns, A-to-C skew 20 ns; at a purely illustrative 1.5 A/µs slope the first-order mismatch is 30 mA. No example number is an MCU specification or AEL-002 setting.
- Mapping review: IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. VBUS/A1 and IA/A0 share the ADCA candidate module; no simultaneous aperture assumption.
- All other ADC settings remain TBD: SOC, trigger, priority, module clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA strategy, sample rate, PWM phase and aperture skew.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; do not generalize SOC0-first beyond same-trigger, no-other-pending/converting-SOC and round-robin-pointer-selects-SOC0 conditions.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN. No SysConfig, firmware, schematic, PCB, BOM or component-value changes.



## 2026-12-09 official PDF indexed-reader recovery attempt

- The TI-hosted canonical PDF became readable through the official indexed PDF result opened in the web document reader: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (the surfaced URL carried a TI product-page ref_url parameter; no alternative viewer GUID or HTML route was inferred).
- The opened document identifies itself as TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C, October 2021–Revised March 2024. Its extracted text has 13,454 lines in this retrieval session.
- The official reader's extracted text at lines around 12,639–13,454 still reaches only printed pp.188–195, in Chapter 3 System Control and Interrupts. It does not contain the actual Chapter 16 body. Therefore this is an improved retrieval route for the early manual, not recovery of Chapter 16.
- Official TI TOC search result confirms Chapter 16 begins p.1849; §16.3.3 ADC Acquisition (Sample and Hold) Window p.1857. The figure index confirms Figures 16-12–16-18 captions and page locators p.1876–1881. The table index confirms Tables 16-35–16-69 titles and page locators p.1916–1988. These are indexes only, not the actual figure artwork or field-description tables.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 bit/field/access/reset/description rows remain NOT RETRIEVED. The TI product page lists PDF | HTML for Rev.C but the actual HTML href/target remains hidden in extracted page content. No URL/GUID guessed.
- Search references for this attempt: official TI product page documentation listing; TI-hosted SPRUIW9C PDF reader; official TI PDF search-index TOC and figure/table indexes. Do not use search results for similarly named older TMS320x2802x/2803x, F2837x, or AM263x manuals as substitutes.
- TRM remains OPEN / NOT SIGNED OFF.


## 2026-12-09 — localized official TI PDF extraction and exact-head CI closeout

- Followed a surfaced official TI search-result link to the TI-hosted localized PDF URL: `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780`. The document identifies itself as SPRUIW9C, October 2021–Revised March 2024.
- The PDF reader returned 10,116 extracted lines. Chapter 16's section, figure and table listings are present in the TOC, but the extracted body still terminates in early Chapter 3 / printed p.198. This localized path therefore confirms a second TI-hosted PDF delivery path, not Chapter 16 body delivery.
- TOC locator verification in this attempt: Chapter 16 starts printed p.1849; §16.3.3 ADC Acquisition (Sample and Hold) Window p.1857; Figures 16-12–16-18 pp.1876–1881; Tables 16-35–16-69 pp.1916–1988. The register-table list identifies Table 16-35 as ADCCTL1, 16-36 ADCCTL2, 16-44 ADCSOCPRICTL, 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL, and 16-67–16-69 ADCEVTSTAT/ADCEVTCLR/ADCEVTSEL. These are titles and page locators only, not field data.
- TI product page opened at https://www.ti.com/product/TMS320F280039C and explicitly lists the Rev.C Technical Reference Manual PDF | HTML dated 2024-03-28, but the extracted page does not expose the HTML href. No HTML endpoint or GUID inferred.
- Attempts to screenshot PDF zero-based pages 1875, 1876 and 1915 returned access errors. Exact Chapter 16 section/field searches again surfaced TOC/index data, not body prose or actual register field rows. Do not use search results for other MCU families or non-TI copies as substitutes.
- Requested Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 actual field/access/reset/description rows remain NOT RETRIEVED. TRM remains OPEN / NOT SIGNED OFF.
- No AEL-002 ADC configuration is promoted. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only; all SOC/trigger/priority/clock/prescale/ACQPS/reference/resolution/mode/interrupt/DMA/sample-rate/PWM-phase/aperture-skew/result-handling settings remain TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- Exact starting HEAD `d40fc0f77d666c35843409b2a782009aed428ff9`: Push run `48212682472` completed SUCCESS, 9/9 jobs; pull_request run `48212689677` completed SUCCESS, 9/9 jobs. Both Jobs endpoints were inspected once. Combined status remained pending with zero individual contexts. These CI results apply only to this exact SHA.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-09 — fresh TI index/page and HTML-route recheck

- Reopened the official TI product page. Its Technical Documentation table lists the TMS320F28003x Technical Reference Manual (Rev. C), PDF and HTML, dated March 28, 2024. The extracted product page still does not expose the HTML href/target.
- Rechecked the previously surfaced official HTML viewer address already recorded in the source register: `https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1`. The current retrieval attempt returned an access error; this is not a successful body retrieval. Do not infer another GUID or route.
- Official TI PDF search-index results now more clearly expose the Chapter 16 TOC: Chapter 16 starts at printed p.1849; §16.3.3 ADC Acquisition (Sample and Hold) Window p.1857. Figure captions list Figures 16-12/13 (early/late interrupt timing) at pp.1876/1877 and Figures 16-14–18 (synchronous/asynchronous examples) at pp.1878–1881. These remain captions/page locators, not artwork.
- Official TI PDF index exposes the names and page locators for Tables 16-35–16-69: ADCCTL1, ADCCTL2, ADCBURSTCTL, ADCINT flags/selection, ADCSOCPRICTL, SOC flag/force/overflow, ADCSOC0CTL–ADCSOC15CTL, and ADCEVT status/clear/select. These remain TOC entries only; no bit, field, access, reset or description row was obtained.
- TI-only exact searches for page 1850, page 1857/ACQPS, page 1876/ADC timings, page 1878/synchronous operation and page 1916/ADCCTL1 returned no results. Direct PDF opens with page fragments 1850, 1876 and 1916 returned access errors. The previously surfaced localized PDF URL also failed to open directly in the current web retrieval session; its earlier extracted contents were only TOC/index and early Chapter 3.
- A TI search result for the exact SPRUIW9C PDF still exposes only early manual Chapter 3 material (for example, printed p.104); another result exposes the Chapter 16 TOC and table locator page. No actual Chapter 16 prose, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field/access/reset/description rows retrieved.
- Strict source boundary maintained: a search result that accidentally returned F2837xD, F2802x/2803x, AM263x or other-family content was excluded. No such content is used as a substitute.
- **Disposition unchanged:** TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. All SOC/trigger/priority/clock/prescale/ACQPS/reference/resolution/mode/interrupt/DMA/sample-rate/PWM-phase/aperture-skew/result-handling settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- New educational work: Academy 15A Section 17 introduces a device-independent aperture-skew uncertainty-budget method, separates review bookkeeping terms from silicon architecture, distinguishes worst-case interval sum from statistically justified RSS, and translates time skew to first-order signal error. Its provenance and limitations were added to SOURCE_REVIEW_REGISTER. Example values are educational only, not device data.
- No SysConfig, firmware, schematic, PCB, BOM, component-value or hardware changes.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-09 — live refresh #31: official TI index expansion and exact-head GitHub refresh

### TI official retrieval (search-index evidence; no source-body promotion)
- TI official PDF search result for SPRUIW9C Rev.C now exposes a detailed Chapter 16 contents/index extract. It confirms Chapter 16 p.1849, §16.3.3 ADC Acquisition (Sample and Hold) Window p.1857, and related sections through SOC operation, conversion priority, burst, EOC/interrupt, PPB, OSDETECT and calibration. Search ref: `turn265233search0`.
- A second TI-hosted PDF index extract lists Tables 16-35–16-69 by exact title and printed page: ADCCTL1 p.1916; ADCCTL2 p.1918; ADCBURSTCTL p.1919; ADC interrupt/status/overflow/priority tables pp.1921–1948; ADCSOC0CTL–ADCSOC15CTL pp.1951–1981; ADC event tables pp.1983–1988. Search refs: `turn265233search1`, `turn265233search2`.
- TI-hosted index result lists Figure 16-12 early-interrupt timing p.1876; Figure 16-13 late-interrupt timing p.1877; Figures 16-14–16-18 synchronous/asynchronous SOC operation examples pp.1878–1881. Search ref: `turn329977search4`.
- Official product-page search result confirms the exact SPRUIW9C Rev.C technical reference manual has PDF and HTML format options dated 2024-03-28, but still does not expose the HTML href/target: `turn853990search0`.
- Targeted TI-only searches for ADC acquisition prose, ADCCTL1 field rows, ADCSOC0CTL fields and Figure 16-12 again returned index/caption material, not actual Chapter 16 body, artwork, or field/access/reset/description rows. Direct PDF page-anchor opens remain inaccessible. No alternate HTML route/GUID was guessed. No non-TI source or other MCU family was used.
- Disposition unchanged: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED; **TRM OPEN / NOT SIGNED OFF**.

### Exact-head CI for starting SHA
- Starting PR #3 head: `090fdcf106cae624c4f62ba4b60a7f44a10a9e88`.
- Push run `48239497391`: completed success; all 9 jobs individually completed success at the single Jobs inspection.
- pull_request run `48239505018`: completed success; all 9 jobs individually completed success at the single Jobs inspection.
- Combined status contexts: empty. No polling.

### Live GitHub snapshot
- All 11 refs refreshed. Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 Open/Draft/Unmerged, head `090fdcf106cae624c4f62ba4b60a7f44a10a9e88`, 2,035 ahead / 2 behind, 223 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 3 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- No merge or rebase.

### Engineering holds
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All ADC clock, prescale, resolution/mode, reference, trigger, trigger phase, SOC assignment/order/priority, ACQPS, interrupt/DMA, sampling rate and result handling remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; do not generalize SOC0-first outside its stated trigger/pending/converting/round-robin conditions.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware test.


## 2026-12-09 — live refresh #32: TI indexed PDF expansion and completed exact-head CI

### Official TI source observations
- Re-opened TI product page for TMS320F280039C. It lists SPRUIW9C Rev.C as a User Guide; extracted page lines show title but no exposed document hyperlink target or HTML format link for this TRM. TI product page ref: `turn807303view0`, lines 14–16. The Korean TI product page search result lists PDF | HTML for the same TRM, dated 2024-03-28: `turn386907search1`.
- Re-opened TI-hosted SPRUIW9C Rev.C PDF index extract. It identifies document number and revision (October 2021 – Revised March 2024): `turn807303view1`, lines 0–9.
- TI PDF TOC index exposes §16.3.3 ADC Acquisition (Sample and Hold) Window at printed p.1857: `turn615994view0`, lines 579–590.
- TI PDF index exposes Table 16-35 ADCCTL1 at p.1916, Table 16-36 ADCCTL2 at p.1918, and the remainder of Tables 16-37–16-69 by title/page. It remains an index extract, not the field rows: `turn615994view1`, lines 5276–5309.
- TI PDF index exposes Table 16-51 ADCSOC0CTL at p.1951 and subsequent SOC table titles/pages: `turn615994view2`, lines 5294–5311.
- TI PDF index exposes register figure captions (including ADCSOC0CTL figure) and page locators; these are register diagram index entries, not the requested Figures 16-12–16-18 timing artwork: `turn615994view3`, lines 2565–2575.
- Direct open of the surfaced canonical TI PDF URL with page fragment `#page=1857` returned inaccessible via the reader (`turn676075view0`). This is an access failure, not evidence of document contents.
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows were obtained. Search results from other device families or E2E attachments were excluded. No URL/GUID guessed. **TRM OPEN / NOT SIGNED OFF**.

### Exact-head CI
- Current PR #3/working branch HEAD remains `a39fae2182fbd78ec615a83353d8df59b21106d6`.
- Push run `48241314393`: completed success; all 9 jobs success, Jobs endpoint inspected once.
- pull_request run `48241320664`: completed success; all 9 jobs success, Jobs endpoint inspected once.
- Combined status contexts empty. No polling.

### Live repository state
- All 11 branches refreshed. Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 Open/Draft/Unmerged, head `a39fae2182fbd78ec615a83353d8df59b21106d6`, 2,037 ahead / 2 behind, 224 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 3 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Neither PR merged or rebased.

### Engineering holds
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. All ADC configuration fields and schedule details remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 conditions for SOC0-first interpretation.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware tests.

## 2026-12-09 — surfaced official TI HTML viewer and exact-head CI refresh

### Official TI HTML delivery route (newly exposed; body still not retrieved)
- Opened the Korean TI product page for TMS320F280039C and inspected the actual document links. The Rev.C Technical Reference Manual row explicitly exposes an HTML link (document date 2024-03-28); the previously hidden target is now surfaced as the official TI viewer: https://www.ti.com/document-viewer/lit/html/SPRUIW9.
- The viewer identifies the document as SPRUIW9C, October 2021–March 2024, and lists the supported F28003x devices including TMS320F280039C. Its extracted page currently contains the document navigation/TOC only, not the Chapter 16 body. The TOC confirms Chapter 16 sections 16.1–16.15, including §16.3.3 ADC Acquisition (Sample and Hold) Window, §16.12 ADC Timings, §16.13 Additional Information, and §16.15 ADC Registers. This is primary-source navigation evidence, not technical content or register field data.
- TI page navigation refs: product page https://www.ti.com/product/ko-kr/TMS320F280039C; HTML link target https://www.ti.com/document-viewer/lit/html/SPRUIW9; opened viewer identifies SPRUIW9C at lines 0–1 and ADC Chapter 16 TOC at lines 706–789. The PDF product-page index also lists PDF | HTML dated 2024-03-28.
- The HTML viewer currently returns only TOC/navigation content in this retrieval interface; no actual §16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows were recovered. Do not infer a section GUID or alternate route. No URL/GUID guessed.
- The official TI-hosted PDF/index references still establish only printed page locators: Chapter 16 p.1849; §16.3.3 p.1857; Figures 16-12–16-18 pp.1876–1881; Tables 16-35–16-69 pp.1916–1988. Index/captions are not the requested body/artwork/field rows.
- Disposition: actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED; **TRM OPEN / NOT SIGNED OFF**.

### Exact-head CI checkpoint
- PR #3 / working branch exact HEAD: 15b8d9b96f83342c4d96deffd8545843d599239e.
- Push run 48242436539: completed SUCCESS, 9/9 jobs; Jobs endpoint inspected once.
- pull_request run 48242445307: completed SUCCESS, 9/9 jobs; Jobs endpoint inspected once.
- The successful KiCad job included schematic netlist export, hierarchical ERC, DRC conditional stage, C11 library refresh comparison, C11 FootprintNeedsUpdate diagnosis and pad-orientation normalization. No hardware activity is implied.
- Combined commit status endpoint returned zero status contexts for this SHA. No polling.
- PR #4 exact HEAD e24134876728467a15a8d512511eb3c2ee1813e5: Push 48004195004 and pull_request 48004204452 completed SUCCESS. Jobs inspected once each; KiCad install/ERC/DRC steps were skipped due no native KiCad file changes. Do not interpret skipped KiCad steps as a KiCad validation pass. Combined status contexts empty.

### Engineering holds unchanged
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only.
- ADC clock/prescale/reference/resolution/mode/trigger/SOC assignment and order/priority/ACQPS/interrupt/DMA/sample rate/PWM phase/aperture/result handling remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; do not generalize SOC0-first beyond stated conditions.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware tests.

## 2026-12-09 — renewed official HTML viewer inspection

- Re-opened the surfaced official TI HTML viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9. The current reader exposes the document identity/revision and the Chapter 16 table of contents, including §§16.1–16.15, §16.3.3 ADC Acquisition (Sample and Hold) Window, §16.12 ADC Timings, §16.13 Additional Information and §16.15 ADC Registers. Official viewer retrieval references: TI page https://www.ti.com/document-viewer/lit/html/SPRUIW9; opened response turn549539view0 lines 0–1 and turn118416view0 lines 706–789.
- This inspection again returned navigation/TOC only. It did not expose actual Chapter 16 prose, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field/access/reset/description rows.
- No section GUID, asset URL, alternate route or unverified endpoint was guessed. No non-TI source or other MCU family was used.
- Disposition unchanged: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED; **TRM OPEN / NOT SIGNED OFF**.
- Added Academy 15C §12, a device-independent first-order RC acquisition-settling derivation with a half-LSB illustration, channel-history explanation and review checklist. All numeric examples are explicitly hypothetical and do not set F280039C or AEL-002 values.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-09 — subsequent exact official viewer and exact-head CI checkpoint

### Official TI HTML viewer
- Re-opened the exact surfaced official viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9. It now returns 1,775 extracted lines, but the Chapter 16 region is still navigation/TOC metadata, not section prose.
- TI identifies SPRUIW9C, October 2021–March 2024, and lists TMS320F280039C and related F28003x devices at line 0 (viewer result turn234154view0).
- Chapter 16 TOC at lines 706–789 lists ADC configuration, SOC, acquisition window, input models, channel selection, conversion priority, PPB, calibration, timings, synchronous operation, acquisition-window duration, simultaneous sampling, result mapping and ADC registers (turn765918view0).
- A targeted find for “Table 16-35” returned no match (turn671698view0). A targeted find for “Figure 16-12” returned only TOC surroundings and no figure caption/artwork (turn301347view0).
- The canonical TI PDF URL already recorded in earlier audit history was opened again, but the current retrieval tool returned an internal access error (turn650339view0). No alternate URL, section GUID or asset path was guessed.
- Disposition: actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF**. TI-only constraint maintained; no unofficial sources or other MCU families used.

### Exact-head GitHub Actions
- Both exact-head workflow listings were queried once for 41d0be05a2d79235b4afc152d8d2ac6645868b3.
- Push run 48246424967 completed successfully; Jobs endpoint inspected once: 9/9 jobs succeeded — lian-regression, kicad, qrr-runtime-probe, scaffold, pwr-model-validation, rk4-crosscheck-probe, resistive-zero-event-probe, post-qrr-test-slice, resistive-zero-event-mna-compare.
- pull_request run 48246430834 completed successfully; Jobs endpoint inspected once: 9/9 jobs succeeded — pwr-model-validation, resistive-zero-event-mna-compare, qrr-runtime-probe, scaffold, resistive-zero-event-probe, lian-regression, post-qrr-test-slice, rk4-crosscheck-probe, kicad.
- KiCad job included CLI verification, custom symbol/footprint library checks, AEL-002 schematic netlist export, hierarchical ERC, DRC-when-boards-exist and controlled C11 library diagnostics. Scaffold included repository contracts, F280039C symbol pin type and 100PZ allocation validation, C scaffold syntax, parameter schema, parameter-store host tests and payload-codec host tests.
- PWR-01/PWR-02 model validations and all named numerical regression/probe jobs succeeded in both runs.
- Combined commit status API still reports pending, total_count=0, statuses=0. Report Actions run conclusions separately; do not relabel combined status.
- No polling; each run's Jobs endpoint inspected once.

### Educational addition
- Academy 15C §13 adds Korean-first device-independent distinction between deterministic bounded error sums and RSS for zero-mean uncorrelated random noise, covariance correction for correlated noise, a non-duplication rule for aggregate manufacturer metrics, and hypothetical arithmetic examples.
- Source Review Register entries classify the derivations as MODEL_DERIVED and the anti-double-counting rule as ENGINEERING_RULE.
- No device-specific ADC setting or error value is inferred. Preserve candidate-only IA=A0, IB=B0, IC=C0, VBUS=A1; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-09 — official viewer retry

- Reopened the exact official TI viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9. The extraction remains 1,775 lines and identifies SPRUIW9C Rev.C / TMS320F280039C, but Chapter 16 content remains TOC-only (sections 16.1–16.15, extracted lines 706–789).
- Targeted find for Table 16-35 returned no match. Find for Figure 16-12 returned only the Chapter 16 TOC context; no figure caption or artwork. No new official source page, asset URL or document GUID was surfaced, so none was guessed.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED. TRM remains OPEN / NOT SIGNED OFF.
- Exact starting SHA 7ecd3f7eddd36bb9e00a087785d47a7f532294b3 separately had Push run 48250050350 and pull_request run 48250057171, both completed success with 9/9 jobs. These results apply only to that SHA, not subsequent documentation commits.
- Keep IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; preserve SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-09 official TI viewer retry and exact-head validation

- Reopened official TI viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9`; it identifies SPRUIW9C and exposes 1,775 extracted lines. Chapter 16 remains TOC-only, lines 706–789.
- `Table 16-35` search returned no matching text. `Figure 16-12` and `Figure 16-18` searches resolved only to TOC context. Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED.
- No new official asset URL or GUID surfaced. No guessed URL/GUID, unofficial source, or other MCU family used. TRM OPEN / NOT SIGNED OFF.
- Exact starting HEAD `be91c2ea1fe4f1cf4bc8693dbe03559c858b7e0e`: Push run `48255412065` and pull_request run `48255420863`, both completed success; 9/9 jobs each, Jobs endpoint inspected once each. Combined status had zero contexts. Results apply only to that SHA.
- ADC settings unchanged: IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-10 live retrieval addendum — official PDF located, content still blocked

- Located TI-hosted official PDF: [SPRUIW9C Rev.C — TMS320F28003x Real-Time Microcontrollers Technical Reference Manual](https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794210538823), revised March 2024. This is the exact F28003x family TRM, not a neighboring family (TI PDF refs: `turn167952search0`, `turn334752view0`, `turn118394view0`). Official HTML viewer continues to list TMS320F280039C in its device coverage.
- PDF TOC confirms Chapter 16 starts at p.1849; Section 16.1 p.1850; 16.2 p.1853; 16.3 p.1856; 16.4 p.1859; 16.5 p.1861; 16.6 p.1864; 16.7 p.1866; 16.8 p.1868 (TI ref `turn402854search0`).
- Figure pagination: Figure 16-12 p.1876; 16-13 p.1877; 16-14 p.1878; 16-15 p.1879; 16-16 and 16-17 p.1880; 16-18 p.1881 (refs `turn254094view2`, `turn254094view3`).
- Table pagination: Table 16-35 ADCCTL1 p.1916 through Table 16-69 ADCEVTSEL p.1988. Intervening table register titles/pages appear in the PDF contents list (refs `turn254094view1`, `turn604757view2`).
- Important limitation: available PDF text extraction only exposes the early part of the document, through printed page ~200. The requested pages 1849–1988 could not be opened or screenshotted through the available route. Thus actual Chapter 16 prose, Figure artwork and Table field/access/reset/description rows remain **NOT RETRIEVED**. This is pagination discovery only, not technical sign-off.
- A search surfaced content from unrelated MCU-family documents; those results were explicitly rejected and are not used. No datasheet or other-family TRM is substituted. No guessed URLs/GUIDs.
- Disposition remains **TRM OPEN / NOT SIGNED OFF**. Continue only through a verifiable official TI route.


## Official PDF extraction breakthrough and hard boundary — 2026-12-10 session 43

- The official TI-hosted SPRUIW9C Rev.C PDF now opens as a parsed PDF reference. Its front matter identifies Literature Number SPRUIW9C, October 2021–Revised March 2024 (official PDF lines 0–8; web ref `turn293868view0`).
- This is an improvement over the previously available HTML viewer: the PDF TOC for Chapter 16 is visible. Chapter 16 section map is in official PDF lines 573–649 (web ref `turn221946view0`). The ADC chapter includes configurability, SOC principle/trigger/acquisition/input model/channel selection, conversion priority, burst mode, EOC/interrupt, PPB, OSDETECT, power-up, calibration, timing, additional information and registers.
- Figure titles and pagination for Figures 16-12–16-18 are verified from the official TOC (refs `turn860882view3`, `turn860882view4`): early/late interrupt timing; basic synchronous operation; multiple trigger sources; uneven SOC numbers; asynchronous trigger overflow; and synchronous non-overlapping conversions. Pages 1876–1881.
- Table names and pagination for Tables 16-35–16-69 are verified from the official TOC (ref `turn860882view2` lines 5278 onward; `turn547780search16`): ADCCTL1/2, burst and interrupt/SOC controls, ADCSOC0CTL–ADCSOC15CTL, and ADC event registers; pages 1916–1988.
- **Extraction limit:** PDF parsing returned 13,041 lines, but parsed body content ends at printed page 196 (section 3.16.3.9). The target Chapter 16 body (printed pages 1849–2026) is outside the extracted range. A screenshot request for the late PDF page range failed as inaccessible. Thus actual prose, figures' artwork and Table 16-35–16-69 field/access/reset/description rows are still **NOT RETRIEVED**.
- Do not misstate TOC evidence as content evidence. Do not infer any register setting, ADC configuration, figure timing edge, or field semantics from titles alone. Keep **TRM OPEN / NOT SIGNED OFF** until the requested pages themselves are readable and cross-checked.
- All results from other device families and community copies were rejected. Official TI only; no guessed URL/GUID.


## 2026-12-10 official TI PDF indexed TOC recheck — locator evidence only

- Queried TI's indexed official SPRUIW9C Rev.C PDF entries. The official indexed TOC confirms Chapter 16 ADC begins at printed p.1849 and lists sections 16.1–16.15. In particular, 16.3 SOC Principle of Operation is p.1856; 16.3.3 ADC Acquisition (Sample and Hold) Window and 16.3.4 ADC Input Models are p.1857; 16.12 ADC Timings begins p.1875; 16.13 Additional Information begins p.1878; 16.15 ADC Registers begins p.1891.
- Official indexed TOC confirms Figures 16-12–16-18 titles/pages: early interrupt timing p.1876; late interrupt timing p.1877; basic synchronous operation p.1878; multiple trigger sources p.1879; uneven SOC synchronous p.1880; asynchronous uneven SOC / trigger overflow p.1880; synchronous equivalent non-overlapping conversions p.1881.
- Official indexed TOC confirms Tables 16-35–16-69 register table names/pages: ADCCTL1 p.1916; ADCCTL2 p.1918; ADCBURSTCTL p.1919; ADCINTFLG p.1921; ADCINTFLGCLR p.1923; ADCINTOVF p.1924; ADCINTOVFCLR p.1925; ADCINTSEL1N2 p.1926; ADCINTSEL3N4 p.1928; ADCSOCPRICTL p.1930; ADCINTSOCSEL1 p.1932; ADCINTSOCSEL2 p.1934; ADCSOCFLG1 p.1936; ADCSOCFRC1 p.1940; ADCSOCOVF1 p.1945; ADCSOCOVFCLR1 p.1948; ADCSOC0CTL–ADCSOC15CTL pp.1951–1981; ADCEVTSTAT p.1983; ADCEVTCLR p.1986; ADCEVTSEL p.1988.
- Opened the official TI indexed PDF extraction: it has 10,116 lines but its extracted body still ends at printed p.200 / Chapter 3 §3.16.3.11. It does not reach Chapter 16 p.1849. The direct canonical PDF open still returns inaccessible/Internal Error in this session. The indexed snippets are TOC only.
- Therefore no Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows have been retrieved. All register semantics/configuration remain unverified. No other MCU family or unofficial source used.
- Disposition remains **TRM OPEN / NOT SIGNED OFF**. Keep IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; preserve SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-10 official PDF open and Chapter 16 retrieval boundary — session 47

- Search-mediated open of TI's official SPRUIW9C Rev.C PDF succeeded: source `turn280752view0` (TI domain, canonical PDF path with product referrer query). Parser reports 13,041 total lines. This supersedes the earlier statement that every open attempt was inaccessible; the initial direct canonical open failed, but the search result could be opened.
- The accessible extraction is still truncated before the requested ADC chapter: final extracted content reaches printed p.200 / Chapter 3 §3.16.3.11 (CLBCLKCTL). The extraction's last content lines are 13013–13039. It does not reach printed p.1849 / Chapter 16. A page-targeted direct open for p.1849 and screenshot request for page index 1848 both returned Internal Error / inaccessible.
- Re-verified official TOC from PDF lines 573–649 (source `turn586749view0`): Chapter 16 starts p.1849; SOC principle §16.3 p.1856; trigger/acquisition/input models §16.3.2–16.3.4 p.1857; ADC timings §16.12 p.1875; additional information §16.13 p.1878; simultaneous sampling §16.13.3 p.1883; ADC registers §16.15 p.1891.
- Corrected Figure 16-12–16-18 captions from the actual TI TOC lines 2520–2523 in `turn805707view2` and neighboring TOC entries: 16-12 ADC timings 12-bit early interrupt mode p.1876; 16-13 12-bit late interrupt mode p.1877; 16-14 basic synchronous operation p.1878; 16-15 synchronous operation with multiple trigger sources p.1879; 16-16 synchronous operation with uneven SOC numbers p.1880; 16-17 asynchronous operation with uneven SOC numbers — trigger overflow p.1880; 16-18 synchronous equivalent operation with non-overlapping conversions p.1881.
- Tables 16-35–16-69 remain TOC-confirmed locator metadata only, not field contents: lines 5278–5312 in `turn805707view1`.
- Actual Chapter 16 prose, actual artwork for Figures 16-12–16-18, and the field/access/reset/description rows of Tables 16-35–16-69 remain **NOT RETRIEVED**. The PDF parser's truncation boundary is before Chapter 16. No claims from other MCU families or unofficial mirrors are imported.
- Disposition remains **TRM OPEN / NOT SIGNED OFF**. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-10 — TI HTML viewer re-open and exact-content search (Session 64)

- Re-opened the exact official TI HTML viewer: https://www.ti.com/document-viewer/lit/html/SPRUIW9. The page identifies SPRUIW9C, October 2021–March 2024, and includes TMS320F280039C in the supported-device list (official TI viewer extraction, web ref `turn317547view0`, line 0).
- The same official viewer extraction has 1,775 lines. Chapter 16 appears only as navigation entries at lines 706–789: §16.3.3 ADC Acquisition (Sample and Hold) Window, §16.3.4 ADC Input Models, §16.12 ADC Timings, §16.13 Additional Information, and §16.15 ADC Registers (web ref `turn317547view0`). These are TOC entries, not section body text.
- Targeted exact-text find on the official viewer:
  - `ADCCTL1 Register Field Descriptions`: no matching text (web ref `turn153907view0`).
  - `ADCSOC0CTL Register Field Descriptions`: no matching text (web ref `turn153907view1`).
  - `Figure 16-12`: result only showed TOC surroundings, no artwork or caption/body (web ref `turn153907view2`).
- Official TI-domain PDF searches for ADCCTL1/ADCSOC0CTL field descriptions returned no matching SPRUIW9C Chapter 16 register rows. Search results from different TI MCU-family manuals and other non-target documents were rejected and not used. The official F28003x Driverlib API guide and F28003x datasheet are not substitutes for the requested TRM pages.
- No undocumented viewer GUID, section URL, asset path or query token was guessed. No other MCU family or unofficial source was used.
- **Evidence disposition:** official document identity/revision and Chapter 16 TOC metadata verified; actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.**
- Engineering state unchanged: IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; preserve SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-10 — Session 65 official PDF extraction retry

- Re-opened the canonical TI official PDF from TI's own search result: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` (web ref `turn742371view0`). Document identity is SPRUIW9C, revised March 2024; extracted PDF has 10,361 lines.
- This extraction exposes Chapter 16 TOC locator entries (including ADC acquisition, input models, ADC timings, and register table titles) at lines 577–588 and 2,420–2,477. Exact find results for `ADCCTL1 Register Field Descriptions` and `ADCSOC0CTL Register Field Descriptions` still land only on TOC rows (web refs `turn381340view0`, `turn381340view1`); Figure 16-12 find returns caption-index rows only (web ref `turn381340view2`).
- Opened the end of the extraction: it stops at printed page 200 / Chapter 3 §3.16.3.11 CLBCLKCTL (web ref `turn439371view0`, lines 10292–10360). It does not include Chapter 16 body pages.
- A direct PDF screenshot request for PDF page index 1875 returned Internal Error / inaccessible (web ref `turn420272view0`).
- Therefore actual Chapter 16 prose remains NOT RETRIEVED; Figures 16-12–16-18 artwork remains NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. TOC/caption metadata is locator evidence only, not technical evidence.
- No other MCU family, unofficial mirror, guessed GUID/URL, datasheet or Driverlib substitute used. No register semantics inferred. **TRM OPEN / NOT SIGNED OFF.**

## Session 70 — TI regional-host retry (2026-12-10)

- Re-opened the official TI regional PDF URL for the same document/revision: https://www.ti.com.cn/cn/lit/ug/spruiw9c/spruiw9c.pdf. TI parser reports SPRUIW9C, October 2021–Revised March 2024, but returns 10,116 extracted lines whose body remains before Chapter 16.
- Direct official TI regional PDF open with printed page 1916 anchor returned an access/internal error. The TI search result turn596829search1 exposes Table 16-35–16-69 names and page locators only; it does not expose the field rows.
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows were retrieved. This retry adds no technical ADC evidence and does not change the engineering disposition.
- Status remains TRM OPEN / NOT SIGNED OFF. No register semantics, reset values, access types, trigger selections, ACQPS values, or ADC timings inferred. Official TI sources only; no other MCU family or unofficial copy substituted.

## Session 71 — Official TI parser coverage and exact-head CI (2026-12-10)

- Primary official TI PDF opened successfully in the document parser: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (web ref turn435605view0), literature number SPRUIW9C, October 2021–Revised March 2024, 13,041 extracted lines.
- The end of the extracted content was inspected at parser line 12,880 (web ref turn509465view0). It reaches only printed page 200 / Chapter 3 §3.16.3.11 CLBCLKCTL; Chapter 16 printed pages 1849–2026 are outside the parser's extracted coverage.
- TOC-only evidence: Table 16-35 ADCCTL1 field descriptions at p.1916 and Table 16-51 ADCSOC0CTL field descriptions at p.1951 are listed in refs turn195175view0 / turn195175view3. Those references do not expose actual table rows.
- Direct official PDF open with printed page anchor #page=1916 failed (web ref turn446724view0).
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 register field/access/reset/description rows were retrieved. This is an extraction coverage limitation, not a technical conclusion.
- Status remains **TRM OPEN / NOT SIGNED OFF**. No register semantics, reset values, access types, trigger selections, ACQPS values, or ADC timings inferred. Official TI source only.
- Exact final repository SHA f47babadbf55ba4021f2a0b0ca522faaab6ffdc1 Push CI run 48482446666 and pull_request run 48482449732 are now completed SUCCESS, 9/9 jobs each. This supersedes Session 70's pending observation for that same SHA.


## Session 72 — Official TI PDF parser re-check (2026-12-10)

- Re-opened canonical official TI PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (web ref `turn911874view0`). Parser reported 13,287 total lines.
- Exact finds expose TOC/caption locators for Table 16-35–16-69 and Figures 16-12–16-18 (refs `turn299873view0`, `turn299873view1`, `turn299873view2`). They remain TOC metadata only; no target register-field rows or figure artwork were surfaced.
- A screenshot request for PDF page index 1918 failed with an inaccessible/internal error (ref `turn500507view0`). The larger line count is not evidence that printed pages 1849–2026 were extracted.
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows retrieved. No alternate MCU family, unofficial source, guessed URL/GUID, or inferred register setting used.
- **Disposition unchanged: TRM OPEN / NOT SIGNED OFF.** IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD; preserve SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## Session 73 — Official TI regional PDF index retry (2026-12-10)

- Opened TI's official regional-hosted SPRUIW9C Rev.C PDF through TI's search result: `https://www.ti.com.cn/cn/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=...` (web ref `turn990441view0`). Parser identifies TMS320F28003x Technical Reference Manual, literature SPRUIW9C, revised March 2024; extraction has 13,175 lines.
- Exact find for Table 16-35 returned only TOC rows at lines 5218–5252 (ref `turn210311view0`), including Table 16-35 ADCCTL1 p.1916 through Table 16-69 ADCEVTSEL p.1988. No table field rows were returned.
- Exact find for Figure 16-12 / Figure 16-18 returned only the figure index at lines 2504–2515 (refs `turn210311view2`, `turn210311view3`): 16-12 early-interrupt timing p.1876; 16-13 late-interrupt timing p.1877; 16-14 basic synchronous operation p.1878; 16-15 multiple trigger sources p.1879; 16-16 uneven SOC synchronous p.1880; 16-17 asynchronous uneven SOC / trigger overflow p.1880; 16-18 synchronous non-overlapping conversions p.1881. Artwork not retrieved.
- Exact search for a purported ADCCTL1 register section matched an unrelated Chapter 3 §3.16.3.1 CLKCFGLOCK1 location, not Chapter 16 (ref `turn210311view1`). Do not interpret that as ADC evidence.
- Direct official regional PDF open at #page=1916 failed (ref `turn891959view0`); screenshot of PDF page index 1915 also failed (ref `turn319851view0`). Parser extraction remains incomplete despite the larger line count; Chapter 16 body is not present.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.** No register semantics, reset/access values, trigger sources, ACQPS or ADC timing inferred. No other MCU family or unofficial source used.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.**


## Session 74 — Canonical TI PDF TOC and exact-head CI refresh (2026-12-10)

- Canonical TI result for SPRUIW9C Rev.C (web ref `turn704074search24`) exposes Figure 16-12–16-18 captions and page locators: early interrupt p.1876; late interrupt p.1877; basic synchronous operation p.1878; multiple trigger sources p.1879; uneven SOC synchronous and asynchronous trigger-overflow p.1880; synchronous non-overlapping conversions p.1881. Captions only; artwork not retrieved.
- Canonical TI result `turn704074search25` exposes Table 16-35–16-69 names and page locators. It identifies ADCCTL1 at p.1916, ADCCTL2 p.1918, ADCBURSTCTL p.1919, interrupt/SOC control tables through ADCEVTSEL p.1988; this is TOC content only, not actual register field rows.
- Canonical parser ref `turn139139view0` reports 13,287 lines, beginning with the Table of Contents. Exact finds `turn643415view0`, `turn643415view2`, `turn643415view3` surfaced TOC entries only. Direct page-1916 open failed (`turn629885view0`). Actual Chapter 16 prose, figures, and register field/access/reset/description rows remain NOT RETRIEVED.
- **TRM OPEN / NOT SIGNED OFF.** Do not infer register semantics, reset/access values, trigger sources, ACQPS or timing. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Exact live SHA `45f857c257e85480a5ff5b1d4d703c7f91620133`: Push run `48486562302` pending; its one Jobs inspection returned zero jobs. pull_request run `48486569486` in_progress; one Jobs inspection returned 9 jobs, 7 completed SUCCESS and `scaffold` + `resistive-zero-event-mna-compare` in_progress. No polling.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## Session 75 — Exact-head CI and official TI PDF extraction boundary (2026-12-10)

- Final exact PR #3 HEAD `3c4ae9e77d7ac30faa07dcc06b955be87d52b41e`; main `670d1aefef45288d979c5098a2c32565781b1bde`. PR #3 comparison: 2,186 ahead / 4 behind, 268 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4: 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`. Both remain Open/Draft/Unmerged.
- Exact-head Push run `48487007887`: completed SUCCESS; one Jobs snapshot 9/9 SUCCESS. Exact-head pull_request run `48487014309`: completed SUCCESS; one Jobs snapshot 9/9 SUCCESS. Both target the same exact SHA. No polling.
- Official TI PDF parser `turn368880view0` returns 13,454 lines, but extracted text reaches only printed page 200 / Chapter 3. Exact find `turn810620view0` and `turn810620view3` returns ADC section TOC locators only; `turn810620view1` returns Chapter 16 table TOC locators only. Official TI search refs `turn417190search12` and `turn297368search0` add Chapter 16 section TOC titles; `turn417190search14` / `turn175350search2` table locators; `turn297368search2` / `turn175350search1` figure captions and register figure index. Direct page open `turn997692view0` and PDF screenshot index 1850 `turn290834view0` failed.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 register field/access/reset/description rows remain NOT RETRIEVED. Do not treat increased parser line count or TOC data as source content. **TRM OPEN / NOT SIGNED OFF.**
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.**


## Session 76 — Exact parser endpoint and target-content retrieval retry (2026-12-10)

- Canonical TI official PDF result `turn262864view0`: SPRUIW9C Rev.C, parser total 13,041 lines. Open at parser line 13,000 (`turn468990view0`) reaches printed page 200 / Chapter 3 §3.16.3.11 CLBCLKCTL and ends at printed page 200; target Chapter 16 pages 1849–2026 are not in extracted content.
- Exact find `turn518469view1` identifies Chapter 16 only in TOC lines 573–578. Exact find `turn518469view0` finds Table 16-35 ADCCTL1 only in TOC lines 5276–5281. Exact find `turn518469view2` finds ADCSOC0CTL figure-index entries only. TI search results `turn617551search12/13`, `turn954432search0/1` provide TOC metadata only. Targeted TI-domain searches for ADCSOC0CTL fields, ADCCTL1 fields, and Figure 16-12 returned no target content; unrelated MCU families were excluded.
- Direct official PDF page opens at #page=1916 and #page=1876 failed (`turn185643view0/1`). No target Chapter 16 prose, Figure 16-12–16-18 artwork, or Table 16-35–16-69 field/access/reset/description rows retrieved. **TRM OPEN / NOT SIGNED OFF.**
- Exact-head SHA `4b1d9532fca6da90fdb82576da1dea2992b22358`: Push `48488080874` and pull_request `48488086810` both in_progress at initial lookup; each Jobs endpoint inspected once, 9 jobs each, 6 success / 3 in_progress. No polling.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.**


## Session 77 — live refs, exact-head CI and TI-only retry (2026-12-10)

- Refreshed all 11 repository refs using GitHub branch search for names and commit resolution for exact heads. PR #3 branch `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`; other ten refs retain the exact SHAs in the Session 76 snapshot; main remains `670d1aefef45288d979c5098a2c32565781b1bde`.
- PR #3 remains Open/Draft/Unmerged, head `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`, 2,196 ahead / 4 behind, 272 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 5 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48488601433` and pull_request run `48488608097` both target PR #3 SHA `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`. Each Jobs endpoint was inspected once: 8/9 jobs success; `resistive-zero-event-mna-compare` remains in_progress in both. Do not poll; no full-run success is claimed. Successful jobs include scaffold, KiCad, PWR-01/PWR-02 model validation, Qrr, RK4, Lian, resistive zero-event probe and post-Qrr slice.
- Fresh exact-head re-fetch of the 17 active files confirmed the Session 76 Blob SHAs unchanged at this SHA. Session 77 documentation changes will produce a new head; re-fetch those changed files at the resulting head before closeout.
- Official TI-only retry: official search result `turn255910search0` exposes the SPRUIW9C Rev.C Table 16-35–16-69 names/page locators only; `turn255910search3` exposes Chapter 16 section TOC entries; `turn255910search5` exposes Figure 16-12–16-18 captions/page locators only. These are index/TOC metadata, not body text, register rows, or figure artwork. Direct official TI PDF open at printed page 1916 failed (`turn277122view0`). An unrelated F280015x and F28004x result was excluded. No register semantics inferred.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.**
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.** No merge, rebase, force-push, branch deletion, local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## Session 78 — refreshed official TI parser and exact-head CI (2026-12-10)

- Live HEAD at session start: `bf1e134e64247cb1fed94e4feb0f29d06e1cc2c1`; main `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs re-resolved; PR #3 remains Open/Draft/Unmerged, 2,200 ahead / 4 behind, 274 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48489152561` and pull_request run `48489160558` target `bf1e134e64247cb1fed94e4feb0f29d06e1cc2c1`. Each Jobs endpoint inspected once. Push: 6 completed success, 3 in_progress (`resistive-zero-event-probe`, `scaffold`, `resistive-zero-event-mna-compare`). pull_request: 5 completed success, 4 in_progress (`resistive-zero-event-probe`, `post-qrr-test-slice`, `resistive-zero-event-mna-compare`, `scaffold`). KiCad, Lian, PWR model, Qrr, RK4 and post-Qrr jobs that completed are successful where surfaced. No polling; workflow completion not established.
- Fresh exact-head re-fetch of all 17 active docs confirmed Session 77 Blob SHAs unchanged before this session's edits.
- Official TI parser refresh `turn539578view0` now exposes 13,172 lines, but opens at lines 11,500–12,500 (`turn685338view0/1/2`) still show Chapter 3 / printed pages 168–190; parser extraction does not reach Chapter 16 printed pages 1849–2026. Exact find `turn458435view0` shows Chapter 16 TOC only; `turn458435view1` lists Table 16-35–16-69 TOC page locators only; `turn458435view2` lists Figure 16-12 onward caption/index only. Official TI searches `turn690934search0/1/2/3/4` also return TOC/index material only. Direct PDF page opens for 1853, 1916 and 1876 failed (`turn539578view1/2/3`); direct container download failed. Searches that surfaced older F2803x or other device-family content were excluded.
- Therefore no actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows retrieved. **TRM OPEN / NOT SIGNED OFF.** No register semantics inferred and no non-target MCU source substituted.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge, rebase, force-push or branch deletion.
undefined

## 2026-12-10 Session 80 — live-state and official TI HTML-route recheck

- Refreshed all 11 refs, PR #3/#4, `main`, and 19 active documents. PR #3 HEAD remained `97972cd60731ee428ec86189d76d160cdbdbd34f`; `main` remained `670d1aefef45288d979c5098a2c32565781b1bde`. PR #3 remains Open/Draft/Unmerged at 2,208 ahead / 4 behind, 278 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged at 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head CI run-list recheck for SHA `97972cd60731ee428ec86189d76d160cdbdbd34f`: Push run `48490739008` completed success; pull_request run `48490745776` completed success. Each Jobs endpoint had already received its one permitted inspection during Session 79 while queued/empty; no second Jobs inspection or polling was performed. The completed run-list conclusion now establishes both workflow runs succeeded; detailed job-level breakdown is not refreshed.
- Reopened official TI product page `https://www.ti.com/product/TMS320F280039C` (`turn812677view0`, lines 285–293). It explicitly lists SPRUIW9C Rev.C as the TMS320F28003x Technical Reference Manual, dated 2024-03-28, with PDF and HTML format options. The page extraction exposes no direct HTML chapter URL or page-specific identifier. Canonical PDF open `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` again failed (`turn636267view0`). Do not invent a document-viewer GUID, page asset URL or split endpoint.
- The newly re-opened TI product page adds confirmation that an HTML format is listed, but does not deliver Chapter 16 body content. Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF**. No other MCU family or unofficial source substituted; no register semantics inferred.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge, rebase, force-push or branch deletion.


## 2026-12-10 — Session 81 official PDF parser breakthrough and extraction boundary

- Re-opened the exact official TI SPRUIW9C Rev.C PDF through a TI-hosted indexed PDF URL. The opened source is `turn946359view0` and identifies the document number SPRUIW9C and revision “OCTOBER 2021 – REVISED MARCH 2024” at PDF lines 0–8. This is the correct F28003x manual, not another MCU family.
- The current PDF parser exposes 13,454 extracted lines, but its readable body reaches only printed page 191 / Chapter 3. Opening around parser line 12,800 (`turn628471view3`) still shows Chapter 3 printed page 191. The target ADC chapter is outside the accessible extracted body; direct `#page=1916` open and screenshots at PDF indices 1875, 1876 and 1915 failed. Direct container PDF downloads also failed.
- The official PDF’s own TOC is now verifiably indexed: Chapter 16 ADC begins at printed page 1849 and §16.1 at page 1850 (`turn324048view2`). Figures 16-12–16-18 are listed at printed pages 1876–1881 (`turn324048view1`). Tables 16-35–16-69 are listed by exact register/table name and printed page, from ADCCTL1 p.1916 through ADCEVTSEL p.1988 (`turn324048view0`). These are TOC/index locators only, not the actual figure artwork or register field rows.
- This updates the earlier “canonical PDF open failed” observation: the official PDF is now reachable by the web document parser, but the parser’s page-coverage boundary still excludes the required Chapter 16 pages. No actual Chapter 16 prose, Figure 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows have been retrieved. **TRM OPEN / NOT SIGNED OFF** remains unchanged.
- No guessed endpoint/GUID, unofficial source, alternate MCU family or inferred register semantics used. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Evidence refs for the next reviewer: `turn946359view0` (official document identity/revision and parser coverage), `turn324048view2` (Chapter 16 TOC), `turn324048view1` (Figures 16-12–16-18 TOC), `turn324048view0` (Tables 16-35–16-69 TOC), and `turn628471view3` (parser still in Chapter 3 at printed p.191).

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-10 — Session 82 additional official TI parser/index attempt

- Revisited the official TI product documentation entry. The product page still identifies the exact TMS320F28003x Technical Reference Manual Rev.C, with PDF and HTML format options and date 2024-03-28 (`turn993340view0`, lines 276–284). The page extraction does not expose a verified chapter-specific HTML URL or page identifier.
- Search indexing returned another official TI-hosted PDF result `turn862301search12`; opening it produced `turn423354view0`, a 13,148-line extraction. It identifies SPRUIW9C, revised March 2024, but the extracted material is still the manual's front matter and table of contents, not the actual ADC chapter pages. A targeted find/open around the ADC index (`turn775271view0`, `turn235521view0`) exposes TOC locators only: Chapter 16 Table 16-35 ADCCTL1 p.1916 through Table 16-69 ADCEVTSEL p.1988. The same official index lists Figures 16-12–16-18 in the prior TOC evidence; the new search result `turn165420search2` additionally exposes their captions and page locators, not the figure artwork.
- Opening the same TI PDF URL with the target page fragment `#page=1916` failed (`turn491002view0`). The official parser therefore remains unable to provide the Chapter 16 page body despite a longer TOC extraction. The PDF's availability in search indexing must not be confused with retrieval of the referenced page content.
- A search result from Scribd appeared but was intentionally excluded; no unofficial source was used. A separate official F28003x datasheet search result (`turn862301search14`) contains a high-level ADC feature summary only and is not the requested TRM Chapter 16 evidence, so it is not substituted for the TRM.
- **No change to technical sign-off:** actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.** Do not infer ADC register semantics. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- New evidence refs: `turn993340view0` (official TI product documentation list); `turn423354view0` (official TI-hosted SPRUIW9C PDF extraction, 13,148 lines, TOC); `turn235521view0` (official TOC table locators); `turn775271view0` (target table find); `turn165420search2` (official TI Japanese-hosted TOC captions/page locators); `turn491002view0` (target page fragment failed).

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-10 — Session 83 live-head refresh and official TI search retry

- Live PR #3 HEAD at Session 83 start: `270bb12f6bdfb7335ecd0a173437b10c7b20dd7a`; `main` `670d1aefef45288d979c5098a2c32565781b1bde`. The prior prompt's `42341bd68a317c292d6fa8d03393c0830c17fef4` was stale and was not treated as current.
- PR #3 remained Open/Draft/Unmerged: 2,226 ahead / 4 behind, 284 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remained Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48495829219` and pull_request run `48495836289` both completed success on `270bb12f6bdfb7335ecd0a173437b10c7b20dd7a`; each one-time Jobs inspection showed 9/9 jobs successful. No polling.
- TI product page `turn878147view0` lines 276–284 again lists the exact SPRUIW9C Rev.C manual and PDF/HTML formats, but does not expose a verified chapter-specific HTML route or identifier.
- Official TI search refs `turn465849search24/25` expose Chapter 16 TOC only; `turn465849search26` and `turn391140search0` expose register-table names/page locators only; `turn373795search0` exposes figure captions/page locators only. Official Driverlib ADC API page `turn465849search0` is collateral, not a substitute for the requested TRM.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.** No guessed route, unofficial source, other MCU family, or inferred register semantics used.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Session record: `memory/SESSION_2026-12-10_LIVE_REFRESH_83.md`. Detailed all-ref and 19-file Blob inventory is in that record.

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-10 — Session 84 official TI Chapter 16 extraction investigation

- Live PR #3 starting SHA: `367c2d89228547d6265bfa8f9c5773f17ac158fe`; `main` `670d1aefef45288d979c5098a2c32565781b1bde`.
- Official TI product page opened as `turn125936view0`; lines 276–284 list the exact SPRUIW9C Rev.C PDF and HTML formats and date 2024-03-28.
- Official TI PDF opened as `turn666889view0`; its extracted text view has 13,268 lines but the readable document portion reaches only printed page 164 (Chapter 3 register material). Chapter 16 pages 1849–2026 are not present in that extracted span. PDF page 1916 open and page-index 1915 screenshot attempts failed (`turn665686view0`, `turn279710view0`).
- The opened TOC `turn340886view0` lines 588–670 identifies Chapter 16 sections/page locators only. Search result `turn833923search15` identifies some Table 16-35–16-69 names and page locators but not their field/access/reset/description rows. Search result `turn886826search6` identifies Figure 16-12–16-18 captions/page locators but not original artwork.
- Product page offers an HTML format, but no verified chapter-specific HTML route or document-viewer identifier has been found. Do not guess a route or GUID. TI Driverlib API `turn833923search3`, device datasheet `turn224595search11`, other MCU family TRMs, and unofficial hosting are not substitutes for the requested Chapter 16 evidence.
- **Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.** No register semantics inferred.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Session 84 record: `memory/SESSION_2026-12-10_LIVE_REFRESH_84.md`.

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-10 — verified TI HTML document-viewer route (content still incomplete)

- Opened the official TMS320F280039 product page: https://www.ti.com/product/TMS320F280039. Its Technical documentation table identifies the exact *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (Rev. C)* as a User guide dated 2024-03-28 and exposes an HTML link (web evidence: turn102639view0, lines 276–284).
- Followed the actual HTML link (link 42) rather than guessing a document slug. The verified official route is https://www.ti.com/document-viewer/lit/html/SPRUIW9 (web evidence: turn525292view0). The viewer identifies SPRUIW9C, October 2021–March 2024, and the F28003x device family.
- The HTML text extraction exposes the Chapter 16 table of contents, including sections 16.1–16.15 and page locators 1849 onward (turn942992view0, lines 706–789; also turn461021view0, lines 745–789). It does not expose actual Chapter 16 body text, figure artwork, or register tables in the retrieved text. Find for “Table 16-35” returned no matching text (turn461021view2); “Figure 16-12” only surfaced the TOC context (turn461021view3).
- This is a real improvement in source-route discovery, but it is not delivery of the required content. Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 complete field/access/reset/description rows remain **NOT RETRIEVED**. **TRM OPEN / NOT SIGNED OFF.** Do not infer register semantics or substitute Driverlib/datasheet content.
- Next retrieval attempt: use only the verified TI viewer and its actual document navigation/resources to obtain chapter-specific body content; do not fabricate query parameters, GUIDs, or alternate endpoints. Keep all ADC candidates and safety holds unchanged.
