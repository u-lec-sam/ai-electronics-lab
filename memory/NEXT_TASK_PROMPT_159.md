Continue AI Electronics Lab from actual live GitHub HEAD.

First read memory/SESSION_2026-12-15_LIVE_REFRESH_159.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_159.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume recorded HEAD remains current.

Session 159 established:
- Start PR #3 HEAD 77b6e9ac755f8746b98cb4420077988c4aea23df; main d273b9be56a63566d9a2f684760cdd34ed0b7da2. PR #3 Open/Draft/Unmerged, 2,598 ahead / 6 behind, 448 changed files. PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind main, 11 changed files. All 11 refs and exact SHAs are in SESSION_2026-12-15_LIVE_REFRESH_159.md.
- Exact-start-HEAD Push electronics-lab-ci run 49413477482 and PR electronics-lab-ci run 49413485386 target exact SHA 77b6e9ac755f8746b98cb4420077988c4aea23df and are in_progress. Each Jobs endpoint was inspected once; several jobs succeeded but scaffold and long-running event probes remained in progress. PR parser-prototype run 49413485378 completed success, 1/1. Combined status zero contexts. No polling; no full CI pass claim.
- Test file Blob 5b3cf1850eeb3921708828dcf3cb7a5a8ef01e84; method name test_adc_lessons_15a_to_15d_have_balanced_math_delimiters; tuple includes 15A–15D. Scanner, assertions and test behavior unchanged by the one-line name correction.
- Runner Blob 11a56b8c07649571abbbd56a53491447e6c1b78f discovers evals/test_*.py, including the renamed test. CI workflow Blob e93206f317603065da9edc122e120de0720b7992. Targeted result not separately reported; scaffold was in progress.
- Source review found no exact shunt manufacturer MPN, four-terminal drawing/numbering, footprint, thermal/pulse/TCR data. RSH_U/V/W remain logical-only; AMC1300B physical GND1-to-INN-side outer lead mapping BLOCKED.
- No exact gate-driver MPN or primary-source electrical contract for AEL 380/650-V bus. ISO7741F remains a digital isolator only; gate-driver selection BLOCKED.
- Preserve ADC Ch16 OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, AMC1311B divider/reference TBD, AMC1300 common-mode vs CMTI, suffix/stock provenance, amplifier delay vs settling/trip latency, logical-vs-physical validator boundary and 15D software-vs-hardware protection separation.
- No engineering or hardware files changed. NO-CHARGE / NO STACK / NO POWER.

Next:
1. Refresh live HEAD and inspect exact-SHA CI once; no polling. If exact-SHA CI completed, report each job result. If still running, report pending/in-progress honestly. Do not transfer results across SHAs.
2. Determine whether authorized workflow dispatch/retry becomes available; do not use unavailable or unsafe methods. Targeted test and full suite are not verified until actual test/job results are available.
3. Continue source-only review for exact shunt drawing/MPN/thermal data and gate-driver primary-source electrical contract; preserve BLOCKED absent evidence.
4. Keep PR #3/#4 Open/Draft/Unmerged. Update only PR #3. Re-fetch changed files and report Blob SHAs. No merge/rebase/force-push/delete. No physical work, hardware access, external contact, assembly, routing, energization, motor drive, flashing or HIL.