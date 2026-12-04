# Chapter 07 — Lian 2008 equivalent-resistive-load DCM benchmark

**Date:** 2026-12-01  
**Branch:** `agent/ael-002-48v-modular-servo-brief`  
**Baseline:** current PR #3 branch content before this benchmark extension  
**Status:** implementation candidate; exact-head CI and GitHub closeout pending

## Hypothesis

The existing six-diode capacitor-input example uses a constant-power DC load. Lian, Perkins and Lehn (2008) analyze a capacitor-filtered three-phase diode bridge with an equivalent resistive DC load. A separately parameter-matched DCM benchmark should reproduce their published switching instants and turn-on bus voltage without changing the existing constant-power case.

## Source and reference conditions

K. L. Lian, B. K. Perkins, and P. W. Lehn, “Harmonic Analysis of a Three-Phase Diode Bridge Rectifier Based on Sampled-Data Model,” IEEE Transactions on Power Delivery, 23(2), 1088–1096, 2008, DOI 10.1109/TPWRD.2008.917671.

Paper DCM example: 120 V phase RMS, 60 Hz, R_s=0.001 Ω/phase, L_s=0.1 mH/phase, C=1000 µF, R_L=25 Ω. Table I sampled-data values: γ=0.72553 ms, η=1.6030 ms, v_dc(γ)=284.7951 V. PSCAD/EMTDC values are γ=0.73927 ms, η=1.6355 ms, v_dc(γ)=284.7908 V.

## Implementation

- Added `evals/lian_2008_resistive_load_reference.py`: one-sixth-period DCM model with two conducting diodes, source loop 2R_s/2L_s, capacitor and R_L discharge.
- Conduction interval is integrated with a separate RK4 routine; turn-on is found from the forward-bias crossing v_ll=v_dc; turn-off is located by bisection on i_d=0; periodic bus boundary is solved by scalar bisection.
- Added `iterate_transient_segments` to forward-iterate the 60° map from a transient initial condition until the periodic boundary converges.
- Added tests for Table I switching values, current-zero event time, 0.50/0.25/0.125 µs refinement, transient-to-periodic convergence, and waveform metric availability.
- Added explicit constant-power metadata to the existing six-diode solver and independent active-set MNA reference. Added configurable on/off hysteresis thresholds and linearly interpolated per-phase current-zero events; thresholds are diagnostic and do not feed back into the physical integration.

## Equations and assumptions

During the two-diode conduction interval:
- 2L_s × di_d/dt = v_ll(t) − 2R_s × i_d − v_dc
- C × dv_dc/dt = i_d − v_dc/R_L

During the nonconduction interval:
- i_d=0
- C × dv_dc/dt = −v_dc/R_L

The model is balanced, ideal-diode, DCM-only and uses the paper's one-sixth-period symmetry. It is not a six-independent-diode model, not the existing constant-power simulation, not the full analytical sampled-data Newton/Jacobian implementation, and not a PLECS/PSCAD run.

## Acceptance and verification

- Table I: γ, η and v_dc(γ) within explicit tolerances.
- Current-zero event time is γ+η and must converge with time-step refinement.
- Transient segment iteration must converge to the same periodic boundary as the direct periodic solution.
- Hysteresis tests must demonstrate counter sensitivity without changing phase-current waveforms or interpolated zero-crossing times.
- Existing KCL, six branch-current complementarity, independent active-set MNA and 0.50/0.25/0.125 µs constant-power regressions remain intact.
- Exact-head Push CI and PR CI must be inspected separately; changed files must be re-fetched and the complete diff reviewed.

## Limitations / next step

The paper's Table I provides switching instants and v_dc at turn-on, but the plotted waveforms/harmonic spectra require digitized figure data for a quantitative pointwise comparison. The current output's mean/ripple/RMS metrics are model-derived and are not values tabulated by the paper. Next extend the six-diode transient MNA model with a separate resistive-load law and compare the full phase-resolved waveform with the reconstructed DCM reference. Keep Q_rr symbolic and stress-only, all exact diode/capacitor series TBD, and **NO STACK / NO POWER**.

