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

**Corrected next-test order:** unittest sorts method names lexicographically. After Qrr, the next method is `test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence`, not the resistive current-zero timing method. It runs three cycles for coarse midpoint (0.50 µs), fine midpoint (0.25 µs) and fine RK4 reference (0.25 µs), with waveform and six branch-current comparisons. It was the immediate post-Qrr method, but the isolated run completed in 32.854 s and therefore rules it out as the 30-minute stall cause. The resistive current-zero test occurs later in the class and remains a separate known failing convergence assertion; it is not the immediate post-Qrr test.

New diagnostics on the working branch: the RK4 test emits per-stage wall-time markers without changing assertions; an isolated exact-method job has a 10-minute cap; the full unittest runner emits TEST_START/TEST_HEARTBEAT/TEST_END lines every 30 seconds; the first attempt's explicit top_level_dir was not importable and has been removed while retaining the repository root in sys.path; an independent active-set MNA probe compares current-zero event keys/times and scalar waveform deltas for the three resistive timesteps. No solver, KCL, branch-current, event, waveform or timing assertion has been weakened.


## 2026-12-02 — exact PR CI #46808000480 results (SHA e04ff612e78ef5911085947149ac6466babc1ba1)

- **Qrr runtime probe: SUCCESS.** **Lian regression: SUCCESS.** **RK4 isolated test: SUCCESS** in 32.854 s (coarse midpoint 5.217 s, fine midpoint 10.532 s, fine RK4 reference 17.105 s). Therefore the immediate post-Qrr RK4 method is not the 30-minute stall cause.
- **Independent active-set MNA event comparison: SUCCESS.** Raw phase-current sign crossings at 0.50/0.25/0.125 µs were 9,952/19,881/39,980 in the six-diode model versus 2,472/4,860/9,616 in the independent MNA model. Both scale almost 2× per timestep halving; the six-diode model produces about 4.1× as many crossings. Thus raw sign-crossing lists are not a stable physical commutation event metric in either formulation. At 0.125 µs, scalar waveform deltas (six-diode minus MNA) were VDC mean +0.003344 V, VDC ripple −0.104334 V, rectifier peak −0.063240 A, rectifier RMS −0.0279636 A and capacitor RMS −0.0535836 A. These deltas trend down with finer steps; do not interpret the raw event-count growth as waveform divergence.
- **Resistive zero-event probe: FAILURE** at the unchanged event-key equality assertion. This remains a separate event-definition/convergence problem. New follow-up compares hysteretic upper/lower diode conduction-state transitions using the existing 0.50 A on / 0.25 A off thresholds against the independent active-set MNA waveform; it does not alter production assertions.
- **Scaffold: FAILURE in 1.245 s, not a timeout.** The new heartbeat runner omitted the repository root from `sys.path`, causing three test-module imports to fail with `ModuleNotFoundError: evals`. It also found the placement contract still expected 124 PCB pads, while C11 correctly raised the total to 126. Runner root path and test contract were fixed; discovery now uses the repository root as `top_level_dir`.
- **KiCad: FAILURE at netlist validation.** Schematic validator correctly found 47 assignments across 14 components, but PCB validator reported U1.24/U1.25 had `ADC_VREFHI_TBD` in schematic and no PCB net. Those two existing footprint pads are now assigned net 7 `ADC_VREFHI_TBD`. C11 adds two pads and the new three-pad reference net adds two disjoint islands; AGND adds one more pad island, so the placement-only DRC expected unconnected count is updated from 37 to **40**, not 39. Exact KiCad CI must confirm this calculated count.
- The full scaffold did not reach C syntax, parameter schema, parameter-store or payload-codec stages because it stopped on the early unit-test failure. Previous 30-minute cancellation root cause remains unresolved: RK4 is now ruled out as a slow method, and the corrected full-suite heartbeat must expose the later slow method. After the RK4 method, the next sorted method is test_independent_active_set_mna_reference_matches_dynamic_waveforms, followed by test_three_level_timestep_refinement; neither is confirmed as the stall cause.
- No assertions were weakened. The current zero-event equality check, KCL/branch constraints, waveform thresholds, and suite timeout remain unchanged.


### 2026-12-02 — exact PR CI #46808670972 KiCad and event results

The exact PR run on SHA 0dd9c49f46c0244023503c7f8b80c5c7482904b9 validated the new C11 capture: 47/47 schematic pin-net assignments across 14 components; 47/47 matching PCB pad-net assignments across 14 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations, 40 expected unrouted pad islands, 0 footprint errors. Artifact 15570271887. The C11 0603 footprint and actual effective capacitance/MPN remain provisional.

The independent MNA diagnostic showed hysteretic transition counts of 19,931/3,004/24 in the six-diode model and 1,638/24/24 in active-set MNA at 0.50/0.25/0.125 µs. At 125 ns both models have 24 transitions (12 upper, 12 lower); at coarser steps the state detector chatters. See Experiment 0007. The next run extends this comparison to 62.5 ns and reports per-key timing deltas.

