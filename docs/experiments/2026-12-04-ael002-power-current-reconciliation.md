
## Final checkpoint for current code tree — 2026-12-04

- Current exact branch HEAD: `eb64f9ace04972e508a3f7ca912857597ddecaee`; current branch tree `a4b2d15b4549b8665339023fc97fdf50b70313f9`. Branch was re-fetched after the repair commit.
- Code-tree consistency repair is now present in this HEAD: shunt source test asserts the U/V/W loop templates; PWR-01/PWR-02 switched models default to 80 samples/period and include 40→80 convergence tests; CTRL-01 symbol validator compares all 100 package pin names with the TI SPRSP61C Rev.C CSV; strict KiCad netlist validator requires U1 pins 1..100 in the hierarchy; dedicated CTRL-01 pin-map regression added.
- Exact-head CI for `eb64f9ace04972e508a3f7ca912857597ddecaee`: Push #2232 / run `47253127969` pending; PR #2233 / run `47253134249` pending. Each queried once. No polling. No test or KiCad pass claimed for this SHA until jobs finish and logs/artifacts are inspected.
- Prior exact SHA `7ba85f4...`: KiCad 9.0.8 hierarchical netlist and strict validators succeeded, ERC/DRC policy accepted; scaffold had 154 tests with one source-contract failure. Four physical-symbol pin tests and three original switching tests passed. The test fix and convergence regression on current code still await exact-head CI.
- Loss/thermal/precharge/discharge sensitivities and Chapter 07 worked examples are recorded in PWR-01/PWR-02, Chapter 07, and SOURCE_REVIEW_REGISTER. They remain AEL_ASSUMPTION/MODEL_DERIVED, not part selections or sign-off.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**. No local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.

## Recovery checkpoint — code-tree consistency repair

- The latest tree audit at `92e901f6935de75849a865d41b7843d03c45c44c` found that earlier commits created from a stale base tree had not retained some code changes described in the state notes. Those changes are being re-applied on top of the actual latest branch tree in this commit. Treat earlier narrative mentions as planned/attempted until the current exact-head CI verifies the re-applied files.
- Re-applied together: CTRL-03 shunt test now matches the validator's U/V/W f-string loop; PWR-01/PWR-02 switched-model defaults use 80 samples/period and enforce 40→80 convergence; CTRL-01 100-PZ symbol pin names are checked against the CSV; strict netlist validator checks all U1 pins 1..100 are present; a dedicated CTRL-01 symbol pin-map test is added.
- Latest code CI before this repair: `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` were in_progress at one-time lookup; `9b8dea3...` Push #2228 / `47252784731` pending, PR list empty. No polling. New repair SHA must have its own exact-head checks.

## Latest continuation — CTRL-01 package-pin audit and exact-head CI — 2026-12-04

- Branch re-fetched after each commit. Latest code commit `9b8dea3eb89418056e7d1d47cb3081b143e0e34f`; previous code commit `307361b59631534fb13a5c4e2d70e37cced789be`; power/thermal docs commit `caf499dc4848c205d2d7e87642abf708c8877b61`; test/model correction commit `103c2b2cd6f646e3e709c520576145773684e19e`.
- Exact-head CI observations (each SHA/event queried once; no polling): `103c2b2...` Push/PR returned no runs; `caf499d...` Push #2224 / run `47252466381` pending and PR run list empty; `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` in progress; `9b8dea3...` Push #2228 / `47252784731` pending and PR run list empty. Do not claim these new code changes passed until their own exact-SHA evidence is inspected; no polling.
- The initial `7ba85f4...` CI pair #2220/#2221 both failed only one scaffold test (154 tests, one source-contract mismatch) while the KiCad 9.0.8 job succeeded. All four CTRL-02/03 physical-symbol pin tests and all three initial switched-model tests passed. The four-terminal shunt netlist pin contracts themselves were confirmed correct in the exported netlist.
- Added CTRL-01 audit: all 100 pin names in `TMS320F280039C_PZ.kicad_sym` were independently compared against the 100-row SPRSP61C Rev.C package CSV and matched; a CI validator now enforces all 100 unique physical symbol pins match the CSV. The strict KiCad netlist validator now also requires U1 package pins 1..100 to all appear in the hierarchical netlist, including explicit unconnected pins.
- Switched PWR-01/PWR-02 models default to 80 samples per switching period; 40→80 timestep refinement regression added. Component loss/thermal, DC-link precharge/discharge and independent protection sensitivity calculations are in PWR-01/02 and Chapter 07, all explicitly provisional.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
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
