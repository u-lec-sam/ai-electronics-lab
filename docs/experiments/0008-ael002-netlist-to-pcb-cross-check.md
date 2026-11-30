# Experiment 0008 — compare exported schematic netlist with native PCB pads

**Date:** 2026-11-30  
**Branch:** `agent/ael-002-48v-modular-servo-brief`  
**Starting PR #3 HEAD:** `60c49d9d4d344efd46f8b19a017dd965742eb21c`  
**Candidate implementation commits:** see PR #3 branch history after this experiment  
**Status:** implementation persisted; exact-head CI and test execution pending.

## Problem and evidence

The existing `scripts/validate_ael002_pcb_netlist.py` encoded expected U1/C1–C10/R1/R2 pad-to-net values directly in the validator. It checked the PCB against that static list, while `.github/workflows/ci.yml` exported the schematic netlist in a separate step but did not pass the exported netlist into the PCB validator. Therefore the check did not prove that the PCB pads matched the netlist generated from the actual native schematic.

A source-level parse of the committed native PCB at the starting HEAD found 13 footprints and 43 connected pad-net assignments. This is a direct observation of the PCB file only; it is **not** evidence that those 43 assignments match a freshly exported schematic netlist.

The initial exact-head CI lookup for `60c49d9...` returned no PR-triggered workflow runs and no combined status checks. The connected GitHub workflow helper filters to PR-triggered runs and exposes no repository-wide Push run listing in this session. Direct Actions API collection lookup was rejected by the connector's URL allowlist. No CI pass or failure is claimed for that SHA.

## Hypothesis

A robust placement checkpoint should compare the exported KiCad XML netlist (generated from the native schematic during CI) directly against all connected `(reference, pin)` to `net` assignments in the native PCB. Static expected connectivity can remain as a separate schematic contract, but must not be the only evidence for PCB mapping.

## Changes

- Replaced the PCB validator's hard-coded connectivity table with an XML-netlist parser and native PCB S-expression pad parser.
- The validator now compares the full connected pin/pad mapping in both directions, detects missing/extra/mis-netted pads, compares schematic component references with PCB footprint references, and retains the no-copper placement-only guard.
- Changed CI to pass the just-exported `ael002-control-board.net` and the committed native `.kicad_pcb` to the validator.
- Added synthetic regression tests for exact match, wrong net, missing connected pad, unexpected connected pad, footprint-reference mismatch, and CI invocation contract.

## Validation and limits

- GitHub writes returned commits for the validator, CI invocation, regression tests and this experiment.
- The native PCB parser observed 43 connected pad-net assignments across U1, C1–C10, R1 and R2 at the starting HEAD.
- Regression test source was added but has **not** been executed in this session.
- Exact-head CI for the new candidate commits remains to be queried; no pass is claimed.
- The actual exported schematic netlist has not been retrieved in this session, so the 43 PCB assignments have not yet been independently reconciled against schematic output.
- No physical assembly, copper routing, energization, motor drive, HIL or hardware tests were performed.

## Decision and next action

Adopt the netlist-to-PCB comparison as the required CI evidence gate. First retrieve CI for the latest exact PR #3 head and inspect the new test and KiCad jobs/artifacts. If the connector still cannot expose exact-head Push runs, report that limitation without treating an earlier run as equivalent. Separately obtain the upstream auxiliary source contract before selecting any input topology, regulator or protection component.

**Safety:** NO STACK / NO POWER.
