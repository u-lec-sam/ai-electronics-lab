# AEL-002 CTRL-02 — Fault-return polarity and ePWM X-BAR / asynchronous Trip Zone source audit

Date: 2026-12-15  
Revalidated at PR #3 HEAD: `1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a`  
Scope: source-only review of the current CTRL-02 fault-return concept and the selected TMS320F280039C ePWM trip-input routing/timing. No connectivity or implementation change.

## Repository evidence at reviewed HEAD

- `projects/002-modular-servo-drive/hardware/CTRL-02_PWM_TRIP.kicad_sch`, Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`: U201–U203 are ISO7741FDWR candidate package maps. Reverse-channel outputs carry `GATE_FAULT_A_MCU` and `GATE_FAULT_B_MCU`; corresponding field-side inputs are `GATE_FAULT_A_ISO` and `GATE_FAULT_B_ISO`. These are functional labels, not a selected driver fault-output truth table. Gate-driver MPN remains unselected.
- `projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md`, Blob `e7ce4f01e4681698567a0dc70698f0a1ac8f957f`: proposes `nFAULT` active-low as a candidate and says it should fan out to asynchronous Trip Zone plus GPIO diagnostics. It explicitly leaves output type and active polarity to the eventual selected driver.
- Root `AEL-002_CONTROL_BOARD.kicad_sch`, Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`: current note labels GPIO12/PZ51 as Fault A, GPIO11/PZ52 as Fault B, GPIO13/PZ50 as latch-clear request, and GPIO10/PZ93 as gate-enable. The note explicitly marks these assignments AEL_ASSUMPTION and says electrical polarity, external bias, isolation and hardware safety are unverified.
- `AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md`, Blob `33fbb1feb514cbca384b000beaa60fbc827c9375`: UCC21520DWR/UCC21520ADWR remain candidates only; no driver selected. This audit does not use UCC21520 as an established device or borrow its truth table.

## Authoritative selected-MCU source

Texas Instruments, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C (October 2021, revised December 2023), official PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf

### 1. Input X-BAR availability and direct Trip Zone routes

- §5.4.2, Figure 5-6 and Table 5-8, printed p.53: GPIO inputs pass through a selectable **Asynchronous / Synchronous / Sync.+Qual.** input path into the Input X-BAR.
- Table 5-8 maps INPUT1 to EPWM TZ1 and TRIP1; INPUT2 to TZ2 and TRIP2; INPUT3 to TZ3 and TRIP3; INPUT6 to TRIP6. INPUT1–INPUT14 are also available to the ePWM X-BAR. This establishes route availability, not the AEL pin assignment, mux register values, polarity conversion or a complete configured trip path.
- §6.13, Figure 6-57, printed p.148: the GPIO input qualification block feeds the Input X-BAR; the ePWM X-BAR accepts INPUT[1:14] and additional peripheral sources (CMPSS trip outputs, ADC events, eCAP, SDFM, EXTSYNCOUT, ADCSOC and CLAHALT) and routes selected signals to the trip inputs of all ePWM modules. The diagram also shows direct TZ1–TZ3 / TRIP1–TRIP3 / TRIP6 paths from Input X-BAR separately from ePWM X-BAR-fed TRIP inputs.
- Do not conflate Input X-BAR direct TZx routes with the separately muxed ePWM X-BAR TRIPx routes. The datasheet block diagram does not specify the complete per-output mux selection, inversion, lock sequence or firmware register programming required for a released implementation.

### 2. Trip input polarity and pulse-width conditions

