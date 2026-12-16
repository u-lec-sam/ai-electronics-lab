Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_137.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_137.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 137 completed a source-only verification pass on exact pinned source trees:
- py-tree-sitter v0.27.0 commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2;
- embedded Tree-sitter core v0.27.2 gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9;
- JavaScript grammar v0.25.0 commit 44c892e0be055ac465d5eeddae6d3e194424e7de.

New findings:
- py-tree-sitter MANIFEST.in grafts core lib/src and include/tree_sitter, but prune path lib/src/wasm does not match lib/src/wasm-stdlib. Thus the WASM standard library source and musl license are in source-sdist material, even though setup flags do not define TREE_SITTER_WASM_STDLIB and it is not an active default compile input.
- Unicode LICENSE is in the source graft and is relevant to ICU-derived Unicode helper headers in the candidate compile closure. Its notice text lists dictionary/time-zone/Google components, but corresponding dictionary/time-zone payload files were not located in pinned core lib/src; do not claim those data sets are shipped.
- Core root LICENSE and lib/LICENSE are not explicitly included by current py-tree-sitter MANIFEST.in rules; explicit notice handling is required.
- Setuptools PEP 639 support begins at 77.0.0. Binding only declares a legacy MIT classifier with setuptools>=43; grammar uses legacy license.text="MIT" with setuptools>=62.4.0. No backend version or modern project.license/project.license-files declaration is pinned. Actual wheel License-Expression/License-File and nested license-file contents cannot be asserted without a selected backend and built-wheel inspection.
- Binding wheel package selection: tree_sitter Python module/type files and compiled extension; include_package_data=False. Grammar wheel selection: Python module/type files, compiled extension, and six root queries copied by custom Build.run. queries has no __init__.py, so package_data mapping alone does not prove inclusion. Actual wheel member lists remain unverified.
- SLSA Provenance v1 mapping corrected: exact in-toto envelope and required predicate fields; externalParameters are actual externally controlled top-level inputs; resolved dependency digests belong in resolvedDependencies; internalParameters are optional/platform-controlled; resolvedDependencies completeness remains best effort even at L3; byproducts are useful digest-bearing evidence; builder.id is trusted platform boundary. AEL's complete material lock is stricter internal policy.

Next task: independently peer-review the Session 137 corrections against exact source manifests, current PyPA license-file/wheel rules, current setuptools licensing migration documentation, and SLSA v1.2 schema/requirements. Focus on the core MIT notice omission and a concrete no-build remediation proposal, prove the grammar queries copy/package-data semantics from setuptools source behavior, and validate that no SLSA predicate field is misclassified. Correct any remaining overclaims and refine the GO/HOLD/NO-GO matrix. Do not download source archives, packages, wheels or executables; do not install/build/test, change dependencies, modify production validator/tests, integrate or expand corpus. No charge.

Preserve all engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED.

Every substantive response must emit adjacent actual Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.