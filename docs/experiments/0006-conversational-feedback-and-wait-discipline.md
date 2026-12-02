# Experiment 0006 — conversational feedback capture and productive-wait discipline

- Date: 2026-12-02
- Branch: agent/mandatory-session-closeout
- Baseline: branch files were fetched before this change. The connected GitHub search response did not expose a trustworthy live branch HEAD SHA, so the exact baseline commit is not asserted here.
- User observation: asked whether the prior work had unnecessary waiting and whether the discussion had been written to GitHub; clarified that long work is acceptable when needed, but idle waiting is not.
- Evidence limitation: the prior assistant summary cited approximately 30 minutes of CI elapsed time, approximately 29 minutes without new test output, and a later 30-minute wait/cancellation. Those intervals were not independently re-audited in this turn. Active analysis/development time is unknown; no inference from elapsed time is valid.
- Hypothesis: making all conversational turns eligible for durable-feedback capture, while separately accounting for active work, necessary waits, and avoidable idle waits, will reduce repeated process failures without shortening necessary engineering work.
- Changes: updated docs/ONE_BUTTON_OPERATOR_LOOP.md, docs/RECURSIVE_IMPROVEMENT.md, docs/SESSION_CLOSEOUT.md, docs/ENGINEERING_RULES.md, memory/PROJECT_STATE.md, and evals/test_repository_contract.py.
- New requirements: screen every user turn for reusable decisions/corrections/defects; persist relevant feedback in the same session; distinguish measured active work from wall-clock wait; diagnose stalled jobs; continue independent safe work during pending CI; do not impose arbitrary short time caps on legitimate engineering analysis.
- Validation plan: run repository contract tests and exact-head GitHub Actions; re-fetch every changed file and commit metadata. At record creation, validation is pending.
- Decision: candidate change only; accept after exact content verification and CI review.
- Safety: NO STACK / NO POWER; no hardware actions.
- Next: verify candidate commit and exact-head CI, then update PR #4 metadata/state without merging PR #3.
