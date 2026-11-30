# Experiment 0004 — AEL-002 native netlist and symbol pin-type verification

- Date: 2026-11-30
- Branch: `agent/ael-002-48v-modular-servo-brief`
- Baseline validated PR #3 HEAD: `1ba0771332ce6810efce295c2c03c4203e3bbece`
- Problem: prior status documents contradicted the committed native KiCad schematic/PCB. The netlist validators checked expected mappings but did not reject extra connected pins/pads or unexpected component references. The MCU symbol electrical types also differed from the pin audit for selected analog-only and muxed pins.
- Evidence: GitHub Actions artifact 15342745449 contains the KiCad CLI XML netlist and ERC/DRC reports. Baseline netlist validation passed 43 connected pin-to-net assignments across 13 components; PCB contained 13 footprints and matching 43 pad-net assignments. ERC 0 errors/0 warnings; DRC 0 geometry violations, 37 expected unrouted pads, 0 footprint errors.
- Source review: TI SPRSP61C Rev. C Table 5-1, Figure 5-1 and §6.13 / Table 6-10. Pins 16 and 35–42 are analog inputs; pins 22/23 have ADC input and buffered DAC output mux alternatives; GPIO/JTAG direction depends on selected mux.
- Changes: corrected nine MCU symbol pin types (pin 16 and pins 35–42), corrected audit CSV notes/types for muxed pins 22/23 and 61/63, added a 100-pin symbol-vs-audit validator, tightened netlist and PCB validators to reject unexpected connected pins/pads and extra/missing references, and updated stale project state documents.
- Expected benefit: detect unintended extra connections, prevent symbol/audit drift, and keep documentation aligned with actual CAD artifacts.
- Validation: the baseline KiCad export/report artifacts are verified. CI for the new symbol-type validator and strengthened netlist validators is pending on the latest PR #3 head; no pass is claimed for those new edits yet.
- Safety: placement-only; no copper, no physical assembly, no energization, no motor drive, no HIL. **NO STACK / NO POWER**.
- Next: inspect exact-HEAD Push/PR CI, then continue external connector-contract and low-voltage interface circuit research.


## Follow-up — ERC library mismatch

- First candidate head `420df9a4edf6ad0fbfc66ca3da0103a58fe62a7b`: scaffold job passed, but KiCad ERC failed because the schematic's embedded U1 symbol copy did not match the updated library symbol (1 `lib_symbol_mismatch` warning, 0 errors).
- Root cause: external symbol library pin types were corrected without refreshing the embedded library symbol stored in the schematic.
- Fix: replace the embedded U1 symbol definition with the updated external symbol definition and extend the validator to compare library, embedded schematic and audit CSV pin signatures.
- Corrected candidate head: `f09caa9f097b1c55c3893168f6a74850149b039f`. CI pending; do not claim ERC success until exact-head report confirms it.