- §6.14.1.1.3.1, “Trip-Zone Input Timing Requirements”, printed p.149: parameter `t_w(TZ)` is explicitly the **pulse duration of TZx input LOW**. Minimum duration is 1 × `t_c(EPWMCLK)` in asynchronous mode, 2 × `t_c(EPWMCLK)` in synchronous mode, and `1 × (t_c(EPWMCLK) + t_w(IQSW))` with the input qualifier.
- Figure 6-58, printed p.149, depicts the active-low TZ pulse and a forced PWM response. Its footnote A defines the covered trip inputs as TZ1, TZ2, TZ3 and TRIP1–TRIP12. Footnote B says the PWM-pin state after the TZ signal returns high depends on PWM recovery software.
- Therefore, for this selected MCU's documented TZ input, the asserted electrical state is LOW. This is **MCU trip-input polarity only**; it does not prove that a not-yet-selected gate-driver fault output is active-low, open-drain, push-pull, or electrically compatible with the isolator reverse channel.
- §6.14.1.1.2, “ePWM Switching Characteristics”, printed p.149: `t_d(TZ-PWM)` is specified up to 25 ns for trip-input-active to PWM forced high, forced low, or Hi-Z, with the table footnote's 20-pF pin load. This is the MCU ePWM trip-to-PWM-output parameter under the stated datasheet conditions; it is not a total fault-to-switch-off budget and excludes external isolator, driver, gate-charge, power-stage and wiring delays.

## Engineering disposition

1. **Fault-return polarity remains OPEN / NOT SIGNED OFF.** The design document's `nFAULT = LOW` is explicitly a candidate convention, not a selected-driver guarantee. The schematic's `GATE_FAULT_A/B` labels do not encode active polarity. Do not silently equate `nFAULT` with either physical reverse-isolator channel or a particular driver pin.
2. Keep three meanings distinct: (a) fault-output electrical assertion and drive type at the selected gate-driver, (b) isolated reverse-channel logic level at the MCU-side receiver, and (c) MCU GPIO / ePWM Trip Zone active-low input state. A valid mapping must establish the inversion count, pull-up/down rail and domain, powered/unpowered behavior, thresholds, pulse width and propagation limits from the selected device datasheets.
3. **Asynchronous Trip Zone is a documented MCU capability, not a proven current circuit route.** A GPIO can enter the Input X-BAR through the asynchronous qualification choice; the direct TZ1–TZ3 / TRIP1–TRIP3 / TRIP6 destinations are documented. The AEL GPIO11/12 assumptions and any specific INPUTXBAR assignment, trip-zone selection, ePWM X-BAR mux, one-shot/cycle-by-cycle mode, action-qualifier output state and recovery behavior are not yet shown as a verified firmware register configuration.
4. A low pulse must satisfy the datasheet minimum `1 × t_c(EPWMCLK)` asynchronous input width. Do not interpret “asynchronous” as zero-width/glitch capture, zero latency, or proof of system-level short-circuit protection.
5. Figure 6-58 makes PWM recovery software-dependent when the trip input returns high. Fault clear/re-arm must remain a separate latched state-machine contract; GPIO13's current latch-clear label does not prove latch release or safe restart.
6. The 25-ns MCU `t_d(TZ-PWM)` value must not be substituted for the complete fault response. The existing ≤2-µs system study target remains an AEL_ASSUMPTION pending selected parts and a worst-case path budget.

## Unresolved evidence / gates

- Exact gate-driver MPN, fault pin name, output topology, active polarity, guaranteed VOH/VOL, source/sink capability, default state, UVLO and loss-of-supply behavior: TBD.
- Isolator reverse-channel powered/unpowered and output default behavior at both domains: retain Session 168 constraints; no assumption that Hi-Z is a safe logic level.
- GPIO11/PZ52 and GPIO12/PZ51 assignments remain AEL_ASSUMPTION; selected GPIO qualification mode, Input X-BAR channel assignment, ePWM module selection, direct TZ versus ePWM X-BAR route, trip source selection and lock sequence: NOT VERIFIED.
- TZ one-shot vs cycle-by-cycle mode, TZA/TZB action (low/high/Hi-Z), trip interrupt/clear ordering, latch dominance, reset/re-arm and post-trip PWM recovery: NOT SIGNED OFF.
- No ePWM X-BAR mux register/API values are asserted from this datasheet-only review. No unrelated MCU, gate-driver or TRM behavior is imported.
- No schematic, net, label, resistor, PCB, BOM, firmware or hardware change. NO-CHARGE / NO STACK / NO POWER; no physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact.

**Disposition: SOURCE AUDIT RECORDED / INTERFACE AND FIRMWARE TRIP PATH OPEN / NOT SIGNED OFF.**


