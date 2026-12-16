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


## Session 133 — PyPI attestations, source build path and language-pack compatibility review (2026-12-14)

### PyPI 1.8.1 publisher attestations: seven-file inventory

PyPI's release page currently labels `tree-sitter-language-pack==1.8.1` as **Full provenance**, with PyPI Publish attestations on all seven files. For each file, PyPI states that the attestation was signed by GitHub Actions and verified by PyPI on 2026-05-15. The page exposes a distinct Sigstore transparency-log index for each artifact. The publisher identity is consistent across all seven: GitHub Actions; repository `github.com/kreuzberg-dev/tree-sitter-language-pack`; source commit `33602ce7d17edd24cc00a1a9fe7129a61138f8ef`; workflow `.github/workflows/publish.yaml`; run `25909892594`.

| PyPI release file | SHA-256 | Sigstore log index |
|---|---|---:|
| `tree_sitter_language_pack-1.8.1.tar.gz` | `800f8a92a2238e1b3abcc25cc86fd3a1b1d3392263c49266640c1b079a8e625e` | 1546988521 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-win_arm64.whl` | `018d0a60eeb8de1aa79ac5ed1cba42643d93d4da140c77640ac1576b541e68b9` | 1546988599 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-win_amd64.whl` | `572a8c0b1528bd150366399f04deb9e8c8d30c5b5a3ee7dabca898c4eab22a9a` | 1546988609 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-manylinux_2_34_x86_64.whl` | `79c5a3ce9a912dfddd08147cc14c91f7baa152ca18d39591eb3db8471e42400d` | 1546988574 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-manylinux_2_34_aarch64.whl` | `fa15da867ca257353fa4a709fb6c10f2fcc4b8c0899f27b883872c2feeaac61e` | 1546988553 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-macosx_11_0_arm64.whl` | `a5c378bf1b920fa2470a668a7bf20b2e99a9288641bf6a04c5cfb8051fe91ea1` | 1546988539 |
| `tree_sitter_language_pack-1.8.1-cp310-abi3-macosx_10_12_x86_64.whl` | `b0e3cd56dc359dbd623cc90df09494be4de1605628e53f92b981cd78a7de1a81` | 1546988562 |

Evidence: https://pypi.org/project/tree-sitter-language-pack/1.8.1/ (release-file and per-file provenance sections); PyPI Integrity API contract: https://docs.pypi.org/api/integrity/ ; PyPI attestation verification guidance: https://docs.pypi.org/attestations/consuming-attestations/ .

**Verification boundary:** PyPI itself reports all seven publisher attestations as verified and exposes seven distinct transparency-log indices. The browser retrieval path in this review could not fetch the raw PyPI Integrity API JSON or Sigstore/Rekor entry bodies, so an independent local cryptographic verification of the signatures, inclusion proofs and subject digests was **not completed**. Do not report this as independently cryptographically re-verified. The seven SHA-256 values and log indices above are transcribed from the PyPI release page. A later authorized verification must retrieve each exact per-file Integrity API response and verify the bundle/signature, Rekor inclusion proof, publisher identity and subject digest using the documented PyPI attestation verifier.

### Source identity, release tag and publishing workflow

- GitHub source repository now resolves as `xberg-io/tree-sitter-language-pack`; PyPI's historical Trusted Publisher identity remains `kreuzberg-dev/tree-sitter-language-pack`.
- Annotated tag object `16fa5807150883644e36656fe04949c46c465907` is `v1.8.1`, targets exact commit `33602ce7d17edd24cc00a1a9fe7129a61138f8ef`, and GitHub reports the tag signature as valid. GitHub also reports the target commit signature as verified.
- GitHub Actions run `25909892594` is workflow_dispatch, head SHA `33602ce7d17edd24cc00a1a9fe7129a61138f8ef`, workflow `.github/workflows/publish.yaml`, conclusion success. PyPI identifies the same workflow/run/source commit for every artifact.
- The Python publish job has `id-token: write`, a `pypi` environment, and calls `pypa/gh-action-pypi-publish@release/v1`. PyPI records Trusted Publishing = Yes and uploader `twine/6.1.0 CPython/3.13.12`.
- The workflow does **not** contain a SLSA Build Provenance generation step or an `attest-build-provenance` action. It uses mutable action references such as `actions/checkout@v6`, `actions/download-artifact@v8`, `actions/upload-artifact@v7`, `kreuzberg-dev/actions/setup-rust@v1`, `astral-sh/setup-uv@v7`, and `pypa/gh-action-pypi-publish@release/v1`. Build commands include `npm install -g tree-sitter-cli`, `pip install maturin`, and `maturin build --release` without exact tool hashes in this workflow.
- The wheel build matrix downloads generated parser sources and builds the Rust extension with maturin. The publish workflow's successful PyPI Publish attestation therefore provides publisher-to-file identity, not a complete immutable build-material/toolchain statement. PyPI's documentation distinguishes PyPI Publish attestations from SLSA attestations: https://docs.pypi.org/using-pypi/package-security/provenance/ .

### Source-only API, ABI, grammar and runtime behavior review

- At commit `33602ce7d17edd24cc00a1a9fe7129a61138f8ef`, Python package metadata is Python >=3.10 and `tree-sitter>=0.25.2`; the Python binding uses maturin and abi3-py310. The package exports `get_language(name)`, whose wrapper casts the Rust result to `tree_sitter.Language`. The Rust extension creates a `PyCapsule` named `tree_sitter.Language` from a raw Tree-sitter language pointer.
- The same source workspace pins its Rust `tree-sitter` crate to `0.26` (Cargo workspace dependency), while the current AEL prototype uses Python binding `tree-sitter==0.27.0`. The declared Python lower bound is not proof that the Rust 0.26 language pointer and Python 0.27 parser/binding are ABI-compatible. No package was imported or executed; `Parser(language)`, capsule lifetime, ABI and parser behavior remain untested.
- **New blocking runtime behavior:** the package's build script says that when `TSLP_LANGUAGES` is unset, no grammars are compiled statically and they are downloaded at runtime through the `download` feature. The Python wheel build job in `publish.yaml` does not set `TSLP_LANGUAGES`. The Python crate enables the `download` feature by default; `get_language` first checks the registry and then calls `DownloadManager.ensure_languages` if the grammar is absent. Therefore the published default wheel is not established as offline/self-contained; a first `get_language("javascript")` may download a parser bundle from the package's GitHub Releases and write it to a cache. This is incompatible with the current no-runtime-download/offline prototype boundary unless a separately built static-only artifact and network-denied test prove otherwise.
- `sources/language_definitions.json` pins JavaScript to upstream `tree-sitter/tree-sitter-javascript` revision `58404d8cf191d69f2674a8fd507bd5776f46cb11` (branch field `master`; extensions js/jsx/mjs/cjs). This differs from the currently pinned `tree-sitter-javascript==0.25.0` source tag commit `44c892e0be055ac465d5eeddae6d3e194424e7de`. Grammar node-kind and byte-range equivalence is not established.
- The package's top-level license is MIT. The exact vendored JavaScript grammar source revision also contains an MIT LICENSE. This is a positive narrow finding only; it does not complete the license audit for the full multi-language bundle and its transitive materials.
- The package advertises a 305-language bundle at this source commit, increasing the code and dependency surface compared with the single-grammar prototype.

### Updated candidate decision

**Do not adopt tree-sitter-language-pack 1.8.1 as-is.** Its publisher attestations are a meaningful improvement over the two currently pinned PyPI releases, but independent Rekor/Integrity API cryptographic verification remains outstanding; it lacks a SLSA build-material predicate; its default wheel has an implicit runtime grammar-download path; it uses a different JavaScript grammar revision; and its Rust Tree-sitter 0.26 / Python Tree-sitter 0.27 interop has not been proven. It is not a drop-in replacement and has not been installed, downloaded, built, tested, or integrated.

A future separately approved compatibility spike would first need an offline/static build plan, then prove: (1) no runtime network or cache mutation with networking disabled; (2) exact `tree_sitter.Language` capsule and `Parser` interoperability across the selected Rust/Python versions; (3) grammar ABI and node-kind equivalence or explicit fixture updates; (4) regex-node byte spans, Unicode/CRLF offsets and malformed-input fail-closed behavior; (5) bounded parser timeout/cancellation; (6) the entire existing isolated prototype corpus; and (7) complete license/material inventory. None of those tests ran in this session.

### Newer releases

As of 2026-12-14, PyPI lists `tree-sitter-language-pack 2.2.0` (released 2026-12-12) as latest and marks it No provenance; the observed 1.25.x, 1.29.x and 2.x releases in the bounded release-page review also show No provenance. The 1.8.1 attestation must never be transferred to any other version. Latest PyPI page: https://pypi.org/project/tree-sitter-language-pack/ .

### Session 133 disposition

- Existing `tree-sitter==0.27.0` + `tree-sitter-javascript==0.25.0` pair remains unchanged and isolated; both PyPI releases still report no provenance.
- No package installation, artifact download, source build, dependency edit, validator/test change, production integration or corpus expansion.
- Next work should refine the no-charge source-build/SLSA assurance specification for the pinned pair, including immutable source materials, pinned toolchains/actions, network-isolated reproducible builds, signed provenance and independent verification. Specification only; do not execute a build or install.


## Session 134 — pinned-pair source-build assurance specification (2026-12-14)

The detailed source-build and SLSA assurance design is now maintained in [`docs/PARSER_SOURCE_BUILD_ASSURANCE.md`](PARSER_SOURCE_BUILD_ASSURANCE.md). It records immutable source/tag/tree identities, recursive submodule lock, source file hashes, build backend and flags, ABI boundaries, upstream workflow references, action SHA resolutions, network-isolated dual-build proposal, wheel/RECORD/SBOM checks, in-toto/SLSA v1 predicate requirements, independent Sigstore/Rekor verification and explicit blockers.

Key source-only discoveries: the signed Python binding v0.27.0 commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2` embeds core submodule `3fb7be49145acfb07e33b61ed5689e2b6771b2e9` (Tree-sitter core v0.27.2), which GitHub reports unsigned. The JavaScript v0.25.0 tag resolves to signed commit `44c892e0be055ac465d5eeddae6d3e194424e7de`; generated parser ABI is 15 and core API accepts 13–15. Upstream setuptools/build/toolchain versions are not fully pinned; upstream publishing workflows contain mutable action/reusable-workflow refs and no demonstrated SLSA build provenance. The core source bundle includes Unicode/ICU and other third-party notices beyond the top-level MIT declarations.

