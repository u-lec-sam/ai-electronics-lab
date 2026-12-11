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
