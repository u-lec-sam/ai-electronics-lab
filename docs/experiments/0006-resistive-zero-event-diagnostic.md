# Experiment 0006 — resistive-load current-zero event diagnostic

**Date:** 2026-12-02  
**Branch base:** `agent/ael-002-48v-modular-servo-brief`  
**Exact tested SHA:** `90239a99d285682dd902854e7bc18c0dba54d8ba`  
**Push CI:** [run #46797207876](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46797207876)

## Findings

### Exact-head job results

| Job | Result | Scope |
|---|---|---|
| `qrr-runtime-probe` | Success | Qrr stress-only/no-feedback invariance passed |
| `lian-regression` | Success | Isolated Lian matched waveform/harmonic regression passed |
| `kicad` | Success | KiCad CLI install, netlist export/verification, ERC, DRC and report upload completed |
| `resistive-zero-event-probe` | Failure | All three simulations completed; event topology assertion failed |
| `scaffold` | Cancelled | Repository tests cancelled after 30 minutes; later C syntax, JSON schema, parameter-store and payload-codec stages were skipped |

Qrr is not the stalled test. The exact-head Qrr probe completed both base and stressed simulations in 1.727 s and 1.811 s respectively. It reported 6,476 stress events, a 0.5 A triangular stress peak, `qrr_feedback_enabled=False`, and identical electrical metrics for base/stressed cases.

### Resistive zero-event probe

The isolated probe ran the same three model calls used by `test_resistive_load_current_zero_event_timing_converges`:

| Timestep | Wall time | Recorded current-zero events | Vdc mean (V) | Rectifier peak (A) | Rectifier RMS (A) | Capacitor RMS (A) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.50 µs | 1.524 s | 9,952 | 290.174685117 | 35.5617955535 | 17.5301647815 | 13.0844557898 |
| 0.25 µs | 3.172 s | 19,881 | 290.156381885 | 35.6323722896 | 17.7017474748 | 13.3409574017 |
| 0.125 µs | 6.441 s | 39,980 | 290.1383212 | 35.7955300884 | 17.8068108156 | 13.4910904303 |

All simulations finished in about 11.14 s total. The probe then failed at the unchanged assertion that the ordered `(phase, direction)` event-key lists must be identical across all three time steps. Event counts approximately double as the timestep halves. This is evidence of timestep-sensitive zero-crossing chatter or event over-counting in the current detector; it is **not** evidence that the electrical waveform itself has converged or diverged, and it does not yet identify the correct physical event sequence.

Do not weaken the event-key, timing, KCL, branch-current or waveform assertions. First print and inspect the actual ordered event keys/timestamps and compare the candidate events with the independent active-set reference. Any event-detector change must be justified by the model's diode complementarity conditions and retain the full six-diode KCL/branch constraints.

### Full scaffold cancellation — what is and is not known

In the exact-head scaffold log, the last printed test in `SixDiodeCapacitorInputTests` was `test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok` at 03:10:01 UTC. The job was cancelled at 03:39:41 UTC. No subsequent test-start line or final unittest summary is present.

The next method in name-sorted order is `test_resistive_load_current_zero_event_timing_converges`. However, the isolated probe executes its three matching simulation calls in about 11 seconds and fails its event-key assertion. Therefore the probe result does **not** explain the scaffold's 30-minute cancellation. The next method remains a candidate, not a confirmed root cause; do not claim that the resistive-zero-event method consumed the full 30 minutes.

The older run #46796443921 was also cancelled: Lian passed, Qrr probe failed only from the then-unfixed script import path, KiCad was cancelled during netlist export, and scaffold was cancelled during repository tests. The root-import correction is present in SHA 90239a99.

## Next actions

1. Add diagnostic output for each timestep's event-key counts, first/last event times and first differing event index; keep all assertions unchanged.
2. Isolate the exact unittest method in its own bounded job and compare its output with the script probe.
3. Compare the event sequence against the independent active-set MNA formulation before changing the production event detector.
4. Add per-test timeout/heartbeat instrumentation to localize the full-suite cancellation without reducing the existing 30-minute job timeout or skipping tests.
5. Re-run exact-head Push CI and separately inspect PR-triggered CI. No PR CI pass is claimed for this SHA.

## Other parallel work and constraints

- Chapter 07 now contains seven worked exercises with derivations, answers, unit checks and a self-assessment list. Source-by-source review and independent technical review remain open.
- AEL-002 native capture baseline and F280039C PZ package audit are recorded. The exact PZ PCB land pattern remains unverified; U1 footprint is provisional.
- **NO STACK / NO POWER.** No physical assembly, energization, motor drive, HIL or local-device access. PR #3 and PR #4 remain Open/Draft/Unmerged; never merge.


### Chapter 07 follow-up added after the CI run

The active Academy chapter was extended after the tested parent SHA with a seventh worked exercise on regenerative DC-link energy. For the hypothetical C=470 µF, V_initial=500 V and E_regen=20 J case: initial energy is 58.75 J, final energy is 78.75 J, and the energy-only final voltage is 578.88 V. A hypothetical 550 V ceiling leaves 12.3375 J of capacitor margin, so 7.6625 J requires another valid energy path. The arithmetic was independently recalculated; these are teaching values, not AEL-002 ratings. The new chapter edit has not yet been validated by exact-head CI.


## 2026-12-02 — correction after complete #46796443921 logs and method-order audit

Run #46796443921 (SHA `3dd6008fa3837f11bccd2cd0c345c0cc202aa7e5`) completed with overall failure: scaffold and KiCad jobs were cancelled at the 30-minute workflow boundary; Lian regression passed; Qrr probe failed at import (`ModuleNotFoundError: evals`) on that old SHA. The scaffold log's last completed test was `test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok` at 02:39:49 UTC, followed by cancellation at 03:09:22 UTC with no unittest summary. The KiCad job installed KiCad and exported the old 13-component netlist successfully: 43 schematic assignments matched 43 PCB pad nets across 13 footprints; cancellation occurred immediately after this export/compare step, so ERC/DRC were skipped.

**Corrected next-test order:** unittest sorts method names lexicographically. After Qrr, the next method is `test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence`, not the resistive current-zero timing method. It runs three cycles for coarse midpoint (0.50 µs), fine midpoint (0.25 µs) and fine RK4 reference (0.25 µs), with waveform and six branch-current comparisons. This is now the primary 30-minute-stall candidate. The resistive current-zero test occurs later in the class and remains a separate known failing convergence assertion; it is not the immediate post-Qrr test.

New diagnostics on the working branch: the RK4 test emits per-stage wall-time markers without changing assertions; an isolated exact-method job has a 10-minute cap; the full unittest runner emits TEST_START/TEST_HEARTBEAT/TEST_END lines every 30 seconds; an independent active-set MNA probe compares current-zero event keys/times and scalar waveform deltas for the three resistive timesteps. No solver, KCL, branch-current, event, waveform or timing assertion has been weakened.
