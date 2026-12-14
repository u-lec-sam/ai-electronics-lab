Continue AI Electronics Lab from the actual live GitHub HEAD.

First read memory/SESSION_2026-12-15_LIVE_REFRESH_158.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_158.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume recorded HEAD remains current.

Session 158 established:
- Start PR #3 HEAD 2c56e9464c91fa158730425c434ad3629aaebfb9; main d273b9be56a63566d9a2f684760cdd34ed0b7da2. PR #3 Open/Draft/Unmerged, 2,595 ahead / 6 behind, 446 changed files. PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind main, 11 changed files. All 11 refs and exact SHAs are in the Session 158 record.
- Start-SHA Push electronics-lab-ci 49412714753 pending / zero jobs; PR electronics-lab-ci 49412728482 pending / zero jobs; PR parser-prototype 49412728315 success / 1 of 1. These results apply only to the start SHA.
- On PR #3 only, changed the unittest method name from test_adc_lessons_15a_to_15c_have_balanced_math_delimiters to test_adc_lessons_15a_to_15d_have_balanced_math_delimiters. The tuple already included 15A–15D. GitHub compare proves exactly one insertion and one deletion in the single test file; scanner behavior, tuple, assertions and all other files are unchanged.
- Code commit SHA c5dba894d7789375f8889e6cf362a4d702f82c99; modified test Blob 5b3cf1850eeb3921708828dcf3cb7a5a8ef01e84.
- scripts/run_unittest_with_heartbeat.py Blob 11a56b8c07649571abbbd56a53491447e6c1b78f runs unittest discovery across evals/test_*.py. .github/workflows/ci.yml Blob e93206f317603065da9edc122e120de0720b7992 enables push and pull_request triggers and runs that complete suite.
- Exact code SHA CI lookup returned no Push runs, no PR runs, zero combined status contexts and no Jobs endpoint. No workflow-dispatch function is available through the connected GitHub interface. Therefore targeted unittest and full CI execution on code SHA are NOT VERIFIED. Do not claim pass, poll, or transfer older results.
- Preserve shunt MPN/terminal drawing/thermal data BLOCKED, AMC1300B physical GND1 outer lead mapping BLOCKED, exact gate-driver MPN/electrical contract BLOCKED, ISO7741F as digital isolator only, ADC Ch16 OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, AMC1311B divider/reference TBD and strict logical-vs-physical validator boundary.
- Preserve 15D ADC software/comparator hardware protection path separation and all unknown timing TBD. NO-CHARGE / NO STACK / NO POWER.

Next tasks:
1. Find an authorized way to observe or trigger exact-SHA Actions runs without polling; if unavailable, report the integration limitation clearly and do not represent CI as passed.
2. If exact-SHA CI becomes available, inspect Push and PR workflow metadata and each available Jobs endpoint exactly once; ensure the renamed 15A–15D test appears in the full scaffold suite and report its actual result.
3. Continue source-only review for exact shunt manufacturer drawing/MPN and exact gate-driver primary-source contract; preserve BLOCKED if absent.
4. Keep PR #3/#4 Open/Draft/Unmerged. Update only PR #3 branch. Re-fetch every changed file and report Blob SHAs. No merge/rebase/force-push/delete, no physical work, no hardware access, no external contact, no assembly, routing, energization, motor drive, flashing or HIL.