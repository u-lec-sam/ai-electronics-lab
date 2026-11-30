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


## Cross-chat continuation: Run button + Copy button

Every substantive ChatGPT response for this repository must present **both** controls together at the end:

1. **Run next task** — a ChatGPT action button that submits the fixed continuation instruction below as a new turn in the current conversation.
2. **Copy for new chat** — a copy button that copies the same complete continuation instruction to the clipboard, so the user can paste it into a newly opened chat where the old conversation's button is unavailable.

The two controls are complementary, not alternatives. Never provide only the Run button. Do not claim the copy button transfers conversation state or executes work; it copies a prompt. The prompt must instruct the next chat to refresh GitHub, read operating rules and active state, resume the single active task, record verified results, and preserve safety boundaries.

**Canonical continuation prompt (use identical text for both controls):**

```text
Continue AI Electronics Lab autonomously from the latest GitHub state. First refresh the repository default branch, active PRs (especially PR #3 and PR #4), exact HEAD CI, docs/RECURSIVE_IMPROVEMENT.md, docs/SESSION_CLOSEOUT.md, docs/ENGINEERING_RULES.md, docs/ONE_BUTTON_OPERATOR_LOOP.md, memory/PROJECT_STATE.md, and the active project's source files. Do not rely on prior chat summaries when GitHub can be checked. Execute the highest-priority safe active task, currently AEL-002 native KiCad schematic netlist export and U1 pin-to-net plus C1-C10/R1/R2 pad-to-net verification. Inspect actual native files and CI evidence; do not infer mappings from prose or hard-coded validator expectations alone. Report material GitHub/tool delays and independently useful intermediate findings promptly. Record user feedback, decisions, changes, exact test outcomes, failures, blockers, and next action in canonical GitHub files. Add regression tests for repeatable process failures. Commit on a traceable branch, re-fetch changed files and commit metadata, and inspect CI for the exact commit/PR HEAD before claiming completion. If any closeout step is blocked, explicitly say INCOMPLETE / NOT PERSISTED and record the blocker. Do not access my local device. NO STACK / NO POWER: no physical assembly, energization, motor drive, or hardware tests.
```

New-chat fallback: when the user opens a new chat, they can press **Copy for new chat**, paste the prompt, and send it. If the button is unavailable, the same canonical prompt must remain visible in this document for manual copying.
