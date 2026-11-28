# One-Button Operator Loop

**Goal:** the user should not need to plan tasks or manage repository files. The user-facing interaction for routine work is one button: **Run next task**.

## Contract for every assistant turn in this project

1. **Self-plan first.** Read the live repository and current project state. Select the highest-value safe next task using dependencies, blockers, evidence, and project goals.
2. **Do useful work now.** A button click starts a work cycle; it is not a substitute for doing work in the current turn.
3. **Keep one active next task.** Update this file when the priority changes. The task must be concrete, scoped, and include rationale, acceptance criteria, and blockers.
4. **Make the next action clickable.** End substantive progress reports with one prominent ChatGPT action button labeled **Run next task**. It submits a continuation instruction as a new user turn.
5. **No false persistence claims.** The button is a conversation action, not a background daemon. It only runs after the user presses it. Refresh GitHub on every activation.
6. **No repeated setup.** Do not ask the user to paste repo URLs, file contents, shell commands, or test output when connected tools can retrieve them.
7. **One blocker question at most.** Ask only when a physical action, essential missing requirement, or consequential safety/cost/security decision prevents safe progress.
8. **Report briefly.** State changes, verified results, unverified items, and the next task.

## Autonomy boundaries

- User approval is standing preference for routine, reversible repository work, but does not grant new platform permissions.
- Do not access my local device or the user's local computer, filesystem, browser profile, or private accounts beyond explicitly connected tools.
- Do not incur costs, publish sensitive information, expose credentials, change account permissions, or make consequential physical/electrical safety decisions without appropriate authorization and safeguards.
- Never claim background execution. GitHub Actions runs only configured deterministic workflows.

## Active next task

### AEL-002: canonical payload codec, semantic validation and provenance binding

**Why now:** Chapter 19 now has a portable dual-slot storage envelope and byte-cut host tests, but the application-specific 62-byte payload still needs a canonical encoder/decoder and a production-grade validator. The current test validator is intentionally minimal and is not the AEL-002 schema validator.

**Scope:**
- Implement explicit little-endian encode/decode for the 62-byte v1 payload; never serialize a C struct directly.
- Validate valid_mask, unset-field zero rules, nonzero constraints, integer overflow, signed fields and cross-field conventions.
- Add round-trip, malformed-length, unknown-bit, boundary, property/fuzz-style and schema JSON consistency tests.
- Bind each valid parameter to a provenance/evidence manifest record; preserve DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED and MEASURED as distinct evidence grades.
- Keep target flash adapter deferred until MCU order code, flash geometry, ECC/program unit, linker ownership and SDK revision are selected.

**Acceptance criteria:** deterministic host tests, strict C warnings, machine-readable schema consistency check, exact-SHA push and PR CI success, documented limitations and source traceability.

**Blockers:** exact MCU/flash selection, motor/encoder identity and all physical parameter values remain TBD. NO STACK / NO POWER.

### Deferred hardware work

- AEL-002 physical sample revision/pin-1/jumper inspection, board mating, power application and motor tests remain prohibited.
- Native schematic/PCB design remains a separate, real engineering workstream; no ERC/DRC pass may be claimed until native KiCad files exist.

### AEL-001: verify STM32G0B1CET6 pin map and provisional power tree (deferred)

**Why deferred:** AEL-002 parameter-store and servo-control dependencies currently have higher priority. Resume after the AEL-002 control/platform interfaces are sufficiently established, unless a concrete dependency changes the priority.

**Acceptance criteria:** exact orderable MCU/package, datasheet/reference-manual/errata pin cross-check, reset/boot/debug and power-tree review, source register update, and host/CI checks. No physical power or hardware assembly.
