Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_128.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_128.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 128 findings:
- On exact SHA 31da52e0ac697bdb64ed3463872541d93cc6d352, Push and PR electronics-lab-ci passed, but parser-prototype failed in both events. Both parser jobs installed pinned wheels, reported ABI 15, and passed all 16 existing validator tests. Eight parser tests passed; two failed because the test fixtures placed one continuation button before the {@body} and one after it. The validator correctly rejected the invalid fixture because the two controls must be adjacent and final.
- Narrowly corrected only evals/test_tree_sitter_regex_prototype.py: regex-bearing {@body} now precedes both adjacent controls; retained CRLF/Unicode offset assertions. Code commit: 126eb50c98d2d457c2101f033612e2af02edab6e. Immediate live ref verification matched.
- Exact code-SHA CI lookup: Push electronics-lab-ci run 49177375836 was queued/in progress when observed; parser-prototype run was not surfaced; pull_request returned no runs; combined status empty. Jobs inspected once. No polling. Do not claim the correction passes CI.
- Upstream source signatures were rechecked: py-tree-sitter v0.27.0 is a lightweight tag pointing to PGP-verified commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2; tree-sitter-javascript v0.25.0 is an annotated SSH-signed, GitHub-verified tag pointing to commit 44c892e0be055ac465d5eeddae6d3e194424e7de. However, neither PyPI wheel has provenance attestation in the reviewed release metadata. Signed source does not establish that those wheels were built from the signed commits; hashes prove integrity only. Production adoption remains blocked.
- Possible future provenance alternatives: controlled source builds from verified commits with internally attested/reproducibility evidence, or an alternative parser package with verifiable PyPI publish/SLSA provenance. No such alternative is approved yet.
- Production validator, production dependencies, parser implementation and workflow remain unchanged.

Next task:
1. Inspect the exact final HEAD Push and pull_request workflow runs once each, combined status separately, and Jobs once for each surfaced run; do not poll.
2. Separately inspect exact code commit 126eb50c98d2d457c2101f033612e2af02edab6e only if needed to determine whether the queued Push CI completed; do not transfer results to a different SHA.
3. If parser-prototype Push and PR both pass on the code-bearing SHA, then expand only the isolated prototype corpus using actual canonical operator response fixtures and edge cases: regex literals containing braces/comment-like text, template interpolation, JSX-like content; prove bounded {@body} extraction does not truncate/misclassify. If either CI fails, repair only demonstrated prototype defects. Do not expand corpus before CI pass.
4. Reassess source-build/attestation alternatives without adding production dependencies or bypassing provenance. No package adoption without stronger provenance or a separately documented, explicit exception.
5. Keep production validator unchanged. Update GitHub record, exact SHA CI and Blob SHAs, PR state, next prompt and closeout. Branch writes must target agent/ael-002-48v-modular-servo-brief explicitly and be immediately verified against live ref.

Preserve engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding and reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED without client evidence.

Every substantive response must emit actual adjacent Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.