# Experiment 0007 — Hysteretic diode-state event convergence

Date: 2026-12-02  
Reference implementation: six-diode midpoint model and independent active-set MNA / RK4 reference  
Safety boundary: **NO STACK / NO POWER**; simulation and documentation only.

## Question

The existing resistive-load regression checks raw phase-current sign-crossing events. Its event-key equality assertion fails as timestep is refined. Are those raw crossings physical commutation events, or are they dominated by zero-current sign chatter? Can the existing hysteretic diode conduction-state thresholds provide a more stable event definition?

## Method

- Use the same equivalent-resistive Lian-matched operating point, one line cycle, zero diode drop and timesteps 0.50, 0.25 and 0.125 µs.
- Run the existing six-diode midpoint model and the independent active-set MNA / classical RK4 reference.
- Extract raw phase-current sign crossings from both sampled current waveforms.
- Separately extract upper/lower diode conduction-state transitions using the existing model thresholds: transition-on = 0.50 A and transition-off = 0.25 A. The diagnostic applies the same hysteresis state machine to each model's sampled phase currents. This is a diagnostic post-process; no production solver or threshold was changed.
- Compare scalar waveform metrics and transition counts. The original raw zero-event assertion remains unchanged and failing.

## Results from exact PR CI #46808670972, SHA 0dd9c49f46c0244023503c7f8b80c5c7482904b9

| Timestep | Six-diode raw crossings | Active-set MNA raw crossings | Six-diode hysteretic transitions | Active-set MNA hysteretic transitions |
|---:|---:|---:|---:|---:|
| 0.50 µs | 9,952 | 2,472 | 19,931 | 1,638 |
| 0.25 µs | 19,881 | 4,860 | 3,004 | 24 |
| 0.125 µs | 39,980 | 9,616 | 24 | 24 |

Raw crossings approximately double each time the timestep halves in both models, with the six-diode model producing about 4.1× as many as MNA. They are therefore not a stable discrete commutation-event count.

The hysteretic transition count is also timestep-sensitive at coarse steps: both models show excessive transitions at 0.50 µs, and the six-diode model still shows excess transitions at 0.25 µs. At 0.125 µs, both models report 24 transitions total (12 upper-group and 12 lower-group changes), with two on/off events for each phase/group key. This is evidence that a sufficiently fine timestep resolves the discrete conduction-state transitions; it does not yet prove event-time convergence.

At 0.125 µs, six-diode minus MNA scalar waveform differences were:
- VDC mean: +0.003344 V
- VDC ripple: −0.104334 V
- Rectifier peak: −0.063240 A
- Rectifier RMS: −0.027964 A
- Capacitor RMS: −0.053584 A

These scalar differences trend smaller as timestep is reduced from 0.50 to 0.125 µs.

## Other exact-SHA CI evidence

- Qrr stress-only/no-feedback probe: SUCCESS.
- Lian matched waveform/harmonic regression: SUCCESS.
- Isolated midpoint-vs-RK4 cross-check: SUCCESS in 32.854 s (coarse midpoint 5.217 s, fine midpoint 10.532 s, RK4 reference 17.105 s). This method is not the historical 30-minute stall cause.
- KiCad: SUCCESS — 47/47 schematic pin-to-net assignments across 14 components; 47/47 PCB pad-net matches across 14 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations, 40 expected unconnected pads at the no-copper placement checkpoint, 0 footprint errors.
- Full scaffold failed before running tests because the heartbeat runner's explicit top-level directory required evals to be an importable package. The follow-up runner retains the repository root on sys.path but restores the original unittest discover -s evals import context.
- Resistive raw zero-event probe: FAILURE at the original event-key equality assertion. No assertion was weakened.

## Interpretation and limits

1. Raw current sign changes close to zero are not equivalent to diode conduction-state transitions. Counting every sign reversal creates a timestep-dependent event list.
2. Hysteresis gives a more physically meaningful state definition, but coarse timesteps still create spurious state transitions. The 0.125 µs match is promising, not a release criterion.
3. At 0.125 µs the six-diode and MNA event counts match, but their chronological ordering can differ for near-simultaneous transitions. The next probe sorts events by phase/group/action and compares event times per key, then refines from 0.125 to 0.0625 µs.
4. Do not replace or relax the existing raw event-key assertion yet. Keep it as an explicit failing diagnostic until a reviewed change defines the intended event observable and a justified tolerance.
5. Do not infer electrical hardware safety, device ratings, or physical validation from these simulations.

## Next steps

- Run the 62.5 ns MNA comparison and report per-key event-time deltas between 125 ns and 62.5 ns for each model.
- Run the corrected full unittest heartbeat runner to identify the later method responsible for any long-running full-suite job. RK4 has been ruled out as the immediate slow method.
- Only after event semantics are reviewed, propose a separate regression test for hysteretic diode-state event timing; preserve the existing raw crossing test and all KCL/branch-current/waveform assertions until that decision is documented.
