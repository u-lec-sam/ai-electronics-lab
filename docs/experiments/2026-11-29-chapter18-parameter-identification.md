# Experiment — Chapter 18 parameter identification and commissioning contract

- Date: 2026-11-29
- Branch: agent/ael-002-48v-modular-servo-brief
- Baseline HEAD: 06b2ffddf4025ed524976f1347d84d010a3ef8a9
- Hypothesis: separating parameter definitions, identification observability, uncertainty, evidence grade and commissioning gates will prevent synthetic/vendor values from being mistaken for measured AEL-002 settings.
- Changes: Chapter 18, deterministic host tests, Academy index, root README, review checklist, source register, AEL-002 project contract, curated project memory and operator queue.
- Validation submitted: existing repository CI plus unittest discovery of evals/test_chapter18_identification.py. Exact-SHA CI result pending.
- Arithmetic checks: eight virtual examples include resistance temperature correction, RL inductance, flux/Kt convention, mechanical torque balance, reflected inertia, x4 encoder scale, Kt uncertainty and encoder quantization. Synthetic test vectors are analytically generated.
- Evidence cross-check: IEEE Access 2026 / Energies 2026 / IEEE TPEL 2021; ABB AN00300 / Mitsubishi servo training; NI / US Digital; NIST TN 1297 / ISO GUM; ST AN4894 Rev 12 / RFC 3385.
- Not performed: physical identification, local device access, target build, SIL execution, HIL, Bode/SFRA, timing capture, power application, board stacking or motor motion.
- Safety decision: NO STACK / NO POWER retained. Actual motor/load/encoder/power/instrument data remain TBD.
- Decision: accept documentary chapter and host-test candidate pending exact-SHA CI and independent review; do not promote any simulated parameter to MEASURED.
- Next experiment: Chapter 19 canonical parameter-store schema, CRC/atomic update, fault-injected rollback and synthetic SIL harness.


## CI failure and correction
- Push run #310 / ID 46198769849 and PR run #311 / ID 46198775005 on candidate SHA d2e1fdf7f4931e97ed67e84a63f52e1cf233190a both failed only in test_flux_and_torque_constant_convention.
- All other 17 discovered tests passed; project validation passed; C syntax step was skipped after the unittest step failed. KiCad install/ERC/DRC were skipped because native KiCad files are absent.
- Failure was a test expectation precision mismatch: the calculation uses rounded virtual back-EMF 50.265 V, yielding 0.848519993... N·m/A_rms, while the assertion expected 0.848528 to five decimal places. Corrected the expected rounded value to 0.84852; no test was removed or weakened.
- Re-run required on the next exact candidate SHA. Do not claim CI success until both push and PR runs complete successfully.

- Corrected the expected rounded RMS torque constant from 0.848528 to 0.84852; the calculated result from the rounded 50.265-V virtual back-EMF is 0.848519993... . The assertion remains at five decimal places and no test was removed.
- Push CI #315 / run 46198843125 on SHA 1c8a2578e828d115d7e5272839602bf19ddc406f passed all jobs. PR CI #316 / run 46198847165 was still in progress at this record. KiCad install/ERC/DRC skipped because native KiCad files are absent. Final exact-SHA push and PR runs must be verified after the checklist update.

## Final cross-chapter consistency and CI
- Rechecked Academy Chapters 00–17 and AEL-002 project docs. Chapter 06 uses \(\lambda_m\) for PM flux linkage and generic \(T_f\) friction; Chapter 08 uses \(\psi_f\) under amplitude-invariant Clarke/Park and peak phase current. Chapter 18 now explicitly maps \(\lambda_m\leftrightarrow\psi_f\) and distinguishes generic \(T_f\) from Coulomb-only \(T_c\).
- Push CI #324 / run 46198973783 and PR CI #325 / run 46198976523 passed on SHA 8df14ca45752044a4929adf8c5c986183811807f. All 18 discovered unittests passed; scaffold and KiCad jobs succeeded; conditional KiCad CLI/ERC/DRC were skipped because no native KiCad design files exist.
- This final evidence-record update changes HEAD; exact-SHA CI will be rerun and the ultimate SHA/run IDs recorded in PR #3.
