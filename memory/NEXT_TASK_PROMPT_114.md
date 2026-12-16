Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read `memory/SESSION_2026-12-11_LIVE_REFRESH_113.md` at initial Session 113 record commit `ab99ffb163b37a48934e8616d35771fd32a45b6c` (Blob `d4cebc1480f6fddacec55c6541da7a3ca829d646`). Then fetch the latest branch version of that record to read its terminal closeout appendix. Only after reading the record, refresh actual HEAD, all 11 refs, main, PR #3/#4, and current active document Blob SHAs.

Every branch-mutating write must explicitly target `agent/ael-002-48v-modular-servo-brief` and be followed immediately by live branch-ref verification matching the returned commit SHA. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged.

Session 113 initial record commit: `ab99ffb163b37a48934e8616d35771fd32a45b6c`. Session 113 changed 15A formula-rendering commit: `2e8cfba144fe5a5a12e53cb75af7c0feaefbd447`, Blob `f99fa10cff1f344032226413118c9035de3a7eda`; Academy checklist commit: `29a1333ff65ce384fcfc3abc7012233dedf6089f`, Blob `38a2badf7eef6e7ceb5072ff59ead3c7252664b4`. The latest terminal SHA and final CI are in the Session 113 record appendix; do not assume these earlier SHAs remain HEAD.

Session 113 corrected five malformed display-math blocks and related LaTeX notation in §17 of `docs/academy/15A-adc-sampling-and-conversion-foundations.md`, then added a recurring formula-render validation item to `docs/academy/LESSON_REVIEW_CHECKLIST.md`. Static exact-file verification passed. Exact-head Push run `48724588919` and pull_request run `48724597500` were inspected once each at commit `2e8cfba144fe5a5a12e53cb75af7c0feaefbd447`; both had a mix of in-progress and successful jobs, so no overall CI pass is claimed. These runs do not validate later commits. No polling.

Continue with source-backed Academy/engineering contract work. The official TI SPRUIW9C Rev.C Chapter 16 body remains unavailable; the Japanese-locale route exposed TOC/index locators only. Do not infer register semantics, reset/access values, ADC configuration or timing from TOC. Attempt official TI retrieval only if a genuinely new access route is identified. Preserve all open gates and candidate-only values in the Session 113 record.

Preserve:
- TRM OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; SOC/priority/trigger/ACQPS/clock/interrupt/DMA/aperture/VBUS cadence/PWM deadline TBD.
- SPRSP61C Rev.C ADC architecture and Figure 6-45 preconditions remain separate datasheet evidence.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- AMC1300 GND1 separate trace to shunt INN-side outer lead; INN inner Kelvin lead; exact four-terminal topology and high-side supply reference OPEN. Never short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
- AMC1311 high-side reference and divider return TBD.
- CTRL-02 GND global-label expected count 13 due C201/C203/C205 bypass returns; never weaken assertions.
- Preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`.
- L1/L2 repository evidence distinct from L3/L4 host UI evidence; ChatGPT rendering/touch NOT VERIFIED.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

At closeout, re-fetch every changed file and exact Blob SHA, all 11 refs, main, PR #3/#4 and ahead/behind, exact-final-HEAD Push and pull_request workflows once each, combined status, and Jobs once only for newly surfaced run IDs. No polling and no stale CI transfer. Record pending/no-run/empty status honestly. Continue independent productive work rather than waiting on CI.
