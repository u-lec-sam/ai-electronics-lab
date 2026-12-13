# JavaScript parser assessment for response preflight

Date: 2026-12-11 (Asia/Seoul)
Status: **candidate identified; implementation not approved or tested**

## Decision summary

Tree-sitter with its official JavaScript grammar is the strongest candidate found for a parser-backed lexical boundary. It is a real JavaScript grammar, uses context-aware lexing, returns a syntax tree with source ranges, and has official Python bindings. It is not yet safe to adopt in the validator: no dependency pair has been pinned and exercised in this repository, no DIL-body compatibility corpus has been run, and no exact-SHA CI has tested an integration. Keep the current explicit regex-literal limitation. Do not add slash heuristics.

## Candidate comparison

| Candidate | Regex-vs-division | Source ranges | CI/dependency cost | Assessment |
|---|---|---|---|---|
| Tree-sitter + tree-sitter-javascript | Parser-backed, context-aware lexing; JavaScript grammar targets current ECMAScript with JSX extensions | Concrete syntax tree byte offsets; convert UTF-8 byte offsets to Python string indices explicitly | Two pinned Python distributions (runtime binding + grammar); public PyPI install, no paid service; adds native wheel/ABI and version-pair maintenance | **Prototype candidate** |
| Esprima | Full parser can produce regex literal AST nodes; Python package is an older implementation and its docs describe regex handling delegated to host JS RegExp | AST locations/ranges need option and code-unit/character conversion review | Separate dependency; older ECMAScript support and host-runtime behavior are maintenance concerns | Do not select without proving current syntax coverage and exact offset semantics |
| Node/V8 alone | V8 can parse JS but standard Node APIs do not expose a public token stream/AST range API for regex masking | No supported public source-range interface for offset-preserving regex masking | Node is not currently an explicit scaffold dependency; adding Node tooling alone does not solve token extraction | Not sufficient by itself |

## Evidence reviewed

- The current scaffold job uses Python 3.12 and runs `python scripts/validate_operator_response.py --self-test`; it has no declared Python dependency-install step. The validator is currently standard-library-only.
- The official Tree-sitter project lists Python as an official binding and JavaScript as an upstream grammar. Its Python binding documents precompiled wheels and a parser API returning a syntax tree.
- The JavaScript grammar project describes itself as a close approximation of ECMAScript with JSX extensions and lists ECMAScript 2025 as its grammar reference. Its Python package metadata currently declares version 0.25.0 and Python >=3.10.
- Tree-sitter's documented lexing is context-aware: tokens are recognized according to parser context, which is the property missing from a slash heuristic.
- Tree-sitter Python node offsets are byte offsets. The validator uses Python string indices, so direct offset reuse would corrupt spans after non-ASCII characters unless an explicit UTF-8 byte-to-codepoint map is built and tested.
- ECMAScript itself defines multiple lexical goal symbols, including division and regular-expression goals. This confirms why a local slash heuristic is not a complete lexical classifier.

## Required prototype gates before adoption

1. Pin and review an exact compatible pair of `tree-sitter` and `tree-sitter-javascript`; record license, release provenance, wheel availability for Python 3.12/Linux, parser ABI compatibility and hashes/lock strategy.
2. Install only in the existing scaffold job, with no paid service and no new runtime service. Confirm public GitHub Actions usage remains within the repository's free-only policy. Do not rely on an unpinned latest package.
3. Parse only the JavaScript payload inside each detected top-level `{@body}`, not the whole DIL/Markdown response. Do not claim Tree-sitter parses DIL or Markdown.
4. Treat any parser ERROR node, missing node, timeout, unavailable package, unsupported grammar feature, or ambiguous body extraction as a fail-closed validation error. Never silently fall back to heuristic slash masking.
5. Collect regex-literal node byte spans from the parser tree; convert offsets through a tested UTF-8 byte-to-Python-index map; blank only those spans while preserving all CR/LF and source length. Keep current string/comment/template handling until equivalence is proven.
6. Preserve existing positive and negative tests. Add positive regex-literal fixtures in expression-start contexts (assignment, return, arrow body, conditional and after control-flow delimiters), division fixtures in expression-continuation contexts, slash/comment adjacency, escaped slash and character-class cases, and decoy button-shaped strings inside regexes.
7. Add adversarial cases where real top-level DIL controls appear before and after regex literals. Prove no live control can be masked by a false regex node. Include Unicode before/inside/after a regex and CRLF source-offset checks.
8. Test malformed JavaScript and parser recovery. Any ERROR/missing node must reject rather than produce a partially trusted mask.
9. Run the full existing self-test and repository unit tests on the candidate, then exact-SHA Push and PR CI. Do not claim success before both exact-SHA workflows complete.

