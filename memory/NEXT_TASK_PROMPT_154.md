Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_154.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_154.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume the recorded HEAD remains current.

Session 154 established:
- Corrected Session 153 durable CI closeout: final SHA 7ab8af9d2191b05d0c9ff51312b3eb789fffc24e had Push 49261179298 9/9 success, PR 49261192657 9/9 success and parser-prototype 49261192639 1/1 success.
- Exact PR #3 tree at Session 154 start has 477 entries and no shunt/RSH/current-sense vendor/datasheet path. RSH_U/V/W remain logical placeholders only; no MPN, manufacturer drawing, datasheet, footprint, BOM inclusion or board placement.
- Strict validator scripts/validate_ael002_netlist.py maps RSH pins 1/2 to PHASE_*_IN/OUT_TBD and pins 3/4 to SHUNT_*_P/N; AMC1300B pins 2/3 map to SHUNT_P/N and pin 4 GND1 maps to GND_FIELD_AFE_TBD. This validates logical pin-to-net completeness only; it does not prove physical GND1 continuity to the INN-side outer shunt terminal. No net change or validator weakening. Physical mapping remains BLOCKED pending exact shunt package drawing and phase placement.
- New Academy 15D is a symbolic current-sense timing/error worksheet. It separates actual low-side conducting interval from PWM period; blanking, AFE recovery, ADC acquisition and margin; in-line switching transient exclusion; shunt I²R/pulse/TCR; AFE/ADC settling; error budget; and independent fault-to-switch-off latency. All unprovided values remain TBD. 16-kHz/62.5-µs and 5-mΩ/2-W remain AEL_ASSUMPTION only.
- No topology, shunt, filter, ADC setting, protection threshold or gate-driver MPN selected. Preserve AMC1300B/AMC1311B suffix and stock distinctions, ADC Ch16 OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, field/MCU ground separation, CTRL-02 GND count 13, malformed/restoration commits, NO-CHARGE / NO STACK / NO POWER.

Next no-hardware tasks:
1. Review Academy 15D equations for dimensional consistency and ensure every interval is defined without overlap/double counting. Correct only source-backed mathematical or wording errors.
2. Revisit the strict netlist validator only if a source-backed physical terminal map becomes available. Do not alter nets, validator behavior or expected pin map based on guesses.
3. Search the current PR #3 tree for any newly introduced exact shunt MPN/package drawing and exact gate-driver primary-source candidate. If absent, leave both BLOCKED; do not substitute by guess.
4. Keep low-side/in-line trade-offs tied to actual motor/control requirements; do not invent modulation, duty, motor current/fault envelope, ADC settings or protection latency.
5. Preserve AMC1300B input common-mode vs CMTI distinction, amplifier signal-delay vs total trip latency, shunt thermal/pulse/TCR, ADC acquisition and independent hardware protection as separate gates.

Update only PR #3 branch. Re-fetch every changed file and report exact Blob SHAs. Inspect exact-SHA Push/PR workflows and each available Jobs endpoint once; no polling and no CI transfer across SHAs. PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete. No physical work, local-device access, external contact, assembly, routing, energization, motor drive, flashing or HIL. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.