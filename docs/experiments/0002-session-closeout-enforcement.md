# Experiment 0002 — enforce durable session closeout

- Date: 2026-11-30
- Branch: `agent/mandatory-session-closeout`
- Baseline commit: `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`
- Problem: user corrections and workflow improvements were sometimes acknowledged in conversation without being propagated into canonical operating rules, memory, and regression tests.
- Evidence: before this change, `docs/RECURSIVE_IMPROVEMENT.md` contained a record step and checklist, but did not define GitHub persistence verification as a completion gate. `evals/test_repository_contract.py` checked required files and selected wording but had no session-closeout contract test.
- Hypothesis: a mandatory closeout specification plus tests requiring the specification and its integration into the operating loop will reduce conversational-only improvements.
- Changes: add `docs/SESSION_CLOSEOUT.md`; make it mandatory in RIP and the one-button contract; add engineering rules requiring persistence and regression coverage; add repository-contract tests; record the incident in project state.
- Expected benefit: durable user corrections, verified commit/file persistence, explicit exact-head CI status, and visible incomplete status whenever closeout cannot be completed.
- Tests: GitHub Actions for the exact PR head — pending at record creation. No local test execution is claimed.
- Regression/side-effect review: existing safety boundaries and L2 gated evolution retained. The new test adds required documentation and exact queue consistency checks; existing tests are retained.
- Decision: candidate implemented; acceptance pending exact-HEAD CI and content verification.
- Next experiment: after CI, test the closeout process on a routine AEL-002 engineering task and inspect whether every outcome is written to the canonical files without duplicative history.
