# TI SPRUIW9C Rev.C Chapter 16 retrieval status

**Status: OPEN / NOT SIGNED OFF — source content not yet retrieved.**

## Authoritative document identity

- Publisher: Texas Instruments.
- Document: TMS320F28003x Real-Time Microcontrollers Technical Reference Manual.
- Literature number: SPRUIW9C.
- Revision: Rev. C, revised March 2024.
- Official product page: https://www.ti.com/product/TMS320F280039
- Official PDF surfaced by TI documentation search: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- TI's product page lists the manual as a User guide and lists PDF and HTML formats in the technical-documentation table (March 28, 2024). The parsed page does not expose the actual HTML anchor/href. Do not synthesize or guess a document-viewer URL or GUID.

## Retrieval attempts and evidence

1. Opened the official TI product page. Its rendered technical-documentation listing identifies the Rev.C TRM and displays PDF / HTML format availability. The actual HTML link target is not present in the extracted page content, so the HTML route remains **NOT LOCATED**.
2. TI's official PDF URL was returned by TI-document search. Opening the search result yields an indexed PDF document with 13,041 extracted lines, but the available extraction stops around printed page 181 (Chapter 3/System Control and Interrupts). It does not contain Chapter 16 body pages. Direct open of the PDF URL/page fragments failed in the web retrieval tool.
3. TI-indexed PDF search output exposes only Chapter 16 table-of-contents entries and page locators. It confirms Chapter 16 begins at printed page 1849, §16.1 at 1850, and Table 16-35 through Table 16-69 at printed pages 1916–1988. These are locators, not actual field content.
4. Figure 16-12 through Figure 16-18 captions appear in TOC/index snippets only. No actual artwork or underlying timing labels were retrieved.
5. Searches for exact table names and register field descriptions did not return actual rows from the target SPRUIW9C Rev.C manual.

## Required evidence still missing

- Actual TI HTML document href/route, obtained from a TI-provided link or document metadata (not guessed).
- Chapter 16 narrative: §§16.1–16.13 and relevant subsection content.
- Actual artwork for Figures 16-12–16-18.
- Actual Table 16-35 through Table 16-69 rows, including bit ranges, field names, access types, reset values and descriptions.
- Source page / table / figure traceability for each captured fact.

Until all required content is retrieved and checked against the correct revision, do not claim ADC configuration, timing, register access/reset values, or sign-off.

## AEL-002 preservation constraints

- IA=A0, IB=B0, IC=C0, VBUS=A1 remain **candidate-only** channel assignments.
- Every other ADC configuration/timing item remains TBD.
- SPRSP61C Rev.C Figure 6-45 preconditions remain separately tracked; do not infer or substitute ADC settings from that datasheet figure.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- Do not transfer content from another C2000 MCU family, another TRM revision, third-party mirrors, forum posts, or search snippets into official TI evidence.
- NO-CHARGE / NO STACK / NO POWER. No local device access, external contact, board assembly, PCB routing, energization, motor drive, flashing, HIL, or hardware testing.

## Next retrieval route

Continue only through TI-origin links or metadata. First obtain the HTML href from the official product-page document controls or a TI document-detail endpoint that explicitly returns it. If that is not exposed to the available retrieval tools, record the access limitation and continue using the official PDF only if a complete source-backed page extraction becomes available. Do not treat TOC snippets or page locators as a substitute for Chapter 16 content.


## Session 94 retrieval retry — 2026-12-11

### Newly confirmed official TI evidence

