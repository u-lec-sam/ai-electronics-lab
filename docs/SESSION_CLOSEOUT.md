# Mandatory Session Closeout

This file defines the minimum durable closeout for every substantive AI Electronics Lab session. It implements the completion gate in `docs/RECURSIVE_IMPROVEMENT.md`.

## Completion rule

A substantive task is **not complete until** its durable outcomes are recorded in GitHub and the resulting commit content has been re-fetched and verified. A message in chat, an apology, a plan, a tool write response, or an unverified commit SHA is not sufficient evidence of persistence.

## Required closeout

1. **Capture outcomes:** record user instructions and corrections that affect future work, decisions, verified facts, assumptions, unresolved questions, failures, cancellations, test results, and next actions.
2. **Choose canonical locations:** update the governing protocol for process changes; engineering/project docs for design facts; curated memory for current state; experiment/incident records for hypotheses, failures, and learning; and the one-button queue for exactly one active next task. Link related records instead of copying long histories.
3. **Add regression protection:** when a failure is repeatable and machine-checkable, add or extend a test that fails if the behavior regresses. Do not weaken or delete existing tests to make the new test pass.
4. **Use traceable change control:** changes to operating rules, memory policy, tests, CI, safety rules, or agent scaffolding go through a feature branch and pull request under the repository's L2 gated-evolution policy.
5. **Verify persistence:** re-fetch each changed file from GitHub and verify the expected content; fetch the resulting commit and confirm the changed paths and parent/head relationship.
6. **Verify validation:** inspect CI for the exact commit or PR head. Report each check as passed, failed, pending, skipped, or unavailable. Do not treat a green CI result as proof of hardware correctness.
7. **Close honestly:** if any required step is blocked, label the work **INCOMPLETE / NOT PERSISTED** (or **PERSISTED / VALIDATION PENDING** when the write is verified but CI is pending) and state the precise blocker plus recovery action.

## Minimal session record

For each meaningful session or incident, retain:
- Date and task/session identifier
- Baseline branch and commit
- User correction or problem statement (summarized without unnecessary personal data)
- Root cause, with evidence
- Files changed and why
- Candidate commit and PR
- Tests/checks and exact results, including skipped/unavailable checks
- What remains unverified
- One next action

## User-facing progress rule

Do not leave the user waiting silently during GitHub lookups, CI, or multi-step work. Share independently useful verified findings as soon as possible, identify the current stage, and explain material delays or tool failures. Never send repetitive status-only updates.

## Scope and safety

This gate does not authorize local-device access, credentials, paid services, public disclosure of sensitive data, consequential electrical decisions, physical assembly, energization, or tests outside the established safety boundaries. User approval and the one-button workflow do not override tool permissions or safety constraints.


## Cross-chat continuation controls

Every substantive final response must include both **Run next task** and **Copy for new chat** controls, using the identical canonical continuation prompt in `docs/ONE_BUTTON_OPERATOR_LOOP.md`. The copy control is required for starting a new conversation; do not rely on the old conversation's action button carrying over. The copied prompt is a user-pasted instruction, not a transfer of hidden chat state or background execution.
