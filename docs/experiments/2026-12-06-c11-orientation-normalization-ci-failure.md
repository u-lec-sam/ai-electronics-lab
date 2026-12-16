# 2026-12-06 — C11 pad-angle normalization CI failure and repair

**Repository:** `u-lec-sam/ai-electronics-lab`  
**Branch:** `agent/ael-002-48v-modular-servo-brief`  
**Candidate baseline:** `8aef438cdbfb03100814afd1510f06b69fdc6f3a`  
**Repair commit:** `f39f63fb93049f4f899d39b2ee77eba09064ce81`

## Hypothesis and acceptance

The C11 library mismatch may be caused by serialized pad angles being expressed in the wrong frame for a 90°-rotated footprint. The proposed disposable-copy experiment transforms the board pad angle to library-local angle plus footprint rotation. Acceptance requires all of: DRC mismatch 1→0; pcbnew `FootprintNeedsUpdate` true→false; local pad geometry and all footprint graphics unchanged/equal; unconnected-pad count unchanged; original PCB/library SHA-256 unchanged.

## Exact candidate CI evidence

- Push run `47625751719`: failure. PR run `47625756412`: failure. Each exact event was inspected once.
- Both scaffold jobs failed after 190 tests due to one import-time `SyntaxError` at script line 62. The closing quote in `children(fp,"pad")` was missing; the new test module could not import.
- KiCad 9.0.8 baseline netlist, ERC, DRC, old disposable refresh, and read-only parity diagnosis steps passed. The new orientation experiment failed before execution; no normalization report was emitted.
- Push artifact `15977687030` SHA-256 `bbb14e425105888e497cc9846ac9d229b08aa4301f63585229b7be83a1cf6a4c` was downloaded and inspected. It contains the existing C11 diagnostics and ERC/DRC reports but not `C11_PAD_ORIENTATION_NORMALIZATION.md`.

## Observed baseline (not normalized)

- DRC: 1 C11 `lib_footprint_mismatch`, 40 unconnected pads, 0 footprint errors.
- ERC: 8 errors / 130 warnings. Do not conflate with DRC.
- Existing disposable refresh: mismatch 1→1 (warning remains).
- pcbnew `FootprintNeedsUpdate`: true. Board pads 1/2 relative orientation -90°; library pads 1/2 0°.
- Original PCB SHA-256 before/after: `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`.
- Original library SHA-256 before/after: `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`.

## Decision

Do not alter the tracked PCB. The orientation-normalization acceptance conditions remain untested. Preserve the visible mismatch and all unrelated design state.

## Corrective action

Fixed only the missing quote in the script. Commit `f39f63fb93049f4f899d39b2ee77eba09064ce81`; changed file blob `2a87b1d3e35d4e962e770d486759123a895499d9`. Re-fetch and commit diff confirm the exact one-line repair.

Corrected-head CI at the one-time query: Push run `47636315897` queued; PR run `47636319709` in progress. No polling. The corrected candidate is **not yet validated**.

## Next action

Inspect corrected-head Push/PR results once on the next continuation. If complete, inspect the orientation-normalization artifact and apply the tracked +90° correction only if every stated acceptance criterion passes. Otherwise retain the board unchanged and diagnose the actual reported difference.

**Safety:** NO STACK / NO POWER. No assembly, copper routing, energization, motor drive, flashing, HIL, local-device access, or external contact.



## 2026-12-07 — corrected-head C11 disposable experiment passed; tracked correction applied

- Exact previous-head Push run `47636661584` and PR run `47636667514` both completed with overall failure. In both runs, KiCad 9.0.8 completed successfully; the scaffold repository suite failed one new test, `test_zero_degree_instance_keeps_library_pad_angle`, because its synthetic `kicad_pcb` S-expression fixture omitted the final root closing parenthesis. 193 tests ran; the other 192 passed. The same single test failed on both events. The other independent model probes and PWR-01/PWR-02 validation jobs passed.
- KiCad artifact `15981194958` (Push run) SHA-256 `b21c9a4b65cac7b8a354139ea4e24cc9b18f8645edbb19602bcbcc5549e91a3d` was downloaded and inspected. `C11_PAD_ORIENTATION_NORMALIZATION.md` proves on disposable copies: DRC mismatch 1→0; pcbnew `FootprintNeedsUpdate` true→false; relative pad angles -90°→0°; pad local geometry equal; all 11 footprint graphics equal; unconnected pads 40→40; original board SHA-256 unchanged `9ef2c58a6bb356802c481c120e1302d03d833090d27c61a3a7db789956e6fda5`; original library SHA-256 unchanged `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`. No source was mutated during this experiment.
- Applied the exact evidence-based +90° serialized-angle change to C11 pads 1 and 2 only in `projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb`. Board commit `31a45d3907836300810eb137c2a07a231febe8ac`; diff confirms exactly two angle tokens changed (0→90). Preserved footprint rotation/placement, pad numbers, x/y positions, size, shape, roundrect ratio, layer set, net numbers/names, pad UUIDs, footprint UUID, reference/value, graphics, model, and all unrelated board bytes.
- Added a tracked-board regression test asserting C11 placement/rotation, reference/value, footprint UUID, exactly pads 1/2, both 90° angles, positions, sizes, shape, layer set, roundrect ratio, nets and pad UUIDs. Fixed the independent zero-degree test fixture's missing root parenthesis. Test commit `4bb88b77ce20d6644479e66b5dfab90f7cb657c6`; test blob `7865d762dbf2d49dd2e5a27fef7bb1a1459c88fb`.
- Re-fetched board and test at final candidate SHA `4bb88b77ce20d6644479e66b5dfab90f7cb657c6`. Board blob `829e1ad6262d2393179ed3f40c51d44f942d8375`; test blob `7865d762dbf2d49dd2e5a27fef7bb1a1459c88fb`.
- Exact final-candidate Push run `47719280711` was queued and PR run `47719283163` was in progress at the one-time query. Do not poll. The tracked-board post-change ERC/DRC and complete suite are not yet verified.
- Baseline artifact still shows DRC 1 mismatch / 40 unconnected pads / 0 footprint errors and ERC 8 errors / 130 warnings. The disposable candidate's zero mismatch is not the final tracked-board DRC result. Keep these categories separate.
- Next: inspect exact final SHA Push/PR results once on the next continuation; if complete, inspect KiCad artifact and scaffold test result. If all pass, record final post-change DRC/ERC. If the fixture or board regression fails, fix only the demonstrated issue; do not undo or broaden the C11 change without evidence.
- Safety: NO STACK / NO POWER. No copper, assembly, energization, motor drive, flashing, HIL, or physical test.


## 2026-12-07 — exact code-candidate CI cancellation

- Exact code-bearing commit `e1056858210d6eb24ec6ef059a2ec81b1fb8c24d` Push run `47719439649` and PR run `47719445047` both returned conclusion `cancelled`. Each jobs endpoint returned an empty list and each artifact list was empty. No tests ran and no validation conclusion can be drawn. Do not call these pass or failure.
- The preceding parent candidate `4bb88b77ce20d6644479e66b5dfab90f7cb657c6` had Push `47719280711` queued and PR `47719283163` in progress at its one-time query; do not poll those same events.
- The current latest docs head before this closeout was `26cba2327d067766997a3b8852dd5613582fa3b7`; exact-head Push/PR lookup returned no runs. A final canonical prompt/state commit will be used as the next exact-head CI trigger. Inspect that new SHA once; no repeated polling.
- The tracked PCB correction remains limited to the two C11 pad-angle tokens. Post-change KiCad DRC/ERC and full suite are still unverified.
