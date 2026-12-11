# Session 125 — parser-backed JavaScript boundary feasibility assessment

Date: 2026-12-11 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Explicit write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live refresh

Read memory/SESSION_2026-12-11_LIVE_REFRESH_124.md and memory/NEXT_TASK_PROMPT_124.md from the live branch. Blob SHAs matched the recorded values:
- Session 124: 1ff1c2142645d51640c3aaa80b2417ab27123c52
- NEXT_TASK_PROMPT_124: 3e3768d2293fb77e4849b61d4e022f91506d90f7

Starting live work-branch HEAD: e919c006987cb81e69cb6e42c2794109e7cea3d1
Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2
All 11 refs refreshed. PR #3 Open/Draft/Unmerged; PR #4 Open/Draft/Unmerged.

## Repository inspection

- scripts/validate_operator_response.py Blob 4367587ecc4b415aba88d012aaa098cdc47362ce; standard-library imports only.
- evals/test_operator_response_validator.py Blob 9446fa4b532ceb5c809807b9e57a41d6b779038d; existing positive/negative fixtures plus documented regex-literal limitation test.
- .github/workflows/ci.yml Blob e93206f317603065da9edc122e120de0720b7992. Scaffold uses ubuntu-latest + Python 3.12 and runs validator --self-test. No Python dependency installation step.
- Current response validator scans Python string offsets, preserves source length and CR/LF in its masking copy, and explicitly does not parse JS regex literals.

## Parser candidate assessment

Tree-sitter + official tree-sitter-javascript grammar is the leading candidate for a controlled prototype:
- Official Tree-sitter supports Python bindings and an upstream JavaScript grammar.
- The JavaScript grammar describes itself as a close approximation of ECMAScript and currently publishes Python package metadata version 0.25.0, Python >=3.10.
- Tree-sitter uses context-aware lexing and syntax-tree nodes/ranges, addressing the regex-vs-division classification problem at the parser level.
- Python binding node ranges are UTF-8 byte offsets. The validator uses Python str indices; a byte-to-codepoint map must be implemented and tested.
- Candidate costs: two pinned Python distributions (runtime binding + grammar), external public PyPI package installation, wheel/ABI compatibility, grammar/binding version pairing and update maintenance. This is no paid service but adds supply-chain and CI dependency surface.
- Esprima was not selected: the documentation describes regex-literal processing delegated to the host JS RegExp implementation, and its older Python implementation requires a separate syntax-support/maintenance review.
- Node/V8 alone was not selected because the current Node APIs inspected in this research do not provide the public source-range token/AST interface needed for offset-preserving regex masking.

## Decision

No parser dependency, code path or heuristic was added. Tree-sitter is a candidate only. The local environment did not have tree_sitter, tree_sitter_javascript or esprima installed, so no local parser smoke test was claimed. No exact-head CI for a parser integration exists yet.

The next safe step is a disposable/pinned prototype that:
1. Parses only extracted JavaScript within top-level {@body}; never DIL/Markdown.
2. Fails closed on ERROR/missing nodes, timeout, unsupported grammar, unavailable package or ambiguous body extraction.
3. Collects regex literal ranges, converts UTF-8 byte offsets to Python indices, and preserves length, CRLF and Unicode.
4. Proves positive regex contexts and negative division contexts, escaped slash/character classes, comment adjacency, malformed JS fail-closed, real buttons before/after regexes, and Unicode/CRLF offsets.
5. Preserves all existing tests and validates exact-SHA Push and PR CI before adoption.

Full assessment: docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md.

## Engineering/provenance/safety gates unchanged

- SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF.
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD.
- SPRSP61C Figure 6-45 preconditions separate.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- AMC1300/AMC1311 grounding/reference gates unchanged.
- CTRL-02 GND expected count 13.
- Preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- L1/L2 source evidence remains separate from L3/L4 host evidence. Host rendering and mobile touch NOT VERIFIED.

## Terminal closeout

This Session 125 record is the terminal branch write. Verify the returned commit SHA against the live branch ref immediately. Then query exact-final-SHA Push and pull_request workflows once each, combined status separately, and inspect Jobs once per surfaced run. No polling. Record CI outcome and final PR state in a PR #3 comment; do not write to the branch after CI inspection.
