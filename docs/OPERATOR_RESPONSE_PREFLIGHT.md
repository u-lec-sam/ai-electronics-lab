# 실질 응답 버튼 사전 검증 계약

## 목적

실질적인 AI Electronics Lab 응답 끝에 다음 두 컨트롤이 실제 대화형 요소로 작성되었는지 확인한다.

- **Run next task** — `GenUI.issueNewTurn(canonicalPrompt)` 호출
- **Copy for new chat** — `GenUI.copy(canonicalPrompt)` 호출

두 컨트롤은 반드시 동일한 canonical prompt 변수를 사용한다. 개선 제안이 있을 때는 `개선 필요:`, `개선 효과:`, `영향 범위:`를 각각 한 번 표시하고, 같은 최상위 `{@body}`에서 선언한 개선 전용 prompt 변수에 연결된 `개선하기` 버튼을 반드시 제공한다. 개선 설명만 있고 버튼이 없거나, 버튼만 있고 세 설명이 없거나, action/prompt가 누락되면 실패다. 단순 라벨, Markdown 링크, 설명 문장, 복사 가능한 코드 블록은 버튼을 대체하지 않는다.

## 응답 작성 규칙

1. 응답 최상위에서 `{@body const nextPrompt = ...}`로 하나의 canonical prompt를 정의한다.
2. 두 개의 독립된 `<button>`을 렌더링한다.
3. Run 버튼의 onClick은 `GenUI.issueNewTurn(nextPrompt)`를 직접 호출한다.
4. Copy 버튼의 onClick은 `GenUI.copy(nextPrompt)`를 직접 호출한다.
5. Run 버튼을 Copy 버튼보다 먼저 작성하고, 두 버튼 사이에는 공백/줄바꿈 외의 내용이나 컨트롤을 두지 않는다.
6. Copy 버튼은 개선 제안이 없을 때 응답의 마지막 콘텐츠여야 한다. 개선 제안이 있으면 세 설명과 개선하기 버튼이 그 아래에 오며, 개선하기 버튼 뒤에는 레이아웃 닫기 태그 외의 콘텐츠를 두지 않는다.
7. 두 버튼의 표시 라벨은 정확히 `Run next task`, `Copy for new chat`으로 한다.
8. 두 이어가기 버튼은 항상 함께 제공한다. 개선 제안이 실제로 있을 때만 세 설명(`개선 필요:`, `개선 효과:`, `영향 범위:`)과 `GenUI.issueNewTurn(improvementPrompt)`에 연결된 `개선하기` 버튼을 추가한다. 개선 설명과 버튼은 선택 사항이지만, 둘 중 하나만 제시하는 것은 금지한다.

## 기계 검증

검증기: `scripts/validate_operator_response.py`

캡처한 응답 DIL 원문을 파일로 저장한 뒤 실행한다.

```sh
python scripts/validate_operator_response.py path/to/response.dil
```

표준 입력도 지원한다.

```sh
cat path/to/response.dil | python scripts/validate_operator_response.py -
```

검증기는 다음을 거부한다.

- 두 이어가기 버튼 중 하나가 없거나 중복됨
- 개선 설명이 제시됐지만 `개선하기` 버튼이 없거나, 개선 버튼이 있지만 세 가지 개선 설명이 모두 없음
- `개선하기` action이 없거나 최상위 `{@body}`에서 선언되지 않은 prompt 변수를 사용함
- 버튼 라벨만 있고 해당 Host action이 없음
- Run과 Copy가 서로 다른 prompt 변수를 사용함
- Run이 Copy보다 뒤에 있거나, 두 버튼 사이에 설명/다른 콘텐츠가 있음
- 마지막 컨트롤 뒤에 일반 텍스트나 다른 콘텐츠가 남아 있음
- 개선 설명이 이어가기 버튼보다 앞서거나 개선하기 버튼 뒤에 콘텐츠가 남아 있음
- prompt 변수가 여러 `{@body}` 블록이 존재하거나, prompt 변수가 버튼 action과 무관한 다른 블록에만 선언됨
- prompt 변수가 어떤 `{@body}` 블록에도 선언되지 않음

