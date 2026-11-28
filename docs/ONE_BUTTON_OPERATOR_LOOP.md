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

### AEL Academy: Chapter 19 — parameter-store schema, integrity and rollback verification

**Why now:** Chapter 18 has defined the parameter/evidence contract and submitted deterministic host tests. The next highest-value safe step is to turn the contract into a versioned machine-readable schema and broaden fault-injection coverage before any sample-specific commissioning procedure is considered.

**Scope:**
- Define canonical binary serialization, units/conventions, schema compatibility and parameter identity.
- Implement or specify dual-slot atomic update, CRC, range/cross-field validation, last-known-good rollback and audit records.
- Extend host tests for torn writes, sequence wrap, corrupt metadata, incompatible firmware and rollback selection.
- Add a SIL mechanical/electrical plant harness with synthetic parameter corners and explicit SIMULATED labeling.
- Preserve existing CI and the NO STACK / NO POWER boundary.

**Acceptance criteria:** deterministic schema/parser tests, corruption/torn-write rejection, rollback tests, parameter compatibility tests, claim-level source review and exact-SHA CI success. No hardware settings or physical actions.

**Blockers:** MCU/flash family, actual memory geometry/endurance, motor/encoder identity and approved physical test setup remain TBD.

### AEL-002: sample-specific no-power inspection and requirements intake (gated)
Resume only when physical inspection and motor/supply/load data can be supplied. Never infer sample jumper states from schematic drawings.

### AEL-001: verify STM32G0B1CET6 pin map and provisional power tree (deferred)
Resume after AEL-002 integration interfaces are established, unless a dependency makes it higher priority.
