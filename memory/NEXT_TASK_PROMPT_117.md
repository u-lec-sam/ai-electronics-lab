Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read the latest branch version of `memory/SESSION_2026-12-11_LIVE_REFRESH_116.md` including its terminal closeout section. Only after reading it, refresh the actual work-branch HEAD, all 11 refs, main, PR #3/#4, and active document Blob SHAs.

Every branch-mutating write must explicitly target `agent/ael-002-48v-modular-servo-brief` and be followed immediately by a live branch-ref fetch confirming that the returned commit SHA matches the branch. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged.

Session 116 improvements:
- `scripts/validate_operator_response.py` now requires Run next task before Copy for new chat, with no intervening content, and requires the final continuation/improvement control to be terminal except for closing layout tags. Improvement descriptions must follow the continuation controls and precede the improvement action.
- The response validator self-test has two valid fixtures and thirteen negative fixtures. Repository contract tests add layout-wrapped positive coverage, order/adjacency/trailing-content negatives and an improvement-terminal negative.
- New `evals/test_academy_math_delimiters.py` statically scans ADC Academy 15A/15B/15C for balanced \\( ... \\) and \\[ ... \\] delimiters, ignoring fenced code and same-line inline code. It includes positive/negative fixtures. This is source syntax validation only, not equation semantic proof or host rendering.
- `docs/OPERATOR_RESPONSE_PREFLIGHT.md` and `docs/RECURSIVE_IMPROVEMENT.md` now document terminal/adjacent control placement and the math scan.
- `docs/SESSION_CLOSEOUT.md` now defines a canonical exact-SHA, per-write branch verification, re-fetch, one-time Jobs, no-polling and evidence-layer closeout gate.
- The ADC SOC proposal now explicitly clarifies that historical “TRM located” notes mean document identity/TOC locators only; Chapter 16 body, figure artwork and field rows remain NOT RETRIEVED.

Verify all tests through the exact final HEAD GitHub Actions. Do not claim tests passed before the exact-SHA Push/pull_request results. The scaffold discovers `evals/test_*.py` through `scripts/run_unittest_with_heartbeat.py`; the response validator self-test is a separate CI step. Inspect each newly surfaced run's Jobs endpoint once only. No polling.

Preserve:
- SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF. TOC/index metadata is not technical body evidence; no register semantics, reset/access values, ADC settings or timing may be inferred.
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; SOC/priority/trigger/ACQPS/clock/interrupt/DMA/aperture/VBUS cadence/PWM deadline TBD.
- SPRSP61C Rev.C ADC architecture and Figure 6-45 preconditions remain separate datasheet evidence.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- AMC1300 GND1 separate trace to shunt INN-side outer lead; INN inner Kelvin lead; exact four-terminal topology and high-side supply reference OPEN. Never short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
- AMC1311 high-side reference and divider return TBD.
- CTRL-02 GND global-label expected count 13 due C201/C203/C205 bypass returns; never weaken assertions.
- Preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`.
- L1/L2 repository/source evidence distinct from L3/L4 host UI evidence; ChatGPT rendering/touch NOT VERIFIED.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

At closeout, re-fetch every changed file and exact Blob SHA, all 11 refs, main, PR #3/#4 and ahead/behind, exact-final-HEAD Push and pull_request workflows once each, combined status, and Jobs once only for newly surfaced run IDs. If a run is absent, pending or has empty Jobs, record it honestly. No polling and no stale CI transfer. Record the exact final SHA and validation result in GitHub without creating a further branch commit after final CI. Continue productive independent work rather than waiting.