The exact PR run overall failed because the scaffold heartbeat runner's top_level_dir was not importable and the raw zero-event probe retained its original failing assertion. The runner is corrected on the follow-up branch to preserve the original discover('evals') context. RK4 isolated test passed in 32.854 s and is not the historical 30-minute stall cause. The next method after RK4 is the independent active-set MNA dynamic waveform cross-check; the full suite heartbeat must continue localization.


### 2026-12-02 — post-Qrr isolation slice added

The corrected full-suite heartbeat runner now preserves the original unittest discovery context. Because the previous scaffold job remains in progress for an extended period and logs are only available after job completion through the current GitHub interface, a bounded 10-minute post-Qrr slice was added. It executes every method lexicographically after the Qrr test in the same test class and prints a 30-second heartbeat per active method. This is diagnostic-only and does not change tests or their assertions.



## 2026-12-02 — independent active-set event comparison expanded to 31.25 ns

- Extracted the full successful diagnostic-only MNA job log from PR run #1459 (workflow ID 46812310240, job ID 143227087948). At 0.50/0.25/0.125/0.0625/0.03125 µs, six-diode raw crossing counts were 9,952/19,881/39,980/80,467/160,622; independent active-set MNA counts were 2,472/4,860/9,616/19,559/34,420. Both grow roughly 2× per timestep halving, while the six-diode count is ~4.1× MNA. The raw event detector counts every sample sign reversal and ignores the solver's hysteretic conduction-state thresholds.
- Hysteretic upper/lower conduction-state post-processing (0.50-A ON / 0.25-A OFF) produces 24 events in both models at 0.125/0.0625/0.03125 µs (12 upper + 12 lower). At 0.50 µs both chatter; at 0.25 µs the six-diode model still reports 3,004 transitions while MNA reports 24. The 24-event count is therefore not a timestep-independent oracle at coarse resolution.
- Cross-model per-key maximum event-time difference shrinks from 23.75 µs at 125 ns to 9.625 µs at 62.5 ns and 3.875 µs at 31.25 ns. Six-diode timestep-convergence max event-time difference falls 14.125 → 6.53125 µs; MNA falls 5.9375 → 1.875 µs.
- Scalar waveform deltas (six-diode minus MNA) shrink at 31.25 ns versus 125 ns: VDC mean +0.001324 V, VDC ripple −0.028792 V, rectifier peak −0.016007 A, rectifier RMS −0.007448 A, capacitor RMS −0.014048 A. The MNA diagnostic job passed, but the overall PR run did not; the raw event probe still failed and KiCad DRC failed separately.
- See Experiment 0007 for the full table and limitations. Keep the raw event-key assertion unchanged until a diode-complementarity-based event contract is reviewed; preserve KCL, all six branch-current constraints and waveform tolerances.



## 2026-12-02 — exact PR HEAD #1554: raw-event failure and full-suite stall localized

**Exact revision:** PR #3 HEAD `d707205e3c69cb1a205f6b897ab911f2613756ca`; PR workflow run #1554 / ID `46825754407`. This is the exact SHA tested, not a synthetic merge SHA.

- The isolated `resistive-zero-event-probe` job (ID `143273443873`) ran the three production-model simulations successfully in 1.5925 s / 3.3212 s / 6.5095 s for 0.50 / 0.25 / 0.125 µs, with raw event counts 9,952 / 19,881 / 39,980. The unchanged ordered event-key assertion then failed: first difference index 6 for the first pair, index 0 for the second. The probe did not hang.
- The separate independent active-set MNA comparison job (ID `143273443200`) passed and completed the 31.25 ns sweep; see Experiment 0007 for raw/hysteretic counts, event-time convergence and waveform deltas.
- The full scaffold job (ID `143273443619`) completed repository structure and symbol pin-type validation, then entered unittest discovery. Its per-test heartbeat identifies the exact stall point: `SixDiodeCapacitorInputTests.test_resistive_load_current_zero_event_timing_converges`. It emitted heartbeats every 30 s for at least 1,740.7 s, then the operation was cancelled at 07:12:23Z; subsequent scaffold steps were skipped. This is the direct cause of the 30-minute full-suite timeout on this SHA, not a general silent CI wait.
- The same method's source calls `solve_lian_2008_dcm()` and the same three `simulate_six_diode_cap_input` steps as the isolated profile script, which completes in about 11.4 s in a separate job. Therefore the discrepancy is process/order/environment-dependent and is not yet explained. Do not infer which stage hangs. A follow-up commit adds explicit reference-start/reference-done and per-timestep start/done prints inside the unittest method so the next exact-head run can identify the blocked stage.
- Qrr, Lian, RK4 and MNA isolated jobs passed. The raw-event probe failed by design/known assertion. Full scaffold and post-Qrr slice were cancelled. Overall PR run #1554 failed.

**Next diagnosis:** inspect the new stage markers on the next full-suite run. If the full-suite method stalls but isolated profile remains fast, capture process CPU/memory and compare the in-process state after preceding tests; do not remove the method, skip it, loosen assertions, or raise the 30-minute timeout.
