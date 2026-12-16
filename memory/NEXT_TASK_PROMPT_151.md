Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_151.md, including terminal closeout, and this prompt. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume the recorded HEAD remains current.

Session 151 established:
- Native CTRL-02 uses three ISO7741F DW-16 candidate symbols with explicit pin labels and EN1/EN2 on separate grounds; this is not gate-driver safe-off proof. Exact driver MPN/electrical contract remains BLOCKED.
- Native CTRL-03 has AMC1300B DWV-8, AMC1311B DWV-8, OPA320 DBV-5 and four-terminal Kelvin shunt placeholders. The strict pin contract labels all pins but does not prove the AMC1300B Kelvin reference topology.
- Material gap: TI AMC1300 Rev.D SBAS895D §9.2.2 / §10 requires INP/INN on inner shunt leads and a separate GND1 trace to the outer lead on the INN side. Current contract leaves GND1 on GND_FIELD_AFE_TBD and does not identify that outer terminal. Do not ground-bond or edit native CAD to guess.
- Exact AMC1300BDWV and AMC1311BDWV B-grade DWV-8 orderables are Active/Production in TI's 2026-02-06 addenda; current product pages show out of stock. Exact identity confirmed; stock not.
- TI SLYT762 documents low-side vs in-line trade-offs. Low-side is discontinuous (only low-side switch ON), near-zero common mode, no phase-to-GND short detection; in-line is continuous, supports phase-to-phase/phase-to-GND fault detection, but requires high common-mode/CMRR and typically isolation for AC-line-fed inverters. No AEL topology selected.

Next high-value no-hardware tasks:
1. Review official four-terminal shunt manufacturer drawings and exact orderable candidates already present in the repository. Determine whether a candidate drawing identifies the INN-side outer lead unambiguously. If not, retain BLOCKED and record the missing evidence; no guessed shunt MPN.
2. Reconcile the candidate shunt's force/Kelvin terminals with the AMC1300B INP/INN/GND1 reference requirement. Treat a separate GND1 trace to the INN-side outer terminal as a physical connectivity requirement, not a generic ground label. Do not edit native CAD, validator or net contracts unless exact part geometry and authoritative source evidence justify a fully traceable change.
3. Continue low-side vs in-line evaluation against explicit AEL system assumptions only. Keep measurement windows, common-mode range/transients, short-fault observability, isolation boundary, shunt thermal/pulse rating and control-loop sampling as separate criteria. Do not infer a winning topology from generic TI articles.
4. Keep AMC1300B/AMC1311B exact B suffix, grade and package provenance distinct from stock availability. No substitute and no BOM release.
5. Gate-driver interface remains BLOCKED; only progress if a primary-source exact gate-driver candidate is found. No invented thresholds, fault polarity, UVLO or timing.
6. Preserve ADC Chapter 16 OPEN / NOT SIGNED OFF, candidate-only IA=A0/IB=B0/IC=C0/VBUS=A1, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, all field/MCU ground separation, CTRL-02 GND count 13, malformed/restoration commits, NO-CHARGE / NO STACK / NO POWER.

Update only PR #3 branch: relevant design/Academy/source-review/capture docs, memory/PROJECT_STATE.md, docs/RECURSIVE_IMPROVEMENT.md, docs/PROJECT_DASHBOARD.md, memory/SESSION_2026-12-14_LIVE_REFRESH_152.md and memory/NEXT_TASK_PROMPT_152.md. Re-fetch every changed file and report exact Blob SHAs. Inspect exact-SHA Push and PR workflows/jobs once each if available; no polling and no CI transfer across SHAs.

PR #3/#4 must remain Open/Draft/Unmerged. No merge/rebase/force-push/delete. NO-CHARGE / NO STACK / NO POWER. No physical work, local-device access, external contact, assembly, routing, energization, motor drive, flashing or HIL. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.