# One-Button Operator Loop

**Goal:** the user should not need to plan, remember, copy commands, or manage repository files. The user-facing interaction for routine work is one button: **Run next task**.

## Contract for every assistant turn in this project

1. **Self-plan first.** Read the live repository and current project state. Select the highest-value safe next task using dependencies, blockers, evidence, and project goals. Do not ask the user what to do when a safe next step can be chosen.
2. **Do useful work now.** A button click starts a work cycle; it is not a substitute for doing work in the current turn. Complete all safe, supported work that fits the current turn.
3. **Keep one active next task.** Update this file when the priority changes. The task must be a concrete verb-led action with scope, rationale, acceptance criteria, and dependencies. Avoid presenting a long to-do menu to the user.
4. **Make the next action clickable.** End substantive progress reports with one prominent ChatGPT action button labeled **Run next task**. The button submits this fixed instruction as a new user turn: `Continue AI Electronics Lab autonomously. First read the latest GitHub repository state and operating protocol, inspect current CI and the active next task, then execute the highest-priority safe task. Update GitHub memory and the next-task queue with verified results. Do not access my local device. Ask only if a physical action, missing essential requirement, or consequential safety/cost/security decision is unavoidable.`
5. **No false persistence claims.** The button is a conversation action, not a background daemon. It only runs after the user presses it. ChatGPT must still refresh GitHub on every activation; never rely on chat memory alone.
6. **No repeated setup.** Do not ask the user to paste repo URLs, file contents, shell commands, or test output when connected tools can retrieve them.
7. **One blocker question at most.** If work is blocked by an essential unknown or a real-world action, ask only the single most important question. Otherwise continue with safe independent tasks.
8. **Report briefly.** State what changed, what was verified, what remains unverified, and the next task. Avoid long plans unless requested.
9. **Mandatory persistence closeout.** Before calling substantive work complete, follow [SESSION_CLOSEOUT.md](SESSION_CLOSEOUT.md): write durable outcomes to the right GitHub records, add regression coverage for repeatable failures, commit, re-fetch and verify the exact content, and inspect exact-HEAD CI. If any step is incomplete, say **INCOMPLETE / NOT PERSISTED** and name the blocker.

## Autonomy boundaries

- User approval is standing preference for routine, reversible repository work, but does not grant new platform permissions.
- Do not access the user's local computer, filesystem, browser profile, or private accounts beyond explicitly connected tools.
- Do not incur costs, publish sensitive information, expose credentials, change account permissions, or make consequential physical/electrical safety decisions without appropriate explicit authorization and safeguards.
- A button click cannot authorize unsafe actions or bypass policy.
- Never claim work continued between conversations. GitHub Actions may run only the deterministic workflows actually configured.

## Active next task

### AEL-002: export native KiCad netlist and verify schematic-to-PCB pad mapping

**Why now:** PR #3 is the active hardware workstream and records native schematic power/reset/debug capture. The previously recorded next action is to verify actual schematic connectivity and propagate it to the PCB. This task is not complete merely because ERC/DRC passed: the current PR explicitly states the PCB is still U1-only and has no netlist transfer or passive placement.

**Scope:**
- Refresh PR #3 head and exact-head Push/PR CI before editing.
- Export the native KiCad schematic netlist from the committed source files.
- Verify every U1 pin-to-net connection and C1-C10/R1 reference-to-pad net mapping against the schematic and exported netlist.
- Propagate the verified netlist to the PCB and place passive footprints only where package, courtyard, assembly, and placement evidence supports them.
- Rerun schematic ERC and PCB DRC; preserve the known limitation that passive MCU symbol pin electrical types may still be placeholders.
- Do not add copper or routing until stack-up, supply source, AGND/GND tie strategy, and return-path plan are approved.

**Acceptance criteria:**
- Netlist export is generated from the exact candidate schematic and retained as reproducible evidence or a documented command/artifact.
- U1 pin-to-net map matches the intended schematic connections with no unexplained missing or extra connections.
- Every C1-C10/R1 pad maps to the expected net; pin/pad mismatches are zero.
- PCB contains the corresponding footprints and net assignments; no copper routing is claimed.
- ERC/DRC results and all limitations are recorded against the exact commit.
- CI and repository regression tests pass.

**Dependencies / blockers:** use the native CAD files and exact PR head; do not infer net mapping from prose. NO STACK / NO POWER. No physical assembly or energization.
