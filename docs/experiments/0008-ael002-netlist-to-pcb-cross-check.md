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



## 2026-12-02 — PR DRC failure root cause and corrective C11 placement

- Retrieved the complete KiCad job log for PR run #1459 / workflow run ID 46812310240, synthetic merge SHA 43f5b16668481d565375e6f5bf89362847ee900d. Netlist export and both schematic-to-PCB mapping checks passed (47/47 assignments across 14 components/footprints); ERC passed. DRC found exactly two violations and 40 unconnected pads.
- `courtyards_overlap`: U1 at (100,100) overlaps C11 at (91,108). U1's provisional courtyard spans x=91.7..108.3 mm and y=91.7..108.3 mm. C11's 3.0×1.9 mm courtyard at (91,108), rotated 180°, intersects the lower-left U1 courtyard corner.
- `lib_footprint_mismatch`: C11's embedded footprint had TDK-specific description/tags while the custom AEL_Passives library copy retained generic description/tags. Pad numbering and nominal 0.80×1.05 mm pad geometry at ±0.925 mm were the same. The library metadata has now been aligned to the embedded candidate footprint; exact KiCad DRC must confirm whether the mismatch is resolved.
- Corrective placement candidate moves C11 to (90.5,107), rotated 90°. Its rotated courtyard horizontal half-span is 0.95 mm, so the right edge is 91.45 mm, leaving 0.25 mm to U1's left courtyard edge at 91.7 mm. Pad 1 remains ADC_VREFHI_TBD and faces the U1 VREF pins. This is a provisional CAD geometry correction, not a footprint/package/manufacturing release.
- The placement validator was not weakened: it still rejects every category except expected `unconnected_items`, requires zero geometric violations, exactly 40 unconnected pads and zero footprint errors. The 40 unconnected pads are expected at this no-copper checkpoint and are not to be hidden.
- Updated C11 library metadata, PCB placement, baseline audit and added a regression test for the courtyard clearance and library metadata. The regression test and DRC correction have not yet been executed by exact-head CI. Current corrective PCB blob: `2a7b1a715331a927f60dc381a4a621ce8e3e5845`.
- **NO STACK / NO POWER.** No physical assembly, copper routing, energization, motor drive, HIL or hardware tests.



## 2026-12-04 — strict PCB cross-check root cause and verified correction

- At starting SHA `3e7fa3ec1c5d9fdfb0df3395760622156b1bc98e`, Push #2135 and PR #2136 both failed because only U1.50/U1.52 PCB pad nets were swapped relative to the schematic. The schematic-side strict validator already passed 192 assignments across 39 components.
- Corrected the native PCB pad mapping and added regression assertions for U1.50/U1.51/U1.52. No validator threshold, expected-unrouted-pad allowance or ERC/DRC policy was relaxed.
- At exact branch SHA `3dd2f3415956c5873e74368aedc081ed52cebb35`, Push #2153 / run `47063069178` and PR #2154 / run `47063075513` both passed. KiCad log confirms: 192 full-hierarchy schematic pin-to-net assignments across 39 components; 70 exported schematic pin-to-net assignments match PCB pad nets across 14 footprints.
- ERC staged policy passed with 13 documented open-interface/power errors and 178 warnings. DRC staged placement policy passed with 40 unrouted pads, one documented C11 library-override warning, and zero hard geometry/clearance/silkscreen errors. This is not a routed or fabrication-ready PCB.
- Host regression explicitly checks pads 50/51/52; generated run #7 files remain immutable. **NO STACK / NO POWER**.
