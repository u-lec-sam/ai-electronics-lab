# AEL-002 CTRL-02 — ePWM Trip Zone latch, OST/CBC and recovery source-bound audit

Date: 2026-12-15 (KST)  
Initial reviewed repository HEAD: 96d9a86ce95983b4b8f6d5698198acc17d0bc139  
Disposition: SOURCE-BOUNDED REVIEW / IMPLEMENTATION CONTRACT OPEN / NOT SIGNED OFF

## 1. Scope and evidence boundary

This is a read-only, selected-MCU source audit for the TMS320F280039C ePWM Trip Zone path. It separates what TI SPRSP61C Rev. C explicitly documents from details that are not established by that datasheet. It does not select a gate driver, define a complete fault-state machine, authorize a PWM restart, or change circuitry or firmware.

Primary source: Texas Instruments, *TMS320F28003x Real-Time Microcontrollers*, datasheet SPRSP61C Rev. C (October 2021; revised December 2023), official PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf

All page references below are printed page numbers in the TI document.

## 2. Repository-side design facts and assumptions

The current CTRL-02 child sheet and design note were re-fetched at the reviewed HEAD:

- `projects/002-modular-servo-drive/hardware/CTRL-02_PWM_TRIP.kicad_sch`, Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`: U201–U203 remain logical ISO7741FDWR candidate package maps; reverse-channel labels include `GATE_FAULT_A_MCU` and `GATE_FAULT_B_MCU`. They do not establish a selected gate-driver fault pin, its polarity, or electrical output type.
- `projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md`, Blob `e7ce4f01e4681698567a0dc70698f0a1ac8f957f`: `nFAULT = LOW` is a candidate convention, and the note leaves the selected driver’s output type and polarity unresolved.
- `projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_sch`, Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`: GPIO10/PZ93 gate-enable request, GPIO11/PZ52 Fault B, GPIO12/PZ51 Fault A, and GPIO13/PZ50 trip-latch-clear request are explicitly AEL_ASSUMPTION. The note says electrical polarity, external bias, isolation and hardware safety remain unverified.
- `projects/002-modular-servo-drive/hardware/AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md`, Blob `33fbb1feb514cbca384b000beaa60fbc827c9375`: UCC21520DWR/UCC21520ADWR remain conditional candidates only. No gate driver is selected; no UCC21520 truth table or behavior is imported here.

These repository labels and assumptions are not proof of a configured MCU trip path or a safe physical fault interface.

## 3. TI source facts

### 3.1 ePWM trip path position — Figure 6-56, printed p.147

Figure 6-56 shows the Trip Zone block in the ePWM signal path after the dead-band and PWM-chopper blocks and before the ePWM output pins. This supports the architectural statement that the Trip Zone can act on the PWM output path. It does not by itself specify which AEL ePWM instance, trip source, TZA/TZB action, latch mode, or output state has been configured.

### 3.2 GPIO qualification, Input X-BAR and ePWM X-BAR — Figure 6-57, printed p.148

Figure 6-57 depicts the GPIO input-conditioning path feeding the Input X-BAR, and the ePWM X-BAR selecting input/peripheral trip sources for ePWM trip inputs. The diagram distinguishes direct TZ1–TZ3 / TRIP1–TRIP3 / TRIP6 routes from the separately selected ePWM X-BAR TRIP routes. Table 5-8, printed p.53, provides the relevant INPUT-to-TZ/TRIP route availability.

This establishes architectural connectivity options only. It does not establish AEL GPIO11/12 pin muxing, Input X-BAR channel selection, ePWM X-BAR mux values, inversion, lock sequence, or register programming. A future implementation review must not conflate a direct TZx path with an ePWM X-BAR-fed TRIPx path.

### 3.3 Input polarity, pulse width and recovery dependency — §6.14.1.1.3.1 and Figure 6-58, printed p.149

The TI timing parameter t_w(TZ) is defined for the duration of the TZx input LOW. The minimum low-pulse duration is:

- Asynchronous qualification: 1 × t_c(EPWMCLK).
- Synchronous qualification: 2 × t_c(EPWMCLK).
- Input qualifier enabled: 1 × (t_c(EPWMCLK) + t_w(IQSW)).

Figure 6-58 illustrates the active-low TZ pulse and the forced PWM response. Footnote A identifies the covered inputs as TZ1, TZ2, TZ3 and TRIP1–TRIP12. Footnote B states that the PWM-pin state after TZ returns high depends on PWM recovery software.

Therefore LOW is the asserted state at the documented MCU TZ input. It does not prove that an unselected gate driver asserts LOW, that an isolator preserves polarity, or that a particular GPIO/X-BAR path is configured. The qualified pulse-width expression is a minimum input condition, not a system-level fault-response guarantee.

### 3.4 Trip-to-PWM output delay — §6.14.1.1.2, printed p.149

TI specifies the ePWM trip-input-active to forced PWM high/low/Hi-Z output delay as up to 25 ns under the table’s 20-pF pin-load condition. This is an MCU parameter under its stated conditions. It is not a total fault-to-switch-off time and excludes isolator propagation, gate-driver response, gate charge/discharge, power-stage behavior, and interconnect effects. Do not use it as proof of a system protection deadline.

### 3.5 CBC and OST feature-level support — Table 8-1, printed p.231

Table 8-1 lists independent PWM action for a Cycle-by-Cycle (CBC) trip event and an One-Shot Trip (OST) event as ePWM features. The table’s feature summary supports the limited conclusion that the device family provides both CBC- and OST-related PWM trip functionality.

