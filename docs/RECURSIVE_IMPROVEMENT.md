# Recursive Improvement Protocol (RIP)

**Purpose:** build a bounded, evidence-driven recursive-improvement system by improving both engineering outputs and the agent scaffold that produces them. The repository versions memory, procedures, tools, tests, and workflows. It does not modify the hosted ChatGPT model weights.

## Operating loop

READ → BASELINE → DIAGNOSE → PROPOSE → IMPLEMENT → TEST → REVIEW → INTEGRATE → RECORD → META-REVIEW

1. **READ:** refresh GitHub at the start of each substantive lab session. Read canonical operating docs, curated memory, active-project files, relevant decisions/episodes/evals, recent commits, and latest CI evidence.
2. **BASELINE:** state what is known and verified. Separate facts, assumptions, unknowns, failures, and skipped checks.
3. **DIAGNOSE:** identify a concrete limitation or repeated failure. Link it to an issue, test, log, source, or design artifact where possible.
4. **PROPOSE:** define a small, reversible change, expected measurable benefit, acceptance criteria, and possible regressions.
5. **IMPLEMENT:** make the candidate on a feature branch for changes to core procedures, memory policy, tools, CI, evaluators, or safety rules. Keep product changes similarly traceable.
6. **TEST:** run deterministic checks, relevant domain checks, and existing regression tests. Preserve the baseline and use held-out cases when feasible.
7. **REVIEW:** inspect the actual diff and evidence. Check that the change did not weaken tests, hide errors, change labels, exploit evaluator gaps, expose secrets, or reduce safety.
8. **INTEGRATE:** merge only when acceptance criteria are met. If evidence is incomplete or checks fail, do not claim success; preserve the candidate and report the blocker.
9. **RECORD:** append an experiment record: hypothesis, baseline, change, commit, exact tests, outcomes, regressions, decision, and follow-up.
10. **META-REVIEW:** evaluate whether the loop itself was efficient and reliable. Improve retrieval, test coverage, tool choice, or reporting only when a specific failure or measurable opportunity supports it.

## Mandatory session closeout gate

A substantive task is **not complete** until the GitHub persistence closeout in [SESSION_CLOSEOUT.md](SESSION_CLOSEOUT.md) has been satisfied. This is a completion gate, not a suggestion or a conversational promise.

Required sequence:
1. Identify every durable outcome from the turn: decisions, user feedback, discovered defects, implementation changes, test results, failures, blockers, and next actions.
2. Update the canonical source of truth: the relevant project/operating document, curated memory, experiment or incident record, and the single active next-task queue as applicable. Do not scatter duplicate notes; link related records.
3. Add or update regression coverage when the failure is deterministic and can be tested. A documentation-only promise is insufficient when an executable contract can be added.
4. Commit the changes to a traceable branch. For core operating rules, evaluators, memory policy, CI, or safety rules, use a feature branch and PR; do not silently bypass review by writing only to main.
5. Re-fetch the changed GitHub files and commit/PR metadata. Verify the exact commit SHA, changed paths, and persisted content. A successful write response alone is not the final verification.
6. Inspect applicable CI for that exact commit/PR head. Report pass, fail, pending, skipped, or unavailable accurately. Do not wait silently for long-running CI; report the delay and any already verified results.
7. If any required step cannot be completed, explicitly mark the task **INCOMPLETE / NOT PERSISTED** and record the blocker and recovery action. Never close with an unqualified success claim.

A response may be conversationally helpful before closeout, but it must not describe the task or improvement as finished until this gate is satisfied. The user's explicit request to remember or record something always triggers this gate.

## What may improve

- Product requirements, schematics, PCB, firmware, BOM, and manufacturing artifacts
- Agent role definitions, planning and review procedures
- Repository retrieval and memory indexing
- Reusable prompts, templates, checklists, and platform profiles
- Deterministic validation scripts, CI workflows, and tool orchestration
- Test fixtures, regression cases, task benchmarks, and evaluation coverage
- Experiment selection and candidate comparison methods

## Memory model