검증기 자체는 개선 제안이 없는 정상 fixture와 개선 버튼이 포함된 정상 fixture를 모두 검사한다. 또한 누락·잘못된 동작·prompt 불일치·미선언·중복·다른 `{@body}` 블록 선언, 버튼 순서 역전, 버튼 사이 콘텐츠, 버튼 뒤 잔여 콘텐츠 및 개선 버튼의 누락·설명 누락·미선언 prompt·잘못된 action을 포함한 부정 fixture를 실행한다.

```sh
python scripts/validate_operator_response.py --self-test
```

이 self-test는 scaffold CI에서 실행되며 기존 repository contract unittest에서도 검사한다.

## 검증 경계 — 중요한 한계

이 검증기는 **캡처한 DIL 응답 원문**을 검사한다. GitHub Actions는 ChatGPT 호스트 UI의 렌더 트리, 모바일 hit target, 터치 이벤트 또는 호스트 action telemetry에 접근하지 못한다. 따라서 CI가 실제 렌더링이나 모바일 클릭 성공을 보증할 수는 없다.

증거 단계를 다음과 같이 구분하고, 상세 절차는 [HOST_UI_INTERACTION_EVIDENCE.md](HOST_UI_INTERACTION_EVIDENCE.md)에 기록한다.

- **L1 — Repository/CI PASS:** 저장소 검증기와 회귀 fixture의 실행 결과만 증명한다.
- **L2 — Response-source PASS:** 캡처한 특정 응답 원문이 source validator를 통과했음을 증명한다.
- **L3 — Host visual check:** 실제 ChatGPT 클라이언트의 사용자 제공 스크린샷이 해당 응답의 버튼 렌더링을 보여준다.
- **L4 — Host interaction check:** 실제 클라이언트의 사용자 제공 화면 녹화 또는 전후 증거가 탭과 기대한 결과를 보여준다.

L1/L2를 L3/L4로 보고하지 않는다. 화면에 보이는 버튼만으로 클릭 성공을 주장하지 않는다. Android 앱과 모바일 브라우저는 서로 다른 클라이언트이므로 각각 별도 증거가 필요하다.

실제 기기 화면·터치 입력은 사용자가 제공한 증거가 있어야 검증할 수 있다. 증거가 없으면 Host rendering/interaction은 **NOT VERIFIED**로 보고한다.

## 보안 및 부작용

- 검증기는 응답 원문을 실행하지 않는다.
- 네트워크, 자격 증명, 외부 서비스, 사용자 로컬 장치에 접근하지 않는다.
- 버튼 action은 실제 사용자 클릭 시에만 호출한다.
- prompt 내용의 공학적 정확성이나 안전성을 검증하지 않는다. 이는 기존 프로젝트 검토·CI·안전 게이트의 책임이다.


## Academy 수식 구분자 정적 회귀 검사

- evals/test_academy_math_delimiters.py는 ADC Academy 15A/15B/15C의 `\(...\)` 및 `\[...\]` 구분자를 CI에서 검사한다.
- fenced code block과 한 줄 inline-code span 안의 토큰은 수식 구분자로 취급하지 않는다. 중첩/고아/미종료 구분자와 닫히지 않은 fenced block은 실패다.
- 이 검사는 Markdown 원문의 구분자 구조만 확인한다. 수식의 수학적 동등성, MathJax/KaTeX 렌더링, ChatGPT 호스트 UI 표시 또는 터치 동작을 증명하지 않는다.
- 실행은 기존 scaffold의 unittest discovery에 포함되며, 결과는 L1 정적 소스 검사로만 보고한다.


## Markdown code-example exclusion regression — 2026-12-11

- The response validator blanks fenced Markdown code blocks before looking for `{@body}` declarations, button elements, actions, improvement markers or terminal placement. A code sample cannot satisfy the actual-response control contract or create a false duplicate.
- An unclosed fenced code block is itself a source-validation failure.
- Regression tests: `evals/test_operator_response_validator.py` (fenced-code-only controls rejected; fenced decoys ignored beside real controls; declarations inside code fences do not authorize real buttons; unterminated fences rejected).
- This remains static source validation. Inline-code parsing, complete DIL parsing, ChatGPT host rendering and mobile touch delivery are not claimed.

## Markdown 인라인 코드와 {@body} 경계

검증기는 fenced code를 먼저 마스킹한 뒤, 최상위 {@body} 지시문을 문자열/템플릿 리터럴/이스케이프/주석의 제한적 lexical scan으로 구분한다. 그 다음 {@body} 구간 밖의 Markdown 인라인 코드 스팬만 마스킹한다.