**This feature-summary entry is not a detailed operating contract.** It does not establish event arbitration or dominance when multiple sources/events coexist; trip-flag register semantics; TZFLG/TZCLR bit definitions; clear ordering; CBC event release timing; OST latch persistence or re-arm sequence; interrupt ordering; TZA/TZB priority; or conditions for safe PWM recovery. No such behavior is inferred from Table 8-1.

The word “one-shot” elsewhere in the device datasheet can refer to capture features (for example, HRCAP). Such capture modes are not ePWM OST and must not be used as evidence for Trip Zone latch semantics.

## 4. Explicitly unresolved MCU behavior

The following items remain OPEN / NOT SIGNED OFF because the cited SPRSP61C Rev. C passages do not establish the required detail:

1. Trip-source arbitration and dominance when more than one TZ/TRIP source is asserted.
2. Exact hardware semantics of TZFLG/TZCBCFLG/TZOSTFLG and TZCLR/TZCBCCLR/TZOSTCLR, including global/source-specific flag interaction. The selected-family TRM and SDK source identities are now known; detailed TRM field descriptions remain unread, and SDK API mappings alone do not establish the complete hardware semantics.
3. Required flag-clear ordering and whether any status must be sampled/retained before clearing.
4. CBC event release behavior and the relationship between the external signal returning inactive and PWM resumption.
5. OST latch persistence, reset conditions and explicit re-arm procedure.
6. TZA/TZB action selection, priority and per-output safe state (low, high, or Hi-Z).
7. Trip interrupt/event ordering and any interaction with software fault state.
8. Conditions under which PWM outputs may be re-enabled after fault removal; no safe recovery sequence is specified by the cited source passages.
9. Selected ePWM module, GPIO qualification, Input X-BAR and ePWM X-BAR mux configuration, inversion, lock and register values.

Do not fill these gaps with assumptions from another C2000 generation, a different MCU, an unrelated TRM, a gate-driver datasheet, or memory of a similarly named register. Obtain and review the exact applicable official device technical reference material and exact SDK/DriverLib definitions before proposing an implementation; then separately verify that the selected source revision applies to TMS320F280039C.

## 5. AEL interface and safety disposition

- Gate-driver MPN, fault pin, output topology (open-drain/push-pull), polarity, thresholds, source/sink capability, default state and UVLO/loss-of-supply behavior: TBD.
- Isolator reverse-channel behavior for powered/unpowered conditions and both domain supply-loss cases: OPEN. Do not assume Hi-Z is safe.
- GPIO11/PZ52 and GPIO12/PZ51 are AEL_ASSUMPTION only. GPIO13/PZ50 is a latch-clear request label only; it does not prove a hardware latch, MCU latch, clear interlock or safe re-arm.
- Fault assertion, fault capture, latch retention, fault removal, clear request, clear acceptance, re-arm and PWM enable are separate states/events. No transition order is approved by this audit.
- UCC21520DWR/UCC21520ADWR remain candidate-only. No device-specific fault behavior is claimed.
- No schematic, net, label, component, firmware, PCB, BOM or hardware change.

## 6. Required evidence before implementation sign-off

- Exact selected gate-driver datasheet and pin-level fault-output contract.
- Exact selected isolator channel/power-domain behavior and complete polarity/inversion/threshold map.
- Exact F280039C-relevant official TRM and SDK/DriverLib source for trip flags, source selection, event mode, action selection, clear/re-arm and recovery behavior.
- AEL-specific GPIO/Input X-BAR/ePWM X-BAR/ePWM instance and register configuration review.
- A written fault-state machine defining source capture, dominant fault handling, latch retention, clear authorization, re-arm and PWM enable interlocks.
- A complete worst-case fault-response budget; the 25-ns MCU datum must remain only one bounded stage under its stated load condition.

## 7. Preserved engineering gates and safety boundary

Bourns CSS2H shunt candidates only; UCC21520 candidates only; RSH_U/RSH_V/RSH_W logical-only; AMC1300B GND1 map BLOCKED; ADC Chapter 16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1311B divider/reference TBD. Gate-driver fault polarity/type, isolator supply-loss behavior, GPIO/X-BAR/Trip configuration, latch/clear/re-arm and safe recovery remain OPEN.

NO-CHARGE / NO STACK / NO POWER. No physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact.

**Final disposition: CBC/OST FEATURE SUPPORT SOURCE-VERIFIED; DETAILED TRIP LATCH / CLEAR / RE-ARM / RECOVERY CONTRACT OPEN / NOT SIGNED OFF.**


## 8. Session 174 — selected-family TRM and C2000Ware 26.02 source discovery

### 8.1 Exact official TRM identity and page locators

The selected-family technical reference is available and revision applicability is confirmed:
- Texas Instruments, TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev. C, October 2021 – revised March 2024.
- Official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official TI PDF search-indexed TOC confirms ePWM Chapter 20 and these printed-page locators: §20.9 Trip Zone pp.2270–2275; Table 20-75 TZFLG p.2421; Table 20-76 TZCBCFLG p.2423; Table 20-77 TZOSTFLG p.2425; Table 20-78 TZCLR p.2427; Table 20-79 TZCBCCLR p.2429; Table 20-80 TZOSTCLR p.2430; Table 20-81 TZFRC p.2431. TI TOC search refs: turn945040search5, turn945040search6, turn581182search3.
- The official PDF body retrieval remains incomplete: accessible extraction exposes TOC/index rows but not §20.9 prose or detailed register table bodies. Direct PDF open/download/page extraction attempts did not yield those pages. Therefore exact register field descriptions and operational narrative are NOT YET READ. Do not use an older C2000 TRM, third-party mirror, or another device-family TRM as a substitute.

