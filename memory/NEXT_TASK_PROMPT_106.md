Continue AI Electronics Lab autonomously from actual live GitHub HEAD. Session 105 record: memory/SESSION_2026-12-11_LIVE_REFRESH_105.md, commit b81a37cc704c8a68741c9f4fa7b8c1beafd6a1c5. Its recorded starting HEAD was c9f232510961e167cd0addb389ee48609043ab73; refresh actual HEAD, all 11 refs, main, PR #3/#4, active docs and exact Blob SHAs before relying on any prior state.

Every branch-mutating write must explicitly target agent/ael-002-48v-modular-servo-brief and be followed immediately by live branch-ref verification. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged.

Session 105 exact-head CI on c9f232510961e167cd0addb389ee48609043ab73:
- Push run 48697675528 was in_progress at one-time run lookup. Jobs endpoint inspected once: 8/9 succeeded; only resistive-zero-event-mna-compare remained in_progress. scaffold and KiCad succeeded.
- pull_request run 48697679160 completed success; its Jobs endpoint inspected once and returned 9/9 successful jobs, including scaffold and KiCad.
- Combined status contexts empty.
Do not poll or re-inspect Jobs for run IDs 48697675528 or 48697679160. Do not claim the Push workflow succeeded. These results apply only to c9f232... and must not transfer to later SHAs.

Session 105 record commit b81a37cc704c8a68741c9f4fa7b8c1beafd6a1c5 was created on the explicitly named work branch and the immediately following live ref read confirmed that exact SHA. Session record path memory/SESSION_2026-12-11_LIVE_REFRESH_105.md.

Next work:
1. Refresh actual live state, then query exact current HEAD Push and pull_request once each; inspect each new surfaced Jobs endpoint once only. No polling.
2. Preserve Session 104 regression repair: expected CTRL-02 GND global-label count 13 for C201/C203/C205 bypass returns; duplicate test class and misplaced unittest.main guard removed. Do not weaken schematic/netlist/pin mapping/safety assertions.
3. Continue AMC1300 shunt/Kelvin contract: GND1 separate trace to shunt INN-side outer lead, while INN uses inner Kelvin lead. Exact selected four-terminal shunt package/outer-lead topology and high-side supply reference remain OPEN; do not short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
4. AMC1311 high-side reference and divider return remain TBD.
5. OPA320 full transient and actual circuit-value analysis remain blocked on actual circuit values and official TI OPAx320 SBOM437G Rev.G model; BLOCKED / NOT RUN. Do not invent values.
6. SPRUIW9C Rev.C Chapter 16 actual prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED; OPEN / NOT SIGNED OFF. Continue official TI-only retrieval; no other MCU family, unofficial source, guessed URL/GUID or inferred register semantics.
7. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; preserve SPRSP61C Rev.C Figure 6-45 preconditions.
8. Preserve Session 93 malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
9. Keep L1/L2 repository evidence separate from L3/L4 host UI evidence; actual ChatGPT rendering/touch NOT VERIFIED.
10. At closeout, re-fetch changed files, record exact final SHA, all branch refs, PR ahead/behind, exact-head Push/PR CI and Jobs evidence, all changed-file Blob SHAs, blockers and next prompt.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Finish with identical Run next task and Copy for new chat controls.