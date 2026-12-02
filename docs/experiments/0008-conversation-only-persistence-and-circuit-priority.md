# Experiment 0008 — Conversation-only persistence failure and AEL-002 circuit priority

**Date:** 2026-12-02  
**Status:** Incident recorded; corrective process committed. Native CTRL-02/03 CAD implementation remains open.

## Observation

The assistant previously acknowledged a user instruction and offered a continuation action but did not write any changes to GitHub. When asked whether the instruction had been entered, the accurate answer was no. This demonstrates that conversational acknowledgment was incorrectly treated as project continuity.

## Fresh evidence

- PR #3 head: `896461653aefe6e682d7f0f0a4039b162b2d5b02`, Open/Draft/Unmerged.
- PR #4 head: `f2c0ca7570818bd2298aad096bed03217123d9d1`, Open/Draft/Unmerged.
- Main/base SHA for PR #3: `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- Exact-head Push #1642 (`46848990834`) and PR #1643 (`46849002378`) both target the PR #3 SHA and were In Progress at inspection.
- Both runs report KiCad DRC failure and resistive-zero-event probe failure. MNA compare, RK4 probe, Lian regression, Qrr runtime probe and PWR model validation succeeded; scaffold and post-Qrr slice were still running.
- Root CTRL-01 schematic has 18 placed symbols, zero hierarchical sheets and zero wire objects. PCB has 14 footprints and is not routed. CTRL-02/03 design note is not native CAD implementation.

## Corrective action

Persist the failure and operating changes in project state, dashboard, operator loop and engineering rules. Make native CAD artifact stages the primary progress metric. Never claim persistence without a commit and re-fetch. Keep PR #3/#4 draft/unmerged and NO STACK / NO POWER.

## Acceptance for the next engineering tranche

- CTRL-01: connected power/reset/boot/debug and MCU interfaces, with pin-to-net evidence.
- CTRL-02: six PWM paths, gate-enable default-off, fault return, hardware inhibit/latch and testpoints in a native hierarchical schematic.
- CTRL-03: three phase-current AFE channels, DC-link voltage sensing variants, analog supply/reference/filter and ADC signal interfaces in a native hierarchical schematic.
- Candidate parts and provisional values must be marked `AEL_ASSUMPTION` until source-backed; abstract symbols must not be represented as package-verified pinouts.
- Export netlist; compare all intended pin-to-net assignments; run ERC and DRC; list all unresolved electrical, package and isolation constraints.

This record does not claim the native circuit tranche is complete.