### 8.2 Exact official SDK source identity

TI C2000Ware 26.02.00.00.LTS is the project-relevant release line. Official release notes list F28003x device_support and driverlib at 26.02.00.00: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html.

The official TI repository is TexasInstruments/c2000ware-core-sdk, commit 699b8c6aa190cf7430a36bdcf7f5b1ea2e928063, message “Added C2000Ware v26.02.00.00.LTS contents”. Exact files:
- driverlib/f28003x/driverlib/epwm.h, Blob 267464bed0e969d639e71d0792d80c22ed424c5f (inline DriverLib API implementations).
- driverlib/f28003x/driverlib/inc/hw_epwm.h, Blob f3b73ab5a0b507187a35124d87697c72f5bce77a (F28003x register offsets and bit masks).
- device_support/f28003x/headers/include/f28003x_epwm.h, Blob 6f9a0338112e07c243e96922ed78bd774ac8202b (F28003x bitfield definitions).
- driverlib/f28003x/examples/epwm/epwm_ex1_trip_zone.c, Blob d38b5ff6d0866bf8498cd19aecdf6a422154916c (demonstration example only).

### 8.3 What exact SDK code proves

At the cited exact F28003x 26.02 source revision:
- EPWM_enableTripZoneSignals() writes selected source bits to TZSEL.
- EPWM_setTripZoneAction() writes the selected action field to TZCTL.
- Global Trip Zone summary status is read from TZFLG; source-specific CBC and OST status is read from TZCBCFLG and TZOSTFLG.
- EPWM_clearTripZoneFlag() writes global/event clear bits via TZCLR.
- EPWM_clearCycleByCycleTripZoneFlag() writes source-specific clear bits via TZCBCCLR.
- EPWM_clearOneShotTripZoneFlag() writes source-specific clear bits via TZOSTCLR.
- EPWM_selectCycleByCycleTripZoneClearEvent() updates TZCLR.CBCPULSE; its API enum exposes clear selection at counter zero, period, or either.

The header also distinguishes TZ1–TZ6 CBC and OST source selections, digital-compare event sources, TZA/TZB action fields, global summary flags and per-source latch flags. This corrects the earlier overly broad statement that TZFLG/TZCLR details were unavailable: names, register mappings and API access paths are present in the exact selected-family SDK; detailed selected-family TRM table descriptions have not yet been retrieved.

The example epwm_ex1_trip_zone.c configures TZ1 as OST on one ePWM and CBC on another, and demonstrates flag handling. Its example flow is not an AEL fault state machine and is not evidence of a safe restart sequence.

### 8.4 Evidence still missing / safety interpretation

The SDK API-to-register mapping does NOT establish complete silicon behavior for concurrent-event arbitration/dominance, global-vs-source-specific clear interaction, write/clear ordering, simultaneous CBC+OST, reassertion races, exact latch release timing, interrupt ordering or safe OST re-arm/PWM recovery. Those require reading exact SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 bodies and checking applicable official F28003x errata/clarifications. No semantics from another C2000 generation or MCU family may be imported.

Disposition remains SOURCE IDENTITY AND SDK API REGISTER MAPPING VERIFIED; DETAILED HARDWARE TRIP SEMANTICS AND SAFE RECOVERY OPEN / NOT SIGNED OFF. No firmware or schematic implementation is authorized by this audit.


## Session 175 — F28003x errata and retrieval boundary

Official selected-family source reviewed: TI TMS320F28003x Silicon Errata SPRZ496E Rev.E, revised August 2026. Official PDF: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf. Three ePWM advisories apply to silicon Revision 0. Actual device REVID is not known and must be verified before assigning silicon revision; do not assume Rev0.

1. Digital Compare force / asynchronous path: DCxEVTy.force may fail to set the OST/CBC trip condition when DCxCTL[EVT1/2FRCSYNCSEL]=1. Applicability is conditional on using the affected Digital Compare force path; do not generalize to direct GPIO/TZ. TI workaround: if EVT1/2FRCSYNCSEL and EVT1/2LATSEL exist, use asynchronous mode with both set to 1 (TI notes EPWMXBAR inversion as a way to trip); otherwise use synchronous mode with FRCSYNCSEL=0.
2. Blanking-window start: trip events are not blanked in the first three cycles of the blanking window; start the window three cycles before blanking is needed.
3. Blanking-window end: an ePWM output glitch may occur if a trip remains active and transitions inactive within the specified three-ePWM-clock interval after blanking-window end; apply TI's prescribed window adjustment.

These errata are silicon-revision/path-specific constraints, not a complete Trip Zone contract. Exact SPRUIW9C Rev.C §20.9 prose and Tables 20-75–20-81 remain NOT READ: official TI-hosted PDF extraction stops around printed page 200 and targeted later-page retrieval failed. Do not substitute another family or unofficial mirror. Arbitration, global/source clear ordering, CBC+OST coexistence, reassertion, interrupt ordering, CBC release, OST re-arm and safe PWM recovery remain OPEN / NOT SIGNED OFF. No firmware implementation is authorized.


