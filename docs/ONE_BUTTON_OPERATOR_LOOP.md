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

### AEL-002: signed commissioning package and anti-rollback threat model

**Why now:** the 62-byte codec and SHA-256-bound provenance manifest now have host tests. SHA-256 prevents accidental sidecar/payload mix-ups but does not authenticate the signer or prevent an attacker from replaying an older, validly hashed parameter set. Servo parameters affect torque, current, speed and protection behavior, so the trust boundary must be designed before a service/import path is added.

**Scope:**
- Create a threat model for unauthorized parameter changes, replay/downgrade, stale schema, compromised service tools, lost signing keys and recovery/rollback.
- Compare standards-based signature choices (EdDSA/Ed25519 and ECDSA P-256) against MCU/bootloader crypto support, secure boot, secure key storage and product service constraints; cite primary standards/vendor documents.
- Specify canonical package bytes, signed manifest fields, signer identity/role, algorithm agility/versioning, key rotation/revocation and compatibility constraints.
- Define anti-rollback counter semantics separately from the two-slot sequence number. Identify what must be protected by immutable/secure storage and what cannot be guaranteed before MCU selection.
- Add host-only negative tests for altered payload, altered manifest, wrong signer, unsupported algorithm/version, stale counter and unsigned package; use ephemeral test keys only.
- Keep key material out of the public repository. Do not claim authenticity until a trusted target root-of-trust and independent security review exist.

**Acceptance criteria:** reviewed threat model, standards/source register, deterministic canonicalization, host verifier tests, exact-SHA push/PR CI, explicit residual-risk table and updated release gate.

**Blockers:** MCU, boot chain, secure storage capability, service interface and product security level are not frozen. No production signing key or secret may be created/committed.

### Deferred hardware work

- AEL-002 physical sample revision/pin-1/jumper inspection, board mating, power application and motor tests remain prohibited.
- Native schematic/PCB design remains a separate, real engineering workstream; no ERC/DRC pass may be claimed until native KiCad files exist.

### AEL-001: verify STM32G0B1CET6 pin map and provisional power tree (deferred)

**Why deferred:** AEL-002 parameter-store and servo-control dependencies currently have higher priority. Resume after the AEL-002 control/platform interfaces are sufficiently established, unless a concrete dependency changes the priority.

**Acceptance criteria:** exact orderable MCU/package, datasheet/reference-manual/errata pin cross-check, reset/boot/debug and power-tree review, source register update, and host/CI checks. No physical power or hardware assembly.
