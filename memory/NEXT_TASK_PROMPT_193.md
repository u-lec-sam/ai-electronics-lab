Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-16_LIVE_REFRESH_193.md (Blob e085987361bacdb8c8e18b6183951aedeb015ed7) and the latest PR #3 Session 193 terminal checkpoint comment. Do not assume any recorded SHA is still current.

Refresh the actual PR #3/work-branch HEAD, all 11 refs, main, PR #3/#4, active Blob SHAs, exact-SHA Push/PR electronics-lab-ci and parser-prototype run metadata/workflows, and combined status.

Session 193 reviewed the CTRL-02/03 design note against docs/experiments/2026-12-15-ael002-ctrl02-fault-trip-audit.md (Blob 1a79c2361e8bff523b54e223a11e4f5a288739f9). The source audit states asynchronous Trip Zone is a documented MCU capability, not a proven current circuit route. GPIO/Input X-BAR selection, direct TZ vs ePWM X-BAR path, ePWM instance, TZSEL source, TZCTL action, qualification and register configuration remain NOT CAPTURED / NOT VERIFIED. The design-note wording was corrected to avoid implying an implemented comparator/Trip Zone route. Re-fetch and inspect the exact current version.

Session 193 exact-start-HEAD CI on 910310019e1502c838ad4b9301321841d7a38c46:
- Push electronics-lab-ci 49700902857 SUCCESS, 9/9 jobs.
- PR electronics-lab-ci 49700910421 SUCCESS, 9/9 jobs.
- PR parser-prototype 49700910416 SUCCESS, 1/1 job.
- Both workflows active; combined status empty.
These results apply only to that exact starting SHA, never to a later commit.

Preserve SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 body NOT READ / NOT SIGNED OFF. Actual MCU REVID unknown; Rev.0 errata conditional on actual REVID; DCxEVTy.force advisory conditional on exact Digital Compare async force path. Preserve ADC Chapter 16, OPAx320 SBOM437G Rev.G, shunt/Kelvin, AMC1300B GND1, AMC1311B divider/reference, exact gate-driver, isolator, source-domain, fault-output, Trip routing, hardwired latch/clear/re-arm and safe-recovery gates.

Required hardwired independent fault latch/inhibit = REQUIRED ARCHITECTURE / NOT CAPTURED / NOT VERIFIED. Software state, GPIO clear request, signal labels and candidate isolator channels do not prove a physical latch, accepted clear, configured Trip Zone path or independent gate-driver inhibit.

NO-CHARGE / NO STACK / NO POWER. No physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact. PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete.

At closeout re-fetch changed files, commit metadata, branch ref, all 11 refs, PR states/comparisons, exact-new-HEAD Push/PR/parser metadata/workflows and combined status. Inspect each Jobs endpoint exactly once only after independently confirming completion; no polling. End with exact SHA, CI evidence, remaining gates, and two adjacent real controls using one canonical prompt.