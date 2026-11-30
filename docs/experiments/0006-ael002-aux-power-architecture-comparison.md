# Experiment 0006 — AEL-002 auxiliary power architecture comparison

- Date: 2026-11-30
- Baseline branch: `agent/ael-002-48v-modular-servo-brief`
- Baseline candidate HEAD: `0aebc886bccfca4ffa68a76e3581913e5a63b320`
- Exact-head Push CI: run `46381290175`, both scaffold and KiCad jobs success.
- Artifact: `15357994403` (`kicad-validation-reports-0aebc886bccfca4ffa68a76e3581913e5a63b320`), re-downloaded and inspected.
- Netlist inspection: 13 components; 43 connected pin-to-net assignments on six connected nets; 100 U1 pin entries include 57 unconnected U1 pins and are not counted as connected assignments.
- ERC: 0 errors / 0 warnings.
- DRC: 0 geometric violations; 37 unconnected pads; 0 footprint errors. The 37 unrouted pads are expected for the placement-only, no-copper PCB; they are not evidence of a routed board.
- PR-triggered CI for this exact SHA was not observed. Push CI only is claimed.

## Problem

The schematic contains `+3V3_MCU` and internal `+1V2_CORE` nets but no implemented external 3.3-V source. Candidate interface devices may require +5V_IF and/or an isolated +5V_BUS_ISO rail. The product input class (3-phase 380 VAC / single-phase 220 VAC) does not specify the control-board auxiliary source.

## Hypothesis

A source-neutral rail-partition architecture can be compared and documented without inventing a 24-V/48-V input, assuming a mains-derived rail, or selecting regulators and isolation components. Distinguishing the main-power-to-control-board isolation boundary from the controller-to-communications-bus isolation boundary prevents a false claim that one isolated auxiliary supply automatically isolates CAN.

## Work performed

- Inspected the current native KiCad netlist artifact, ERC and DRC reports rather than relying only on the PR description.
- Re-read the upstream source decision, low-voltage topology options, interface power-domain plan and TI-backed candidate supply requirements.
- Compared five source architectures: external regulated 3.3 V, external regulated 5 V, separate low-voltage DC auxiliary (range TBD), isolated auxiliary from the main power module, and mains/DC-link-derived offline isolated supply.
- Mapped mandatory `+3V3_MCU`, conditional `+5V_IF`, conditional isolated `+5V_BUS_ISO`, internal `+1V2_CORE`, and separate control/analog/bus/chassis return domains.
- Recorded protection, startup/brownout, EMI/surge, thermal and isolation review dependencies without assigning component values or ratings.

## Result

Created `design/AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md`. The recommended current action is to freeze only the functional rail partition: +3V3_MCU mandatory, +5V_IF conditional on selected 5-V interface loads, +5V_BUS_ISO conditional on an isolated bus interface. This is not a selection of upstream source architecture A–E.

## Open product input

The upstream source type, nominal/minimum/maximum voltage, continuous/peak power, isolation relationship, startup/hold-up/brownout and transient/EMI envelope remain unknown. This blocks regulator, fuse, connector, input protection and isolation-component selection. No 24-V, 48-V or mains-derived source is assumed.

## Acceptance / safety

- [x] Source alternatives and unknowns are explicit.
- [x] +3V3_MCU / +5V_IF / isolated +5V_BUS domains are distinguished.
- [x] Main-power-to-control isolation is distinguished from controller-to-CAN-bus isolation.
- [x] Internal +1V2_CORE is not treated as an external supply.
- [x] Exact-head Push CI and artifact inspected.
- [ ] PR-triggered CI for this SHA: not observed.
- [ ] Upstream source contract: user/product input still required.
- [ ] Regulator/input-protection selection: blocked until source contract is known.

NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware tests.