- 백틱 delimiter 길이가 같은 경우에만 닫는 구분자로 인정한다. 더 긴 delimiter 안의 짧은 백틱은 내부 텍스트다.
- 이스케이프된 백틱은 인라인 코드 시작으로 취급하지 않는다.
- {@body} 내부의 JavaScript 문자열과 템플릿 리터럴은 변경하지 않는다. 템플릿 리터럴 안의 중괄호와 escaped backtick을 포함한 회귀 테스트가 이를 확인한다.
- 인라인 코드 마스킹은 원본과 동일한 문자 길이를 유지하고 CR/LF 문자를 보존한다. 따라서 버튼 위치 및 원본 source offset이 이동하지 않는다.
- {@body}처럼 보이는 토큰이 인라인 코드 스팬 안에 있으면 예제 텍스트로 취급하고, 실제 body opener로 인정하지 않는다.

이 로직은 캡처 응답의 제한된 source preflight다. 완전한 CommonMark, JavaScript 또는 DIL 파서가 아니며, ChatGPT 호스트 렌더링이나 모바일 터치 전달을 검증하지 않는다. 복잡한 중첩 템플릿 표현식 등 지원 범위를 벗어난 문법은 정식 파서 검증으로 간주하지 않는다.
### 추가 경계: 인라인 delimiter가 실제 {@body} 내부 템플릿 tick와 만나는 경우

인라인 backtick이 {@body} 시작보다 앞에 열리고, 같은 길이의 닫는 후보가 실제 JavaScript template literal 내부에 나타날 수 있다. 이 경우 body opener부터 닫는 brace까지 제한된 body scanner로 확인한다. 후보 body가 Markdown delimiter의 닫힘 후보보다 뒤에서 끝나면, inline span이 body 경계를 가로지르는 모호한 입력으로 판정하고 응답 검증을 실패시킨다. 해당 body span은 마스킹하지 않으므로 template literal과 원본 offset은 보존된다. 반대로 후보 body 전체가 inline span 안에서 끝나면 inline 예제 텍스트로 건너뛴다.

이 경계 검사는 모호한 입력을 조용히 허용하지 않는 fail-closed 규칙이다. 일반적인 완전 파서 대체가 아니다.

## Fixture ordering for terminal-control enforcement — 2026-12-11

Positive fixtures that include fenced or inline-code decoys must place those examples before the real continuation controls. The validator intentionally rejects non-layout content after the Copy control; a fixture that places illustrative prose after the live controls is invalid even when its code span is correctly masked. Keep decoy-exclusion assertions and terminal-placement assertions simultaneously meaningful by ordering examples first and the canonical live controls last.


## JavaScript literal decoys inside {@body} — 2026-12-11

The button scan now uses an offset-preserving masked copy of the source for the contents of each detected {@body} span. Single-quoted strings, double-quoted strings, template-literal text, line comments and block comments are blanked in that scan copy before looking for DIL <button> tokens, while the original source remains the basis for body declaration discovery. Real response buttons outside {@body} remain visible to the button scanner.

- Regression coverage demonstrates that a button-shaped Copy example inside a single-quoted JavaScript string previously duplicated the real Copy control and caused a false rejection.
- A button-shaped Run example inside a template literal is also excluded from button discovery.
- The mask preserves total source length and CR/LF positions, and leaves the real controls' source offsets unchanged.
- If a template literal appears to contain a nested template boundary inside interpolation, the bounded scan reports ambiguity and fails closed instead of claiming to parse nested JavaScript template interpolation.
- This is not a JavaScript parser. Regex literals are not tokenized; button-like text inside a regex literal remains outside the supported guarantee. Do not claim arbitrary template interpolation, regex-literal grammar, CommonMark completeness, DIL parsing, host rendering, or mobile touch verification.
- The source is not executed. Masking affects only a disposable scan copy; it does not alter the response or the collected source offsets.


## Regex-literal boundary — 2026-12-11

A minimal JavaScript regex-literal example such as `/<button>Copy for new chat<\\/button>/` inside `{@body}` remains visible to the bounded button scanner. The current validator can therefore count that regex source as a button-shaped token and reject an otherwise valid response. A regression test records this known limitation explicitly.

