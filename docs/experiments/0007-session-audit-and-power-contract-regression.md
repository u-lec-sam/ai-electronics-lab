# Experiment 0007 — session audit and AEL-002 power-contract regression

- Date: 2026-11-30
- Branch: `agent/ael-002-48v-modular-servo-brief`
- Previously validated baseline: `0aebc886bccfca4ffa68a76e3581913e5a63b320`
- Branch tip before this experiment: `1d3aca4215599b15a67d94ec43dd808f1314c423`
- Baseline Push CI: run `46381290175`, scaffold and KiCad jobs success. This does not validate subsequent documentation/test commits.
- Current-tip CI: exact-head Push run listing is unavailable through the connected GitHub Actions lookup; no PR-triggered run or combined status was returned for `1d3aca...`. Exact-head CI is unverified, not passed or failed.

## Observed repeatable process drift

1. PR #3's Korean recursive-improvement protocol required a single Run button while its operator queue already required Run and Copy controls.
2. The operator queue retained an obsolete historical candidate list that named 24-V and 48-V DC auxiliary inputs, conflicting with the source-neutral requirement not to assume those rails.
3. The mandatory standalone `docs/SESSION_CLOSEOUT.md` existed only on the separate PR #4 branch; it was absent from both `main` and PR #3 candidate branch because PR #4 remains unmerged.
4. PR #3 and PR #4 are diverged from current main: PR #3 is 576 ahead / 2 behind; PR #4 is 17 ahead / 1 behind. No rebase or merge was attempted.

## Hypothesis

Updating the Korean RIP and queue together, and adding contract tests, will prevent the most direct regressions: losing the copy control, allowing conversational-only completion claims, or reintroducing an assumed auxiliary DC voltage.

## Changes

- Updated `docs/RECURSIVE_IMPROVEMENT.md` to require both Run and Copy controls and make GitHub persistence, re-fetch verification, and exact-head CI a completion gate.
- Updated `docs/ONE_BUTTON_OPERATOR_LOOP.md` to remove the stale 24-V/48-V examples and keep the separate DC source range TBD.
- Added `test_rip_requires_dual_controls_and_verified_github_closeout`.
- Added `test_ael002_auxiliary_power_architecture_is_source_neutral`.
- Updated `memory/PROJECT_STATE.md` with branch divergence, source-document and native schematic inspection, CI limitations, and next blocker.

## Validation

- GitHub write operations and file re-fetch verification: all changed files re-fetched successfully after the sequential commits; final branch-tip verification is recorded in the appended project-state closeout.
- Python regression suite: not run in this environment; new assertions were reviewed in source but remain unexecuted until an exact-head CI run is observable.
- Exact-head Push/PR CI: connected GitHub lookup returned no PR-triggered runs and no combined status entries for the candidate SHA; the connector available in this session does not expose a repository-wide Push-run listing. Exact-head CI is **UNVERIFIED**; do not claim pass or failure.
- Native schematic review: re-fetched branch file; `+3V3_MCU`, `+1V2_CORE`, `VREGENZ` present; `+5V_IF` and `+5V_BUS_ISO` absent, consistent with optional rails not yet implemented.

## Decision and next step

Keep the source-neutral rail partition. Do not select regulator, fuse, connector, input protection, isolation working voltage or topology until the actual upstream source contract is known. Obtain source type, nominal/minimum/maximum voltage, available continuous/peak power, isolation relationship, startup/hold-up/brownout and transient/EMI envelope.

**NO STACK / NO POWER.** No physical assembly, energization, motor drive, HIL or hardware tests.


## Follow-up correction

- Reviewed the newly added regression assertions and tightened the stale-input check: the operator queue must state `Do not assume 24 V, 48 V` and must not contain the old phrase `separate 24-V or 48-V DC auxiliary source`.
- The test source was updated accordingly. This is a source-level correction only; execution is still pending exact-head CI.
