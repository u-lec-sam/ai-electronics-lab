# Engineering rules

1. Mark each design as concept, preliminary, verified, or released.
2. Do not invent pin numbers, package footprints, ratings, or alternate-function mappings.
3. Verify the exact orderable part, package, datasheet revision, reference manual, and errata.
4. Document the power tree, worst-case current, regulator dissipation, capacitor requirements, and protection strategy.
5. Check reset, boot, programming/debug access, decoupling, and unused pins.
6. Verify interface voltage levels, pull-ups, termination, ESD, and connector pinouts.
7. Run KiCad ERC and DRC on the actual committed native files before claiming a pass.
8. Do not claim firmware builds without the exact startup files, linker script, SDK/HAL, and compiler configuration.
9. Public repository contents and history are visible to everyone. Do not commit secrets or files without redistribution rights.
10. Treat AI-generated hardware and firmware as drafts until independently reviewed and tested.
11. Do not fabricate a board until schematic, layout, BOM, footprints, thermal, and manufacturing checks are complete.
12. **Persistence is part of completion:** every substantive user instruction, correction, decision, discovered failure, and verified result that should survive the conversation must be recorded in the appropriate GitHub source of truth. Verify the resulting commit and content before claiming it is saved.
13. **No conversational-only improvements:** when a user identifies a repeatable workflow failure, update the governing protocol and add a regression test where feasible; do not stop after apologizing or adding an isolated note.
14. **Honest closeout:** report incomplete writes, missing verification, failed/pending CI, and skipped checks explicitly. A plan or promise is not an implementation.

15. **Capture durable conversational feedback:** questions, complaints, corrections, and observations that reveal reusable project decisions or process improvements must be recorded in GitHub during the same session; explicit write-this-down wording is not required.
16. **Separate work from waiting:** do not equate wall-clock elapsed time with active work. Measure active analysis/development, necessary external wait, and avoidable idle wait separately; if timing evidence is unavailable, say so.
17. **No unproductive waiting:** investigate stalled CI/tool operations, report material delays, and continue independent safe work. Long evidence-producing analysis is acceptable; idle waiting without progress or diagnosis is not.

18. **Distinguish persistence from integration:** a verified feature-branch commit is persisted on that ref, but is not part of `main` until integrated. State the exact ref and SHA in every completion report.
19. **Audit branch topology:** refresh live `main`, PR base/head refs, all branches and exact-head CI; report ahead/behind divergence. Never merge, rebase, delete branches, or change protection when prohibited.