No regex-literal masking was added. Distinguishing JavaScript regex literals from division operators requires lexical context (including expression-start rules, comments, strings, templates, and nested expressions) that this bounded scanner does not parse. A heuristic slash masker could silently hide actual DIL controls or mis-handle division/comment boundaries. Keep regex-literal content outside the supported guarantee until a parser-backed, offset-preserving strategy and positive/negative fixtures establish a safe boundary.

This test intentionally demonstrates the unsupported case; it is not a passing validation case. Do not claim JavaScript regex support.

## Parser-backed JavaScript boundary assessment — 2026-12-11

- The current validator remains standard-library-only; scaffold CI uses Python 3.12 and has no dependency-install step.
- Tree-sitter plus the official JavaScript grammar is the leading prototype candidate because it provides context-aware JavaScript lexing and syntax-tree source ranges. It is not yet adopted: exact package pins, Python 3.12/Linux wheel compatibility, DIL-body parse compatibility, error-recovery behavior and byte-offset conversion have not been tested in this repository.
- Tree-sitter node offsets are UTF-8 byte offsets; the validator uses Python string indices. A byte-to-codepoint mapping and CRLF/Unicode offset-preservation tests are mandatory.
- Parse only extracted JavaScript inside {@body}; never claim to parse DIL or Markdown. Any parser ERROR/missing node, timeout, unsupported syntax or extraction ambiguity must fail closed. No heuristic slash masking and no fallback to partial parser output.
- Keep the regex-literal false-positive limitation active until a pinned parser prototype passes positive regex, negative division, escaped slash/character-class, comment adjacency, real-control non-masking, malformed-source and Unicode/CRLF tests plus exact-SHA Push and PR CI.
- Full assessment: `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`.


## Session 126 — isolated parser proof status

The disposable Tree-sitter proof uses exact hash-pinned Python 3.12/Linux wheels, but does not change the production validator. The pair is MIT-licensed and ABI-compatible by published metadata/source declarations; PyPI reports no provenance attestations for either distribution. Treat that missing provenance as a supply-chain blocker to adoption. The isolated workflow tests parser-confirmed regex-node spans, UTF-8 byte-to-codepoint conversion, CRLF preservation, malformed/timeout fail-closed behavior and real controls around regex-bearing bodies. Keep the documented regex-literal false-positive limitation until exact-SHA Push/PR CI and broader extraction fixtures pass. No slash heuristic or partial-tree fallback.


## Session 127 — isolated parser test dependency boundary

The prototype test module participates in generic `evals/test_*.py` discovery, but Tree-sitter wheels are intentionally installed only in the isolated parser workflow. It must import safely without those packages and skip its parser-specific test class when unavailable. The dedicated workflow installs exact hash-pinned wheels and executes the full class.

The pinned 0.27.0 timeout path uses `parse(progress_callback=...)` with a read-callable source; passing `timeout_micros` to Parser is rejected, and parsing a bytes buffer ignores progress callbacks. Use a UTF-8 byte reader and monotonic deadline callback. Timeout/cancellation rejects closed. No production validator integration.

## Session 172 — recurrence prevention / mandatory emission gate

The Session 172 recurrence confirms that repository source validation does not itself compel the assistant to emit the controls. This is a response-authoring failure, not a missing button-validator feature. Therefore the authoring sequence is mandatory for every substantive project response:

1. Write the canonical next-task prompt first and declare it in one top-level §{@body}§ as §nextPrompt§.
2. Write the concise work-status line immediately before the controls.
3. Emit these two real controls, in this exact order, with no prose or other control between them:
   - §<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>§
   - §<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>§
4. Confirm both actions reference the same §nextPrompt§, both controls are present exactly once, and the pair is the final response content (apart from closing layout tags).
5. If an improvement proposal is included, append all three improvement explanations and the separate §개선하기§ action after the pair; never provide only half of that improvement contract.
6. Do not send a substantive response that only describes, promises, or links to the controls. Re-author it until the actual elements and actions are present.
7. Run the source validator on the exact captured response source when available. The repository's self-test is not a substitute for checking the current response.

The validator's L1/L2 scope and the L3/L4 host evidence boundary remain unchanged. Lack of client evidence means rendering/touch are NOT VERIFIED; it does not waive the mandatory source-emission requirement.
