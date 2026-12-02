# F280039C PZ 100-pin package / footprint evidence audit

**대상:** TI TMS320F280039C, PZ (LQFP, 100-pin)  
**상태:** package family and nominal envelope confirmed; exact PCB land pattern not yet source-closed.  
**결정:** existing KiCad footprint remains **PROVISIONAL**. Do not release it or treat the current DRC pass as package-footprint sign-off. **NO STACK / NO POWER**.

## 1. Manufacturer-confirmed facts

TI datasheet SPRSP61C Rev. C, Package Information table lists TMS320F280039C as PZ (LQFP, 100), package size 16 mm × 16 mm and nominal body size 14 mm × 14 mm. The footnote says package size includes pins. These are package-envelope dimensions, not pad/land dimensions.

The exact device orderable page identifies F280039CSPZ as active and PZ/LQFP/100-pin. TI's product page provides a CAD-symbol/footprint/3D-model link via Ultra Librarian; the linked third-party CAD availability is not itself the manufacturer mechanical drawing or a released land-pattern specification.

## 2. Packaging data — explicitly not PCB geometry

TI package-material information dated 2025-05-23 lists F280039CSPZR and F280039CPZRQ1 as LQFP / PZ / 100-pin. The tape-and-reel table includes carrier-pocket A0/B0 dimensions of 16.9 mm and K0 of 2.1 mm, with pin-1 quadrant Q2. These are shipping-carrier cavity dimensions. They must not be copied into PCB pad geometry, body outline, courtyard or solder-mask dimensions.

## 3. Why the generic MQFP drawing is not accepted as the PZ footprint

A separate TI mechanical drawing found during the search is labelled **PJM (R-PQFP-G100)**, drawing MQFP013 / 4040022/B. The current F280039C datasheet identifies its package drawing as **PZ (LQFP, 100)**. No manufacturer statement was found in the reviewed sources mapping the PJM / R-PQFP-G100 drawing to this device's PZ package. Therefore the generic PJM drawing is not accepted as proof of PZ lead pitch, lead width, toe/heel, lead span, coplanarity or recommended PCB land pattern.

Do not infer equivalence from the shared 100-pin count or similar body size.

## 4. Known / unknown register

| Attribute | Evidence state | Engineering disposition |
|---|---|---|
| Device/package | TMS320F280039C, PZ, LQFP, 100 pins | Confirmed |
| Nominal package envelope | 16 mm × 16 mm including leads | Confirmed |
| Nominal body | 14 mm × 14 mm | Confirmed |
| Pin numbering | TI SPRSP61C Rev. C Figure 5-1 | Confirmed separately by pin audit |
| Lead pitch | Not confirmed by the reviewed PZ-specific mechanical source | TBD |
| Lead width/thickness | Not confirmed for this exact PZ drawing | TBD |
| Lead span / toe / heel / seating / coplanarity | Not confirmed for this exact PZ drawing | TBD |
| Recommended PCB land pattern | Not found in reviewed manufacturer sources | TBD |
| Current KiCad footprint | `AEL_F28003x:TMS320F280039C_PZ_LQFP100_PROVISIONAL` | Provisional only |

## 5. Release gate

Before footprint release, obtain the exact PZ mechanical drawing or manufacturer-approved package CAD for the exact F280039C PZ orderable. Cross-check package drawing revision and all dimensions against the physical pin numbering/orientation, then derive the PCB land pattern using the relevant IPC/manufacturer guidance and document pad geometry, courtyard, solder mask, paste and fab tolerances. A generic third-party footprint may be used only as a comparison candidate, never as the sole source of truth.

Until this gate is closed, keep the current KiCad footprint name explicitly provisional. The existing 0 footprint errors / DRC geometry pass validates only the current CAD files against the current provisional footprint definition; it does not validate that footprint against the physical package.

## 6. Sources reviewed

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, Package Information table, printed page 4: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, F280039CSPZ orderable page: https://www.ti.com/product/TMS320F280039C/part-details/F280039CSPZ
- TI, *TMS320F28003x Real-Time Microcontrollers*, package materials information dated 2025-05-23, printed package materials pages 2–3: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, *PLASTIC QUAD FLATPACK*, MQFP013, labelled PJM (R-PQFP-G100), drawing 4040022/B 03/95: https://www.ti.com/lit/ml/mqfp013/mqfp013.pdf — reviewed as a non-matching/unproven drawing; not used for PZ geometry.

**Conclusion:** the PZ identity and nominal envelope are confirmed, but exact land-pattern geometry is not. The footprint must remain provisional.
