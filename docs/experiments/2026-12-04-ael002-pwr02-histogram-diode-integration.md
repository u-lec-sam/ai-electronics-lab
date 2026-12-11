# AEL-002 PWR-02 histograms and exact diode trace integration — 2026-12-04

## Baseline and evidence
- Branch: `agent/ael-002-48v-modular-servo-brief`
- Base HEAD before this session's implementation commit: `c5b03ce4dcddd82522d0c054d053e4c88640c9a8`
- Implementation commit: `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`
- Parent exact-head CI: Push #2276 / run 47270220372 and PR run 47270226258 both SUCCESS on the base SHA; scaffold reported 179 tests, OK. These results do not validate the implementation commit.
- KiCad 9.0.8 parent run: root netlist export and validators passed; ERC allowed 10 documented open-interface/power errors and 131 warnings; DRC allowed 40 unrouted pads at the placement-only checkpoint with no hard geometry/footprint errors.

## Changes
- PWR-02 three-phase current classifier accepts caller-supplied histogram edges and emits a histogram for each of the 12 U/V/W upper/lower transistor/diode paths.
- Added tests for all 12 histogram outputs, bin counts, sample accounting and invalid edges.
- Added C3D16065A time-weighted conduction loss integration for nonuniform timestamps. The current is piecewise linear; segment integrals of I and I² are evaluated analytically, then combined with the manufacturer VT(Tj)+IF·RT(Tj) model.
- Added tests for expected energy/current/RMS values and invalid timestamp/current inputs.
- Chapter 07 now explains the physical equations and limitations in Korean-first prose.

## Manufacturer source audit
- C3M0025065D Rev.04 (2024-09), Figure 21, printed p.7.
- C3D16065A Rev.3 (2024-10), Figure 9, printed p.5.
- C3M0032120K1 Rev.2 (2024-10), Figure 21, printed p.7.
- C4D40120D Rev.10 (2026-08), Figure 9, printed p.5; VF tabulated test point is 20 A. Arbitrary-current integration is blocked until Figure 1 is digitized.
- No numeric Foster coefficients or fit residuals are claimed until traceable numeric curve points have been extracted. Shared-heatsink mutual transfer remains TBD.

## Validation and open work
- Implementation content was re-fetched at commit `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`; exact-head CI for that code commit is not yet observed.
- Run #7 immutable hashes remain board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- Next: verify this closeout commit, inspect exact-head Push/PR once, inspect test logs/artifact, and continue curve digitization.
- Safety: PR #3/#4 Open/Draft/Unmerged. NO STACK / NO POWER. No local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.



## Follow-up closeout — 2026-12-04

- Documentation closeout commit after the implementation commit: `4bac5476bfcdd8075b07124cfab2fae4646ca7bc`.
- One-time exact-head workflow lookup for `4bac5476bfcdd8075b07124cfab2fae4646ca7bc`: Push run `47273173486` was pending; no exact-head PR workflow run was returned. No polling was performed. This is not a pass/fail result.
- The preceding implementation commit is `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`; its newly added tests are awaiting an exact-head completed run. Parent SHA `c5b03ce4dcddd82522d0c054d053e4c88640c9a8` passed Push #2276 / 47270220372 and PR workflow / 47270226258, 179/179 scaffold tests; do not transfer that result to later commits.



## KiCad artifact inspection correction — 2026-12-04

The downloaded Push and PR KiCad report ZIPs were inspected directly:
- Push artifact 15811445762, 10,993 bytes, SHA-256 `d4d193988446bc8c186524c298d7718a37b2e09ad47211e7c0266d9a8e079175`.
- PR artifact 15810808328, 10,993 bytes, SHA-256 `35a53d356c3fa325766c0f6009bc8e8947aba163e55cf8e267718aa7b9718e61`.
- Each ZIP contains the exported `ael002-control-board.net`, ERC report and DRC report. Netlist identifies Eeschema 9.0.8, 3 sheets, 59 components and 143 nets. Both netlists have the same design structure.
- Both ERC reports: 141 messages = 10 errors + 131 warnings.
- Both DRC reports: 1 warning-level `lib_footprint_mismatch` for C11 footprint `C_0805_2012Metric` versus `AEL_Passives` (Local override; warning); 40 unconnected pads at placement-only checkpoint; 0 footprint errors. This is not a clean DRC pass. The prior shorthand “0 hard geometry/footprint errors” must not hide this one warning.
- No Update Footprint from Library action was performed. Do not modify the original board; reproduce only on disposable copies with KiCad CLI/GUI if available.

Current branch before this documentation correction was `4bab0a1417db2ca7ad18aceadcfc966a93a93a53`. The preceding code commit remains `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`. No exact-head workflow runs were returned for `4bab0a1417db2ca7ad18aceadcfc966a93a93a53`; the prior closeout Push run `47273173486` on parent `4bac5476bfcdd8075b07124cfab2fae4646ca7bc` was pending at its one-time inspection. No polling.
