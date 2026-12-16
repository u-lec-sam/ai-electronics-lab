Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_152.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_152.md. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Never assume the recorded HEAD remains current.

Session 152 established:
- RSH_U/V/W are logical 4-terminal symbols only: pin 1 PHASE_IN, pin 2 PHASE_OUT, pin 3 KELVIN_P, pin 4 KELVIN_N. They have no manufacturer, exact MPN, datasheet, footprint, BOM inclusion or physical board placement. No four-terminal shunt drawing or physical terminal geometry is present in the AEL-002 project tree.
- The current phase-series PHASE_IN/PHASE_OUT abstraction is inline-like, but does not prove its exact position in a physical inverter/motor path. No low-side shunt is captured.
- TI AMC1300B requires INP/INN on inner Kelvin leads and a separate GND1 trace to the outer lead on the INN side. Without exact manufacturer drawing, GND1 outer-terminal mapping remains BLOCKED. No ground tie or CAD edits.
- AEL comparison uses only assumptions: 380-VDC 1P220 / 650-VDC 3P380 bus, 16-kHz PWM (62.5 µs period), 5-mΩ/2-W placeholder, 13.5/18 Arms provisional examples. Low-side has a duty-dependent conduction/sample window; in-line offers continuous phase current but high common-mode/CMRR/isolation burden. TI SLYT762 is generic trade-off evidence, not AEL topology approval. No topology selected.
- 5 mΩ/2 W remains AEL_ASSUMPTION; at 13.5 Arms = 0.911 W, 18 Arms = 1.62 W; 20 Arms = 2 W ideal before derating; 50 A instantaneous = 250 mV / 12.5 W instantaneous, not a continuous rating.

Next no-hardware tasks:
1. Search the repository's source records and existing design documents for any newly added exact shunt MPN, manufacturer drawing or datasheet. If absent, do not search by guess or select a substitute; keep BLOCKED and make the evidence gap explicit.
2. Review TI AMC1300 SBAS895D and any exact manufacturer drawing if found. Verify exact terminal numbering, force/Kelvin geometry and INN-side outer lead; do not infer physical geometry from generic pin labels.
3. Improve the AEL current-sense comparison only with source-backed or explicitly labelled AEL_ASSUMPTION data. Distinguish PWM period from actual low-side sampling window; keep common-mode, CMTI, fault detection, protection path, shunt thermal/pulse/TCR and ADC settling separate. No topology selection without motor/inverter requirements.
4. Gate-driver exact MPN/electrical contract remains BLOCKED; only progress if a primary-source exact candidate applicable to AEL's 380/650-V bus is found. Do not reuse low-voltage half-bridge ICs or invent parameters.
5. Preserve AMC1300B/AMC1311B suffix provenance, stock distinction, ADC Ch16 OPEN / NOT SIGNED OFF, OPAx320 Rev.G BLOCKED / NOT RUN, field/MCU ground separation, CTRL-02 GND count 13, malformed/restoration commits, NO-CHARGE / NO STACK / NO POWER.

Update only PR #3 branch: relevant design/Academy/source-review/capture docs, PROJECT_STATE, RECURSIVE_IMPROVEMENT, PROJECT_DASHBOARD, memory/SESSION_2026-12-14_LIVE_REFRESH_153.md and memory/NEXT_TASK_PROMPT_153.md. Re-fetch every changed file and report exact Blob SHAs. Inspect exact-SHA Push/PR workflows and each available Jobs endpoint once; no polling and no CI transfer across SHAs.

PR #3/#4 remain Open/Draft/Unmerged. No merge/rebase/force-push/delete. No physical work, local-device access, external contact, assembly, routing, energization, motor drive, flashing or HIL. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.