## 9. Session 179 — exact 26.02 F28003x DriverLib access mapping and TRM extraction limit

### 9.1 Official source files re-fetched

The exact official TI C2000Ware 26.02.00.00.LTS repository commit `699b8c6aa190cf7430a36bdcf7f5b1ea2e928063` was fetched from `TexasInstruments/c2000ware-core-sdk`:

- `driverlib/f28003x/driverlib/epwm.h`, Blob `267464bed0e969d639e71d0792d80c22ed424c5f`.
- `driverlib/f28003x/driverlib/epwm.c`, Blob `00297e48d13f0e31cce1989770b68bcb3a1417d0`.
- `driverlib/f28003x/driverlib/inc/hw_epwm.h`, Blob `f3b73ab5a0b507187a35124d87697c72f5bce77a`.

### 9.2 Register offsets and API access mapping

The exact F28003x `hw_epwm.h` definitions map the relevant registers as follows:

| Register | Offset | DriverLib API access path |
|---|---:|---|
| TZFLG | 0x93 | `EPWM_getTripZoneFlagStatus()` reads and masks 0x7F |
| TZCBCFLG | 0x94 | `EPWM_getCycleByCycleTripZoneFlagStatus()` reads and masks 0xFF |
| TZOSTFLG | 0x95 | `EPWM_getOneShotTripZoneFlagStatus()` reads and masks 0xFF |
| TZCLR | 0x97 | `EPWM_clearTripZoneFlag()` OR-writes requested bits; `EPWM_selectCycleByCycleTripZoneClearEvent()` updates CBCPULSE field |
| TZCBCCLR | 0x98 | `EPWM_clearCycleByCycleTripZoneFlag()` OR-writes source CBC clear bits |
| TZOSTCLR | 0x99 | `EPWM_clearOneShotTripZoneFlag()` OR-writes source OST clear bits |
| TZFRC | 0x9B | `EPWM_forceTripZoneEvent()` OR-writes force-event bits |

Header masks separately identify the global summary CBC/OST/DCAEVT/interrupt flags and the source-specific CBC1–6/DCAEVT2/DCBEVT2 and OST1–6/DCAEVT1/DCBEVT1 flag masks. The source also uses `EALLOW/EDIS` around the documented write accesses above.

This table is strictly an API-to-register access map. It does not establish hardware arbitration, event dominance, W1C timing, clear ordering, simultaneous CBC+OST behavior, reassertion races, interrupt sequencing, CBC release, OST re-arm, or safe PWM recovery. No implementation is authorized.

### 9.3 Updated official TI TRM retrieval boundary

The official SPRUIW9C Rev.C PDF can be opened by the document reader, but extracted content ends at printed page 198. Target §20.9 prose and Tables 20-75–20-81 are not included. Internal find returns TOC lines only; direct page open and screenshot attempts for printed pages 2270, 2421 and 2427 fail. Detailed bodies remain NOT READ. The F28003x API Guide is not used as a substitute for the missing TRM body.

### 9.4 Disposition

Exact C2000Ware 26.02 API/register mapping is verified. Detailed silicon semantics and safe recovery remain OPEN / NOT SIGNED OFF. All earlier errata applicability, component, ADC, driver and isolator gates remain unchanged. No firmware or hardware change.


## 10. Session 180 — expanded exact 26.02 F28003x Trip Zone setup/access map

### 10.1 Source identity and re-fetch
The following files were re-fetched from the official TexasInstruments/c2000ware-core-sdk repository at exact commit `699b8c6aa190cf7430a36bdcf7f5b1ea2e928063`:
- `driverlib/f28003x/driverlib/epwm.h`, Blob `267464bed0e969d639e71d0792d80c22ed424c5f`.
- `driverlib/f28003x/driverlib/inc/hw_epwm.h`, Blob `f3b73ab5a0b507187a35124d87697c72f5bce77a`.
- `driverlib/f28003x/driverlib/epwm.c`, Blob `00297e48d13f0e31cce1989770b68bcb3a1417d0`.

### 10.2 Additional function-to-register access mappings
The exact F28003x inline DriverLib bodies contain these direct register access paths:

| DriverLib API | Register offset | Source-observed operation |
|---|---:|---|
| `EPWM_enableTripZoneSignals()` | TZSEL `0x80` | ORs the supplied source mask into TZSEL |
| `EPWM_disableTripZoneSignals()` | TZSEL `0x80` | Clears the supplied source mask from TZSEL |
| `EPWM_setTripZoneDigitalCompareEventCondition()` | TZDCSEL `0x82` | Replaces the selected field using the supplied output/event enum values |
| `EPWM_setTripZoneAction()` | TZCTL `0x84` | Replaces the selected two-bit action field |
| `EPWM_enableTripZoneAdvAction()` / `EPWM_disableTripZoneAdvAction()` | TZCTL2 `0x85` | Sets/clears ETZE |
| `EPWM_setTripZoneAdvAction()` | TZCTL2 `0x85` | Replaces selected advanced-action field and sets ETZE |
| `EPWM_setTripZoneAdvDigitalCompareActionA()` | TZCTLDCA `0x86`, TZCTL2 `0x85` | Replaces selected A advanced-action field and sets ETZE |
| `EPWM_setTripZoneAdvDigitalCompareActionB()` | TZCTLDCB `0x87`, TZCTL2 `0x85` | Replaces selected B advanced-action field and sets ETZE |
| `EPWM_enableTripZoneInterrupt()` / `EPWM_disableTripZoneInterrupt()` | TZEINT `0x8D` | Sets/clears supplied interrupt mask |

