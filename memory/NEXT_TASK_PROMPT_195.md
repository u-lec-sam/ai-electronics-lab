Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-16_LIVE_REFRESH_195.md and memory/NEXT_TASK_PROMPT_195.md, plus the Session 195 terminal checkpoint comment in PR #3. Refresh actual PR #3/work-branch HEAD, all 11 refs, main, PR #3/#4 states/comparisons, active Blob SHAs, exact-SHA Push/PR electronics-lab-ci and parser-prototype metadata/workflows, and combined status. Never assume recorded SHAs remain current.

Session 195 made a documentation-only correction to projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md:
- TRIP_LATCH_CLEAR is explicitly the MCU request net only; physical latch, clear interlock, accepted-clear feedback and safe re-arm remain NOT CAPTURED / NOT VERIFIED.
- nDESAT/OCP default state, polarity and loss-of-supply behavior are TBD against an exact selected driver; fail-safe behavior NOT VERIFIED.
- detect + isolation + Trip Zone + gate disable is a conceptual candidate-path study budget, not a configured/measured AEL chain. ≤2 µs remains AEL_ASSUMPTION.
Re-fetch and verify the actual changed file and exact commit metadata.

Session 195 starting-HEAD CI on 5be69d57f236dd29b9d19c7f8cdc29d0cae473c5:
- Push electronics-lab-ci 49702454760 SUCCESS, 9/9 jobs; Jobs inspected once.
- PR electronics-lab-ci 49702460746 SUCCESS, 9/9 jobs; Jobs inspected once.
- PR parser-prototype 49702460722 SUCCESS, 1/1 job; Jobs inspected in Session 193, do not inspect again.
- Workflows 432348368 and 452304391 ACTIVE; combined status empty.
These runs apply only to the starting SHA. Inspect exact-new-HEAD run metadata. No polling. Inspect each Jobs endpoint exactly once only after independently confirming completion. Do not commit while either exact-new-HEAD electronics-lab-ci run is queued/active.

Preserve asynchronous Trip Zone as documented MCU capability, not a configured AEL route. GPIO/Input X-BAR selection, direct TZ vs ePWM X-BAR, ePWM instance, TZSEL source, TZCTL action, qualification and register configuration remain NOT CAPTURED / NOT VERIFIED. Required hardwired independent fault latch/inhibit = REQUIRED ARCHITECTURE / NOT CAPTURED / NOT VERIFIED.

Preserve SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 body NOT READ / NOT SIGNED OFF. Actual MCU REVID unknown; Rev.0 errata conditional on actual REVID; DCxEVTy.force advisory conditional on exact Digital Compare asynchronous force path. Preserve ADC Chapter 16, OPAx320 SBOM437G Rev.G, shunt/Kelvin, AMC1300B GND1, AMC1311B divider/reference, gate-driver, isolator, source-domain, fault-output, Trip routing, latch/clear/re-arm and safe-recovery gates.

NO-CHARGE / NO STACK / NO POWER. No physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact. PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete.

At closeout re-fetch changed files, commit metadata, branch ref, all 11 refs, PR states/comparisons, exact-new-HEAD Push/PR/parser metadata/workflows and combined status. Inspect each Jobs endpoint exactly once only after independently confirming completion; no polling. End with exact SHA, CI evidence, remaining gates, and two adjacent real controls using one canonical prompt.
