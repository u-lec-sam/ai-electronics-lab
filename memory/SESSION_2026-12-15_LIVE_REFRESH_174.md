# Session 174 — F28003x Trip Zone source discovery and exact-head closeout

Date: 2026-12-15 (KST)

## Start-of-session live refresh

- Read PR #3 comments 7722057801, 7722080721 and 7722083553, Session 173 record and next-task prompt.
- Re-fetched Session 173 fault-trip and latch/OST/CBC audits at actual PR #3 HEAD 96d9a86ce95983b4b8f6d5698198acc17d0bc139.
- PR #3 Open/Draft/Unmerged; head 96d9a86ce95983b4b8f6d5698198acc17d0bc139; 2,614 ahead / 6 behind main; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #4 Open/Draft/Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind main; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
- main d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- All 11 refs re-fetched: work branch 96d9a86ce95983b4b8f6d5698198acc17d0bc139; ch07 exercise dc72d8c1d3f626fb28b303845f7c8e6355bc22f1; ci-closeout 0c50c282c03764f99cd58bf3c2481e846b3f221a; ci-diagnostic 9ace4635a2d06342aae4f9f231ecd66034dc73c4; ci-fixes 0dd9c49f46c0244023503c7f8b80c5c7482904b9; ci-fixes2 d31dccc67241b75c342a78262ec01ecf9b7d3584; mna-heartbeat 72c7e217c896f919fbdaca9e10bdfae1e4e8acad; mandatory-session-closeout e24134876728467a15a8d512511eb3c2ee1813e5; one-button-operator-loop 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d; recursive-evaluation-bootstrap ec2845ae7623f53ddba8d70fa2d138dda625c9e2; main d273b9be56a63566d9a2f684760cdd34ed0b7da2.

## Exact-HEAD CI — SHA 96d9a86...

All run records target exactly 96d9a86ce95983b4b8f6d5698198acc17d0bc139. Each Jobs endpoint inspected exactly once after completion:
- Push electronics-lab-ci 49452968468: SUCCESS, 9/9. Jobs 152230762034, 152230762527, 152230762552, 152230762572, 152230762591, 152230762618, 152230762629, 152230762674, 152230762805, all SUCCESS.
- PR electronics-lab-ci 49452976249: SUCCESS, 9/9. Jobs 152230788998, 152230789444, 152230789461, 152230789462, 152230789492, 152230789500, 152230789573, 152230789589, 152230789693, all SUCCESS.
- PR parser-prototype 49452976298: SUCCESS, 1/1; job 152230789917 SUCCESS.
- Parser workflow 452304391 remains active. Combined commit status is 0 contexts / pending, separately from successful Actions workflows.
- No polling. Jobs were inspected only after completion.

## Selected-family official source review

### Exact TI TRM

- TI TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev.C, October 2021–revised March 2024: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official TOC refs turn945040search5, turn945040search6, turn581182search3 establish §20.9 Trip Zone pp.2270–2275; Tables 20-75 TZFLG p.2421, 20-76 TZCBCFLG p.2423, 20-77 TZOSTFLG p.2425, 20-78 TZCLR p.2427, 20-79 TZCBCCLR p.2429, 20-80 TZOSTCLR p.2430, 20-81 TZFRC p.2431.
- Important limitation: TI PDF extraction returned TOC/index material, not detailed §20.9 prose or register table bodies; direct open/download/page extraction attempts failed. These bodies remain NOT READ. No other MCU-family or third-party TRM was used as substitute.

### Exact TI C2000Ware 26.02 source

- Official repository TexasInstruments/c2000ware-core-sdk, commit 699b8c6aa190cf7430a36bdcf7f5b1ea2e928063 (“Added C2000Ware v26.02.00.00.LTS contents”). TI release notes list F28003x device_support and driverlib as 26.02.00.00.
- DriverLib epwm.h Blob 267464bed0e969d639e71d0792d80c22ed424c5f; inline DriverLib Trip Zone API implementations.
- hardware header hw_epwm.h Blob f3b73ab5a0b507187a35124d87697c72f5bce77a.
- F28003x bitfield header Blob 6f9a0338112e07c243e96922ed78bd774ac8202b.
- example epwm_ex1_trip_zone.c Blob d38b5ff6d0866bf8498cd19aecdf6a422154916c.
- Source verified API mappings: enable selected sources → TZSEL; set action → TZCTL; read summary status → TZFLG; read source-specific CBC/OST status → TZCBCFLG/TZOSTFLG; global/event clear → TZCLR; source-specific CBC/OST clear → TZCBCCLR/TZOSTCLR; select CBC auto-clear event → TZCLR.CBCPULSE (counter zero, period, or both).
- API/example confirms access patterns and enumerated options, not the complete silicon contract. Example is demonstration only, not an AEL fault-state machine.

## Evidence disposition and next step

The older blanket wording that TZFLG/TZCLR details were unavailable is corrected. Exact selected-family TRM and SDK exist, and SDK source establishes API-to-register mappings. Detailed register descriptions in exact TRM remain unread. Concurrent-event arbitration/dominance, global/source-specific clear interaction/order, CBC+OST coexistence, reassertion races, interrupt ordering, OST re-arm and safe PWM recovery remain OPEN / NOT SIGNED OFF. No firmware implementation until exact official TRM body is read and reviewed.

Next task: obtain a readable official TI SPRUIW9C Rev.C copy/page extract for §20.9 and Tables 20-75–20-81, then map every field and prose statement to exact F28003x C2000Ware 26.02 code/header. Check only applicable official F28003x errata/clarifications. No cross-generation inference.

## Engineering gates and restrictions

Bourns CSS2H shunt candidates only; UCC21520 candidates only; RSH_U/V/W logical-only; AMC1300B GND1 map BLOCKED; ADC Chapter 16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1311B divider/reference TBD. Driver fault polarity/type, isolator supply-loss behavior, GPIO/X-BAR/Trip setup, latch/clear/re-arm and safe recovery remain OPEN.

No schematic, net, label, component, PCB, BOM, firmware, ADC or hardware change. NO-CHARGE / NO STACK / NO POWER. No hardware, physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact. PR #3/#4 remain Open/Draft/Unmerged; no merge/rebase/force-push/delete.

## Final commit and exact-new-SHA CI

Pending: this record, next prompt, source audit corrections and PROJECT_STATE update will be committed together in one docs-only commit. Re-fetch changed files, commit metadata, all refs, PR states/comparisons, active Blob SHAs, exact-new-SHA Push/PR/parser runs and combined status before terminal closeout. Never transfer CI from parent SHA.