The same source defines ordinary TZA/TZB event enums and HIGH_Z/HIGH/LOW/DISABLE action enums, plus advanced-action enums. These are API parameter identifiers and access mappings, not proof that any AEL source, event, output action, mux or interrupt is configured.

### 10.3 Explicit boundary
This addendum reports only the register addresses and operations directly visible in the exact SDK inline function bodies. It does not interpret the register bitfields as a complete device behavior contract; it does not resolve event priority, simultaneous sources, asynchronous/synchronous qualification, trip propagation timing, CBC/OST arbitration, clear/reassert races, interrupt ordering, latch release, safe recovery, or AEL pin/X-BAR allocation. Detailed SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 remain NOT READ. No firmware, schematic, PCB, BOM, or hardware change is authorized.


## 11. Session 183 — official TI Rev.C document identity confirmed; target-body retrieval still blocked

### 11.1 Official source identity and stable locators

A fresh independent search found and opened the official Texas Instruments-hosted document directly:

- Title: *TMS320F28003x Real-Time Microcontrollers — Technical Reference Manual*.
- Literature number: SPRUIW9C, Revision C.
- Document footer: October 2021 — Revised March 2024.
- Official URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- The TI PDF text reader confirms the literature number and revision/date on the document's opening pages and page footers. The TOC identifies §20.9 Trip-Zone (TZ) Submodule at printed page 2270; §20.9.1 at 2270; §20.9.2 at 2271; §20.9.3 at 2273.
- The same official TOC identifies the exact register table locators:
  - Table 20-75 TZFLG: printed page 2421.
  - Table 20-76 TZCBCFLG: printed page 2423.
  - Table 20-77 TZOSTFLG: printed page 2425.
  - Table 20-78 TZCLR: printed page 2427.
  - Table 20-79 TZCBCCLR: printed page 2429.
  - Table 20-80 TZOSTCLR: printed page 2430.
  - Table 20-81 TZFRC: printed page 2431.

Official TI search/index results also expose the Chapter 20 TOC and figure locators (Figures 20-42 through 20-44, printed pages 2270, 2274 and 2275). This confirms document identity and where the relevant content belongs; it does not provide the missing prose or register-field table bodies.

### 11.2 Exact retrieval boundary observed this session

- The official TI-hosted PDF opens through the document reader and its parsed text includes the document identity, TOC, the Chapter 20 §20.9 locator, and the Table 20-75–20-81 names/page locators.
- The parsed body available from that opened PDF terminates around printed page 189 (the final parsed section shown is still Chapter 3). It does not include the target printed pages 2270–2273 or 2421–2431.
- Direct open attempts against the PDF URL with page anchors for printed pages 2270 and 2421 returned inaccessible/internal errors.
- Screenshot attempts against the opened PDF at the corresponding estimated zero-based PDF page indices also returned inaccessible errors.
- Exact-text searches for §20.9 headings and target register/table names returned the TOC occurrences only, not the target body text.
- This is an official source route with verified identity and precise locators, but not a successful retrieval of the technical body. No target semantics were read or inferred.

### 11.3 Correction to the earlier retrieval wording

Earlier entries described the official PDF route as unavailable. Refine that statement: the official TI PDF itself and its TOC are accessible; the *specific late-page body content* remains inaccessible through the current reader/search/screenshot paths. Keep the distinction between source discovery and body retrieval explicit. Do not call the manual absent or claim TI has no official source.

### 11.4 Disposition

Status: OFFICIAL DOCUMENT IDENTITY / REVISION / TARGET PAGE LOCATORS VERIFIED; §20.9 PROSE AND TABLES 20-75–20-81 BODY NOT READ.

Continue to preserve all semantic and recovery gates as OPEN / NOT SIGNED OFF. The API/register map in Sections 9–10 remains access evidence only. No new silicon-behavior conclusion, firmware, schematic, PCB, BOM or hardware change is authorized by this discovery.


## 12. Session 184 — independent TI index, online API guide and TI-owned SDK route review

### 12.1 Independent TI-hosted search/index route

A fresh search/index pass queried the exact official SPRUIW9C PDF URL and the target register names, separately from the prior direct PDF-reader attempts.

Official TI-hosted results confirmed:
- §20.9 and its subsections in the official TOC at printed pp.2270–2273.
- Tables 20-75–20-81 in the official TOC at printed pp.2421, 2423, 2425, 2427, 2429, 2430 and 2431.
- Figures 20-144–20-150 corresponding to TZFLG, TZCBCFLG, TZOSTFLG, TZCLR, TZCBCCLR, TZOSTCLR and TZFRC in the TOC.
- The search index did not return the body of the requested §20.9 prose or the field-description rows of Tables 20-75–20-81. The hits are TOC pages/snippets only. This independently reproduces the locator-only result, not the missing body.

### 12.2 Separate official TI software collateral — useful but not a substitute

The official F28003x DriverLib API Guide is available at:
https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/epwm.html

It documents F28003x Trip Zone API names, enum identifiers and documented API-level descriptions for signal enables, event conditions, actions, interrupt masks, flag reads/clears, CBC pulse-clear selection and software-forced events. The current online guide identifies itself as F28003x API Guide v5.04.00.00. This is a separate software reference, not SPRUIW9C Rev.C. It may corroborate API naming and intended API usage, but it cannot fill the TRM field-description tables or establish silicon arbitration/timing semantics. No semantic conclusions are promoted from this API guide.

