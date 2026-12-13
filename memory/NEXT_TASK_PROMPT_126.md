Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-13_LIVE_REFRESH_126.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_126.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 126 built an isolated Tree-sitter proof, not a production validator integration:
- Pinned runtime tree-sitter==0.27.0 and grammar tree-sitter-javascript==0.25.0 with Linux wheel SHA-256 hashes.
- Runtime supports grammar ABI 15; grammar parser.c declares ABI 15. Python 3.12 manylinux x86_64 wheels are published for both distributions; grammar wheel uses CPython abi3.
- Both packages declare MIT. PyPI currently reports NO provenance attestations for either distribution. Treat this as a supply-chain adoption blocker; keep dependencies isolated from the production validator and do not silently approve adoption.
- Parser processes only the JavaScript payload extracted from one top-level {@body}; parser timeout/no tree, ERROR/missing nodes, unavailable/incompatible packages and ambiguous extraction fail closed.
- Prototype maps UTF-8 byte offsets to Python code-point offsets and masks only parser-confirmed regex nodes while preserving Python string length and CRLF positions.
- Production scripts/validate_operator_response.py remains unchanged and standard-library-only. Regex-literal false-positive remains an explicit unsupported case.

Next task: inspect exact Session 126 Push and pull_request CI runs once each and the parser-prototype workflow results, including each surfaced run's Jobs exactly once; do not poll. If tests fail, fix only demonstrated prototype defects. If they pass, extend the fixture corpus to actual captured canonical operator responses and tricky DIL body extraction edge cases (regex containing braces, comment-like text, template interpolation, JSX-like content). Recheck signed upstream tag/source correspondence and package provenance alternatives; do not adopt a package with unresolved provenance unless a documented supply-chain exception is justified. Keep production validator unchanged until the entire boundary is proven. Record exact SHA, run IDs, all changed Blob SHAs, PR states and next task in GitHub.

Starting Session 126 parent HEAD: 7190b19cd08a12287655febdb75d8129f3b65998. Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.

Every branch write must explicitly target agent/ael-002-48v-modular-servo-brief and be followed immediately by live branch-ref verification matching the returned commit SHA. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged. Query exact-final-SHA Push and pull_request CI once each, combined status separately, inspect Jobs once per surfaced run; no polling or cross-SHA result transfer.

Preserve engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding and reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED without client evidence.

Every substantive response must emit actual adjacent Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.