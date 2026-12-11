Continue AI Electronics Lab autonomously from actual live GitHub HEAD. Session 107 record: memory/SESSION_2026-12-11_LIVE_REFRESH_107.md, commit 7efcefc0dbd15ba6e573f98de4febf31e5bdbcf1 (Blob da5790f448178f107a7428951f9acc3338be4901). Session 107 refreshed all 11 refs, main, PR #3/#4 and active documents; read that record before proceeding, then refresh actual HEAD and every ref again before relying on any prior state.

Every branch-mutating write must explicitly target agent/ael-002-48v-modular-servo-brief and be followed immediately by live branch-ref verification. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged.

Session 107 updated docs/TI_SPRUIW9C_CH16_RETRIEVAL_STATUS.md in commit 2c6fa93ce659b3e9e98053bdf5fb18c2165a8b61 (Blob 971d787ad3209d0618fbb07e327e423be5cba7d6). The official TI HTML route https://www.ti.com/document-viewer/lit/html/SPRUIW9 is reachable and identifies SPRUIW9C Rev.C/F280039C, but current extraction provides only Chapter 16 TOC, not body. The official PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf currently extracts only through Chapter 3 / printed page 198; Chapter 16 tables/figures are TOC locators only. Actual Chapter 16 narrative, Figures 16-12–16-18 artwork and Tables 16-35–16-69 rows remain NOT RETRIEVED. Keep TRM OPEN / NOT SIGNED OFF. Do not infer register semantics, use other MCU families/revisions, unofficial sources or guessed URLs/GUIDs. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD.

Session 107 exact initial HEAD 8703e66771ba99a38c20f87a85f64a5d9f0fb4dc:
- Push run 48714037104: completed / success. Its Jobs endpoint was already inspected once while queued; do not re-inspect.
- pull_request run 48714042636: in_progress at one-time run-list lookup. Jobs lookup was attempted once in a combined retrieval call but its result was lost due an unrelated missing-file error; do not retry/re-inspect.
- Combined commit status contexts empty.
Do not transfer these results to later SHAs.

Session 107 commits:
- TI retrieval status update: 2c6fa93ce659b3e9e98053bdf5fb18c2165a8b61.
- Session record: 7efcefc0dbd15ba6e573f98de4febf31e5bdbcf1.
Re-fetch actual current files and CI at new HEAD. Query exact-head Push and pull_request once each; inspect Jobs once only for new run IDs. No polling.

Preserve Session 104 regression repair: CTRL-02 GND global-label expected count 13 due C201/C203/C205 bypass returns; duplicate test class and misplaced unittest.main guard removed. Do not weaken schematic/netlist/pin mapping/safety assertions.

Preserve analog blockers:
- AMC1300 GND1 separate trace to shunt INN-side outer lead, INN inner Kelvin lead; exact four-terminal shunt package/outer-lead topology and high-side supply reference OPEN. Do not short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
- AMC1311 high-side reference and divider return TBD.
- OPA320 actual circuit values and official OPAx320 SBOM437G Rev.G model unavailable; BLOCKED / NOT RUN.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions.
- Preserve Session 93 malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- Keep L1/L2 repository evidence separate from L3/L4 host UI evidence; actual ChatGPT rendering/touch NOT VERIFIED.

No unsafe schematic/PCB/firmware changes. If TI retrieval remains blocked, continue source-backed Academy/contract work and preserve explicit provenance and TBD labels. Re-fetch all changed files and record exact SHA, PR ahead/behind, exact-head CI and Blob SHAs at closeout.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Finish with identical Run next task and Copy for new chat controls.