### 12.3 TI-owned source-controlled collateral route

TI's official C2000Ware software guide links the C2000Ware core SDK GitHub repository. The TI-owned repository README states that the SDK contains device-specific drivers, bit-field source, peripheral examples and documentation, and supports F28003x. This confirms an official source-controlled collateral route exists for SDK source; it does not establish that the complete SPRUIW9C Rev.C manual or its late-page body is versioned in that repository. No exact Rev.C TRM source file or equivalent authoritative body was located in this pass.

Official TI references:
- C2000Ware software guide: https://software-dl.ti.com/C2000/docs/software_guide/c2000ware/index.html
- TI-owned SDK repository: https://github.com/TexasInstruments/c2000ware-core-sdk
- F28003x API Guide: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/epwm.html

### 12.4 Retrieval conclusion

Status remains: OFFICIAL SPRUIW9C REV.C IDENTITY / TOC LOCATORS VERIFIED; TARGET §20.9 PROSE AND TABLES 20-75–20-81 BODY NOT READ.

The independent search route yielded TOC-only material. The official API Guide and TI-owned SDK repository are available complementary sources, but neither is the requested TRM body. Do not substitute their API semantics, older TRMs, other MCU-family documents, or generic Trip Zone explanations. Continue to keep hardware semantics and all safety/recovery gates OPEN / NOT SIGNED OFF.


## 13. Session 185 — TI release metadata and direct PDF extraction boundary

### 13.1 Official product-page document listing

The TI TMS320F280039C product page lists the selected-family *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (Rev. C)* as a separate User Guide, with PDF and HTML formats represented in the technical-documentation listing. This independently confirms the official document listing and direct product-to-document association; it is not evidence that a different SDK package embeds the TRM.

Official product page: https://www.ti.com/product/TMS320F280039C

### 13.2 C2000Ware 26.02 release metadata

TI's official C2000Ware 26.02.00.00.LTS release notes identify themselves as a version/path inventory for C2000Ware directories. The device-support table lists F28003x 26.02.00.00 under both /device_support/f28003x and /driverlib/f28003x; the software library table separately lists F28003x Flash API 1.58.10.00 and F280033_34 Flash API 1.58.11.00.

The release notes do not list SPRUIW9C, a Technical Reference Manual package, or a manual revisioned document artifact. This is a bounded negative result about the published release-note inventory only; it does not prove the SDK installer or every TI download bundle lacks other documents.

Official release notes: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html

### 13.3 Direct official PDF extraction retest

The official PDF URL opens in the document reader and exposes the exact cover identity (SPRUIW9C, October 2021 – Revised March 2024), full table-of-contents locators, and opening technical body. The accessible parsed body still terminates around printed page 197/198, while the TOC places §20.9 at printed pp.2270–2273 and Tables 20-75–20-81 at pp.2421–2431. Exact-text searches against the opened PDF find the §20.9 and table strings only in TOC entries; they do not return the target technical prose or table field rows. The opened document therefore confirms the correct source and target locations, but this retrieval route still does not expose the requested late-page body.

Official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf

### 13.4 Retrieval disposition

No separate independently versioned SPRUIW9C Rev.C source artifact was identified in the C2000Ware 26.02 release-note inventory. The official TI product page confirms the manual is separately listed as a user guide, and the official PDF remains the canonical document route; however, target body retrieval is still unsuccessful through the available parsed PDF/search interface.

Status: OFFICIAL PRODUCT LISTING / PDF IDENTITY / REVISION / TOC LOCATORS VERIFIED; C2000WARE RELEASE NOTES DO NOT LIST A TRM PACKAGE; TARGET §20.9 PROSE AND TABLES 20-75–20-81 BODY NOT READ.

Do not infer silicon behavior from this retrieval failure, SDK API docs, release notes, examples, or a different MCU family. Preserve all trip arbitration, clear/reassert, CBC/OST coexistence, interrupt, release, re-arm, and safe-recovery gates as OPEN / NOT SIGNED OFF. No firmware, schematic, PCB, BOM, component or hardware change.


## 14. Session 186 — official TI HTML alternate retrieval

### 14.1 Product-page HTML route discovered

The official TMS320F280039C product page exposes a distinct HTML-format link for the *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (Rev. C)*, dated March 28, 2024. Following that exact product-page link opens TI's document viewer at:

https://www.ti.com/document-viewer/lit/html/SPRUIW9

The document-viewer cover identity is SPRUIW9C, October 2021 – March 2024, and its listed supported devices include TMS320F280039C. This is a stronger provenance chain than guessing an HTML URL: product page -> explicit HTML link -> official document viewer. The corresponding PDF remains SPRUIW9C at https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.

### 14.2 HTML content boundary

The official HTML viewer is accessible and exposes a long table of contents, including Chapter 20, §20.9 Trip-Zone (TZ) Submodule and subsections 20.9.1 Purpose, 20.9.2 Operational Highlights, 20.9.2.1 Trip-Zone Configurations, and 20.9.3 Generating Trip Event Interrupts. It also confirms the same document's chapter and register structure.

However, the retrieved HTML representation contains the cover and TOC only (1775 extracted lines ending with the Technical Reference Manual title); it does not expose the body prose for §20.9 or the field-description rows for Tables 20-75–20-81. Thus HTML alternate discovery is VERIFIED, but target-body extraction remains NOT READ. Do not treat TOC presence as body retrieval, and do not infer any silicon behavior.