## Session 173 notation and scope correction

- The input-qualified minimum-width expression is now rendered unambiguously as `1 × (t_c(EPWMCLK) + t_w(IQSW))`; the multiplier applies to the full parenthesized sum.
- This audit was revalidated against PR #3 HEAD `1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a`; the referenced schematic, control-board note, circuit-design note and exact-part review blobs were re-fetched and remain unchanged.
- The additional source-bound latch / OST-CBC review is recorded separately in `docs/experiments/2026-12-15-ael002-ctrl02-trip-latch-ost-cbc-audit.md`. The distinction between the Table 8-1 feature summary and detailed trip-state semantics is intentional.


## Session 174 — correction and selected-family source traceability

The earlier statement that selected-MCU sources did not establish TZFLG/TZCLR register details was too broad. It was true only that the cited SPRSP61C Rev.C datasheet passages and Table 8-1 feature summary did not provide the detailed register contract. The exact selected-family technical reference and SDK have now been identified:
- SPRUIW9C Rev.C (October 2021–revised March 2024), official PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Its official TOC locates §20.9 pp.2270–2275 and Tables 20-75–20-81 (TZFLG, TZCBCFLG, TZOSTFLG, TZCLR, TZCBCCLR, TZOSTCLR, TZFRC) at pp.2421–2431. Detailed body/table content is not yet retrieved; do not claim its fields have been reviewed.
- TI C2000Ware 26.02.00.00.LTS exact repository commit 699b8c6aa190cf7430a36bdcf7f5b1ea2e928063. F28003x DriverLib epwm.h Blob 267464bed0e969d639e71d0792d80c22ed424c5f; register header hw_epwm.h Blob f3b73ab5a0b507187a35124d87697c72f5bce77a; bitfield header Blob 6f9a0338112e07c243e96922ed78bd774ac8202b.
- Exact SDK code confirms API-to-register mappings for TZSEL/TZCTL, TZFLG/TZCBCFLG/TZOSTFLG reads, TZCLR/TZCBCCLR/TZOSTCLR clears, and TZCLR.CBCPULSE configuration. It does not independently prove concurrent-event arbitration, all clear interactions/order, reassertion races or safe recovery.

Keep detailed hardware semantics and safe PWM recovery OPEN / NOT SIGNED OFF until the exact official TRM body is read and cross-checked. This correction changes the evidence inventory, not the engineering gate or implementation status.


## Session 175 — F28003x errata and retrieval boundary

Official selected-family source reviewed: TI TMS320F28003x Silicon Errata SPRZ496E Rev.E, revised August 2026. Official PDF: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf. Three ePWM advisories apply to silicon Revision 0. Actual device REVID is not known and must be verified before assigning silicon revision; do not assume Rev0.

1. Digital Compare force / asynchronous path: DCxEVTy.force may fail to set the OST/CBC trip condition when DCxCTL[EVT1/2FRCSYNCSEL]=1. Applicability is conditional on using the affected Digital Compare force path; do not generalize to direct GPIO/TZ. TI workaround: if EVT1/2FRCSYNCSEL and EVT1/2LATSEL exist, use asynchronous mode with both set to 1 (TI notes EPWMXBAR inversion as a way to trip); otherwise use synchronous mode with FRCSYNCSEL=0.
2. Blanking-window start: trip events are not blanked in the first three cycles of the blanking window; start the window three cycles before blanking is needed.
3. Blanking-window end: an ePWM output glitch may occur if a trip remains active and transitions inactive within the specified three-ePWM-clock interval after blanking-window end; apply TI's prescribed window adjustment.

These errata are silicon-revision/path-specific constraints, not a complete Trip Zone contract. Exact SPRUIW9C Rev.C §20.9 prose and Tables 20-75–20-81 remain NOT READ: official TI-hosted PDF extraction stops around printed page 200 and targeted later-page retrieval failed. Do not substitute another family or unofficial mirror. Arbitration, global/source clear ordering, CBC+OST coexistence, reassertion, interrupt ordering, CBC release, OST re-arm and safe PWM recovery remain OPEN / NOT SIGNED OFF. No firmware implementation is authorized.
