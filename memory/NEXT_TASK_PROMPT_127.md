Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_127.md, including terminal closeout, and memory/NEXT_TASK_PROMPT_127.md. Refresh actual work-branch HEAD, all 11 refs, main, PR #3/#4 and active document Blob SHAs. Never assume the recorded HEAD remains current.

Session 127 repaired two exact-SHA CI defects in the isolated Tree-sitter prototype:
- Exact SHA 64056cd2d616b730008867db0575bd974b7d3bfd Push and PR electronics-lab-ci and parser-prototype workflows all failed.
- Parser wheels installed and ABI 15 check passed; all 16 existing response-validator regression tests passed.
- Eight parser tests failed because tree-sitter 0.27.0 rejects timeout_micros as a Parser constructor keyword. Its supported timeout path is parse(progress_callback=...) using a read-callable source; byte-buffer parsing ignores progress_callback. Prototype now uses UTF-8 byte reader and monotonic deadline cancellation, fail-closed.
- Generic scaffold unittest discovery imported the optional parser test module without Tree-sitter packages, causing ModuleNotFoundError. The test class now skips only when optional wheels are absent; isolated workflow still installs and runs it.
- Production validator and production dependency set remain unchanged. No slash heuristics or partial-tree fallback.
- Package provenance remains a blocker; do not adopt into production.

Next task: inspect exact Session 127 Push and pull_request runs once each, combined status separately, and Jobs once for each surfaced run; do not poll. If both CI paths pass, expand only the isolated prototype corpus using actual canonical operator response fixtures and edge cases: regex literals with braces/comment-like text, template interpolation and JSX-like content; prove the bounded {@body} extractor does not truncate or misclassify them. If failures remain, repair only demonstrated prototype defects. Reassess upstream signed source tags and package provenance alternatives; do not integrate the package absent stronger provenance or an explicit documented exception. Keep production validator unchanged.

Starting Session 127 parent HEAD: 64056cd2d616b730008867db0575bd974b7d3bfd. Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.

Every branch write must explicitly target agent/ael-002-48v-modular-servo-brief and be followed immediately by live branch-ref verification matching the returned commit SHA. No merge, rebase, force-push or branch deletion. Keep PR #3/#4 Open/Draft/Unmerged. Query exact-final-SHA Push and pull_request CI once each, combined status separately, inspect Jobs once per surfaced run; no polling or cross-SHA result transfer.

Preserve engineering gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding and reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering and mobile touch remain NOT VERIFIED without client evidence.

Every substantive response must emit actual adjacent Run next task and Copy for new chat buttons using one identical canonical prompt, with a short work-status line above them. Never substitute Markdown labels or code examples.