### 14.3 Source disposition

The official HTML route is now identified and independently linked from TI's product page. This resolves the earlier uncertainty about whether a product-page HTML alternate exists, but does not resolve the technical evidence gap. Next retrieval attempt should target the viewer's own chapter/section navigation or page-specific document delivery mechanism, while preserving the exact SPRUIW9C identity/revision. If the viewer continues to expose only TOC content, retain NOT READ and stop rather than substituting another source.

Status: OFFICIAL PRODUCT-PAGE HTML LINK / VIEWER IDENTITY / SUPPORTED DEVICE / §20.9 TOC VERIFIED; §20.9 BODY AND TABLES 20-75–20-81 BODY NOT READ.


## 15. Session 187 — official PDF index and extraction boundary re-check

### 15.1 Exact official PDF identity and TOC locator confirmation

The exact TI-hosted PDF was independently opened through an official TI PDF search-index result:
- https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Extracted cover identifies *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, literature number SPRUIW9C, October 2021 – revised March 2024.
- The indexed PDF TOC confirms §20.9 Trip-Zone (TZ) Submodule at printed p.2270; §20.9.1 p.2270; §20.9.2 p.2271; §20.9.3 p.2273.
- The same TOC confirms Table 20-75 TZFLG p.2421; 20-76 TZCBCFLG p.2423; 20-77 TZOSTFLG p.2425; 20-78 TZCLR p.2427; 20-79 TZCBCCLR p.2429; 20-80 TZOSTCLR p.2430; 20-81 TZFRC p.2431.

### 15.2 Actual extraction boundary

The PDF resource opened successfully, but its text extraction returned 13,092 lines and terminates at printed page 200 (the last extracted content is §3.16.3.11 / Page 200). The requested §20.9 and register tables occur at printed pages 2270–2431, well beyond the extracted range. Direct opening of the PDF URL and page-fragment URLs did not yield a page-specific body response. The indexed TOC is not the register-table body.

Therefore this attempt verifies the official PDF identity and exact target page locators, but does **not** retrieve any §20.9 prose or Tables 20-75–20-81 field-description rows. Target body remains **NOT READ**. The HTML viewer still returns only cover/TOC. No technical interpretation is added.

### 15.3 Disposition

The official TI viewer and PDF routes are now both provenance-confirmed, but neither delivered the target body through the available retrieval representation. Stop this retrieval branch rather than inventing viewer endpoints, treating TOC as body, or substituting other families, SDK examples, API guides, older TRMs or mirrors.

Status: OFFICIAL SPRUIW9C REV.C IDENTITY / TARGET TOC LOCATORS VERIFIED; §20.9 BODY AND TABLES 20-75–20-81 BODY NOT READ / NOT SIGNED OFF. All trip arbitration, clear/reassert, CBC+OST coexistence, interrupt ordering, release, re-arm and safe-recovery gates remain OPEN.


## 16. Session 188 — current official datasheet / silicon errata applicability refresh

### 16.1 TI product-folder document inventory

The TI TMS320F280039C product page currently lists:
- *TMS320F28003x Real-Time Microcontrollers datasheet*, SPRSP61C Rev.C, dated December 7, 2023.
- *TMS320F28003x Real-Time MCUs Silicon Errata*, SPRZ496E Rev.E, dated August 20, 2026 in the product-folder document table; the PDF footer states revised August 2026.
- The product page separately lists the F28003x TRM SPRUIW9C Rev.C.

Official source: https://www.ti.com/product/TMS320F280039C

The datasheet and errata have independent literature numbers and revision sequences. Do not describe SPRZ496E Rev.E as a newer revision of SPRSP61C, or treat the datasheet's Rev.C as superseded by the errata's Rev.E.

### 16.2 Datasheet identity and selected-device coverage

The official datasheet PDF is https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf.
- Cover identifies SPRSP61C, revised December 2023.
- The supported-device list explicitly includes TMS320F280039C.
- The datasheet feature summary identifies integrated ePWM hardware Trip Zones, but that summary is not the detailed §20.9 register/behavior contract.
- The product page lists the 100-pin PZ package option for this family; package and exact orderable part must remain tied to the selected device suffix.

### 16.3 Current silicon errata identity and direct applicability

The official errata PDF is https://www.ti.com/lit/er/sprz496e/sprz496e.pdf.
- PDF cover/footer: SPRZ496E, revised August 2026, Silicon Revision 0.
- §2.2 explicitly lists TMS320F280039C among supported devices.
- Table 2-1 identifies REVID at address 0x5D000C and maps silicon revision code 0 / silicon revision 0 to REVID value 0x0000 0000.
- The errata's applicability to the device family is direct; applicability of its Rev.0 advisories to a particular physical MCU remains conditional on that MCU's actual REVID. No device REVID is available in this documentary-only workflow, so the AEL instance is NOT VERIFIED as Rev.0.

### 16.4 ePWM advisories relevant to the existing CTRL-02 review

