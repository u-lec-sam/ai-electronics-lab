Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-15_LIVE_REFRESH_169.md, memory/NEXT_TASK_PROMPT_169.md, docs/experiments/2026-12-15-ael002-ctrl02-fault-trip-audit.md, and PR #3 Session 169 terminal checkpoint comment. Refresh actual PR #3 HEAD, all 11 refs, main, PR #3/#4, active Blob SHAs, exact-SHA Push/PR CI, parser workflow and combined status. Never assume recorded SHAs remain current.

Session 169 read-only audit findings:
- TI SPRSP61C Rev.C §5.4.2 Figure 5-6 / Table 5-8 p.53 maps INPUT1→TZ1/TRIP1, INPUT2→TZ2/TRIP2, INPUT3→TZ3/TRIP3, INPUT6→TRIP6; INPUT1–14 are also available to ePWM X-BAR.
- §6.13 Figure 6-57 p.148 shows GPIO Async/Sync/Sync+Filter → Input X-BAR and separately selected ePWM X-BAR routes to ePWM trip inputs.
- §6.14.1.1.3.1 p.149 specifies active-LOW TZx pulse width: async minimum 1 tc(EPWMCLK), sync 2 cycles, input qualifier 1 cycle + tw(IQSW). Figure 6-58 p.149 says PWM state after TZ returns high depends on PWM recovery software.
- §6.14.1.1.2 p.149 specifies up to 25 ns trip-to-forced-PWM-output delay with 20-pF pin load; not total fault-to-switch-off latency.
- Design doc's nFAULT LOW remains a candidate convention only. Selected gate-driver output type/polarity is not established. Do not assume UCC21520 is selected.
- GPIO11/PZ52 and GPIO12/PZ51 are AEL_ASSUMPTION. No verified GPIO qualification, Input X-BAR channel, ePWM X-BAR mux, trip selection, TZ action, latch/clear/recovery register configuration exists. No schematic/net/firmware change.

Keep PR #3/#4 Open/Draft/Unmerged. No merge, rebase, force-push or branch deletion. NO-CHARGE / NO STACK / NO POWER. No hardware access, physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact.

Preserve unresolved gates: Bourns CSS2H candidates only; UCC21520 candidates only; RSH_U/V/W logical-only; AMC1300B GND1 map BLOCKED; ADC Chapter 16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1311B divider/reference TBD; gate-driver fault polarity/type, reverse isolator supply-loss behavior, GPIO/XBAR/Trip register setup, TZ latch/recovery all OPEN.

Next independent task: read-only review of the CTRL-02 fault-latch dominance, clear/re-arm behavior and ePWM one-shot vs cycle-by-cycle contract using only exact TI SPRSP61C Rev.C and selected-device evidence. Do not change electrical connectivity or assume a driver. Record exact source revision, printed page, table/figure, conditions and unresolved assumptions. Persist findings to GitHub only after exact HEAD/CI gate is checked.

Before closeout, re-fetch changed files, commit metadata, all 11 refs and exact-SHA CI. Record exact SHA, Blob SHAs, CI results and remaining blockers. Never poll; inspect each surfaced Jobs endpoint once only after run completion. Do not create another branch commit while exact-head electronics-lab-ci runs are active.

Session 170 transition: Session 169's exact-HEAD electronics-lab-ci runs completed SUCCESS (Push 49444915707 and PR 49444922462, each 9/9 jobs); parser-prototype 49444922456 is SUCCESS. The notation-only correction was made in the audit after the gate cleared. Continue with read-only CTRL-02 fault-latch dominance, clear/re-arm, and ePWM OST-vs-CBC review using only exact TI SPRSP61C Rev.C and selected-device evidence. Do not assume UCC21520 is selected. Preserve all existing safety and unresolved gates. Never poll; inspect surfaced Jobs endpoints once only after completion.
