# Session 127 — repair isolated parser proof after exact-SHA CI

Date: 2026-12-14 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Explicit write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live refresh
- Read Session 126 and NEXT_TASK_PROMPT_126. Blobs: Session 126 `5e27fb40f0d6e45cd7a6f5e93bfda18c471d6f9c`; Prompt 126 `fddf63bc58d518cfd2e0464fe44b616e212a5af7`.
- Starting work HEAD `64056cd2d616b730008867db0575bd974b7d3bfd`; main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- All 11 live branches were re-enumerated. Work branch `64056cd2d616b730008867db0575bd974b7d3bfd`; ch07 `dc72d8c1d3f626fb28b303845f7c8e6355bc22f1`; ci-closeout `0c50c282c03764f99cd58bf3c2481e846b3f221a`; ci-diagnostic `9ace4635a2d06342aae4f9f231ecd66034dc73c4`; ci-fixes `0dd9c49f46c0244023503c7f8b80c5c7482904b9`; ci-fixes2 `d31dccc67241b75c342a78262ec01ecf9b7d3584`; mna-event-heartbeat `72c7e217c896f919fbdaca9e10bdfae1e4e8acad`; mandatory-session-closeout `e24134876728467a15a8d512511eb3c2ee1813e5`; one-button-operator-loop `2c5d27655a848e5d86d4ef4da486dd7a662ecd1d`; recursive-evaluation-bootstrap `ec2845ae7623f53ddba8d70fa2d138dda625c9e2`; main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`.
- PR #3 Open/Draft/Unmerged at `64056cd2d616b730008867db0575bd974b7d3bfd`; PR #4 Open/Draft/Unmerged at `e24134876728467a15a8d512511eb3c2ee1813e5`.
- Active starting Blob SHAs: assessment `bbc5faa84ad69f52c0b23146318742a18f2a347c`; preflight `f4c5dd52bdfc69f099bb85cf6dafa11e868ca8b4`; recursive `1bb10fddedb2d5733d4dd35d06e1466dfa06b3bb`; project state `c51dbbe56e6c383bb27645017cac7018a5686ff6`; operator loop `35463fad69d4f248c8fcd4a05689b46c7be6f4e4`; prototype `6edb78d900542e700d6ad5f59fa25649a18d5b0a`; prototype tests `e4f5c6a60df2991ae9a5e52f47df44892d9b9dda`.

## Exact-SHA CI
- Push electronics-lab-ci `49114940434`: failure; parser-prototype `49114940539`: failure.
- PR electronics-lab-ci `49114944681`: failure; parser-prototype `49114944679`: failure.
- Combined status contexts empty. Inspected Jobs once for all four runs.
- Parser install/ABI report and all 16 existing response-validator tests passed. Eight parser tests failed because `Parser(language, timeout_micros=...)` is invalid for installed 0.27.0. Generic scaffold discovery failed importing optional parser module when packages absent. No other repo-contract assertion failure identified. KiCad and PWR/Qrr/RK4/Lian jobs succeeded.

## Narrow repair
- Prototype uses Parser(language), a UTF-8 read callable, and monotonic-deadline `progress_callback`. Tree-sitter 0.27.0 ignores progress callback for bytes input.
- Parser tests skip only when optional wheels are absent; isolated parser workflow installs both pinned wheels and executes the class.
- Production validator and its tests remain unchanged. No slash heuristic, partial-tree fallback, DIL/Markdown parser claim, or production dependency addition.

## API evidence
- https://tree-sitter.github.io/py-tree-sitter/classes/tree_sitter.Parser.html
- https://github.com/tree-sitter/py-tree-sitter/blob/master/tree_sitter/binding/parser.c

## Preserved gates
SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; preserve malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`. NO-CHARGE / NO STACK / NO POWER; no physical/hardware actions. L1/L2 separate from L3/L4; host rendering/mobile touch NOT VERIFIED.

## Terminal closeout
Immediately verify commit SHA against live branch ref. Query exact-final-SHA Push and pull_request once each, combined status separately, inspect Jobs once per surfaced run; no polling. Re-fetch changed files/Blob SHAs and PR states. Do not write after CI inspection; record terminal closeout in PR #3 comment.