Decision remains SPECIFICATION ONLY: no installation, executable download, source archive creation, compilation, dependency change, production validator/test change, integration or corpus expansion. Core submodule signature, complete license inventory, exact toolchain/image, reproducibility, SBOM, attestation and independent verification remain unresolved.


## Session 135 — independent peer review of pinned-pair source-build assurance

- Re-fetched the live work branch and the complete Session 134 assurance specification before review. Reviewed immutable upstream text at py-tree-sitter v0.27.0 commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`, core submodule `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, JavaScript grammar v0.25.0 commit `44c892e0be055ac465d5eeddae6d3e194424e7de`, reusable workflow commit `dca539e07998ac429e185349d3dd194d2c7418d3`, and CLI setup-action commit `faab9a23fa6195da0f1cf868219cc1e89f238d3d`. This was GitHub text/source inspection only.
- Corrected a PEP 440 error: grammar extra `tree-sitter~=0.24` is approximately `>=0.24, ==0.*`, so it admits 0.27.0. It is optional and does not establish compatibility either way.
- Added the CPython ABI distinction: py-tree-sitter 0.27.0 requires Python >=3.11 and builds a CPython-minor-specific extension; grammar 0.25.0 uses `Py_LIMITED_API=0x030A0000` / `cp310-abi3` for GIL-enabled CPython. Its setup code disables limited API for `Py_GIL_DISABLED` but unconditionally overrides CPython wheel tags to cp310-abi3; current cibuildwheel config selects `cp310-*`, so custom free-threaded builds require a separate tag/ABI audit. Tree-sitter language ABI 15 is distinct from CPython ABI.
- Found an important upstream workflow gap: grammar publish uses `generate: true`; reusable PyPI workflow invokes setup-action CLI then `tree-sitter generate` before source/wheel builds. The CLI action defaults `tree-sitter-ref: latest` and `rust-toolchain: stable`, dynamically resolves the latest release and downloads the CLI binary. Thus the committed parser.c blob alone is not the full upstream PyPI build input. Internal bounded build should compile the locked generated parser without regeneration, or separately lock and verify CLI/toolchain/binary and regenerated outputs.
- Corrected attestation interpretation: grammar top-level publish workflow permissions include `id-token: write` and `attestations: write`, but the PyPI reusable workflow does not invoke `actions/attest-build-provenance` for wheels. The separate GitHub release reusable workflow attests only `*.wasm` and the generated source tarball. The PyPI job uses an API token; the reusable PyPI source build also upgrades pip/build/setuptools/wheel unpinned and marks sdist build `continue-on-error: true`.
- Corrected SLSA Provenance v1 schema wording: `builder.id` identifies the trusted platform boundary, not a workflow run; workflow/config identity belongs in build type/configuration and dependency/parameter evidence. There is no `metadata.completeness` field. Wheel files are subjects; SBOM/logs/reports are digest-bearing byproducts; source bundle and image are dependencies. Container `--network=none` does not by itself establish Build L3 isolation or unforgeable control-plane provenance. Two separate GitHub runner executions are not independent trust domains.
- Expanded license notice findings from the core Unicode LICENSE: Unicode/ICU, IBM ICU legacy terms, Chinese/Japanese, Lao and Burmese dictionary data, public-domain TZ database, and Google/V8 double-conversion BSD notices. The musl license file also lists TRE/BSD, Android/Bionic/BSD and Arm contributions, but the WASM subtree is not a listed Python extension compile input. Full file-to-license mapping remains incomplete.
- Wheel RECORD verification now explicitly treats the RECORD self-row and optional detached RECORD signatures separately. SLSA/in-toto links added. No package, executable, wheel or source archive downloaded; no build/install/test/dependency change, production validator/test edit, integration or corpus expansion.
- Decision remains SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED. Core submodule unsigned status, complete license mapping, locked toolchain, builder isolation, reproducibility, SBOM, provenance and independent signature/transparency verification remain blockers.


