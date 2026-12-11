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
