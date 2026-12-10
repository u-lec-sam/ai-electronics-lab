# Experiment 0003 — cross-chat continuation controls

- Date: 2026-11-30
- Branch: `agent/mandatory-session-closeout`
- Problem: the user requested a copy button in addition to the current-chat Run button because action buttons do not carry over to a newly opened conversation.
- Hypothesis: two explicit controls backed by one canonical prompt will make continuation reliable across chat windows and prevent users from having to reconstruct project context manually.
- Change: require both **Run next task** and **Copy for new chat** in the operator contract; store the canonical prompt in `docs/ONE_BUTTON_OPERATOR_LOOP.md`; update README, recursive-improvement protocol, session closeout, project memory, and regression tests.
- Acceptance: both controls are documented in all canonical entry points; their prompt is identical; regression tests assert cross-document presence; exact PR-head CI passes.
- Implementation status: documentation and regression test changes committed to the PR #4 feature branch. The response UI must render both controls; the copy control copies the exact canonical prompt and does not claim to transfer hidden chat state.
- Validation: pending exact-head CI at record creation.
- Decision: candidate implementation; do not merge before exact-head CI and review.
- Next: include both controls in every substantive response and continue the active AEL-002 native KiCad connectivity review.
