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
