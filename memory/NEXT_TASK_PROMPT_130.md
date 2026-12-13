Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_130.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_130.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 130 confirmed:
- Exact code SHA 89279022bf437ea22f13fef2d425db3b7337c6e7 parser-prototype Push run 49178530960 and PR run 49178534418 both succeeded. Each tree-sitter-prototype job completed hash-pinned Linux wheel install, ABI report, existing validator regression suite and isolated parser/offset proof. The expanded boundary/corpus tests are confirmed on this exact code SHA.
- General electronics-lab-ci Push run 49178530954 and PR run 49178534447 on that code SHA were cancelled. Do not claim whole CI matrix green.
- Current documentation SHA 60048b276514108716a1228d0bd945a965d353d7: Push electronics-lab-ci run 49178782368 in_progress at one Jobs inspection (8/9 jobs success, MNA compare in progress); PR parser-prototype run 49178788048 success; PR electronics-lab-ci run 49178788052 in_progress at one Jobs inspection despite all nine jobs appearing completed successfully. Combined status contexts empty. No polling and no SHA/result transfer.
- Production validator, validator tests, production dependency set and parser workflow unchanged.
- PyPI provenance remains absent for pinned Tree-sitter distributions. Controlled internal source build requires immutable source/submodule, pinned backend/toolchain/runner, explicit ABI/flags, clean isolation, exact output hashes, tests, signed internal provenance and ideally independent rebuild. Not implemented. No production adoption/integration.

Next task:
1. Refresh live state and inspect exact current HEAD Push and pull_request workflows once each, combined status separately, Jobs once per surfaced run. Do not poll.
2. Preserve the separate code-SHA result above; do not rerun or transfer CI outcomes.
3. Continue no-charge provenance investigation only: determine whether a currently published compatible release with verifiable PyPI/SLSA attestations exists, or design a fully pinned internal reproducible source-build pipeline. No package install/adoption, no production dependency changes, no further corpus expansion.
4. Keep production validator unchanged. Any future integration requires separately documented provenance resolution/authorized exception and its own exact-SHA Push+PR evidence.
5. Update GitHub session record, project state, parser assessment, final SHA CI and Blob SHAs, PR state and next prompt. Every branch write must explicitly target agent/ael-002-48v-modular-servo-brief with expected parent SHA and force=false, then immediately verify the live ref. No merge/rebase/force-push/delete.

Preserve engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding and reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED without client evidence.

Every substantive response must emit actual adjacent Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.