## Adoption boundary

A successful prototype would establish only a JavaScript lexical/syntax boundary for the extracted `{@body}` payload under the pinned grammar. It would not establish complete DIL, Markdown, ChatGPT host rendering, click delivery, or mobile touch correctness. L3 rendering and L4 mobile touch remain NOT VERIFIED without client evidence.

## Sources

- Tree-sitter overview and official language bindings: https://github.com/tree-sitter/tree-sitter
- Tree-sitter Python bindings and wheel/API documentation: https://github.com/tree-sitter/py-tree-sitter
- Tree-sitter JavaScript grammar and ECMAScript scope: https://github.com/tree-sitter/tree-sitter-javascript
- JavaScript grammar Python package metadata: https://github.com/tree-sitter/tree-sitter-javascript/blob/master/pyproject.toml
- Tree-sitter context-aware lexing: https://tree-sitter.github.io/tree-sitter/creating-parsers/3-writing-the-grammar.html
- Python Tree-sitter parser API: https://tree-sitter.github.io/py-tree-sitter/classes/tree_sitter.Parser.html
- ECMAScript lexical goals: https://tc39.es/ecma262/#sec-ecmascript-language-lexical-grammar
- Esprima regex-literal handling notes: https://docs.esprima.org/en/latest/lexical-analysis.html


## Session 126 — pinned isolated prototype (2026-12-13)

### Dependency and provenance review