- The official TI product page is accessible at https://www.ti.com/product/TMS320F280039. Its document listing names the exact Rev.C TMS320F28003x TRM as a user guide, but the extracted HTML page lists only the document title and does not expose a clickable PDF/HTML anchor target (official product-page extraction, lines 15–18). A TI search-indexed rendering of the same product page explicitly lists both PDF and HTML format options for the Rev.C TRM, dated March 28, 2024. This confirms format availability, not the HTML URL.
- The official PDF was opened as a TI-hosted PDF result: https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ts=1781643365273. Its extracted text is 13,456 lines and includes the front matter / table of contents plus Chapter 3 body. The extracted content does not include Chapter 16 narrative or register rows.
- Official PDF TOC extraction confirms Chapter 16 begins on printed page 1849 and §16.1 on 1850. TOC locators confirm Figure 16-12 to Figure 16-18 at printed pages 1876–1881, and Tables 16-35 to 16-69 at pages 1916–1988. These remain only locators/captions.
- The table-of-contents entries identify Table 16-35 as ADCCTL1 Register Field Descriptions (p.1916), Table 16-36 as ADCCTL2 (p.1918), and Table 16-51 as ADCSOC0CTL (p.1951); no actual table rows were returned.
- Search operations on the opened PDF for “The ADC module”, “The ADC has”, “ADC clock”, “ADCSOC0CTL” and “Sample and Hold” returned only TOC/index material, not Chapter 16 body text.
- Screenshot attempts for PDF page indices 1875 and 1915 failed because the PDF URL was not accessible to the screenshot tool. No artwork or table images were obtained.
- Searches for an explicit TI HTML URL or the literal document ID under TI HTML routes returned no confirmed HTML route. No URL or GUID was synthesized.

### Retrieval status unchanged

Actual Chapter 16 narrative, Figures 16-12–16-18 artwork, and Table 16-35–16-69 field rows remain **NOT RETRIEVED**. TRM remains **OPEN / NOT SIGNED OFF**. The candidate-only IA=A0, IB=B0, IC=C0, VBUS=A1 mapping and all TBD / blocked constraints above remain unchanged.


## Session 97 retrieval retry — 2026-12-11

### Official TI page and PDF index observations

- Re-opened the TI product page https://www.ti.com/product/TMS320F280039. Its technical-documentation table identifies the TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (Rev. C) as a User guide and lists both PDF and HTML format options, dated March 28, 2024 (TI product page, extracted lines 284–292; web source `turn711399view1`). The extracted page still does not expose the HTML anchor target. The HTML href therefore remains NOT LOCATED; no viewer route or GUID was guessed.
- The TI-hosted PDF URL is an actual official href: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Direct open of this URL and direct page-fragment access remain inaccessible in the retrieval tool.
- A TI-indexed PDF extraction was opened. One indexed rendering exposes 10,361 lines and another exposes 13,041 lines, but their accessible body text ends in earlier chapters / table-of-contents material; searching for `16.1 Introduction` and `ADCCTL1 Register Field Descriptions` in those opened extracts locates only TOC entries, not Chapter 16 prose or field rows (TI PDF sources `turn690931view0`, `turn690931view1`, find results `turn805226view0`, `turn805226view1`, `turn805226view2`).
- TI PDF search-index output reconfirms the Chapter 16 TOC locator and figure captions, including Figures 16-12–16-18, but does not return their artwork or the actual register-table contents (TI PDF search result `turn574482search0`). A targeted search for the ADCCTL1 table and timing terminology did not surface relevant SPRUIW9C Rev.C field rows. Results from unrelated MCU families or older revisions are excluded.
- The official product-page crawl and TI PDF index are evidence of document identity, format availability, and TOC locators only. They are not evidence for ADC register settings, field values, timing, or sign-off.

### Status unchanged

- Actual SPRUIW9C Rev.C Chapter 16 narrative, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field rows remain NOT RETRIEVED.
- TRM remains OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. Every other ADC configuration/timing item remains TBD.
- SPRSP61C Rev.C Figure 6-45 preconditions remain separate evidence. OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- Do not import unrelated MCU/revision material or infer ADC fields, reset/access values, trigger selections, ACQPS or timing.


## Session 106 retrieval retry — 2026-12-11

### Verified TI HTML route and current extraction boundary

