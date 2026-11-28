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

### AEL Academy: motor/load parameter identification and evidence-based servo commissioning (Chapter 18)

**Why now:** Chapter 17 defines the cascade control and motion envelope, but real gains and operating limits cannot be selected until motor, load, feedback and power-source parameters are measured or sourced with traceable evidence.

**Scope:**
- Define motor/load parameter data contracts and evidence quality for \(R_s,L_d,L_q,\psi_f,K_t,J,B,T_c,T_L\), pole pairs and encoder scaling.
- Compare manufacturer data, offline identification, safe low-energy measurements, and online estimation; state when each method is invalid.
- Derive inertia/friction/torque-constant estimation models and uncertainty propagation.
- Design a staged commissioning state machine: document review, no-power inspection, logic-only validation, current-sense/feedback checks, gated current-loop validation, speed/position tuning and load/duty validation.
- Integrate Chapter 13 evidence levels, Chapter 16 current-loop characterization, Chapter 17 cascade tuning and fault/regen/thermal limits.
- Define reproducible measurement records, calibration uncertainty, parameter version/CRC and rollback.
- Include fully solved virtual calculations, host/SIL identification tests, fault injection and claim-level source review.
- Do not authorize physical action; preserve **NO STACK / NO POWER** until a separately approved sample-specific procedure exists.

**Acceptance criteria:** parameter definitions and units are unambiguous; each identification method states assumptions/observability/uncertainty; commissioning gates have stop conditions and evidence; no gains or ratings are invented; source register and checklist updated; final exact-SHA CI passes.

**Blockers:** exact motor, encoder, supply, load, physical sample/revision, instrumentation, safety review and authorized test setup remain unknown.

### AEL-002: sample-specific no-power inspection and requirements intake (gated)
Resume only when physical inspection and motor/supply/load data can be supplied. Never infer sample jumper states from schematic drawings.

### AEL-001: verify STM32G0B1CET6 pin map and provisional power tree (deferred)
Resume after AEL-002 integration interfaces are established, unless a dependency makes it higher priority.