- Prototype-only exact pair: `tree-sitter==0.27.0` and `tree-sitter-javascript==0.25.0`.
- Runtime wheel: CPython 3.12 / manylinux2014 x86_64; SHA-256 `646e716cc256497e76a86b7651e2aa32c01c15b8e2ff703fa19d2fb952f0a368`.
- Grammar wheel: CPython abi3 / manylinux x86_64; SHA-256 `9dc04ba91fc8583344e57c1f1ed5b2c97ecaaf47480011b92fbeab8dda96db75`.
- Runtime source tag v0.27.0 resolves to commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`; grammar v0.25.0 is a verified signed tag resolving to commit `44c892e0be055ac465d5eeddae6d3e194424e7de`. Grammar `src/parser.c` declares ABI 15; py-tree-sitter 0.27.0 supports ABI 13–15.
- Both packages declare MIT. PyPI reports no provenance attestations for either distribution. Wheel hashes provide integrity pinning but do not establish build provenance. This remains a supply-chain blocker to production adoption.
- Isolated proof installs only these hash-pinned wheels with `--only-binary=:all: --no-deps --require-hashes` in a separate Python 3.12 GitHub Actions workflow. It adds no paid service and does not alter the production scaffold dependency set.

### Prototype boundary and tests

- Added `scripts/prototype_tree_sitter_regex_boundary.py` and `evals/test_tree_sitter_regex_prototype.py`; production validator and its existing tests remain untouched.
- Extraction delegates to the current bounded top-level `{@body}` scanner and rejects missing/multiple bodies, unclosed fences and ambiguous inline-code boundaries.
- Only extracted JavaScript is parsed. Timeout/no tree, parser ERROR/missing nodes, import/version/ABI failures and UTF-8 range-boundary mismatches reject closed.
- Regex node byte ranges are converted through an explicit UTF-8 byte-boundary → Python code-point map. The disposable mask preserves source length and all CR/LF offsets.
- Added positive regex contexts, negative division contexts, escaped slash/character-class, adjacent comments, malformed JavaScript, timeout fail-closed, genuine live controls on either side of regex-bearing body, Unicode and CRLF cases.
- This prototype does not establish that the existing body extractor can safely delimit every possible regex containing braces or comment-like text; those cases remain a follow-up corpus gate.
- No production validator integration or dependency adoption. Keep the regex-literal false-positive limitation active until exact-SHA CI, broader real-response corpus, body-extraction boundary and provenance gates are satisfied.

### Evidence sources

- PyPI runtime release: https://pypi.org/project/tree-sitter/0.27.0/
- PyPI grammar release: https://pypi.org/project/tree-sitter-javascript/0.25.0/
- Runtime ABI/API: https://tree-sitter.github.io/py-tree-sitter/
- Grammar signed source tag: https://github.com/tree-sitter/tree-sitter-javascript/tree/v0.25.0
- Runtime source tag: https://github.com/tree-sitter/py-tree-sitter/tree/v0.27.0


## Session 127 — CI-discovered API and test-discovery defects (2026-12-14)

Exact SHA `64056cd2d616b730008867db0575bd974b7d3bfd` ran Push and pull_request CI. Both parser-prototype jobs failed: the prototype passed `timeout_micros` to the Parser constructor, but the installed 0.27.0 runtime rejects that keyword. The supported parse API exposes `progress_callback`; its implementation invokes the callback with current byte offset and error state only when parsing a read-callable source. Passing bytes ignores the callback. The prototype now uses a UTF-8 byte-offset reader plus monotonic deadline callback; cancellation is fail-closed. API: https://tree-sitter.github.io/py-tree-sitter/classes/tree_sitter.Parser.html ; implementation: https://github.com/tree-sitter/py-tree-sitter/blob/master/tree_sitter/binding/parser.c .

Generic scaffold unittest discovery also imported the prototype test module without the isolated wheels, causing `ModuleNotFoundError`. The module now skips its parser-specific test class only when either optional package is absent; the dedicated workflow installs both packages and runs the tests. Production validator remains unchanged.

The exact-SHA run logs show wheel installation, ABI report and all 16 existing response-validator tests passed. Eight parser tests failed on the invalid constructor keyword. The scaffold's observed failure was the parser test module import, not a separate repository-contract assertion. Fixes are limited to the isolated prototype and tests. Do not expand the corpus or integrate before exact-SHA CI confirms these corrections.


## Session 129 — parser-backed bounded-body corpus and provenance reassessment (2026-12-14)

### Exact-SHA CI gate before corpus expansion

- On code-bearing SHA 126eb50c98d2d457c2101f033612e2af02edab6e, isolated parser Push run 49177375794 and PR run 49177381032 both completed success. Each parser job completed wheel install, ABI report, existing validator regression suite and isolated parser/offset proof.
- The general electronics-lab-ci Push/PR runs on that code SHA were cancelled; do not describe the whole CI matrix as passing on that SHA.
- On documentation SHA 2ef28014801ab0e922b20411617e136bd908a40e, parser-prototype PR run 49177574305 succeeded; Push surfaced only the general electronics-lab-ci run 49177569247, which succeeded. PR electronics-lab-ci 49177574297 also succeeded. Combined status contexts were empty. Jobs for all surfaced runs were inspected once.
- Corpus expansion was therefore permitted by the specific parser-prototype Push+PR success on 126eb50...; this is not production-adoption approval.

### Bounded {@body} extraction experiment

- The prior prototype delegated DIL body-boundary discovery to the production validator's lightweight brace scanner. That scanner intentionally does not lex regular-expression literals; a } inside a regex character class could be mistaken for the DIL terminator, and comment-like sequences can be ambiguous.
- The isolated prototype now uses Tree-sitter to prove the closing boundary: candidate } positions are examined from the end of the bounded response body; the preceding JavaScript must parse completely, and including the candidate must produce a root-level ERROR node spanning that exact UTF-8 byte. Braces consumed by JS syntax, comments, regexes, template interpolation or JSX are not accepted as DIL terminators. Failure to prove a boundary rejects closed.
- The canonical positive response fixture is reused from evals/test_operator_response_validator.py::VALID_CONTROLS; tests add regex brace class /[}]/, quantifier /a{2,4}/, escaped comment-like regex text, nested template interpolation, JSX expressions/comments, and a negative case where a brace inside a line comment is not accepted as the missing DIL terminator.
- Changed only scripts/prototype_tree_sitter_regex_boundary.py and evals/test_tree_sitter_regex_prototype.py. Production validator, its tests, production dependency set and CI workflow remain unchanged. The new code is isolated and not integrated.

### Source-build and attestation alternative review

- At the verified py-tree-sitter v0.27.0 source commit 79cb0b8e43cf12a9cdbd6613956176d1695020a2, pyproject.toml uses setuptools >=43 without a build-tool upper bound. Its tagged PyPI workflow builds the sdist and wheels with cibuildwheel v4.3, uses GitHub-hosted runner labels and major-version Actions references, and publishes with pypa/gh-action-pypi-publish@release/v1. The source workflow does not, by itself, create a provenance attestation for each released artifact.
- At the verified tree-sitter-javascript v0.25.0 commit 44c892e0be055ac465d5eeddae6d3e194424e7de, pyproject.toml requires setuptools >=62.4.0 and wheel; setup.py compiles the Python binding with src/parser.c and optional src/scanner.c, C11 flags, and the CPython limited API/abi3 path when applicable. A controlled source build is technically feasible, but its output is not automatically bit-for-bit equivalent to PyPI wheels.
- A credible internal source-build path would need immutable source commit/tag verification, submodule identity, pinned build backend and wheel tooling, pinned compiler/toolchain and runner image, explicit build flags/target ABI, clean build isolation, artifact hashes, tests against the exact produced wheels, and signed build provenance/attestation. Reproducibility comparison against an independent rebuild would strengthen the evidence. None of that pipeline has been implemented or run here.
- The current PyPI release pages still report no provenance for the pinned runtime and grammar distributions. PyPI explains that missing provenance is not evidence of maliciousness, but means artifact origin cannot be cryptographically verified; its SLSA and PyPI Publish attestations bind distribution digests to publisher/build identity. An alternative release with verifiable attestations is preferable if one exists and its API/ABI can be proven equivalent.
- Decision: source build is a viable future investigation, not an immediate exception. Do not install from source into production, adopt the package, or weaken the supply-chain gate. Keep the parser workflow isolated, hash-pinned and no-charge.

### Exact code SHA and pending validation

- Parser prototype and tests commit: 89279022bf437ea22f13fef2d425db3b7337c6e7, parent 2ef28014801ab0e922b20411617e136bd908a40e; immediate live work-branch ref verification matched.
- Exact SHA Push run 49178530960 (parser-prototype) and 49178530954 (electronics-lab-ci) were queued/in progress when Jobs were inspected once. The parser job was in progress; the scaffold and several other general CI jobs were also in progress. Exact SHA pull_request lookup returned no runs; combined status contexts were empty. No polling. Do not claim the new extraction/corpus tests pass until the exact-SHA parser-prototype Push and PR both complete successfully.
- The new tests specifically prove only isolated prototype behavior. They do not prove complete DIL parsing, production validator correctness for regexes, ChatGPT host rendering, or mobile interaction.


## Session 130 — exact-SHA parser boundary CI confirmation (2026-12-14)

- Exact code SHA `89279022bf437ea22f13fef2d425db3b7337c6e7` now has parser-prototype Push run 49178530960 and PR run 49178534418 both completed success. The tree-sitter-prototype job on each run completed exact hash-pinned Linux wheel installation, parser/ABI report, existing response-validator regression suite and isolated parser/offset proof. The added bounded-body extraction/corpus tests are therefore confirmed on this code SHA.
- General electronics-lab-ci Push run 49178530954 and PR run 49178534447 on that same code SHA were cancelled. Do not describe the full CI matrix as green.
- Current documentation HEAD `60048b276514108716a1228d0bd945a965d353d7`: Push electronics-lab-ci run 49178782368 remained in_progress at its one Jobs inspection, with only resistive-zero-event-mna-compare still running and eight jobs successful. PR parser-prototype run 49178788048 succeeded; PR electronics-lab-ci run 49178788052 was still in_progress even though its nine jobs were completed successfully at the one inspection. Combined status contexts were empty. No polling.
- The code-SHA parser success validates only the isolated prototype and the tests executed by that job. It does not approve production integration or resolve PyPI provenance.
- Provenance decision unchanged: PyPI reports no attestations for the pinned distributions. Controlled internal source build requires pinned source/submodule, backend, compiler/toolchain, runner, ABI/flags, isolated build, output hashes, exact-wheel tests, signed internal provenance and ideally independent reproducibility. Not implemented or run. Keep production validator standard-library-only and package adoption blocked.
- Production validator, its tests, production dependencies and parser workflow remain unchanged by the Session 129 prototype commit.


## Session 130 terminal closeout — final SHA 351b0c77068c6e601a6b175ae0e71f767f63b639

- Code-bearing SHA 89279022bf437ea22f13fef2d425db3b7337c6e7 has parser-prototype Push 49178530960 and PR 49178534418 both success. Both jobs ran hash-pinned wheel install, ABI report, validator regression suite and isolated parser/offset proof successfully. General electronics-lab-ci Push 49178530954 and PR 49178534447 were cancelled.
- Final documentation SHA 351b0c77068c6e601a6b175ae0e71f767f63b639: Push electronics-lab-ci 49179240273 and PR electronics-lab-ci 49179244896 were in_progress at their single Jobs inspections; PR parser-prototype 49179244906 succeeded. Combined status contexts empty. No polling.
- No production integration or package adoption. PyPI provenance blocker remains; source-build alternative is not implemented. Production validator/dependencies unchanged.


## Session 131 provenance re-check — 2026-12-14

The exact pinned distributions remain `tree-sitter==0.27.0` and `tree-sitter-javascript==0.25.0`. PyPI's pages for both releases report no provenance for all release files. For the JavaScript grammar, PyPI additionally reports Trusted Publishing = No and a twine 6.1.0 upload. Upstream v0.27.0 and v0.25.0 source tags/commits are signed/verified on GitHub, but that does not cryptographically bind the PyPI distributions to those source commits or build environments. The upstream tree-sitter PyPI workflow's successful run likewise does not replace missing PyPI artifact attestations.

PyPI's PEP 740 Integrity API supports per-file provenance objects with SLSA Provenance and PyPI Publish attestations. No compatible attested release was identified in this bounded search. Do not interpret absence as proof of maliciousness; it is an unresolved origin-verification gap. A new release may be re-evaluated only after checking every intended artifact's PyPI provenance record and cryptographically verifying its signer, repository, workflow and subject digest.

**Adoption remains BLOCKED.** The isolated prototype's exact-SHA CI success is evidence for parser behavior only, not supply-chain provenance or production approval. No installation, version change, production dependency/validator/test change, or corpus expansion was performed.

### Proposed internal source-build gate (not implemented or executed)
1. Pin upstream repository, full signed tag and peeled commit; verify tag signature and record signer trust root.
2. Fetch source archive at the immutable commit; record SHA-256, submodules and all source materials.
3. Pin build backend and all build dependencies, compiler/linker, Rust/C toolchain, Python/ABI, target triple, flags and environment; use a digest-pinned build image and isolated ephemeral runner with no secrets.
4. Set deterministic build inputs (including timestamps) and record complete build logs and SBOM.
5. Build twice in independent clean environments; require byte-identical wheel hashes, or stop for a reviewed and explicitly justified normalization policy.
6. Run ABI, parser boundary and existing validator regression checks against the exact produced artifacts.
7. Produce and internally sign an in-toto/SLSA-style provenance statement binding materials, builder identity/image digest, workflow, parameters and artifact digests; verify the signature and subject hashes independently.
8. Keep the artifact quarantined until a separate engineering decision explicitly authorizes adoption.

This is only a candidate assurance design. No build, attestation, reproducibility claim or production adoption is authorized by this assessment.


## Session 132 — attested alternate candidate and exact source/build assessment (2026-12-14)

### Exact pair review
The pinned isolated prototype pair remains `tree-sitter==0.27.0` and `tree-sitter-javascript==0.25.0`; PyPI reports no provenance for all files in either release. The Python binding's tagged PyPI workflow builds sdist/wheels and publishes with an API-token password. The JavaScript grammar's tagged publish workflow requests OIDC/attestation permissions and calls a reusable PyPI publish workflow with a PyPI API token, but PyPI reports Trusted Publishing = No, twine 6.1.0, and no provenance for every release file. The observed PyPI file state is authoritative over workflow permission declarations.

The grammar package's optional `core` extra declares `tree-sitter~=0.24`, which is incompatible with the prototype's pinned 0.27 runtime if that extra is installed. The prototype installs the two exact packages with no extras. Its isolated CI success remains valid for the tested pair and workflow, but no production adoption is approved.

### Attested alternate candidate: tree-sitter-language-pack 1.8.1
PyPI release 1.8.1 (2026-05-15) reports Full provenance for all seven artifacts. The per-file details show PyPI Publish attestations signed by GitHub Actions and verified by PyPI. The Linux x86_64 wheel `tree_sitter_language_pack-1.8.1-cp310-abi3-manylinux_2_34_x86_64.whl` has SHA-256 `79c5a3ce9a912dfddd08147cc14c91f7baa152ca18d39591eb3db8471e42400d`. The displayed publisher identity is `github.com/kreuzberg-dev/tree-sitter-language-pack`, source commit `33602ce7d17edd24cc00a1a9fe7129a61138f8ef`, workflow `.github/workflows/publish.yaml`, run `25909892594`. The repository is now redirected to `xberg-io/tree-sitter-language-pack`; GitHub marks the exact source commit signature verified.

At that commit, Python package metadata declares Python >=3.10 and `tree-sitter>=0.25.2`. The Python API exports `get_language(name)`, which returns a standard `tree_sitter.Language`; source includes JavaScript parse smoke fixtures. Thus the candidate is plausibly compatible with the current 0.27 runtime at the declared lower-bound/API level, but this is not a runtime compatibility proof. Existing prototype code imports `tree_sitter_javascript`, checks that distribution's version and calls its `language()` function. An adapter to `tree_sitter_language_pack.get_language("javascript")` would require separate proof of ABI, node kinds, regex node ranges, UTF-8 offsets, bounded parser callbacks, and the complete current isolated corpus. No package was installed or executed.

Important limitation: the PyPI page shows PyPI Publish attestations; it does not show a SLSA Build Provenance attestation. A publisher attestation binds artifact digest to publisher/repository/workflow identity, but does not by itself provide the full build-material/toolchain predicate required for SLSA reproducibility. Newer language-pack releases surfaced in this bounded search (1.29.0 and 2.1.0) show no provenance; do not transfer 1.8.1 provenance to them.

**Decision:** keep the current exact pair isolated and production adoption blocked. Record language-pack 1.8.1 as a plausible attested alternate for further no-install source/API review only. It is not a direct drop-in and not approved for installation or use. Independently verify the attestation/transparency proof and all file digests before any future compatibility spike.

### Refined source-build and SLSA assurance design (proposal only)
- Lock immutable source URL, signed annotated tag, full commit, signer trust root, archive digest, submodule gitlinks, grammar source revision, generated parser/scanner sources, licenses and notices.
- Pin digest-addressed OCI build image, OS/libc, Python ABI, Rust toolchain/target, C/C++ compiler/linker, maturin/setuptools/hatchling/cibuildwheel, every transitive build dependency with hashes, exact flags/environment, and GitHub Actions/reusable workflows by immutable commit SHA.
- Build in an ephemeral unprivileged container with no secrets and no network after verified source/material acquisition. Preserve tool versions, commands and logs.
- Normalize SOURCE_DATE_EPOCH, locale/timezone, umask, paths, archive ordering, modes and compiler path remapping. Build twice from independent clean workspaces; require byte-identical wheels/sdists. Any non-identical result blocks pending a documented independent review; no silent normalization.
- Verify wheel RECORD, dependency metadata, native and grammar ABI, SBOM/license inventory, parser tests, malformed-input fail-closed behavior, Unicode/CRLF byte offsets and validator regressions against the exact output hashes.
- Generate in-toto/SLSA provenance binding all source materials, submodules, builder image, workflow identity/ref, parameters/toolchain and artifact digests. Sign keylessly through OIDC/Sigstore or an internal key; independently verify issuer, signer, repository, workflow, transparency entry, predicate and subject SHA-256. Treat PyPI Publish attestations as publisher identity evidence, not a substitute for a complete SLSA build predicate.
- Keep artifacts quarantined until separate provenance, reproducibility, license, ABI and compatibility review explicitly approves their use.

This is not implemented or executed. No installation, build, dependency change, production integration, validator/test modification or corpus expansion is authorized by this assessment.
