# Session 173 — CTRL-02 trip timing notation and OST/CBC audit

Date: 2026-12-15 (KST)

## Start-of-session live refresh

- Read `memory/SESSION_2026-12-15_LIVE_REFRESH_172.md`, `memory/NEXT_TASK_PROMPT_172.md`, and Session 172 appendices in the response-control incident, operator preflight, operator loop, recursive improvement and PROJECT_STATE.
- Actual PR #3 HEAD: `1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a`; branch ref matched.
- PR #3 Open/Draft/Unmerged; 2,613 ahead / 6 behind main; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4 Open/Draft/Unmerged; HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`; 150 ahead / 7 behind main; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 refs re-fetched: PR #3 work branch `1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a`; ch07 exercise `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`; ci-closeout `0c50c282c03764f99cd58bf3c2481e846b3f221a`; ci-diagnostic `9ace4635a2d06342aae4f9f231ecd66034dc73c4`; ci-fixes `0dd9c49f46c0244023503c7f8b80c5c7482904b9`; ci-fixes2 `d31dccc67241b75c342a78262ec01ecf9b7d3584`; mna-heartbeat `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`; mandatory-session-closeout `e24134876728467a15a8d512511eb3c2ee1813e5`; one-button-operator-loop `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`; recursive-evaluation-bootstrap `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`; main as above.

## Exact-HEAD CI closeout for Session 172 commit

All run records target exactly `1f71a7a2def2cb9e7db8c7abc453cd7a0b7d851a`:
- Push electronics-lab-ci `49451647508`: SUCCESS, 9/9 jobs. Jobs endpoint inspected once; job IDs `152226308014`, `152226308200`, `152226308205`, `152226308246`, `152226308247`, `152226308262`, `152226308264`, `152226308334`, `152226308405` all SUCCESS.
- PR electronics-lab-ci `49451653531`: SUCCESS, 9/9 jobs. Jobs endpoint inspected once; job IDs `152226327212`, `152226327423`, `152226327428`, `152226327451`, `152226327497`, `152226327517`, `152226327519`, `152226327556`, `152226327690` all SUCCESS.
- PR parser-prototype `49451653507`: SUCCESS, 1/1 job `152226326594` SUCCESS; Jobs endpoint inspected once.
- Parser workflow `452304391` active. Combined status: 0 contexts. No polling and no CI transfer across SHAs.

## Work completed in this commit

1. Corrected the input-qualified minimum-width notation in `docs/experiments/2026-12-15-ael002-ctrl02-fault-trip-audit.md` to the unambiguous parenthesized expression `1 × (t_c(EPWMCLK) + t_w(IQSW))`. Refreshed the reviewed HEAD and linked the dedicated audit.
2. Added `docs/experiments/2026-12-15-ael002-ctrl02-trip-latch-ost-cbc-audit.md`, a source-bound audit for the F28003x selected MCU.
3. Corrected the interpretation of TI SPRSP61C Rev.C Table 8-1 printed p.231: it identifies CBC and OST feature support at summary level only. It does not define arbitration, flag semantics, clear ordering, CBC release, OST re-arm, TZA/TZB selection or safe recovery.
4. Bounded Figure 6-56 p.147, Figure 6-57 p.148, Figure 6-58 and §§6.14.1.1.2 / 6.14.1.1.3.1 p.149. The 25-ns MCU trip-to-PWM datum is not a full fault-to-switch-off budget; TZx input timing is specified for LOW pulses.
5. Re-fetched unchanged supporting artifacts: CTRL-02 child schematic `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`; circuit-design note `e7ce4f01e4681698567a0dc70698f0a1ac8f957f`; exact-part review `33fbb1feb514cbca384b000beaa60fbc827c9375`; control-board schematic `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`.
6. Updated Session 172 terminal closeout and PROJECT_STATE. Added this Session 173 record and next-task prompt.

## Engineering disposition / gates

CBC/OST feature support is source-verified. Detailed trip-source arbitration, TZFLG/TZCLR semantics, clear ordering, CBC release, OST re-arm, TZA/TZB action, GPIO/Input X-BAR/ePWM X-BAR configuration, latch-clear interlock and safe PWM recovery remain OPEN / NOT SIGNED OFF. Gate driver is not selected; UCC21520 is candidate-only. Preserve all existing shunt, AMC1300B, ADC Chapter 16, OPAx320 and AMC1311B gates. No schematic, net, label, firmware, PCB, BOM or hardware change.

NO-CHARGE / NO STACK / NO POWER. No physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact.

## Final closeout pending

The documentation commit and exact-new-SHA Push/PR/parser CI have not yet been created/observed. Re-fetch all changed files, commit metadata, all 11 refs, PR states/comparisons, exact-SHA runs and combined status before claiming completion. Do not poll; inspect each completed run's Jobs endpoint once. Do not commit while exact-head electronics-lab-ci is active.