## Session 136 — independent wheel/SLSA/build-material peer review

- Starting live HEAD refreshed as 0c57a18ee48d53a536b538fe491633140ad90ba6; main d273b9be56a63566d9a2f684760cdd34ed0b7da2; all 11 branch refs re-read. Session 135 record (including terminal closeout) and next-task prompt read from live branch. PR #3/#4 remain Open/Draft/Unmerged.
- Inspected current PyPA wheel specification and approved SLSA v1.2 Build requirements. Wheel spec: minimum .dist-info files METADATA/WHEEL/RECORD; every ordinary file except RECORD and deprecated RECORD.jws/RECORD.p7s must have SHA-256-or-stronger hash; MD5/SHA-1 forbidden; signature files are not listed in RECORD; PEP 639 licenses and PEP 770 SBOM directory semantics apply. PEP 815 deprecates RECORD.jws/p7s (Jan 2026), so builders must not generate them; only legacy verification compatibility remains.
- Strengthened wheel acceptance criteria: validate expanded WHEEL tags vs filename, native Root-Is-Purelib=false, byte-size/hash CSV semantics, exact archive-to-RECORD set, unique member names and safe path policy. Explicitly distinguish defensive path/duplicate/symlink policies from normative wheel requirements; directory entries need not have RECORD rows.
- Corrected provenance placement and semantics: SBOM embedded under .dist-info/sboms becomes a wheel member and must be in RECORD before final digest; external SBOM/logs/RECORD/license/dual-build reports are runDetails.byproducts. Only independently released artifacts become separate subjects. Current internal complete resolved-dependency lock is stricter than SLSA L2 normative requirements.
- Important SLSA v1.2 nuance: L2 authentic provenance is control-plane generated from platform data and hosted; resolvedDependencies may be tenant-generated and completeness is best effort. L3 requires unforgeability, protected signing secrets, platform-verified provenance fields, fully enumerated externalParameters and isolation across concurrent/subsequent builds, caches and remote services. SLSA explicitly distinguishes L3 isolation from hermetic/no-network execution; --network=none is additional policy, not sufficient proof.
- Important C-core build-closure discovery: py-tree-sitter setup.py names core lib.c, but that file textually includes 13 core C implementation files (alloc, get_changed_ranges, language, lexer, node, parser, point, query, stack, subtree, tree_cursor, tree, wasm_store). The material lock must include all transitive source/header files, not just lib.c. Grammar setup compiles binding.c/parser.c/optional scanner.c; Build.run copies six query files into the wheel; src/tree_sitter/*.h are material. These packaged queries and source/header dependencies are material. Under no-regeneration, grammar.js/CLI/Rust/Node are not direct build execution dependencies; immutable source tree identity remains recorded.
- Refined dependency roles: build frontend build plus pyproject_hooks/packaging, setuptools, grammar's wheel backend package and their transitive closures are build-step inputs. pip is only an image/wheelhouse provisioning tool if not invoked in builder; auditwheel/patchelf only if repair; SBOM/attestation tools are separate post-build evidence tools unless they mutate wheel.
- Compiler dependency output and exact sysroot/header closure remain unobserved because compilation is prohibited. No source archive, wheel, executable or package downloaded; no install/build/test/dependency change/production validator/test modification/integration/corpus expansion. No charge.
- Specification remains **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED**. No SLSA level claimed. All electrical gates, NO-CHARGE / NO STACK / NO POWER and host/mobile NOT VERIFIED boundaries remain unchanged.


## Session 137 — exact source-tree, package inventory, licensing and Provenance v1 review

- Re-read pinned GitHub trees and setup/manifests for py-tree-sitter commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`, core gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, and JavaScript grammar commit `44c892e0be055ac465d5eeddae6d3e194424e7de`. No archives, packages, wheels or executables were downloaded.
- Precise source/license correction: py-tree-sitter MANIFEST.in grafts core `lib/src` and public headers, but its prune path `lib/src/wasm` does not match the pinned `lib/src/wasm-stdlib` directory. Thus the source sdist includes the WASM stdlib subtree and its musl license notice even though default setup flags do not define `TREE_SITTER_WASM_STDLIB`. The Unicode notice is in the same source graft and applies to ICU-derived Unicode helper headers in the candidate compile closure. The notice text mentions dictionary/time-zone/Google components, but matching dictionary/time-zone payload files were not found in the pinned core lib/src tree; do not claim those data sets ship. Core root `LICENSE` and `lib/LICENSE` are not explicitly included by the current MANIFEST.in directives and need explicit source/wheel notice handling.
- Setuptools PEP 639 SPDX license metadata support begins at 77.0.0. The binding declares only a legacy MIT classifier with setuptools>=43; grammar declares legacy `license.text = "MIT"` with setuptools>=62.4.0. No version is pinned and neither source explicitly declares modern SPDX `project.license` plus `project.license-files`. Actual wheel License-Expression/License-File and nested notice contents are therefore unverified and cannot be inferred without a built wheel.
- Binding wheel selection is explicit: `tree_sitter`, `include_package_data=False`, `py.typed` and `*.pyi`, plus the compiled extension. Grammar finds the Python package, copies six root queries via custom Build.run; queries has no __init__.py, so its package_data mapping alone does not prove inclusion. EggInfo explicitly adds queries and source headers to the sdist. Actual wheel archive contents remain unverified.
- Reconciled SLSA Provenance v1: Statement envelope and required predicate fields, exact predicateType, externalParameters vs resolvedDependencies, optional internalParameters/metadata/byproducts, builder identity and best-effort resolvedDependencies completeness even at L3. AEL complete lock remains stricter internal policy. No predicate was generated.
- Go/no-go: source/doc review GO; compiler closure HOLD; license/PEP639 NO-GO; wheel member/metadata verification HOLD; build/reproducibility/SBOM/attestation NO-GO. Overall **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED**, no SLSA level claimed. No build/install/test/dependency edits/production validator/test changes/integration/corpus expansion. NO-CHARGE.


## Session 138 — independent source/package/license/SLSA peer review

- Re-read the live Session 137 record and next-task prompt; refreshed the branch, all 11 refs, main, PR #3/#4 and active document blobs before work. Reviewed exact pinned py-tree-sitter/core/grammar sources and the current PyPA, setuptools and SLSA/in-toto specifications. No archives, packages, wheels or executables downloaded.
- Core recursive tree scan found 11 license-named paths. Only lib/src/unicode/LICENSE and lib/src/wasm-stdlib/libc/LICENSE are under py-tree-sitter's current grafts. Core root LICENSE and lib/LICENSE share the same upstream blob but are separate omitted paths; the seven crates/*/LICENSE files are outside the source-manifest graft. Proposed (not applied) appending explicit include rules for the core root and lib MIT notices after the existing prune rule and listing all five relevant binding license paths under PEP 639 project.license-files.
- Setuptools v84.2.1 source shows default license discovery uses root-level patterns LICEN[CS]E*, COPYING*, NOTICE*, AUTHORS*; nested core notices are not found by those patterns. PEP 639 support begins at 77.0.0. The pinned binding/grammar floors remain >=43 and >=62.4.0. PEP 639 requires listed files in every distribution archive and corresponding License-File metadata. Static project.license should be set only if the SPDX expression is the same across all archives. Since the binding sdist includes more vendored source than the wheel and file-level applicability is incomplete, do not declare MIT-only expression; leave unset/dynamic until reviewed. If a valid SPDX string is later added, remove the binding's legacy License classifier.
- Setuptools v84.2.1 build_py source confirms package data is enumerated only for discovered packages; the grammar's tree_sitter_javascript.queries key is not matched because find_packages discovers only tree_sitter_javascript and root queries/ lacks __init__.py. The custom Build.run copy into build_lib before standard subcommands is the source-visible wheel inclusion mechanism. EggInfo separately adds queries to the sdist. This is source-path proof only; actual wheel ZIP members remain unverified. Fresh build directory and exact six-query ZIP inventory required in any future authorized build.
- Cross-checked in-toto Statement v1 and SLSA Provenance v1. Generic Statement predicate is optional; SLSA Build L1 requires buildDefinition/runDetails and required nested buildType/externalParameters/builder/builder.id. Subject digest is required. ResolvedDependencies/internalParameters/metadata/byproducts/builder.version/builderDependencies are optional predicate fields; L3 externalParameters complete, resolvedDependencies completeness best effort. AEL complete material lock remains a stricter internal policy. Corrected subjects vs byproducts: standalone SBOM is subject only if intended output; auxiliary evidence generated in same invocation is byproduct; separately generated evidence needs its own attestation; embedded PEP 770 SBOM is a wheel member.
- Updated assurance spec, parser assessment, project state, recursive-improvement notes and dashboard. No build/install/test/dependency edits/production validator/test changes/integration/corpus expansion. No charge. Decision remains specification only, not executed/not approved; no SLSA level claimed.