## Full six-diode resistive-load MNA extension

- Added `load_model="equivalent_resistive"` and required `load_resistance_ohm` to the full three-phase six-diode production solver. The default `constant_power` law and its 1 kW baseline remain unchanged.
- Extended the independently formulated active-set MNA reference to the same resistor law. It still enumerates upper/off/lower diode states and solves the floating neutral from KCL.
- Added a matched-condition regression using 120 V phase RMS / 60 Hz / 1 mΩ per phase / 0.1 mH per phase / 1000 µF / 25 Ω / zero ideal diode drop. It compares full-model scalar waveform metrics and checks every sample's phase KCL and diode complementarity.
- This is a code-to-code independent MNA comparison. It does not assert that the full-model waveform is pointwise identical to the paper's reduced two-diode DCM sampled-data solution; Table I switching instants remain tested by the separate Lian DCM periodic reference.
- Exact-head Push CI and PR CI are still pending; do not promote the candidate to verified until both are checked separately.

## Figure 10/11 harmonic reconstruction and digitization

- Inspected the author-hosted PDF images for printed pages 1093 and 1094. Figure 10 uses a 0–14 A linear axis and plots complex current space-vector harmonics at orders −17, −11, −5, 1, 7, 13, 19. Figure 11 uses a 0.01–400 V logarithmic axis and plots DC-link voltage harmonics at orders 0, 6, 12, 18.
- Added full-cycle reconstruction: repeat the 60° DCM segment six times, rotate the two conducting phase pair each sector, calculate the Clarke complex space vector, and extract Fourier coefficients. DC voltage harmonics are extracted separately.
- Approximate Figure 10 Sampled-Data bar reads (A): {−17: 0.95, −11: 5.10, −5: 11.10, 1: 13.30, 7: 9.30, 13: 3.20, 19: 0.90}. Model coefficients: {−17: 0.959, −11: 5.077, −5: 11.158, 1: 13.305, 7: 9.290, 13: 3.206, 19: 0.850}.
- Approximate Figure 11 Sampled-Data bar reads (V): {0: 290, 6: 7.8, 12: 1.55, 18: 0.22}. Model Fourier amplitudes: {0: 290.13, 6: 7.860, 12: 1.571, 18: 0.220}.
- Regression tolerances account for manual raster/axis reads: current max(0.25 A, 6%); voltage {0: 10 V, 6: 1.0 V, 12: 0.25 V, 18: 0.05 V}. These are visual digitization targets, not exact source tables.
- Added a test for these harmonic targets. CI has not yet run/been verified for the current exact HEAD.

## Event-grid waveform metrics and current-zero refinement

- Found that the reduced DCM waveform contains nonuniform sample spacing at turn-on/turn-off boundaries. Replaced unweighted sample-count mean/RMS with exact piecewise-linear time-weighted integration. For a segment with endpoints a,b and duration Δt, the mean integral is Δt(a+b)/2 and the square integral is Δt(a²+ab+b²)/3.
- Added a synthetic nonuniform-grid test with analytically known mean and RMS values.
- Extended the full six-diode zero-crossing detector to include a crossing whose right endpoint is exactly 0 A while avoiding duplicate events when the left endpoint is already 0 A.
- Added matched Lian-condition resistive-load tests at 0.50 / 0.25 / 0.125 µs. Tests compare event sequence by phase/direction and require timing differences to shrink under refinement. A separate 0.5/0.25 A versus 50/25 A hysteresis test requires identical electrical waveform and zero-event times while diagnostic group counters change.
- These remain numerical model regressions. No physical diode reverse recovery, parasitic commutation, or hardware switching is modeled. CI remains unverified for the latest exact head.

## Source-page reinspection correction