- Re-opened the TI-hosted HTML document at the previously verified route: https://www.ti.com/document-viewer/lit/html/SPRUIW9. The live page identifies SPRUIW9C, October 2021–March 2024, and lists the TMS320F28003x family including TMS320F280039C (web evidence: turn578520view0, lines 0–1).
- The current HTML extraction is now directly accessible and exposes the complete Chapter 16 table of contents at lines 706–789 (web evidence: turn132897view0). It explicitly enumerates §16.1–§16.15, including voltage reference, SOC operation, acquisition window, input models, channel selection, conversion priority, EOC/interrupt behavior, PPB, OSDETECT, power-up, calibration, timing, synchronous operation and ADC register sections.
- The same live HTML extraction does not contain actual register table content: find for "ADCCTL1 Register Field Descriptions" returned no match (turn132897view1); find for "Table 16-35" returned no match (turn132897view2).
- Official PDF index continues to provide only TOC locators: Figures 16-12–16-18 at printed pages 1876–1881 (turn549114view1); Tables 16-35–16-69 at printed pages 1916–1988, including Table 16-35 ADCCTL1 p.1916 and Table 16-69 ADCEVTSEL p.1988 (turn549114view0). The PDF parser extraction accessible in this run is still only front matter/TOC and does not expose those target pages.
- This confirms the official HTML route is reachable and its Chapter 16 TOC is readable, but does not deliver body paragraphs, actual figure artwork, or register field rows. Do not downgrade the blocker based on navigation metadata.

### Disposition unchanged

- Actual Chapter 16 narrative body: NOT RETRIEVED.
- Figures 16-12–16-18 artwork: NOT RETRIEVED.
- Tables 16-35–16-69 bit/field/access/reset/description rows: NOT RETRIEVED.
- TRM: OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD.
- SPRSP61C Rev.C Figure 6-45 preconditions remain separate evidence; OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.
- No other MCU family, unofficial source, guessed endpoint/GUID, or inferred register semantics used.


## Session 107 retrieval retry — 2026-12-11

### Additional official TI evidence and extraction boundary

- Re-opened the official TI HTML route https://www.ti.com/document-viewer/lit/html/SPRUIW9. It identifies SPRUIW9C (October 2021–March 2024) and lists the F28003x family including TMS320F280039C. The current extraction exposes the Chapter 16 table of contents (sections 16.1–16.15, including SOC operation, trigger/acquisition, conversion priority, interrupt behavior, PPB, OSDETECT, calibration, timing, synchronous operation and register sections), but no chapter body.
- Live HTML searches for "ADCCTL1 Register Field Descriptions" and "Table 16-35" returned no match. This route is verified as reachable, but the currently exposed content remains navigation/TOC only.
- Re-opened the official TI-hosted SPRUIW9C PDF from TI's indexed search result: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. The extracted PDF identifies SPRUIW9C Rev.C, revised March 2024. Its current parsed text has 10,361 lines, but the extracted body stops in Chapter 3 / printed page 198; Chapter 16 appears only in TOC locators. Searches locate Table 16-35 as ADCCTL1 Register Field Descriptions at printed p.1916 and Figure 16-12 as the 12-bit early-interrupt timing figure at printed p.1876, but do not return their content or artwork.
- The official TI search result's TOC enumerates Tables 16-35–16-69 and their page locators (pp.1916–1988); that is navigation evidence only, not register semantics. The separate HTML TOC also exposes section titles and locators. Neither extraction contains the requested ADC body, figures, or field rows.
- Sources checked this session: TI HTML route (web evidence turn329413view0; Chapter 16 TOC turn576971view0; negative body searches turn576971view1 and turn576971view2); TI-hosted PDF identity/extraction turn787891view0; table locator turn194921view1; figure locator turn194921view2; Chapter 16 start locator turn402687view3. The PDF find result for the ADCCTL1 register body did not surface Chapter 16 content (turn402687view0).

### Disposition unchanged

- Actual Chapter 16 narrative body: NOT RETRIEVED.
- Figures 16-12–16-18 artwork: NOT RETRIEVED.
- Tables 16-35–16-69 actual bit/field/access/reset/description rows: NOT RETRIEVED.
- TRM remains OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; every other ADC configuration/timing item remains TBD.
- No register semantics inferred; no other MCU family/revision or unofficial source used; no guessed endpoint/GUID used.


## Session 108 — separate SPRSP61C Rev.C ADC evidence (not a TRM substitute)

### Source identity and scope

- Reopened the official TI-hosted TMS320F28003x datasheet PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf.
- Source identity: SPRSP61C Rev.C, October 2021–December 2023; document device list explicitly includes TMS320F280039C. The datasheet's family scope includes multiple F28003x variants; only facts explicitly relevant to the F280039C family/package are retained here.
- Official product page identifies F280039C as an active device and lists its datasheet and the SPRUIW9C Rev.C TRM separately (turn355276search0). Datasheet PDF evidence: turn943875view0 / turn915190view0.

