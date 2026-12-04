

## Exact-head correction and engineering checkpoint — 2026-12-04

- Starting SHA `7ba85f45330d1a577393718412c7c70ac1c703dc`: Push #2220 / run `47250790764` and PR #2221 / run `47250797864` both failed; scaffold 154 tests had exactly one failure (literal-vs-loop shunt source assertion). All four physical-symbol pin-map tests and all three switched-model tests passed; remaining scaffold tests passed.
- KiCad 9.0.8 jobs succeeded on both runs: hierarchical netlist export, strict full-hierarchy pin-to-net and PCB-netlist validators, ERC/DRC policy. ERC: 10 errors / 131 warnings; DRC: 40 expected unrouted pads, one C11 library override warning, no hard geometry/clearance/silkscreen errors. Artifact `15802150045` inspected. This is not zero-error ERC or routed-board sign-off.
- Test correction plus switched-model timestep refinement committed as `103c2b2cd6f646e3e709c520576145773684e19e`; branch refetched at that exact HEAD. One-time exact-head Push and PR lookups returned no runs. No polling; no test pass claimed for this SHA yet.
- 40→80 samples/period refinement: PWR-01 peak/RMS changes 1.32%/0.27%; PWR-02 phase RMS/peak changes 1.19%/0.53%. Both model defaults now use 80 samples/period; a convergence regression was added.
- Additional loss/thermal/precharge/discharge sensitivity calculations are documented with explicit provisional assumptions; no device ratings or thermal pass inferred.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 hashes preserved: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.
## Latest exact-head checkpoint — 2026-12-04

- Latest engineering/docs commit: `67788d6e5aa724044ddccb4465b8b8822556a9c2`; exact-head Push #2216 / run `47250628097` was queued at one-time lookup; PR CI lookup returned no run.
- Latest state/CI closeout commit: `df0d708fcedbb26e9bd3e5b3d640f196bab51325`; Push #2218 / run `47250698874` was pending at one-time exact-head lookup; PR-triggered run list was empty. No polling. The Python tests and KiCad 9.0.8 job are not yet confirmed executed/completed for this SHA.
- PR #3/#4 each rechecked after the closeout commit: Open / Draft / Unmerged.
- The two requested tests remain in CI discovery: `evals/test_ael002_ctrl02_ctrl03_physical_sheets.py` and `evals/test_ael002_physical_symbol_pinmaps.py`; the new switched-model regression is also discovered. KiCad 9.0.8 must export the hierarchical root netlist, run strict pin-to-net validators and ERC/DRC; do not claim success until run/artifact evidence is inspected.
- Current branch HEAD was re-fetched as `df0d708fcedbb26e9bd3e5b3d640f196bab51325`.
- Run #7 generated blob IDs preserved exactly: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**. No local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.

## Exact-head CI observation after power-model commit — 2026-12-04

- Power-stage/documentation commit: `67788d6e5aa724044ddccb4465b8b8822556a9c2`; branch was re-fetched at this exact SHA after the atomic tree commit.
- Push workflow #2216 / run `47250628097` for this SHA was **queued** at the one-time lookup. No polling.
- No `pull_request` workflow run was returned for this SHA. No PR-CI pass is claimed.
- Therefore the two requested Python tests (`evals/test_ael002_ctrl02_ctrl03_physical_sheets.py`, `evals/test_ael002_physical_symbol_pinmaps.py`) and KiCad 9.0.8 hierarchical netlist/ERC/DRC have **not yet been verified on this SHA**. The new switched-model regression is also queued in the same scaffold test discovery.
- PR #3 and #4 rechecked: both Open / Draft / Unmerged. No merge.
- Run #7 hashes remain board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- Next: continue independent engineering while CI runs; inspect the resulting final SHA's Push/PR only once. Do not treat queued CI as test execution or KiCad validation.



## 2026-12-04 — source-document correction and switched-model expansion

The current branch was refreshed at `26cb89cb200e05a803065ff4099e263ba7d4cecf`. The input-current values are now reconciled in the source design docs and Chapter 07, not only in this experiment memo.

| Case | Nominal | −10% input |
|---|---:|---:|
| 1P baseline η=.93 PF=.98, 1 kW | 4.99 A @220 V | 5.54 A @198 V |
| 1P PWR η=.95 PF=.99, 1 kW | 4.83 A @220 V | 5.37 A @198 V |
| 3P baseline η=.94 PF=.95, 5 kW | 8.51 A @380 V L-L | 9.45 A @342 V |
| 3P PWR η=.97 PF=.99, 5 kW | 7.91 A @380 V L-L | 8.79 A @342 V |

The PWR-01 source doc now includes low-line inductor peak, CCM ripple, 2f bus ripple, capacitor ripple-current component, switching-state equations, component loss/thermal worksheet and independent protection checklist. PWR-02 now includes low/high-line current, modulation reserve, conservative PWM ripple envelope, reactor copper loss, bus energy/transient calculation, switched SVPWM model and component/protection worksheet. Chapter 07 now teaches the same assumptions and links to these design artifacts.

A new carrier-based Python switched model is added for the bridge-boost PFC and 2-level 3-phase AFE. Its ideal-switch scope excludes parasitics, device recovery, deadtime, detailed DC-link ripple/PLL/ADC delay and thermal networks. It is not PLECS, hardware, THD certification or device SOA proof. The new model regression complements the two physical CTRL-02/03 pin-map tests.

Source cross-check: TI SLUA896, TIDUBK8B, TIDUET4A and SSZTB75 support the CCM boost-PFC equations, current stress and 2f capacitor ripple method; TI TIDA-01606 supports AFE/dq architecture but is an 11-kW three-level T-type reference design, not an AEL-002 5-kW 2-level design. See SOURCE_REVIEW_REGISTER.

No exact-head CI or KiCad run is claimed until the post-commit Push/PR runs are fetched for the resulting SHA. Run #7 blobs unchanged: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.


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