Reopened the author-hosted PDF at printed pages 1093–1094. The DCM parameter set is R=0.001 Ω, L=0.1 mH, C=1000 µF, R_L=25 Ω and 120 V phase RMS at 377 rad/s. Table I Sampled-Data values are γ=7.2553×10⁻⁴ s, η=1.6030×10⁻³ s and v_dc(γ)=284.7951 V. Figure 10 current space-vector bars are approximately 1, 5, 11.2, 13.3, 9.3, 3.2 and 0.9 A for h=−17,−11,−5,1,7,13,19. Figure 11 voltage bars are approximately 290, 7.8, 1.55 and 0.22 V for h=0,6,12,18. The zero-order target was corrected from the earlier rough 285 V read to 290 V; this remains a digitized plot estimate.

## Code-diff review and syntax correction

Inspected individual GitHub commit patches for the event-grid integration, endpoint-zero detection, and test changes. Diff inspection caught literal escaped newline characters in the two appended unittest files (which would have caused Python syntax errors); both were normalized to actual source newlines in dedicated follow-up commits. This was a source-level correction only; no test pass is claimed because exact-head Actions results remain unavailable through the current connector.

The independent active-set reference's `model_scope` metadata was also corrected to report `equivalent_resistive` when that load law is selected, rather than always saying constant-power. A regression assertion covers this metadata contract.


## Matched full-model waveform and harmonic cross-validation — 2026-12-01

- Added optional phase_angle_rad to the full six-diode production solver and independent active-set MNA reference. Default remains 0 rad; the Lian comparison uses −π/6 to align the line-to-line time origin. Initial DC-link voltage is seeded from the reduced DCM model's periodic bus boundary.
- Added analyze_three_phase_harmonics for Clarke complex space-vector current orders −17, −11, −5, 1, 7, 13, 19 and DC-link voltage orders 0, 6, 12, 18.
- The new matched test compares full six-diode VDC, rectifier-current and capacitor-current waveforms against the reduced two-diode DCM segment repeated over six sectors; compares all three phase currents and six diode branch traces between production midpoint and independent active-set RK4 MNA; and compares both MNA harmonic spectra. DC-link harmonic magnitudes are additionally compared against the reduced Lian DCM result.
- The harmonic analyzer receives a synthetic balanced three-phase fundamental plus known sixth-order DC ripple regression to verify normalization and order selection. The matched waveform test uses an integer 12,000 samples per 60-Hz line cycle to avoid DFT window leakage.
- Existing 0.50/0.25/0.125 µs current-zero timing test now prints the interpolated event times for each timestep in the CI test log, while preserving event order and timing-refinement assertions.
- Model-mode distinction: the reduced Lian reference assumes two conducting diodes in each DCM conduction interval and zero current in the off interval. The full six-diode MNA solves three phase-current states and all upper/off/lower diode-state combinations, so it can represent three-diode commutation overlap and other conduction patterns. Agreement is evaluated only for the matched DCM operating point; it is not generalized to CCM/overlap or reverse-recovery conditions.
- Q_rr remains a decoupled symbolic stress envelope. No physical device, parasitic, thermal or hardware validation is claimed.
- Exact-head Push CI and PR CI for the new candidate must be recorded separately after completion.


### Test runtime refinement

The matched DCM waveform/harmonic test now uses one periodic line cycle with exactly 12,000 samples (integer samples per cycle) rather than simulating a warm-up cycle plus a denser measurement cycle. The initial bus state is the reduced model's periodic fixed point, so a warm-up cycle is unnecessary for this matched case. This reduces active-set enumeration cost while retaining 12,000 samples/cycle; the independent 0.50/0.25/0.125 µs current-zero convergence test remains unchanged.


## 2026-12-02 — CI interruption and targeted recovery

