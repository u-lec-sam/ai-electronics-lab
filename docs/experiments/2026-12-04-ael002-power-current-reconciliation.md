# AEL-002 power input-current reconciliation — 2026-12-04

## Purpose
Reconcile differing 1P220 and 3P380 input-current calculations across product baseline and PWR studies without silently changing product ratings.

## Recomputed values

| Case | V | Pout | eta | PF | Iline RMS |
|---|---:|---:|---:|---:|---:|
| 1P baseline nominal | 220 V | 1 kW | .93 | .98 | 4.99 A |
| 1P PWR nominal | 220 V | 1 kW | .95 | .99 | 4.83 A |
| 1P baseline low line | 198 V | 1 kW | .93 | .98 | 5.54 A |
| 1P PWR low line | 198 V | 1 kW | .95 | .99 | 5.37 A |
| 3P baseline nominal | 380 V L-L | 5 kW | .94 | .95 | 8.51 A |
| 3P PWR nominal | 380 V L-L | 5 kW | .97 | .99 | 7.91 A |
| 3P baseline low line | 342 V L-L | 5 kW | .94 | .95 | 9.45 A |
| 3P PWR low line | 342 V L-L | 5 kW | .97 | .99 | 8.79 A |

Single phase: I=P/(V eta PF). Balanced three phase: I=P/(sqrt(3) VLL eta PF). The differences are explained by efficiency/PF assumptions. Baseline factors are retained for preliminary input-path sensitivity; PWR factors remain optimistic comparison values.

These values are not fuse, cable, connector, bridge, reactor or semiconductor ratings. Harmonics, inrush, overload duration, fault clearing, thermal impedance and ambient derating remain open.

At 650 VDC, ideal SVPWM maximum fundamental line-line RMS is 459.6 V. A 418-V high-line grid is 91.0% of that ideal ceiling. This is a control-reserve warning, not validated operating margin. The AFE model must include filter voltage, deadtime, grid imbalance, voltage-vector saturation and transient current control.

## Validation status
These are algebraic MODEL_DERIVED checks; no CI, simulation or hardware test is claimed for these numbers. Exact-head Push #2212 / 47248452230 and PR #2213 / 47248458735 were each queried once at starting SHA 46e5d7253ad49cc4c3b0d550340eae4605546cf1; both were in_progress. No local checkout or KiCad executable was used. PR #3/#4 remain Open/Draft/Unmerged. NO STACK / NO POWER.
