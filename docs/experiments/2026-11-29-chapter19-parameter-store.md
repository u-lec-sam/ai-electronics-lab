# Experiment — Chapter 19 parameter-store implementation and fault recovery

- Date: 2026-11-29
- Branch: agent/ael-002-48v-modular-servo-brief
- Baseline: bcd9531428cc79455a3ccb68f0a677594a00bcdb
- Verified candidate HEAD: d285ecd6939544d482863e901b465b9b1b875db9
- PR: #3, open/draft/unmerged.
- Hypothesis: a portable two-slot snapshot store with a final commit marker, CRC validation, semantic validation and explicit rollback diagnostics can make the AEL-002 parameter persistence contract testable before MCU selection without inventing flash geometry.

## Changes
- Added portable C API and implementation under projects/002-modular-servo-drive/firmware.
- Explicit 24-byte little-endian record header, 1..256-byte payload, CRC-32C header/payload checks, fixed end-of-slot 8-byte commit marker programmed last.
- Independent slot erase/program callbacks; erase only inactive slot; readback compare before commit marker; re-read after commit.
- Modular 32-bit sequence selection with wrap support and equal/half-range ambiguity rejection.
- Mandatory application validation callback; null validator fails closed.
- Distinguishes erased peer from corrupt peer and returns AELPS_WARN_ROLLBACK when falling back to the valid slot.
- Added 62-byte AEL-002 v1 payload schema with explicit offsets, validity mask, integer scales, SI units and convention notes.
- Added fake-flash C tests for CRC-32C known vector, first/second commit, corrupt-newest fallback, successful replacement after rollback, null validator, invalid payload, sequence wrap and every-byte interruption across the 40 bytes programmed by a commit.
- Added Python contract checks for schema offsets/length, unique validity bits, source invariants and fault-injection coverage.
- CI now parses the schema JSON and compiles/runs the C host test with strict C11 warnings.

## Validation and iteration history
- Early CI candidates exposed an existing operator-queue contract regression (AEL-001 deferred task was accidentally omitted); restored the deferred task without weakening tests.
- The first schema contract assertion counted 14 fields but the layout correctly contains 15 entries: one valid_mask plus fourteen parameter fields. Corrected the expected count; no test was removed.
- CI shell continuation escaping initially passed a literal backslash to the linker; replaced it with a single-line compile/run command.
- Strict compilation then identified one unused local variable; removed it.
- Final exact-HEAD PR CI run #367 / ID 46200669846 on d285ecd6939544d482863e901b465b9b1b875db9: **success**.
- Scaffold job: repository validation, 22 Python tests, C scaffold syntax, JSON parsing, strict C11 build and parameter-store host tests all passed. C output: "parameter_store: all host tests passed".
- KiCad job succeeded as a job, but CLI installation, ERC and DRC were skipped because no native KiCad schematic/PCB files exist. No ERC/DRC pass is claimed.
- Push CI run #366 / ID 46200665120 for the same SHA was still pending at the time of this record; PR CI #367 is the exact-SHA successful required evidence.

## Evidence boundary / not performed
- Fake flash is a host model with byte programming and independent slot erase. It does not emulate MCU ECC, native program phrase alignment, erase stalls, RWW, endurance, retention, brownout or target watchdog behavior.
- No exact MCU flash adapter, linker reservation, target firmware build or target timing analysis.
- No physical flash programming, board stacking, power application, HIL or motor motion.
- Actual motor, encoder, load, supply, current and speed limits remain TBD. Synthetic values are not MEASURED.
- **NO STACK / NO POWER** retained.

## Decision
Accept the portable host storage core as an implementation candidate only. Do not mark target persistence as verified. Keep MCU adapter and payload codec/semantic validation as follow-up work. Independent firmware/storage review remains open.

## Next experiment
Implement the canonical v1 payload encoder/decoder, full valid_mask and cross-field validation, provenance-manifest binding, and malformed-input/property-style host tests. Re-check the MCU selection gate before any flash adapter.
