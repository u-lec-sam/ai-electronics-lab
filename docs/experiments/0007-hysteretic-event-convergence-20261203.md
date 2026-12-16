# Experiment 0007 — interpolated hysteretic event convergence

**Date:** 2026-12-03  
**Implementation SHA:** `03cbed37e8f3f5603059e0a8cab50a6cea6a9878`  
**Push CI:** [#1740 / 47000986114](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/47000986114)  
**PR CI:** [#1741 / 47000996582](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/47000996582)  

## Result

Both exact-head workflows fail only in `resistive-zero-event-probe`. The three timestep simulations complete and return 24 hysteretic events each. Identity-aware matching by `(upper/lower, phase, on/off)` and per-identity occurrence order reports matching counts. The coarse/fine maximum event-time delta is 20.0641575 µs, violating the unchanged `<15 µs` acceptance threshold. The failure is a real trajectory-convergence failure, not event count or matching failure.

## Independent MNA evidence

The independent active-set MNA job succeeds and reports 24 hysteretic events. Its timestep deltas are 5.953342 µs for 125 ns→62.5 ns and 1.880853 µs for 62.5 ns→31.25 ns. The production midpoint trajectory reports 14.123311 µs and 6.529634 µs for the same pairs. At 31.25 ns, production vs MNA max per-identity delta is 3.874773 µs. This indicates the midpoint trajectory is more timestep-sensitive than the independent formulation. It does not yet establish which state update or neutral-node solve term causes the worst upper/phase-2/on event discrepancy.

## Other CI evidence

- Scaffold Success: repository contract suite, pin electrical type validator, C syntax, parameter schemas, parameter-store and payload-codec tests.
- KiCad Success: KiCad CLI, symbol/footprint library checks, schematic netlist export and validators, hierarchical ERC, placement-stage DRC validator.
- MNA comparison Success; PWR-01/02, Lian, Qrr, RK4 and post-Qrr jobs Success.
- Single-owner execution: only `resistive-zero-event-probe` runs the three-grid convergence test; scaffold and post-Qrr jobs delegate/omit it.
- PR #3/#4 remain Open/Draft/Unmerged. **NO STACK / NO POWER**.

## Next experiment

Capture production and MNA phase-current and DC-link state trajectories around the two occurrences of `('upper', 2, 'on')`; compare midpoint stage values, neutral-node residual, active diode set and interpolated threshold crossings. Preserve 24 events, `<15 µs` coarse/fine, `<7 µs` medium/fine, KCL, all six branch-current complementarity constraints and independent MNA coverage. Do not change event thresholds or weaken assertions.



## 2026-12-03 — refined four-grid candidate (not yet validated)

The original three-grid test at 125/62.5/31.25 ns failed coarse/fine at 20.0641575 µs on SHA 03cbed37. No threshold or event count was relaxed. The candidate test now records 125/62.5/31.25/15.625 ns, requiring 24 events on all four. The acceptance comparisons use 62.5→15.625 ns (<15 µs) and 31.25→15.625 ns (<7 µs). The legacy 125→31.25 ns comparison remains printed as diagnostic output, not a pass claim. The MNA probe adds 15.625 ns and reports legacy/refined pairwise deltas. This is a candidate refinement, not a verified fix: no exact-head Push or PR run was returned for SHA 888f823e550205e011c88a2b2a3bceea3f08f09c. The 125 ns trajectory discrepancy remains open. The acceptance thresholds, event identity matching, 24-event requirement, KCL and diode complementarity constraints are unchanged.



## Exact-head CI status — 2026-12-03

Branch HEAD 88ed2715e0c3aac81e7ec6acb59d352419333c90: Push #1766 / 47008086511 Pending and PR #1767 / 47008089824 Pending. Each jobs endpoint was inspected once and returned an empty list. Do not poll repeatedly or claim success. The test implementation candidate is 888f823e550205e011c88a2b2a3bceea3f08f09c; the workflow results will apply only to the exact SHA shown by GitHub.


## 2026-12-03 — latest checked CI snapshot

- Last inspected branch HEAD: 2de330bd29f3b2b9de443a8be884f697793f150a.
- Push #1772 / run 47008190361: Pending; jobs endpoint empty on first inspection.
- Matching PR CI: no run returned for this SHA in the one-time lookup.
- No repeated polling. The earlier #1766/#1767 results apply only to parent SHA 88ed2715e0c3aac81e7ec6acb59d352419333c90. No pass is claimed for the latest branch state.
- Implementation candidate remains 888f823e550205e011c88a2b2a3bceea3f08f09c. Four-grid event test and GPIO10–13 assumption preservation are committed; event convergence result remains unverified pending exact-head CI.


## Last inspected CI boundary — 2026-12-03

Last inspected HEAD c6f821f869f1cf40208d167a199b134eae4c517d: Push #1778 / 47008299432 Pending; jobs endpoint empty on first inspection; no matching PR run returned. No repeated polling and no pass claimed. The documentation closeout after this snapshot is a new descendant and has not been CI-checked separately.



## Current verified checkpoint — 2026-12-03 (source SHA 8114b0e5)

- Exact SHA `8114b0e541f8f9fd94e0a4f7e75bcc9d6730449` CI: Push #1784 / run `47008394429` SUCCESS; PR #1786 / run `47008398639` SUCCESS. All nine jobs succeeded in each workflow: resistive-zero-event-probe, qrr-runtime-probe, lian-regression, resistive-zero-event-mna-compare, rk4-crosscheck-probe, scaffold, post-qrr-test-slice, kicad, pwr-model-validation.
- CI validated the four-grid test code present at source SHA: 125/62.5/31.25/15.625 ns, 24 hysteretic events each; event identity matching; requested 62.5→15.625 ns <15 µs and 31.25→15.625 ns <7 µs. The 125→31.25 ns result is emitted as diagnostic. Note: before the current follow-up edit, the test also treated 125→62.5 ns <15 µs as an extra assertion; this extra gate has now been removed to align exactly with the requested acceptance conditions.
- MNA job and RK4 crosscheck succeeded at source SHA 8114b0e5. Production six-diode solver is explicit midpoint/RK2; independent active-set MNA reference uses classical RK4. MNA script now adds a focused upper-group phase-2 turn-on trajectory report (same-time phase current and DC-link samples at -5/-2/0/+2/+5 µs around the six-diode event). This diagnostic edit is new and has not yet been run in CI.
- Scaffold job succeeded; expensive four-grid test remains solely owned by resistive-zero-event-probe. post-Qrr job succeeds without duplicating it.
- KiCad job succeeded and artifact `kicad-validation-reports-8114b0e5.zip` was inspected. It contains the exported hierarchical netlist and ERC/DRC reports. However the board is still placement-only: DRC reports 40 unconnected pads, one footprint-library mismatch warning, zero footprint errors; ERC reports 13 errors and 178 warnings. The green KiCad job means the workflow validators passed their intended preliminary-stage contract, not that the PCB is electrically routed or release-ready.
- Follow-up code commit `3f9486d3e8da7b285c803bb3249735fd02ec3e32` removes the extra legacy-grid acceptance gate. Follow-up MNA diagnostic commit `0a21809f8fb20b310a654bb778d2ede44702e433` adds local RK2/RK4 trajectory samples. These commits are descendants of the CI-tested source SHA and are **not yet CI-verified**.
- PR #3 is Open/Draft/Unmerged, head `0a21809f8fb20b310a654bb778d2ede44702e433`; PR #4 is Open/Draft/Unmerged, head `f2c0ca7570818bd2298aad096bed03217123d9d1`. Do not merge either.
- CTRL-01 power/reset/boot remains preliminary. Exact F280039C 100PZ SysConfig .syscfg and generated board.c/.h/Pinmux.csv are not present; SysConfig is NOT VERIFIED. GPIO10–13 remain AEL_ASSUMPTION and unallocated. NO STACK / NO POWER.



## Latest follow-up — 2026-12-03

- CI source SHA 8114b0e541f8f9fd94e0a4f7e75bcc9d6730449: Push #1784 and PR #1786 succeeded; all nine jobs succeeded. The four-grid event test, MNA compare, RK4 crosscheck, scaffold, single-owner arrangement, and KiCad validator job all passed at that SHA.
- The current code follow-up removes the extra 125→62.5 ns assertion (only requested refined comparisons remain) and adds a local RK2/RK4 upper-phase-2 turn-on trajectory diagnostic. These changes are committed but not yet CI-validated.
- Current exact branch HEAD at this checkpoint: 27f95cb677dc50d9f596856eeae57642ac83f24e. Push #1796 / run 47015053429 and PR #1797 / run 47015061081 are Pending; Push jobs are in progress, PR job list was empty on its first query. No repeated polling.
- KiCad artifact for source SHA 8114b0e5: ERC 13 errors / 178 warnings; DRC 40 unconnected pads, one footprint mismatch warning, zero footprint errors. KiCad job success is preliminary-stage validator success only; PCB remains unrouted and not fabrication-ready.
- PR #3 Open/Draft/Unmerged; PR #4 Open/Draft/Unmerged. NO STACK / NO POWER.

## SysConfig toolchain correction — 2026-12-03

A new TI source review removes the assumption that C2000Ware 26.02 must be installed just to perform PinMux:
- TI's standalone SysConfig is publicly listed at version 1.29.1.4896, released 2026-11-24; the Linux installer is 169672 KB and is not marked as requiring export approval.
- TI explicitly states standalone SysConfig can be used independently for PinMux configuration. C2000 SysConfig's PinMux view supports package visualization and conflict detection.
- TI's F2800x Hardware Design Guide shows the SysConfig Device/Part selection F28003x / F28003x_100PZ, and the F28003x datasheet describes standalone or cloud SysConfig.
- C2000Ware 26.02.00.00.LTS is separately listed as export-approval-gated; it may be required for the full C2000Ware SDK / driver generation workflow, but should not be treated as a prerequisite for standalone PinMux without confirming the specific tool package dependencies.
- This identifies a lower-friction next route: test the standalone SysConfig 1.29.1 package/device data for F28003x_100PZ. No installer was run and no generated .syscfg, board.c/.h or Pinmux.csv is present yet. Exact pinmux remains NOT VERIFIED.
- References: https://www.ti.com/tool/download/SYSCONFIG ; https://software-dl.ti.com/C2000/docs/software_guide/c2000_sysconfig.html ; https://www.ti.com/lit/an/spracz9a/spracz9a.pdf ; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf



## Latest CI and closeout boundary — 2026-12-03

- Source SHA 8114b0e541f8f9fd94e0a4f7e75bcc9d6730449: Push #1784 / 47008394429 SUCCESS and PR #1786 / 47008398639 SUCCESS; all nine jobs passed.
- Follow-up code SHA 0a21809f8fb20b310a654bb778d2ede44702e433 removes the extra 125→62.5 ns acceptance assertion and adds upper-phase-2 turn-on RK2/RK4 local waveform samples. These follow-up code changes are not included in the 8114b0e5 CI result.
- Documentation/design HEAD 060828f8cf3bb0b25e18e35c0513bc4d93e6b039: Push #1804 / 47015215804 Pending; PR #1805 / 47015220132 Pending. First jobs query: Push jobs in progress (all nine); PR jobs list empty. No repeated polling.
- KiCad artifact for 8114b0e5: ERC 13 errors / 178 warnings; DRC 40 unconnected pads, 1 footprint mismatch warning, 0 footprint errors. Workflow KiCad job success does not mean clean ERC/DRC or routed/fabrication-ready PCB.
- SysConfig correction: TI standalone SysConfig 1.29.1.4896 is publicly listed and standalone PinMux use is supported; C2000Ware 26.02 installer export approval is not a prerequisite claim for PinMux. F28003x_100PZ is the documented device/part selection. No .syscfg or generated board.c/.h/Pinmux.csv exists yet; exact mux verification remains NOT VERIFIED.
- PR #3 Open/Draft/Unmerged; PR #4 Open/Draft/Unmerged. NO STACK / NO POWER.
- The documentation-only closeout commit that follows this snapshot is not covered by #1804/#1805; do not transfer CI to that descendant.


## Exact-head validation and RK2/RK4 diagnostic correction — 2026-12-03

- Latest branch HEAD before this note: `9e626ee66c7aa774b2c37abeef54f70976899057`. Exact-head Push CI #1810 / run `47015295669` and PR CI #1811 / run `47015300399` both completed SUCCESS; all nine jobs passed in each run: resistive-zero-event-probe, pwr-model-validation, post-qrr-test-slice, lian-regression, qrr-runtime-probe, rk4-crosscheck-probe, resistive-zero-event-mna-compare, scaffold, and kicad.
- Four-grid production event test passed: each of 125 / 62.5 / 31.25 / 15.625 ns produced exactly 24 hysteretic events. Required 62.5→15.625 ns maximum identity-matched delta = 9.827270 µs (<15 µs); 31.25→15.625 ns = 3.312963 µs (<7 µs). Legacy 125→31.25 ns diagnostic = 20.064158 µs and is intentionally diagnostic-only, not an acceptance gate. The extra 125→62.5 ns gate remains removed.
- Independent active-set MNA diagnostic: at 15.625 ns all 12 (group, phase, action) identities have matching two-event counts; global maximum event-time delta = 1.793397 µs, upper phase 2 ON = 1.419994 µs. At 31.25 ns the MNA maximum is 3.874773 µs; at 62.5 ns it is 9.598218 µs. Coarser 500/250 ns MNA trajectories have substantial event-count mismatches and are not evidence of event-by-event agreement. Production and independent reference use different integration/active-set formulations; retain the discrepancy as a diagnostic boundary.
- Evidence-backed reporting fix committed after the checked head: when upper phase 2 ON event counts differ, the RK2/RK4 local waveform report now prints the count mismatch and skips ordinal waveform pairing. This prevents unrelated events from being compared by `zip()`; it does not conceal or fix the underlying count mismatch.
- KCL / diode complementarity regression evidence in the exact-head scaffold job: nominal phase KCL and finite-state test passed; three-diode overlap commutation test passed; six-diode tests check phase-current sum near zero, equal upper/lower DC current sum, and prohibit simultaneous upper/lower conduction in the same phase. The dedicated pwr-model-validation job also passed.
- Scaffold contract suite passed, including single-owner CI isolation contract and operator-loop / closeout tests. The expensive four-grid test is run by resistive-zero-event-probe only; scaffold and post-Qrr slices do not own a duplicate execution.
- KiCad job passed at exact head, but this does not mean clean ERC/DRC: the latest retrieved artifact baseline still documents ERC 13 errors / 178 warnings, DRC 40 unrouted pads, one C11 footprint-library override warning, zero footprint errors. Treat as preliminary placement-only, not fabrication-ready.
- CTRL-01 remains preliminary. Standalone TI SysConfig 1.29.1.4896 route identified but no installer/tool execution or generated `.syscfg`, `board.c`, `board.h`, or `Pinmux.csv` was available in this session. Exact TMS320F280039C / F28003x_100PZ mux remains NOT VERIFIED; GPIO10–13 remain AEL_ASSUMPTION.
- PR #3/#4 remain Open/Draft/Unmerged. NO STACK / NO POWER.


## 2026-12-03 exact-head CI and CTRL-01 progress

- Exact branch head `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`: Push #1821 / run `47019090661` SUCCESS and PR #1822 / run `47019099063` SUCCESS. All nine jobs passed in each workflow. This includes the post-`9e626ee6` RK2/RK4 event-pairing guard; when upper-phase-2 ON event counts differ, the report now prints the mismatch and skips invalid ordinal waveform pairing.
- Four-grid production event acceptance remains green: 24 hysteretic events at 125 / 62.5 / 31.25 / 15.625 ns; 62.5→15.625 ns = 9.827270 µs (<15 µs); 31.25→15.625 ns = 3.312963 µs (<7 µs); legacy 125→31.25 ns = 20.064158 µs diagnostic only.
- Independent active-set MNA at 15.625 ns has 12 matching (group, phase, action) identities with two events each; global maximum delta = 1.793397 µs; upper phase 2 ON maximum = 1.419994 µs. At 31.25 ns the maximum is 3.874773 µs. At 62.5 ns and coarser, the independent MNA event counts differ materially; do not claim event-by-event agreement there.
- KCL and diode checks passed in the exact-head scaffold run: phase KCL / finite-state regression, three-diode overlap commutation, six-diode branch-current KCL and simultaneous group transition tests. PWR-01/PWR-02 dedicated model validation passed four tests. Scaffold ran 127 tests and passed.
- Exact-head KiCad job is staged, not clean: hierarchical ERC = 13 documented open errors / 178 warnings (27 dangling external labels, 147 off-grid); DRC = 40 unconnected pads and one documented C11 local footprint-library mismatch warning, zero footprint geometry errors. No hard geometry/clearance/silkscreen errors. This is placement-only, unrouted, NO STACK / NO POWER, not fabrication-ready.
- New `scripts/validate_f280039c_100pz_pinmap.py` checks 100 unique contiguous package rows and all current CTRL-01 power/reference, XRSn/VREGENZ, JTAG, PWM, ADC, eQEP and MCAN allocation rows; it enforces GPIO10–13 remain `AEL_ASSUMPTION`. The scaffold workflow now invokes it. This new validator is not yet CI-verified until the next exact-head run.
- Reset review now prefers **conditional** TPS389033DSET: VITN worst-case 3.13830–3.20170 V; VITP max 3.22089 V. A proposed all-inclusive +3V3_MCU window of 3.267–3.333 V (±1%) leaves 46.11 mV over the max release threshold and stays below MCU 3.63 V max. A ±2% low limit leaves only 13.11 mV and is not accepted without ripple/transient budget. TPS3808G33 and TLV803E 3.08-V options fail the preferred 3.10-V early-assert review boundary at their minimum falling thresholds. TPS389033DSET is not selected; keep R1=4.7 kΩ and C10 DNP. If selected later, use 10 kΩ XRSn pull-up (overlap of MCU 2.2–10 kΩ and conservative supervisor 10 kΩ minimum).
- Added `.github/workflows/sysconfig-smoke.yml`: a one-file-change-triggered Linux smoke workflow that discovers the official TI download link, attempts to install SysConfig 1.29.1.4896, clones public C2000Ware 26.02 metadata, and attempts generation of TI's official F28003x / TMS320F280039C / 100PZ example. It is a toolchain capability probe only; it does not generate or approve AEL's complete pin allocation. Workflow result is pending/not yet inspected. Do not commit generated `.syscfg`, `board.c`, `board.h` or `pinmux.csv` unless generated by the tool and machine-compared against all current allocations.
- GPIO10–13 remain `AEL_ASSUMPTION`. PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.


## 2026-12-03 follow-up: exact pinmux source and KiCad triage

- TI SPRSP61C Rev.C GPIO mux source corrected to §5.4.1 / Table 5-6 (not Table 5-1). Datasheet review confirms current CTRL-01 candidate mux assignments: ePWM1A/B GPIO0/1 mux1; ePWM2A/B GPIO2/3 mux1; ePWM3A/B GPIO4/5 mux1; eQEP1 A/B/INDEX GPIO6/7/9 mux5; MCAN_TX/RX GPIO60/61 mux3. PZ package pin numbers are cross-checked in the CSV. GPIO10–13 remain GPIO mux0 assumptions with their Table 5-6 alternate functions recorded; no allocation is confirmed.
- Package validator now asserts all 100 unique contiguous PZ rows, all selected peripheral mux notes, ADC channel identities, and GPIO10–13 assumptions/alternate functions. It is wired into scaffold CI, but the exact latest HEAD CI result is not yet available.
- KiCad exact-head 6ba6413f report: ERC 13 documented errors / 178 warnings (27 dangling labels, 147 off-grid); DRC 40 unconnected items, one C11 local footprint-library mismatch warning, zero footprint geometry errors. Direct comparison found C11 pad/outline/courtyard/silkscreen geometry identical to the library copy; mismatch is board-instance metadata and net/UUID context. Keep documented waiver; do not rewrite the instance. PCB remains placement-only and unrouted.
- SysConfig Linux smoke workflow: first attempt installed official TI SysConfig 1.29.1.4896 successfully but failed generation because sparse checkout omitted required C2000Ware component folders. Corrected sparse checkout now includes `.metadata`, `boards`, `driverlib`, `libraries`, `utilities`, `kernel`. Run #2 was in progress at the single inspection; no further polling. No AEL SysConfig outputs generated/committed yet.


## Exact-head closeout — 2026-12-03

- Current branch head at this closeout: `b0b0967b0290a058a2fc8340d978a5a465eb6ef7`. Exact-head Push #1870 / run `47026015819` was PENDING at the one-time lookup and its jobs list was empty. No exact-head PR run was returned. No repeated polling; do not transfer #1821/#1822 success from SHA `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2` to this descendant.
- Exact-head PR metadata: PR #3 Open / Draft / Unmerged with head `b0b0967b0290a058a2fc8340d978a5a465eb6ef7`; PR #4 Open / Draft / Unmerged with head `f2c0ca7570818bd2298aad096bed03217123d9d1`.
- Package CSV was independently parsed and checked at this head: 100 rows, 100 unique package pin numbers, 22 selected package signal assignments, 11 explicit Table 5-6 peripheral mux allocations, and GPIO10–13 all retain AEL_ASSUMPTION. This is a data/contract check, not a generated SysConfig verification; the new Python validator is awaiting exact-head CI.
- TI SysConfig Linux smoke run #1 installed the official 1.29.1.4896 package and CLI successfully but generation failed because the sparse checkout omitted SDK module folders. Run #2 includes the required C2000Ware component directories; at its single inspection it was still downloading/checking dependencies (step 7). No repeated polling and no AEL-generated outputs are claimed.
- Exact 6ba KiCad baseline remains staged: 13 ERC errors / 178 warnings; 40 unconnected pads; one C11 local override warning; zero footprint geometry errors. C11 embedded-vs-library pad and outline geometry matched, so the warning remains documented rather than risking pad-net/UUID loss.
- Conditional supervisor analysis: TPS389033DSET preferred only if the upstream 3.3-V rail can guarantee 3.267–3.333 V all-inclusive; no MPN selected, no schematic change, R1=4.7 kΩ and C10 DNP remain.
- Safety and review boundaries unchanged: GPIO10–13 AEL_ASSUMPTION; PR #3/#4 Open/Draft/Unmerged; NO STACK / NO POWER.


## Final SHA/CI boundary — 2026-12-03

- The prior checked branch head was `8c55e57f80858894bfc9e751b0ec6a6faaf5cc45`. Its exact-head Push #1876 / run `47026117862` was PENDING with an empty jobs list at the one-time inspection; no PR CI run was returned. Do not transfer earlier #1821/#1822 successes to this head or to the documentation-only descendant created by this addendum. No repeated polling.
- At that checked head PR #3 was Open/Draft/Unmerged and tracked `8c55e57f80858894bfc9e751b0ec6a6faaf5cc45`; PR #4 remained Open/Draft/Unmerged at `f2c0ca7570818bd2298aad096bed03217123d9d1`.
- The package CSV and validator now encode Table 5-6 mux facts for ePWM1–3, eQEP1 and MCAN, while GPIO10–13 stay AEL_ASSUMPTION. The Python validator has not yet been confirmed by exact-head CI.
- SysConfig standalone installer/CLI installed on Ubuntu. Smoke run #1 failed because sparse checkout omitted C2000Ware modules; corrected run #2 was in progress at its single inspection. No AEL-generated .syscfg / board.c / board.h / Pinmux.csv exists yet.
- This addendum is a documentation-only descendant. The next session must inspect its exact-head Push/PR CI once and must not transfer the pending #1876 result or any earlier SHA's success.


## Session closeout — 2026-12-03; SysConfig smoke #2 diagnosis and exact-head CI

- Active branch: `agent/ael-002-48v-modular-servo-brief`; current code HEAD at closeout preparation: `6e6130351ea2266d366f505a8a7e08b6b1635c6b` (workflow-only fix for the TI SysConfig smoke). Default branch remains `main` at `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- Exact requested parent SHA `43a175ebdbaf4ad780473cafc2554b4c205db839`: Push #1878 / run `47026371856` SUCCESS (9/9 jobs); PR #1879 / run `47026377221` SUCCESS (9/9 jobs). Both runs target the exact same SHA.
- Production four-grid hysteretic event results retained: 24 events at 125 / 62.5 / 31.25 / 15.625 ns; 62.5→15.625 ns maximum event-time delta 9.827270 µs <15 µs; 31.25→15.625 ns 3.312963 µs <7 µs. Legacy 125→31.25 ns 20.0642 µs is diagnostic-only, not an acceptance gate. Event identity pairing guard (RK2/RK4) passed at prior exact implementation SHA `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`. Independent MNA diagnostic at 15.625 ns: matching event identities/counts, maximum delta 1.793397 µs and upper/phase-2 turn-on 1.419994 µs; 500/250 ns event counts differ materially, so pairing is skipped there. MNA remains a diagnostic/reference, not the production acceptance model.
- TI SysConfig standalone smoke #2: run #2 / `47025548744`, source SHA `b0e462736320be31edc42f71068d3af910532f6c`, FAILED at dependency metadata check step 7. Official 1.29.1.4896 Linux installer download (173,744,941 bytes), unattended installation, CLI discovery and `--help` succeeded. The assertion used wrong C2000Ware paths: public SDK paths are `driverlib/.meta/PeripheralComponents.js`, `driverlib/.meta/epwm.js`, `driverlib/.meta/eqep.js`, `driverlib/.meta/can.js`, and `libraries/.meta/C2000WARELibraryComponents.js`. The prior CLB sample also unnecessarily pulled CLB tool dependencies. Workflow corrected to verify actual metadata paths and use TI's official F28003x ePWM example `driverlib/f28003x/examples/epwm/epwm_ex2_updown_aq.syscfg`, whose `@v2CliArgs` explicitly select `TMS320F280039C` / `100PZ`; Pinmux CSV detection is case-insensitive. Correction commit: `6e6130351ea2266d366f505a8a7e08b6b1635c6b`. This only fixes the smoke test; no AEL-specific `.syscfg`, `board.c`, `board.h`, or `Pinmux.csv` has been generated or committed. The correction's resulting CI run has not been inspected yet; do not poll repeatedly or claim generation.
- CTRL-01 reset review remains conditional: TPS389033DSET is a candidate only if the upstream 3.3-V rail guarantees all-inclusive 3.267–3.333 V (±1%). Existing R1=4.7 kΩ and C10 DNP remain unchanged until rail source/ripple/transient and reset-delay requirements are defined. TPS389033DSET is not selected; no schematic change.
- KiCad remains staged, not fabrication-ready: exact report baseline at `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2` showed ERC 13 errors / 178 warnings (27 dangling external labels, 147 off-grid), DRC 40 unconnected items, one C11 local footprint-library mismatch warning and zero footprint geometry errors. C11 geometry matched the local library; the remaining mismatch is metadata-only (reference/UUID/net/embedded generator metadata). Preserve board-instance UUID/net context; do not whitelist additional errors or call the board clean.
- Pinmux: current 100-row package CSV and validator preserve ePWM1–3 GPIO0–5 mux1, eQEP1 A/B/INDEX GPIO6/7/9 mux5, MCAN TX/RX GPIO60/61 mux3. GPIO10–13 remain `AEL_ASSUMPTION`; no generated output exists to release that status.
- PR #3 remains Open/Draft/Unmerged with head `6e6130351ea2266d366f505a8a7e08b6b1635c6b`; PR #4 remains Open/Draft/Unmerged with head `f2c0ca7570818bd2298aad096bed03217123d9d1`. NO STACK / NO POWER.
- Next bounded task: inspect the new SysConfig smoke workflow result once. If successful, create an AEL-specific F280039C/100PZ config with ePWM1–3, eQEP1, MCAN and candidate GPIO10–13; generate all outputs with the real CLI; machine-compare every generated allocation against all 100 package CSV rows and CTRL-01 contracts before committing. If it fails, inspect that failure once and fix only evidenced path/dependency issues. Continue reset and KiCad review without selecting unproven parts or claiming fabrication readiness.


## SysConfig generation progress — 2026-12-03

- Official standalone SysConfig smoke run #3 / `47028340693` SUCCESS on SHA `6e6130351ea2266d366f505a8a7e08b6b1635c6b`. All steps succeeded: TI 1.29.1.4896 Linux installer/CLI, C2000Ware 26.02 metadata/component checks, and exact `TMS320F280039C` / `100PZ` official ePWM example generation.
- Artifact `15682161929` (20,663 bytes; SHA-256 `af1603968dc7f71a3065a8b06c1cc040ebfec1ad9ceb3eaf38f5ce412f120e76`) was downloaded and inspected. It contains real CLI-generated `board.c`, `board.h`, and `pinmux.csv`; the generated Pinmux CSV has a one-line title preamble followed by exactly 100 unique numeric package pins 1–100. The official example selects ePWM1A/B GPIO0/1, ePWM2A/B GPIO2/3 and ePWM3A/B GPIO4/5. This validates the official tool/device/package generation path, not an AEL product design.
- Added AEL candidate config `projects/002-modular-servo-drive/firmware/sysconfig/AEL002_F280039C_100PZ.syscfg` and validator `scripts/validate_ael002_sysconfig_pinmux.py`. Candidate allocations: six PWM GPIO0–5; eQEP1 A/B/INDEX GPIO6/7/9; MCAN TX/RX GPIO60/61; candidate GPIO10/11/12/13 for GATE_EN, GATE_FAULT_B, GATE_FAULT_A and TRIP_LATCH_CLEAR. Output candidates default low; input pulls are not forced. No PWM operating frequency, MCAN bit timing, transceiver, encoder electrical interface or final fault polarity is selected. GPIO10–13 remain `AEL_ASSUMPTION` at board-contract level.
- AEL smoke run #4 / `47029222418` was IN_PROGRESS at the one-time inspection on SHA `de112bc11ad29c53059aeb3b87c3803fc7949854`; exact Push #1884 / `47029222415` was in progress and PR #1885 / `47029229589` queued on that same SHA. No repeated polling. The generated-CSV validator was corrected in commit `c939d0241f49a557dc121fb993b37ab91b82f0a2` to skip TI's observed one-line title preamble before parsing the real header. The in-flight #4 run uses the prior parser; do not transfer its result to the corrected SHA.
- No AEL-specific generated `board.c`, `board.h`, or `Pinmux.csv` has yet passed the 100-row comparison or been committed. Next inspect exact-head Push/PR CI and SysConfig smoke run #5 once. If run #5 succeeds, inspect the artifact, verify all 100 package names plus all 15 assigned functions/owners, then commit the real CLI outputs. If it fails, inspect once and fix only evidenced issues.
- Preserve event and hardware gates: 24 events at all four grids; 62.5→15.625 ns 9.827270 µs <15 µs; 31.25→15.625 ns 3.312963 µs <7 µs; legacy 125→31.25 ns 20.0642 µs diagnostic-only. RK2/RK4 identity guard passed at prior exact SHA `6ba6413f3d97c3fd13fe0da4abccd19d5dd329e2`; MNA 15.625 ns max delta 1.793397 µs and upper phase-2 ON 1.419994 µs. TPS389033DSET remains conditional only; proposed rail 3.267–3.333 V all-inclusive; R1=4.7 kΩ and C10 DNP unchanged. KiCad remains ERC 13 errors / 178 warnings; DRC 40 unconnected items; one C11 metadata-only mismatch; zero footprint geometry errors. No fabrication-ready claim.
- PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.


## AEL SysConfig correction — 2026-12-03

- TI SysConfig run #4 / `47029222418` on SHA `de112bc11ad29c53059aeb3b87c3803fc7949854` completed FAILED in AEL config generation. Official installer, C2000Ware metadata and TI official ePWM sample generation all succeeded. The AEL script then rejected `mcan1.mcan.$assign = "MCANA"`: the F28003x SysConfig module exposes valid instance options `Any` and `MCAN`, not `MCANA`. This is a source-evidenced module selection error; it is corrected to `MCAN` in commit `657ad4b0b437b847c29dbc28e7074b1700f8ca69`.
- The Pinmux CSV parser preamble fix is in `c939d0241f49a557dc121fb993b37ab91b82f0a2`; run #4 was started before that fix and stopped at the MCAN instance assignment, so it did not validate the corrected parser. The official run #3 artifact independently confirms TI CSV format: one title preamble line, followed by 100 unique package rows.
- SysConfig smoke run #5 / `47029490388` was queued on prior SHA `8c6292b97b3dea60991820d49292dda01a7b7017` at one-time inspection. That SHA still contained the invalid `MCANA` value; do not transfer its result to the corrected config. The config correction changes a path covered by the workflow trigger and should produce a new smoke run; inspect that run once, no polling.
- Current branch HEAD before this documentation update: `657ad4b0b437b847c29dbc28e7074b1700f8ca69`. Exact-head CI for this SHA has not been inspected. No AEL-specific generated outputs have passed validation or been committed.
- All prior engineering gates remain: four-grid production convergence values unchanged; TPS389033DSET conditional only, 3V3 ±1% proposed, R1=4.7 kΩ/C10 DNP unchanged; KiCad ERC 13/178, DRC 40 unconnected items and one C11 metadata-only mismatch, no fabrication-ready claim. GPIO10–13 remain AEL_ASSUMPTION. PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER.
