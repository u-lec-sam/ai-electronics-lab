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