### Confirmed datasheet-level ADC facts

- Printed p.124, §6.13.3: the ADC is 12-bit SAR; each ADC module has one sample-and-hold circuit; the ADC wrapper is SOC-based; there are 16 configurable SOCs and 16 individually addressable result registers per ADC; single-ended input mode; external reference via VREFHI/VREFLO or selectable internal 2.5-V / 3.3-V reference; multiple trigger source classes; and four PPBs per ADC. These are datasheet-level architecture/features, not a register programming recipe (turn915190view0).
- Printed pp.125–126, Figure 6-42 / Table 6-12: ADC clock is configured per module; trigger, converted channel and acquisition-window duration are per SOC; EOC location and burst mode are per module. TI warns that writing module-scoped values differently across ADC modules could cause asynchronous operation. This is a design-review warning only; it does not establish AEL's required clock/SOC/acquisition values (turn915190view0).
- Printed p.126, §6.13.3.1.1: the single-ended input is sampled at ADCINx and referenced to VREFLO. This is an architectural statement; it does not authorize grounding or analog-front-end topology changes in AEL schematics (turn915190view0).
- Printed p.132, Figure 6-45: the depicted two-SOC timing example assumes SOC0 and SOC1 use the same trigger; no other SOC is converting or pending at trigger time; round-robin arbitration causes SOC0 to convert first; and ADCINTSEL sets an ADCINT flag at SOC0 EOC (CPU interrupt propagation additionally depends on PIE configuration). These assumptions are mandatory context whenever the figure is cited; do not treat it as a general timing guarantee (turn744282view2).
- Printed pp.121–123, Table 6-10 / Table 6-11 provide package-specific analog pin/channel availability and analog signal definitions. They are a separate pinout source, not evidence that any particular AEL signal assignment or ADC SOC setup is approved (turn915190view0).

### Explicit separation from SPRUIW9C Chapter 16

- This datasheet evidence improves the device-family architectural and Figure 6-45 precondition record only. It does not fill the missing SPRUIW9C Rev.C Chapter 16 narrative, Figures 16-12–16-18, or Tables 16-35–16-69.
- TRM remains OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC channel/SOC/trigger/acquisition/clock/interrupt/timing configuration remains TBD.
- No register bitfields, reset values, access modes, ADC timing numeric values, firmware configuration or pin assignments were inferred or changed. No other MCU family/revision or unofficial source was used.


## Session 110 — targeted official TI PDF and HTML retry (2026-12-11)

### New retrieval observations

- Targeted official TI search for the exact SPRUIW9C Rev.C register-table title again returned the PDF table-of-contents index. The returned rows identify Table 16-35 ADCCTL1 at printed p.1916 through Table 16-69 ADCEVTSEL at p.1988, but they are table names and page locators only (web result turn867261search0).
- A direct open of the official TI PDF with the printed p.1916 page fragment returned inaccessible/Internal Error (turn202866view0). No table rows, field bit positions, access types, reset values or descriptions were returned.
- The official TI HTML route remains verified as a reachable navigation page with Chapter 16 TOC, but targeted body terms are not exposed in the current extraction. No new official section GUID or direct content route was observed.
- A search result for an unrelated F2837xD manual exposes ADC field rows, but it is a different MCU family/revision and is explicitly excluded. No data from that source was imported.

### Disposition unchanged

- Chapter 16 narrative body: NOT RETRIEVED.
- Figures 16-12–16-18 artwork: NOT RETRIEVED.
- Tables 16-35–16-69 actual bit/field/access/reset/description rows: NOT RETRIEVED.
- TRM remains OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All other ADC configuration and timing remain TBD.
- SPRSP61C Rev.C datasheet architecture facts and Figure 6-45 preconditions remain separate datasheet evidence only. No TRM semantics inferred; no firmware or schematic setting changed.
- OPAx320 SBOM437G Rev.G remains BLOCKED / NOT RUN.


## Session 111 — full-document extraction boundary retry (2026-12-11)

### Official TI PDF extraction observation

