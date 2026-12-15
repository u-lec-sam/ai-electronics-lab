# AEL-002 CTRL-02 — ePWM Trip Zone latch, OST/CBC and recovery source-bound audit

Date: 2026-12-15 (KST)  
Reviewed repository HEAD: 1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a  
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
2. Exact TZFLG/TZCLR register fields, sticky/latched behavior, write-one-to-clear semantics, and interaction between CBC and OST flags.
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