The current Rev.E advisories matrix marks all three ePWM advisories as affecting silicon revision 0:
1. **Trip active near blanking-window end:** an undesired ePWM output glitch can occur when a trip remains active at blanking-window completion and transitions inactive within the stated three-ePWM-clock interval. TI's stated workaround is to extend or reduce the blanking window to avoid the undesired trip action.
2. **Digital Compare force async path:** DCxEVTy.force used as a one-shot/CBC source can fail to set the trip condition when DCxCTL[EVT1/2FRCSYNCSEL]=1. TI documents the conditional async-path configuration using EVT1/2FRCSYNCSEL=1 and EVT1/2LATSEL=1 where those fields exist; otherwise use the synchronous path with FRCSYNCSEL=0. This advisory is specifically about the Digital Compare force path; it must not be generalized to direct GPIO/TZ routes.
3. **Blanking-window start:** trip events are not blanked during the first three cycles after the blanking window starts. TI's workaround is to start the window three cycles before blanking is required.

These are silicon-revision- and signal-path-specific constraints, not a complete Trip Zone latch/clear/arbitration contract. Do not select an AEL trip path or blanking strategy from the advisory alone. Preserve exact source, path, field-presence, timing and REVID checks as implementation gates.

### 16.5 Repository consistency check and disposition

The existing CTRL-02 circuit-design contract already records:
- fault returns and asynchronous Trip Zone as architectural candidates, not a completed electrical contract;
- gate-driver fault type/polarity, pull-up domain, latch/clear/re-arm, blanking and propagation as unresolved;
- the three Rev.0 ePWM errata constraints as future hardware-shutdown proof requirements;
- the device REVID and exact Digital Compare path as conditional applicability gates.

The Trip Zone audit's Section 15 already records the official SPRZ496E Rev.E source and the same three advisory topics. This Session 188 refresh adds explicit current product-folder inventory, datasheet/errata revision separation, direct F280039C device coverage and the REVID address/value mapping.

Disposition: SPRSP61C Rev.C and SPRZ496E Rev.E identity/device applicability VERIFIED from official TI sources. Actual MCU silicon revision NOT VERIFIED. Rev.0 advisory application remains conditional on actual REVID; Digital Compare advisory remains conditional on the exact DCxEVTy.force/async path. SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 body remain NOT READ / NOT SIGNED OFF. No Trip Zone semantics, AEL pin allocation, blanking selection, firmware, schematic, PCB, BOM or hardware change is authorized.



## 17. Session 189 — captured-sheet versus hardwired-inhibit architecture boundary

### 17.1 Exact repository artifacts re-fetched at HEAD 9cff32b10da789d0cf39912a7f4b81fdf4c11258

- Root control-board schematic, `projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_sch`, Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`.
- CTRL-02 child schematic, `projects/002-modular-servo-drive/hardware/CTRL-02_PWM_TRIP.kicad_sch`, Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`.
- CTRL-02/03 circuit design note, `projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md`, Blob `e7ce4f01e4681698567a0dc70698f0a1ac8f957f`.

### 17.2 What the native capture currently contains

The root sheet contains the F280039C MCU symbol and a hierarchical CTRL-02 child-sheet instance. Its GPIO10–13 gate-enable, fault-return and trip-latch-clear labels are explicitly marked `AEL_ASSUMPTION`; the adjacent note says polarity, external bias, isolation and hardware safety are unverified.

The CTRL-02 child contains:
- U201–U203 ISO7741F-class DW-16 logical/package-map candidates;
- R201, labelled `10k AEL_ASSUMPTION` for a gate-enable default-OFF pull-down;
- GATE_FAULT_A/B, GATE_EN and TRIP_LATCH_CLEAR labels across the isolator boundary.

The child sheet contains no separately instantiated fault-latch logic, set-dominant latch, latch-state feedback, hardware clear interlock, or independent gate-driver inhibit element. The root sheet contains no such additional fault-latch implementation either. A `TRIP_LATCH_CLEAR_ISO` label is a routed request net, not evidence of a latch or accepted clear operation. R201 is a candidate pull-down on the gate-enable net, not proof of safe behavior for all isolator/driver supply-loss states.

### 17.3 Reconcile architecture prose with implementation evidence

The circuit design note's CTRL-02 topology paragraph describes a desired hardwired inhibit in which a fault latch and gate-driver disable path operate independently of PWM firmware. That statement is an architecture requirement/target, not a claim that the present native schematic implements or verifies the latch.

For evidence accuracy, retain these separate statuses:
- hardwired independent fault latch and inhibit: REQUIRED ARCHITECTURE / NOT CAPTURED / NOT VERIFIED;
- gate-driver fault output type, polarity, thresholds, default state and supply-loss behavior: OPEN;
- isolated fault-return behavior and clear-request behavior: OPEN;
- MCU GPIO/X-BAR/ePWM Trip routing and latch/clear/re-arm semantics: OPEN / NOT SIGNED OFF.

No safety credit may be assigned to the current labels, isolator symbols, R201 assumption, or firmware state-machine prose as proof of an independent hardware inhibit.

### 17.4 Disposition

This is a documentary consistency clarification only. No component, net, symbol, pin, footprint, firmware, BOM, PCB, or physical design was changed. Before any implementation claim, a separately reviewed circuit must identify the actual latch/inhibit components, set-dominant fault behavior, default-off path, clear authorization/interlock, gate-driver disable connection, supply-loss behavior and exact selected-device electrical limits.

Status: ARCHITECTURE REQUIREMENT IDENTIFIED; CURRENT CAPTURE DOES NOT IMPLEMENT/PROVE HARDWIRED FAULT LATCH OR INDEPENDENT INHIBIT. NO IMPLEMENTATION SIGN-OFF.