- Re-opened the official Rev.C PDF at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` through the document viewer. The viewer exposes the table of contents, including Chapter 16 at printed p.1849, §16.1 at p.1850, §16.12 timing diagrams at p.1875, §16.13 additional information at p.1878, and §16.15 register tables beginning p.1891; Table 16-35 is still listed at p.1916 and Table 16-69 at p.1988 (official TI PDF extraction: web refs `turn187042view0`, `turn193943view0`).
- The same PDF extraction's last available parsed lines are printed p.200 and still contain Chapter 3 System Control and Interrupts, not Chapter 16. Its extracted text therefore terminates far before the ADC chapter despite the TOC being present. This is an extraction-coverage boundary, not evidence that the official PDF lacks Chapter 16 (web ref `turn140863view0`, lines 13033–13040).
- A direct viewer page request at the ADC register-table locator p.1916 has not yielded the table body in prior attempts. No actual Chapter 16 narrative, timing-diagram artwork, ADC register field/access/reset/description rows, or ADC-specific software examples were retrieved in this retry.

### Disposition

- The new evidence narrows the failure mode: the official PDF TOC is extractable, but the available PDF text extraction stops at printed p.200. The requested Chapter 16 content is outside the extracted range. Do not treat the TOC locators as retrieved technical content.
- Chapter 16 remains **NOT RETRIEVED / OPEN / NOT SIGNED OFF**. Do not infer register semantics, field values, timing, reset/access behavior, or firmware settings from titles, page locators, or another MCU family.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All other channel/SOC/trigger/acquisition/clock/interrupt/DMA/aperture/timing settings remain TBD. SPRSP61C Rev.C architecture evidence and Figure 6-45 preconditions remain separate datasheet evidence.
- No schematic, PCB, firmware, or hardware state was changed.


## Session 112 — alternate official TI PDF endpoint and index coverage (2026-12-11)

### Alternate endpoint examined

- Opened the official TI Japanese-locale copy of the same document, `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF identifies itself as **SPRUIW9C, revised March 2024**; it is the same Rev.C manual, not a different MCU-family source (web ref `turn565403view0`, lines 0–8).
- This alternate endpoint exposes a more complete searchable TOC. It explicitly lists Chapter 16 sections: ADC configurability (clock, resolution, voltage reference, signal mode, expected results); SOC principle (configuration, trigger, acquisition window, input models, channel selection); conversion examples; priority; burst mode; EOC/interrupt; PPB; timing diagrams; and register chapters. This is TOC evidence only, not the section bodies (web refs `turn402517view1`, `turn402517view2`, `turn211988search13`, `turn211988search14`).
- The TOC search result enumerates ADC register tables: Table 16-10 base address through Table 16-69 ADCEVTSEL; field-description tables include ADCCTL1/2, ADCBURSTCTL, interrupt, SOC priority/force/overflow, ADCSOC0CTL–ADCSOC15CTL, and ADC event registers. It also lists Figures 16-12–16-18 for ADC timing/synchronous and asynchronous examples. These names and page locators must not be treated as field semantics or as the missing figure artwork (web refs `turn211988search13`, `turn211988search14`).
- Opening the PDF via this alternate endpoint yields a parsed document of 13,456 lines, but the extracted body still reaches only printed page 200 in Chapter 3. The TOC appears separately before the body. The attempted direct page open at the Chapter 16 start locator was inaccessible in the web viewer (`turn282398view0`); a local PDF download attempt was also unsuccessful. No Chapter 16 body text, timing diagram artwork, ADC register-field rows, or ADC software examples were retrieved.

### Retrieval disposition

- This is a genuinely new endpoint/index observation, but it does **not** cross the extraction boundary. The root cause remains the viewer/index exposing TOC metadata without the later body pages.
- Chapter 16 remains **NOT RETRIEVED / OPEN / NOT SIGNED OFF**. Do not infer register semantics, access/reset values, clock settings, ADC channel assignments, timing or firmware configuration from the TOC.
- Candidate mapping IA=A0, IB=B0, IC=C0, VBUS=A1 remains candidate-only. All SOC, trigger, priority, acquisition-window, clock, interrupt, DMA and aperture timing decisions remain TBD. Keep SPRSP61C Rev.C datasheet architecture and Figure 6-45 preconditions as separate evidence.
- No schematic, PCB, firmware or hardware changes made.