- Baseline exact candidate SHA: `0913938f825e0ef3a158e37dadf2bf56b395db76`; Push run #1291 / ID `46663906996`.
- KiCad job succeeded; scaffold job was cancelled. The Lian matched waveform/harmonic test explicitly logged FAIL, but cancellation occurred before unittest emitted the traceback. Exact failing assertion is unknown.
- The Q_rr no-feedback test passed. The next alphabetical test is the three-step current-zero event convergence test; the log gap until cancellation suggests this may be the long-running test, but no standalone timing has been measured.
- Root cause of repeated Push cancellations: `cancel-in-progress: true` combined with multiple commits to the same branch while earlier workflows were still active. The assistant's repeated commit cadence caused avoidable cancellations.
- Recovery: set `cancel-in-progress: false`, add an isolated 5-minute Lian regression job, set the scaffold job timeout to 15 minutes, and add a contract test that protects these workflow properties.
- No scientific conclusion about the Lian mismatch is drawn yet. Do not relax thresholds, omit harmonic orders, or remove checks to obtain a green result.
- Next: inspect the isolated job traceback; correct the actual mismatch; then profile the current-zero convergence test and optimize only with equivalent event-order and timestep-convergence coverage.
- NO STACK / NO POWER; software/model validation only.


## 2026-12-02 — isolated failure traceback and timestep refinement hypothesis

- Exact candidate SHA `00aa4ced16a57be9add05dee3151688894b0c709`; Push workflow run `46769237358`.
- Isolated job `lian-regression` failed in 2.885 s at test line 352. Exact result: relative RMS error = 0.1252814657142626 for Lian reduced DCM waveform column 2 (capacitor current), against the existing 0.12 limit.
- VDC (column 0) and rectifier current (column 1) comparisons passed. The test stopped at capacitor current, so later production-vs-active-set waveform and harmonic assertions were not reached in this isolated run.
- Hypothesis to test, not yet accepted: the 12,000-sample/line-cycle midpoint integration grid may contribute enough discretization error to explain the 0.528-percentage-point threshold exceedance.
- Candidate refinement: use 30,000 integer samples per 60-Hz line cycle, retain all existing error limits, and print all three relative RMS errors before asserting. No threshold is relaxed.
- Next validation: exact-head isolated Lian job plus full scaffold and KiCad jobs. If mismatch persists, analyze time origin, periodic bus boundary, source-loop equivalence, energy integration and DCM/full six-diode conduction-mode limits.
- NO STACK / NO POWER; software-only analysis.


## 2026-12-02 — Lian 30,000 samples/cycle result and CI timeout diagnosis

- Candidate SHA `da6c1febaf158ecab16b8aa7cd77ffc7d37f54f1`, Push run `46769555420`: isolated `lian-regression` **SUCCESS**; exact job log reports 1 test / 9.462 s and relative RMS errors `{0: 0.0009337089330984141, 1: 0.0361232700602991, 2: 0.04744349699772158}`. DC-link voltage 0.09337% (limit 1%), rectifier current 3.6123% (limit 12%), capacitor current 4.74435% (limit 12%). All three pass; the 0.12 threshold is unchanged. The prior 12,000-sample capacitor-current error 0.1252814657 remains a recorded failure, not overwritten.
- Same Push run: KiCad job **SUCCESS** (netlist export/checks, ERC and DRC completed); scaffold job **CANCELLED** at its 15-minute job timeout while full unittest discovery was still running. Its log shows multiple tests passing, including independent active-set MNA, Lian matched waveform, Qrr stress-only and six-diode regression tests; no Python assertion failure is reported before cancellation. Overall Push CI is not green and the full suite remains unverified.
- CI diagnosis: scaffold's 15-minute timeout is insufficient for the current full test suite. Increase only this explicit bounded timeout to 30 minutes; preserve the isolated Lian 5-minute timeout, KiCad 20-minute timeout, `cancel-in-progress: false`, and every test/acceptance threshold. This is a runtime-budget correction, not a test relaxation.
- Independent audit: t=k·dt sample indexing matches the recorded state; strict two-diode source-loop and resistive DC-link equations reduce consistently to Lian's DCM model. Remaining work is to verify the full suite under the 30-minute bound and exact-head PR-triggered CI separately.
- Preserve 3-wire KCL, six branch-current direction/complementarity constraints, Qrr stress-only/no-feedback, reduced two-diode DCM vs full six-diode MNA boundary, PR #3 Open/Draft/Unmerged, PR #4 Draft, and NO STACK / NO POWER.


