Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-15_LIVE_REFRESH_175.md and memory/NEXT_TASK_PROMPT_175.md, plus the latest PR #3 Session 175 closeout comment. Refresh actual PR #3 HEAD, all 11 refs, main, PR #3/#4, active Blob SHAs, exact-SHA Push/PR electronics-lab-ci, parser-prototype runs/workflow and combined status. Never assume recorded SHAs remain current.

Session 175 docs-only commit reconciles Session 174 closeout, updates both Trip Zone audits and PROJECT_STATE with official SPRZ496E Rev.E errata evidence, and adds Session 175 record/prompt. Verify exact new commit, changed-file Blob SHAs, commit metadata, branch ref, all 11 refs, PR states/comparisons, exact-SHA CI and combined status. Never transfer CI across SHAs. If either exact-SHA electronics-lab-ci is active, do not create another commit; do not poll; inspect each completed run's Jobs endpoint exactly once. Do not re-inspect already inspected PR/parser Jobs.

Continue seeking detailed §20.9 and Tables 20-75–20-81 from official TI SPRUIW9C Rev.C only: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. Locators §20.9 pp.2270–2275; tables pp.2421, 2423, 2425, 2427, 2429, 2430, 2431. Existing TI-hosted extraction stops around printed p.200. If still unavailable, document exact gap; never substitute unofficial/other-family docs.

Cross-check official F28003x errata SPRZ496E Rev.E (August 2026) against actual device REVID when evidence becomes available. Three ePWM advisories affect Revision 0: DCxEVTy.force may miss OST/CBC in async FRCSYNCSEL=1 path (conditional; workaround async FRCSYNCSEL/LATSEL=1 if present or synchronous FRCSYNCSEL=0); first three blanking-window cycles are not blanked; transition active-to-inactive in specified three-ePWM-clock interval after blanking-window end may glitch output. Do not assume physical silicon revision or applicability of Digital Compare path.

Exact C2000Ware 26.02 commit 699b8c6aa190cf7430a36bdcf7f5b1ea2e928063 confirms API/register mappings only, not full silicon semantics. Keep simultaneous-event arbitration/dominance, global/source clear interaction/order, CBC+OST coexistence, reassertion races, interrupt ordering, CBC release, OST re-arm, safe PWM recovery, GPIO/X-BAR/Trip setup, driver fault polarity/type and isolator supply-loss behavior OPEN / NOT SIGNED OFF. No firmware implementation.

Preserve gates: Bourns CSS2H candidates only; UCC21520 candidates only; RSH_U/V/W logical-only; AMC1300B GND1 map BLOCKED; ADC Chapter 16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1311B divider/reference TBD.

PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete. NO-CHARGE / NO STACK / NO POWER. No hardware, physical work, assembly, routing, energization, motor drive, flashing, HIL or external contact. No routine approval requests. End with exact SHA, commit/CI evidence, remaining gaps, and two adjacent real controls bound to one canonical prompt.
