# Session 123 — bounded JavaScript literal exclusion for response controls

Date: 2026-12-11 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
Explicit write target: agent/ael-002-48v-modular-servo-brief

## Read-first and live state

Read memory/SESSION_2026-12-11_LIVE_REFRESH_122.md from the live branch. Actual starting HEAD was c2596f777de99720bc7e90960ca5c04e26d5f7bb; main remained d273b9be56a63566d9a2f684760cdd34ed0b7da2. Refreshed all 11 branch refs, PR #3/#4, and active document blobs. PR #3/#4 remained Open / Draft / Unmerged.

Session 122 exact-final-SHA CI for c2596f777de99720bc7e90960ca5c04e26d5f7bb was pending at the previous single lookup. This session did not poll that older SHA.

## Defect demonstrated

scripts/validate_operator_response.py::_button_spans searched the entire response source after Markdown masking. It therefore saw literal HTML-like button examples inside JavaScript data in {@body}.

Two minimal reproductions:
- A single-quoted JS string containing a Copy-button example produced two raw Copy-button blocks alongside the real controls.
- A JS template literal containing a Run-button example produced two raw Run-button blocks alongside the real controls.

These were false duplicate detections that could reject a valid response. The regression tests assert the pre-mask raw duplicate counts and then require validate_response to accept the real controls after masking.

## Bounded fix and tests

Added _mask_body_literals to create an offset-preserving scan copy. Within each detected {@body} span it blanks:
- single-quoted strings;
- double-quoted strings;
- template-literal spans through the next unescaped backtick;
- line comments;
- block comments.

The original source remains unchanged. Body declarations are collected before this scan mask. The masked copy preserves total character length and CR/LF positions; real DIL controls outside the body retain their source offsets and remain visible to button discovery.

If a template literal with interpolation appears to contain additional template boundaries, the scanner reports ambiguity and fails closed. It does not parse nested template interpolation. Regex literals are not tokenized and remain outside the guarantee.

Added four tests:
1. single-quoted button example is not counted as a live control; proves raw duplicate count first;
2. template-literal button example is not counted; proves raw duplicate count first;
3. nested template boundary ambiguity fails closed;
4. CRLF and real-button source offsets are preserved.

Existing four fenced-code and seven inline-code tests remain. Total response-validator regression scope: 15 tests. Repository unittest-discovery is the authoritative test execution; no local test pass is claimed.

## Files and exact Blob SHAs at pre-record terminal tree

- scripts/validate_operator_response.py: 4367587ecc4b415aba88d012aaa098cdc47362ce
- evals/test_operator_response_validator.py: e030133322b53c50a29d42e9f15bd51eaba83056
- docs/OPERATOR_RESPONSE_PREFLIGHT.md: 7f5c18e58eaf50267be44ab7750f8f2424fedc48
- docs/RECURSIVE_IMPROVEMENT.md: bbc86f522b45edac8012c8879e2c7d46a4e69653
- memory/NEXT_TASK_PROMPT_123.md: be79800213183aef2d91f21e3d6b5b3d4c876027
- memory/SESSION_2026-12-11_LIVE_REFRESH_122.md: a85792501975809d4e6a8fad1027ddab4db86d92
- docs/ONE_BUTTON_OPERATOR_LOOP.md: 1018e85dcc8656957a5db0629726fee433e41c0e
- memory/PROJECT_STATE.md: d35a6404b98bbd0858e09d16f109b09bb2cc42cc
- docs/ENGINEERING_RULES.md: 211a6dfec3aed6041cf28fc5a19f13b983b29c59
- docs/RESEARCH_NOTES.md: 118463c547a63517e5c7270ad94e6986e0bd69da
- docs/PROJECT_DASHBOARD.md: a853b649dda8f3a00963645739da64cbf089fd73
- docs/academy/SOURCE_REVIEW_REGISTER.md: daf8d005dc6f7ce7b2928ceb18f0619ece4e8976
- docs/academy/LESSON_REVIEW_CHECKLIST.md: 38a2badf7eef6e7ceb5072ff59ead3c7252664b4
- docs/LANGUAGE_AUDIT.md: e4d5621af1532665c0e27f238212f373e2b52abc
- docs/academy/15A-adc-sampling-and-conversion-foundations.md: 609ad3230d5636e3bf68815a0273d1bfafd05b17
- docs/academy/15B-adc-aperture-skew-budget-workbook.md: 562d44384328dd0a8d24f61b8bf1b3f425a81b02
- docs/academy/15C-adc-source-settling-and-error-budget.md: ef4fe1f88b1a767e6139bba66b34dd98bd78aabc
- docs/TI_SPRUIW9C_CH16_RETRIEVAL_STATUS.md: d90663fd450b50b3b189de1615de1a67d457c845

## Branch and PR snapshot before terminal record

Pre-record branch HEAD: 321568c258ef1e0c0e31ae816910eab065d2fdf5.
Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.

PR #3: Open / Draft / Unmerged; head 321568c258ef1e0c0e31ae816910eab065d2fdf5; 2,479 ahead / 6 behind; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819; 370 changed files.
PR #4: Open / Draft / Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 7 behind; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f; 11 changed files.

All 11 refs refreshed:
- agent/ael-002-48v-modular-servo-brief 321568c258ef1e0c0e31ae816910eab065d2fdf5 (pre-record)
- agent/ael-002-ch07-regeneration-exercise-20261202 dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
- agent/ael-002-ci-closeout-20261202 0c50c282c03764f99cd58bf3c2481e846b3f221a
- agent/ael-002-ci-diagnostic-20261202 9ace4635a2d06342aae4f9f231ecd66034dc73c4
- agent/ael-002-ci-fixes-20261202 0dd9c49f46c0244023503c7f8b80c5c7482904b9
- agent/ael-002-ci-fixes2-20261202 d31dccc67241b75c342a78262ec01ecf9b7d3584
- agent/ael-002-mna-event-heartbeat-20261202 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
- agent/mandatory-session-closeout e24134876728467a15a8d512511eb3c2ee1813e5
- agent/one-button-operator-loop 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
- agent/recursive-evaluation-bootstrap ec2845ae7623f53ddba8d70fa2d138dda625c9e2
- main d273b9be56a63566d9a2f684760cdd34ed0b7da2

## Engineering/provenance/safety gates unchanged

- SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; TOC/index metadata is not technical body evidence.
- IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC timing/settings TBD.
- SPRSP61C Figure 6-45 preconditions remain separate evidence.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- AMC1300/AMC1311 grounding and reference gates unchanged; never short GND_FIELD_AFE_TBD to AGND or SHUNT_x_N at IC.
- CTRL-02 GND expected count 13.
- Preserve malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- L1/L2 repository/source evidence is distinct from L3/L4 host evidence. L3 rendering and L4 touch remain NOT VERIFIED.

## Terminal closeout

This Session 123 record is the final branch write. Immediately verify its returned commit SHA against the live branch ref. Then query exact-final-HEAD Push and pull_request workflows once each, combined status separately, and inspect Jobs once per surfaced run. No polling. Record exact outcomes in a PR #3 comment; do not write to the branch after CI inspection.