- **Working:** current conversation and active task state; temporary.
- **Episodic:** append-only session and experiment logs, including failures.
- **Semantic:** curated engineering facts, architecture, and verified decisions.
- **Procedural:** reusable checklists, prompts, scripts, and skills.
- **Evaluation:** regression tests, expected outcomes, coverage, and known evaluator limitations.

Do not indiscriminately dump complete histories into every prompt. Retrieve the smallest relevant evidence set. Attach sources, revisions, and commit references to durable claims.

## One-button interaction contract

For every substantive response in this project:
1. Read the live repository and choose the next safe, high-value task without asking the user to plan it.
2. Execute all useful supported work in the current turn; do not merely describe a plan.
3. Keep exactly one prioritized next task in `docs/ONE_BUTTON_OPERATOR_LOOP.md`, including scope, rationale, acceptance criteria, and blockers.
4. End the response with two controls together: a ChatGPT action button labeled **Run next task** and a clipboard button labeled **Copy for new chat**. Both must use the identical fixed continuation instruction specified in `docs/ONE_BUTTON_OPERATOR_LOOP.md`; the copy control is required because a new conversation cannot rely on the previous chat's action button.
5. On button activation, refresh GitHub again before doing anything. Never assume chat memory is current.
6. Do not ask the user to repeat repository URLs, paste files, run shell commands, or inspect CI when connected tools can do it.
7. Ask only one essential blocker question when a physical action, missing requirement, or consequential safety/cost/security decision prevents progress.
8. The button is user-triggered conversation continuation, not background execution or a persistent agent daemon. Never claim work happened between presses.
9. Apply the mandatory session closeout gate before reporting substantive work as complete.

## Evaluation and anti-gaming rules

- A change is an improvement only against a stated baseline and acceptance criteria.
- Do not delete or weaken a failing test merely to improve a score.
- Do not change evaluation criteria after observing a candidate result without a separate rationale and review.
- Keep regression tests when adding new tests; preserve known failures as cases.
- Report skipped checks as skipped, never passed.
- Use more than one evidence type for important changes: automated tests, static analysis, independent review, datasheet checks, simulation, and prototype measurements as appropriate.
- A green CI badge does not prove electrical correctness, manufacturability, or physical safety.
- Preserve rejected candidates and explain why they were rejected.

## What must not be self-approved

- Removing or weakening a failing test to make a score improve
- Changing safety rules or evaluation criteria solely to pass a candidate
- Marking unverified hardware or firmware as verified
- Overwriting historical experiment results
- Committing credentials, private data, or unlicensed vendor material
- Making consequential electrical, safety, thermal, or manufacturing decisions without appropriate review

## User-effort and access policy

- Minimize repetitive user questions. Perform supported research, repository reads/writes, documentation, code generation, and deterministic tests directly.
- The user does not need to operate a local development environment for the default workflow.
- Do not access the user's local device, filesystem, or accounts outside the explicitly connected tools.
- Ask only for missing requirements, physical measurements/actions, or consequential decisions that cannot be safely inferred or executed.
- User approval does not override platform permissions, tool limitations, legal obligations, or engineering safety.
- Never claim that an action was completed unless the tool or test result confirms it.

## Autonomy levels

- **L0 — Manual:** user directs every change.
- **L1 — Assisted iteration:** ChatGPT reads, diagnoses, proposes, tests, and records supported changes.
- **L2 — Gated evolution:** candidate branches and CI are used; consequential merges are gated by review.
- **L3 — Bounded automation:** pre-approved low-risk changes may be merged automatically under fixed tests and rollback controls.
- **L4 — Open-ended self-modification:** the agent changes its own code and improvement mechanism with broad autonomy.

Current target: L2 for the repository workflow. L3 requires proven rollback, evaluator robustness, least-privilege permissions, and a bounded change allowlist. L4 is not claimed or enabled. This ChatGPT + GitHub workflow is not an always-on autonomous process and does not self-train the foundation model.

## Experiment record template

Store meaningful experiments under `docs/experiments/`:
- Date, branch, baseline commit, and candidate commit
- Problem and evidence
- Baseline and hypothesis
- Proposed change and expected measurable benefit
- Tests and exact results
- Regression/side-effect review
- Decision: accepted, rejected, or needs more evidence
- Next experiment

