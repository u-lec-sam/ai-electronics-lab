Continue AI Electronics Lab autonomously from actual live GitHub HEAD. Session 109 record: memory/SESSION_2026-12-11_LIVE_REFRESH_109.md, final closeout commit 10d12b86ebaed6a80109609a9d4c64e059017ed2 (Blob d8f04fb141d66731918fcee96f5bd7ee85e4c6b5). Read it first, then refresh actual HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs before relying on prior state.

Every branch-mutating write must explicitly target agent/ael-002-48v-modular-servo-brief and be followed immediately by live branch-ref verification. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged.

Session 109 added Section 18 to docs/academy/15A-adc-sampling-and-conversion-foundations.md:
- Commit 20ef99367140a08531c8d0cd2243a626f887f400, Blob 9d37fba38c9af93dc23ff74f03a41ca1fbbbd2e3.
- Official TI SPRSP61C Rev.C datasheet Table 6-12 (printed p.126) distinguishes module-scoped ADC clock/EOC/burst settings from per-SOC trigger/channel/acquisition-window settings; 12-bit and single-ended mode are fixed; reference choice is common to all modules; TI warns differing module-scoped settings can cause asynchronous operation. §6.13.3.1.1 says ADCINx single-ended input is referenced to VREFLO.
- This is datasheet architecture evidence only, not SPRUIW9C TRM register evidence and not a register recipe.
- No SOC/channel/priority/trigger/ACQPS/clock/interrupt/DMA/aperture timing or firmware setting was selected.

Session 109 exact starting HEAD ffa821211ad66812cae3aff22196159010027fd8:
- Push run 48715260475 completed success; Jobs inspected once, 9/9 success.
- pull_request run 48715268531 completed success; Jobs inspected once, 9/9 success.
- Combined status contexts empty.
Do not transfer these results to later SHAs.

Session 109 record commit 3f5c674ccab2ba7bee4ca7c9b834d711f21ac63b. Re-fetch its Blob SHA and current branch state. Query exact final-head Push and pull_request once each after all writes; inspect Jobs once only for newly surfaced run IDs. No polling. Do not re-inspect historical runs 48715260475 or 48715268531.

Official SPRUIW9C Rev.C HTML viewer retry at https://www.ti.com/document-viewer/lit/html/SPRUIW9C was inaccessible. Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset rows remain NOT RETRIEVED. Do not invent GUIDs, endpoints or page routes. Keep TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions separately. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.

Preserve Session 104 regression repair: CTRL-02 GND global-label expected count 13 due C201/C203/C205 bypass returns; duplicate test class and misplaced unittest.main guard removed. Do not weaken schematic/netlist/pin mapping/safety assertions.

Preserve analog blockers:
- AMC1300 GND1 separate trace to shunt INN-side outer lead, INN inner Kelvin lead; exact four-terminal shunt package/outer-lead topology and high-side supply reference OPEN. Do not short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
- AMC1311 high-side reference and divider return TBD.
- OPA320 actual circuit values and official OPAx320 SBOM437G Rev.G model unavailable; BLOCKED / NOT RUN.
- Preserve Session 93 malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- Keep L1/L2 repository evidence separate from L3/L4 host UI evidence; actual ChatGPT rendering/touch NOT VERIFIED.

No unsafe schematic/PCB/firmware changes. If TRM extraction remains blocked, continue source-backed Academy/contract work with explicit provenance and TBD labels. Re-fetch all changed files and record exact SHA, PR ahead/behind, exact-head CI and Blob SHAs at closeout.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Finish with identical Run next task and Copy for new chat controls.