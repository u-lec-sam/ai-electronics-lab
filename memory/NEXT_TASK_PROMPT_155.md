Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_155.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_155.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume the recorded HEAD remains current.

Session 155 established:
- PR #3 tree at session start had 480 entries and no exact shunt MPN/package drawing/vendor datasheet or exact gate-driver source path. RSH_U/V/W remain logical placeholders only; no MPN, drawing, datasheet, footprint, BOM inclusion or physical placement. Physical AMC1300B GND1-to-INN-side outer shunt lead mapping remains BLOCKED.
- Exact gate-driver MPN/electrical contract applicable to the 380/650-V bus remains BLOCKED. ISO7741F is a digital isolator only. No candidate selected.
- Academy 15D equation corrections: PWM inline math delimiter fixed; low-side valid sample set is W_LS,on minus the union of blanking, AFE-recovery and guard intervals; overlapping exclusions are removed once; sample aperture must fit in one contiguous valid component; do not sum disjoint valid windows. Add durations only for sequential non-overlapping intervals.
- Shunt average loss uses the integral of I²(t)R(T(t)); I_RMS²R is only the effectively constant-resistance special case. TCR uses K⁻¹ with ppm/K conversion. Protection delay sums apply only to serial elements on one fault path; parallel paths are evaluated independently.
- These are symbolic mathematical definitions, not source-backed device ratings. No modulation, dead time, blanking, motor current/fault envelope, ADC timing, shunt thermal/pulse rating, topology, filter, threshold, gate driver or protection latency was invented or selected.
- Strict validator scripts/validate_ael002_netlist.py remains unchanged and checks logical connectivity only; it does not prove physical GND1 terminal geometry. Do not weaken or modify it without exact physical drawing evidence.
- Preserve AMC1300B/AMC1311B suffix provenance and stock distinction, AMC1300 common-mode vs CMTI, amplifier delay vs settling/trip latency, ADC Ch16 OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, AMC1311B divider/reference TBD, CTRL-02 GND count 13, malformed/restoration commits, NO-CHARGE / NO STACK / NO POWER.

Next no-hardware tasks:
1. Review the corrected Academy 15D equations and Korean explanation for mathematical clarity, units and Markdown rendering syntax. Do not infer host rendering/mobile validation from repository text.
2. Search current PR #3 source records for exact shunt MPN/package drawing and exact gate-driver primary-source evidence. If absent, keep BLOCKED; do not search by guess or select substitutes.
3. Preserve the validator's logical-vs-physical boundary. Only add a physical terminal contract after an exact manufacturer drawing and phase placement establish terminal numbering/geometry.
4. If useful, add a symbolic worksheet for ADC-mediated protection latency separately from analog comparator hardware trip. Keep ADC acquisition/conversion, interrupt/scheduling, software detection, PWM trip, driver propagation and switch turn-off distinct; unknowns remain TBD.
5. Preserve all current-sense, AMC1300B/AMC1311B, ADC, OPAx320, supply, isolation and safety gates.

Update only PR #3 branch. Re-fetch every changed file and report exact Blob SHAs. Inspect exact-SHA Push/PR workflows and each available Jobs endpoint once; no polling and no CI transfer across SHAs. PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete. No physical work, local-device access, external contact, assembly, routing, energization, motor drive, flashing or HIL. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.