## Per-session checklist

- [ ] Refresh repository identity, default branch, and latest commit
- [ ] Read canonical operating documents and curated memory
- [ ] Read relevant active-project files and historical evidence
- [ ] Inspect latest applicable CI evidence
- [ ] State facts, assumptions, unknowns, failures, and skipped checks
- [ ] Define measurable acceptance criteria before changing the system
- [ ] Make a small, reversible, traceable change
- [ ] Run old and new tests; inspect the diff
- [ ] Record exact outcomes and update curated state
- [ ] Re-fetch changed files and verify exact commit content
- [ ] Inspect CI for the exact candidate commit/PR head and report its actual state
- [ ] Mark any unfinished persistence/verification step INCOMPLETE, with blocker and recovery action
- [ ] Meta-review the workflow itself for evidence-backed improvements


## Conversational feedback is part of the improvement loop

Every user turn—not only explicit continuation or implementation requests—must be screened for durable project information. Questions, complaints, corrections, preferences, and observations can expose process defects or reusable decisions. When a durable improvement is identified, update the governing protocol, curated state, and an incident/experiment record in the same session; add a deterministic regression test when feasible. Do not create noise for transient small talk or log content with no future value. Acknowledge-only chat is not an acceptable substitute for persistence.

## Productive-time and wait-time discipline

- Track active analysis/development, necessary external wait, and avoidable idle wait as separate categories whenever timestamps are available.
- Never infer active work duration from wall-clock elapsed time or a UI spinner. If telemetry is absent, say active duration is unknown.
- Continue independent safe work while CI or an external dependency is pending; wait only for results that are genuinely required by the next action.
- Investigate stale CI at job/step/log level and report the last verified state. Use reasonable polling intervals; do not busy-poll or repeatedly wait without new evidence.
- Long work is appropriate when it produces meaningful engineering evidence. Optimize idle time, not the duration of necessary analysis or validation.
- Record timing evidence and any avoidable-wait incident in the session/experiment log.


## Response-delivery regression: continuation controls

The continuation interaction is not complete merely because the canonical prompt exists in this repository. The assistant must render both user-facing controls in every substantive project response:

- **Run next task** submits the canonical continuation prompt through the conversation action.
- **Copy for new chat** copies that exact same prompt text to the clipboard.
- Both controls must be present together, at the end of the response. A plain-text prompt, a single button, or a promise to include the controls later is a failure.
- Before sending, compare the prompt used by both controls byte-for-byte with the canonical prompt in docs/ONE_BUTTON_OPERATOR_LOOP.md.
- If the response environment cannot render a control, report that limitation explicitly; do not claim the control is present or treat the interaction contract as satisfied.
- CI can verify the repository's canonical prompt and written contract, but cannot prove that a hosted ChatGPT response actually rendered its UI controls. Record this as a platform-level limitation, not a passed regression test.

This corrective rule addresses a repeated delivery failure observed on 2026-12-07: the repository already contained the Run + Copy requirement, but the assistant omitted the copy control in its user-facing answer. Treat that as an execution defect, not a missing-documentation defect.



## 2026-12-07 follow-up — official TI PDF parser reach and CI recheck

### Official-source retrieval result (SPRUIW9C Rev.C only)

The official TI PDF is accessible at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF reader identifies the document as **TMS320F28003x Real-Time Microcontrollers Technical Reference Manual**, literature number **SPRUIW9C**, revised March 2024. This confirms document identity and revision.

A new full-document open through TI's own PDF URL returned a parsed document of 13,268 lines, but the extracted body stops around printed page 182. The ADC Chapter 16 body (printed pages 1849 onward) is therefore not present in the retrieved text. Searches within the opened PDF locate only table-of-contents entries, not the ADC body. Direct page-anchor opens for printed pages 1876, 1878 and 1930 still return an internal error.

