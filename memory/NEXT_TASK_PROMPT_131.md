Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_131.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_131.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 131 findings:
- Starting HEAD 4a7ec296680cd1b4d28a18c8ca89c2f13a8541c5; exact starting-HEAD Push electronics-lab-ci run 49179421087 succeeded (9/9 jobs), PR parser-prototype run 49179426961 succeeded (1/1), PR electronics-lab-ci run 49179426971 succeeded (9/9). Jobs inspected once per surfaced run; combined status contexts empty; no polling.
- PR #3 Open/Draft/Unmerged, 2,498 ahead / 6 behind, 390 files; PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind, 11 files. Main d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- PyPI explicitly reports no provenance for pinned tree-sitter 0.27.0 and tree-sitter-javascript 0.25.0 distribution files. Signed upstream tags do not prove PyPI artifact-to-source/build binding. No compatible attested release identified in bounded search. No installation/adoption/dependency changes/production integration/validator changes/corpus expansion.
- Proposed, not implemented, internal source-build assurance: verify signed immutable source tags and commit; pin sources/submodules/build dependencies/backend/compiler/Rust-C/Python ABI/target/flags; digest-pin build image; isolated no-secret builds; deterministic settings; two independent byte-identical rebuilds; ABI/regression tests; internally signed and independently verified in-toto/SLSA-style provenance tied to artifact hashes.

Next task: continue no-charge provenance investigation only. Re-check PyPI Integrity API provenance per intended artifact and upstream release/build workflow identity; determine whether a compatible attested release exists. If none, refine a no-charge source-build pipeline specification without building/installing anything. No package adoption, production dependency changes, validator/test changes, or corpus expansion until provenance gate is independently satisfied and separately reviewed. Record findings in GitHub.

Preserve all engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED without client evidence.

Every substantive response must emit adjacent actual Run next task and Copy for new chat buttons with one identical canonical prompt, and a short work-status line above them. Never substitute Markdown labels or code examples.