## 2026-12-02 — exact-head CI #1294 closeout and corrective action

- Repository: u-lec-sam/ai-electronics-lab; branch: agent/ael-002-48v-modular-servo-brief; inspected HEAD: 71e8be158f4ac432f2b0efda4b17956512bc795c; default main: 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #3: Open / Draft / Unmerged, head 71e8be158f4ac432f2b0efda4b17956512bc795c; PR #4: Open / Draft / Unmerged. No merge, rebase, stack, or local-device access.
- Push workflow run #1294 / 46777546941, event push, exact SHA 71e8be158f4ac432f2b0efda4b17956512bc795c: overall Completed / Cancelled, not green.
- lian-regression: Success. One test / 7.401 s. Relative RMS errors: VDC 0.0009337089 (0.09337%, limit 1%); rectifier current 0.0361232701 (3.6123%, limit 12%); capacitor current 0.0474434970 (4.74435%, limit 12%). The 30,000-sample-per-60-Hz-cycle matched test passes without changing thresholds. The prior 12,000-sample capacitor-current error 0.1252814657 (12.5281%) against 0.12 remains historical failure evidence.
- kicad: Success. Netlist validation reports 43 schematic pin-to-net assignments across 13 components and 43/43 corresponding PCB pad-net assignments across 13 footprints; no copper routing. ERC reports 0 violations (0 errors / 0 warnings). DRC reports 0 geometry violations, 37 unconnected pads, 0 footprint errors. The 37 unrouted pads are explicitly accepted only at the NO STACK / NO POWER placement checkpoint; this is not routed-board or powered validation. Artifact kicad-validation-reports-71e8be158f4ac432f2b0efda4b17956512bc795c (ID 15557500511; 5,212 bytes) was uploaded.
- scaffold: Cancelled after 30 minutes. Structure/table validation and F280039C symbol pin-type validation passed. The repository-contract test test_ci_preserves_running_jobs_and_isolates_lian_regression emitted FAIL because its assertion still expected timeout-minutes: 15, while the intentional workflow setting is now timeout-minutes: 30. This is a stale test expectation, not a reason to revert the bounded timeout. The test must assert 30 minutes; no assertion is removed and no engineering threshold is relaxed.
- The last visible unittest completion in the scaffold log was the Q_rr stress-only/no-feedback test at 00:18:21 UTC; no final unittest summary was emitted before cancellation at 00:47:34 UTC. Logs do not establish which subsequent test or process consumed the remaining time. Profile the full suite after correcting the stale assertion; do not speculate about the exact slow test.
- Exact-SHA check-runs show only the three Push jobs above. The PR-triggered workflow-run lookup returned no PR run; PR CI remains unverified, not passed.
- Corrective source change in this commit: update the repository contract to expect the existing 30-minute scaffold bound. Preserve cancel-in-progress: false, Lian 5-minute bound, KiCad 20-minute bound, all test coverage and numerical thresholds.
- Preserve three-wire KCL, all six diode branch-current direction/complementarity constraints, Q_rr stress-only/no-feedback, reduced two-diode DCM versus full six-diode active-set MNA boundaries, and the distinct constant-power / equivalent-resistive load laws.
- Safety: NO STACK / NO POWER. No physical assembly, power application, motor drive, HIL, or local-device access.

Next task: re-run exact-head Push CI after this contract correction; inspect the full scaffold job log and profile any remaining long-running suite segment. Check exact-head PR-triggered CI independently. Do not increase timeouts or reduce test coverage without measured runtime evidence.