The official TI PDF's indexed table of contents confirms:
- Figures 16-12 and 16-13: 12-bit ADC timing in early/late interrupt modes, printed pages 1876–1877.
- Figures 16-14 through 16-18: synchronous/asynchronous operation examples, printed pages 1878–1881.
- Table 16-44: ADCSOCPRICTL register field descriptions, printed page 1930.
- Tables 16-51 onward: ADCSOCxCTL register field descriptions, beginning printed page 1951.
- Chapter 16 register section starts at printed page 1891.

These are page/title indexes only. No waveform detail, synchronization condition, arbitration behavior, timing field semantics, register bit positions, reset values or field descriptions were extracted from those entries. Do not treat a figure title or table index as its contents.

**Disposition remains OPEN / NOT SIGNED OFF.** The retrieval limitation is the TI PDF text-delivery/parser boundary, not evidence that the manual is unavailable. No nonofficial copy, other MCU family, or API-only substitute was used to fill the gap. Next allowed attempts: official TI document endpoint variants/localized TI-hosted URL and TI official HTML document landing page/download links; if those fail, retain the explicit blocker and do not infer.

### Exact-head CI recheck (before this follow-up commit)

- PR #3 branch was identical to `67e5f95e8e0d899f55b0def11a036dbc27de6777`; exact-SHA Push run `47778793673` and PR run `47778800196` both completed **success**. Jobs scaffold, QRR runtime probe, PWR model validation, RK4 crosscheck, resistive zero-event probe, KiCad, MNA compare, Lian regression and post-QRR slice all succeeded in both runs.
- PR #4 branch was identical to `ff37669bdbb2d6b71997b4d6a8e940b89a6b1931`; exact-SHA Push run `47778812024` and PR run `47778823326` both completed **success**. Scaffold and KiCad jobs succeeded.
- The PR #4 repository contract regression `test_response_delivery_contract_documents_both_controls_and_limit` is present and checks the dual controls, shared canonical prompt, response-rendering limitation, and closeout incident.
- These CI results validate the named pre-follow-up SHAs only. They do not validate the new documentation commit created by this follow-up.

### Preserved project constraints

Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. Do not select SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline. Preserve the separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable; transient status is **BLOCKED / NOT RUN**.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 and PR #4 remain unmerged; do not merge or rebase.



## 2026-12-07 exact-head CI failure diagnosis and remediation

Latest pre-remediation PR #4 HEAD was 7f9fabc8cb6c3a4a54fca5bbc9f719d81cc6488c. Exact-head Push run 47780537173 and PR run 47780546414 both completed **failure**. The KiCad jobs succeeded; the scaffold job failed in the repository contract test.

Both runs failed the same parameterized assertion: test_cross_chat_continuation_has_run_and_copy_contract for operator document, expected text no physical assembly. The current canonical prompt had the words “physical assembly” but not the exact contiguous phrase “no physical assembly”. The new response-control regression test itself passed. This is a real documentation/test contract mismatch, not a CI infrastructure failure.

Remediation: update the canonical prompt to explicitly say “No physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing”; keep that exact same prompt for both Run and Copy controls. Re-run exact-head CI on the resulting new commit; do not claim this remediation is validated until those runs complete.

PR #3 at HEAD 3ad4117e4ed2fa70644185a1e1bcd3b3c6f22f0a: Push 47780389173 and PR 47780395576 both completed **success** across scaffold, QRR, PWR model, RK4, resistive zero-event, MNA comparison, KiCad, Lian regression and post-QRR test slice. These results apply only to that PR #3 SHA.

## Branch topology and integration audit

A GitHub write and integration into the default branch are different states. At every substantive session start, refresh the live default-branch SHA, every open PR's base/head SHA, and all branch refs. Compare each PR head against the current default-branch SHA and record ahead/behind/diverged counts. Explicitly identify which improvements exist only on a feature branch.

Never describe a PR-branch commit as “in main” or as the repository-wide integrated baseline. If merge/rebase is prohibited, do not perform it; report **PR-BRANCH PERSISTED / MAIN NOT INTEGRATED**. Do not silently update a stale PR base, delete historical branches, or change branch protection. Before any later integration, review branch history size, base drift, changed-file overlap, exact-head CI, and the user's explicit integration constraints. See [Branch State and Persistence Boundary](BRANCH_STATE_AND_PERSISTENCE.md).
