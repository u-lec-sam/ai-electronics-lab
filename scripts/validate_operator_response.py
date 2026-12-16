#!/usr/bin/env python3
"""Validate the two interactive continuation controls in a captured DIL response.

This checks authored response source, not the ChatGPT host renderer or click delivery.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys


BUTTON_START = re.compile(r"<button\b")
ACTION = {
    "Run next task": re.compile(
        r"GenUI\.issueNewTurn\(\s*([A-Za-z_]\w*)\s*\)"
    ),
    "Copy for new chat": re.compile(
        r"GenUI\.copy\(\s*([A-Za-z_]\w*)\s*\)"
    ),
}
BODY_START = "{@body"
CONST_DECLARATION = re.compile(r"\bconst\s+([A-Za-z_]\w*)\s*=")


def _backtick_run(source: str, index: int) -> int:
    """Return the length of an unescaped Markdown backtick run at index."""
    tick = chr(96)
    if index >= len(source) or source[index] != tick:
        return 0
    slashes = 0
    cursor = index - 1
    while cursor >= 0 and source[cursor] == "\\":
        slashes += 1
        cursor -= 1
    if slashes % 2:
        return 0
    end = index
    while end < len(source) and source[end] == tick:
        end += 1
    return end - index


def _matching_backtick_end(source: str, start: int, run_length: int) -> int | None:
    """Find the next exact-length Markdown code-span closing run."""
    tick = chr(96)
    cursor = start + run_length
    while cursor < len(source):
        run = _backtick_run(source, cursor)
        if run:
            if run == run_length:
                return cursor + run
            cursor += run
        else:
            cursor += 1
    return None


def _scan_body_directive(
    source: str, start: int
) -> tuple[int | None, set[str]]:
    """Return the end offset and const names for one bounded {@body} directive."""
    index = start + len(BODY_START)
    body_start = index
    depth = 1
    quote = None
    escaped = False
    line_comment = False
    block_comment = False
    while index < len(source) and depth:
        char = source[index]
        nxt = source[index + 1] if index + 1 < len(source) else ""
        if line_comment:
            if char == "\n":
                line_comment = False
        elif block_comment:
            if char == "*" and nxt == "/":
                block_comment = False
                index += 1
        elif quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
        elif char == "/" and nxt == "/":
            line_comment = True
            index += 1
        elif char == "/" and nxt == "*":
            block_comment = True
            index += 1
        elif char in ('"', "'") or ord(char) == 96:
            quote = char
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
        index += 1
    if depth:
        return None, set()
    return index, set(CONST_DECLARATION.findall(source[body_start:index - 1]))


def _body_declarations(source: str) -> tuple[set[str], int, list[tuple[int, int]]]:
    """Collect const names and source spans for individual DIL @body directives.

    Markdown inline-code spans outside a body are skipped. If an inline span
    appears to close inside a candidate body but the body extends beyond that
    delimiter, retain the body span so the later masking pass can reject the
    crossing as ambiguous. This avoids swallowing a JavaScript template tick.
    """
    declarations = set()
    body_spans = []
    body_count = 0
    cursor = 0
    while cursor < len(source):
        run = _backtick_run(source, cursor)
        if run:
            code_end = _matching_backtick_end(source, cursor, run)
            if code_end is not None:
                candidate = source.find(BODY_START, cursor + run, code_end)
                if candidate >= 0:
                    candidate_end, candidate_declarations = _scan_body_directive(
                        source, candidate
                    )
                    if candidate_end is not None and candidate_end > code_end:
                        body_count += 1
                        declarations.update(candidate_declarations)
                        body_spans.append((candidate, candidate_end))
                        cursor = candidate_end
                        continue
                cursor = code_end
                continue
            cursor += run
            continue
        if not source.startswith(BODY_START, cursor):
            cursor += 1
            continue
        body_count += 1
        body_end, found_declarations = _scan_body_directive(source, cursor)
        if body_end is None:
            body_spans.append((cursor, len(source)))
            break
        declarations.update(found_declarations)
        body_spans.append((cursor, body_end))
        cursor = body_end
    return declarations, body_count, body_spans


def _mask_inline_code(
    source: str, body_spans: list[tuple[int, int]]
) -> tuple[str, bool]:
    """Blank Markdown inline-code spans outside @body while preserving offsets.

    A code span whose closing delimiter would cross a @body boundary is left
    untouched and reported ambiguous rather than masking JavaScript template text.
    """
    output = list(source)
    ambiguous = False
    cursor = 0
    span_index = 0
    while cursor < len(source):
        while span_index < len(body_spans) and cursor >= body_spans[span_index][1]:
            span_index += 1
        if span_index < len(body_spans):
            body_start, body_end = body_spans[span_index]
            if body_start <= cursor < body_end:
                cursor = body_end
                continue
        run = _backtick_run(source, cursor)
        if not run:
            cursor += 1
            continue
        code_end = _matching_backtick_end(source, cursor, run)
        if code_end is None:
            cursor += run
            continue
        crossing = any(
            cursor < body_start < code_end or cursor < body_end < code_end
            for body_start, body_end in body_spans
        )
        if crossing:
            ambiguous = True
            cursor += run
            continue
        for index in range(cursor, code_end):
            if source[index] not in "\r\n":
                output[index] = " "
        cursor = code_end
    return "".join(output), ambiguous



def _mask_body_literals(
    source: str, body_spans: list[tuple[int, int]]
) -> tuple[str, bool]:
    """Blank bounded JS strings/comments inside @body while preserving offsets.

    Template literals are treated as opaque through their next unescaped backtick.
    If interpolation appears to contain another template boundary, fail closed:
    this scanner does not parse nested template interpolation or JavaScript regexes.
    """
    output = list(source)
    ambiguous = False

    def blank(start: int, end: int) -> None:
        for offset in range(start, end):
            if source[offset] not in "\r\n":
                output[offset] = " "

    def unescaped_ticks(start: int, end: int) -> int:
        count = 0
        cursor = start
        while cursor < end:
            if source[cursor] == chr(96):
                slashes = 0
                back = cursor - 1
                while back >= start and source[back] == "\\":
                    slashes += 1
                    back -= 1
                if slashes % 2 == 0:
                    count += 1
            cursor += 1
        return count

    for body_start, body_end in body_spans:
        cursor = body_start + len(BODY_START)
        limit = max(cursor, body_end - 1)
        while cursor < limit:
            char = source[cursor]
            nxt = source[cursor + 1] if cursor + 1 < limit else ""
            if char == "/" and nxt == "/":
                end = source.find("\n", cursor, limit)
                if end < 0:
                    end = limit
                blank(cursor, end)
                cursor = end
                continue
            if char == "/" and nxt == "*":
                end_marker = source.find("*/", cursor + 2, limit)
                if end_marker < 0:
                    blank(cursor, limit)
                    ambiguous = True
                    break
                end = end_marker + 2
                blank(cursor, end)
                cursor = end
                continue
            if char not in ("'", '"', chr(96)):
                cursor += 1
                continue

            quote = char
            literal_start = cursor
            cursor += 1
            escaped = False
            interpolation = False
            closed = False
            while cursor < limit:
                current = source[cursor]
                following = source[cursor + 1] if cursor + 1 < limit else ""
                if escaped:
                    escaped = False
                elif current == "\\":
                    escaped = True
                elif quote == chr(96) and current == "$" and following == "{":
                    interpolation = True
                elif current == quote:
                    closed = True
                    if quote == chr(96) and interpolation:
                        # More than the outer close suggests a nested template
                        # or another ambiguous template boundary in this body.
                        if unescaped_ticks(cursor + 1, limit) > 1:
                            ambiguous = True
                    cursor += 1
                    break
                cursor += 1
            blank(literal_start, cursor)
            if not closed:
                ambiguous = True
                break
    return "".join(output), ambiguous

def _button_spans(source: str) -> list[tuple[int, int, str]]:
    """Return source offsets and text for each button block."""
    spans = []
    cursor = 0
    while True:
        match = BUTTON_START.search(source, cursor)
        if match is None:
            break
        end = source.find("</button>", match.end())
        if end < 0:
            spans.append((match.start(), len(source), source[match.start():]))
            break
        end += len("</button>")
        spans.append((match.start(), end, source[match.start():end]))
        cursor = end
    return spans


def _button_blocks(source: str) -> list[str]:
    """Return button blocks by pairing each opening token with its closing tag."""
    return [block for _, _, block in _button_spans(source)]


def _mask_fenced_code(source: str) -> tuple[str, bool]:
    """Blank Markdown fenced code blocks while preserving line breaks and offsets."""
    output = []
    fence_char = None
    fence_length = 0
    for line in source.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(\`{3,}|~{3,})", line)
        if fence_char is None and marker:
            fence_char = marker.group(1)[0]
            fence_length = len(marker.group(1))
            output.append(re.sub(r"[^\r\n]", " ", line))
            continue
        if fence_char is not None:
            closing = re.match(
                r"^ {0,3}(" + re.escape(fence_char) + r"{" + str(fence_length) + r",})[ \t]*(?:\r?\n)?$",
                line,
            )
            output.append(re.sub(r"[^\r\n]", " ", line))
            if closing:
                fence_char = None
                fence_length = 0
            continue
        output.append(line)
    return "".join(output), fence_char is not None


def validate_response(source: str) -> list[str]:
    """Return contract violations; an empty list means the source passes."""
    source, unclosed_fence = _mask_fenced_code(source)
    errors = []
    if unclosed_fence:
        errors.append("response contains an unclosed Markdown fenced code block")
    declarations, body_count, body_spans = _body_declarations(source)
    source, ambiguous_inline = _mask_inline_code(source, body_spans)
    if ambiguous_inline:
        errors.append("Markdown inline-code delimiter crosses a {@body} boundary; source is ambiguous")
    source, ambiguous_body_literals = _mask_body_literals(source, body_spans)
    if ambiguous_body_literals:
        errors.append("JavaScript string/comment boundary inside {@body} is ambiguous; source is not validated")
    spans = _button_spans(source)
    blocks = [block for _, _, block in spans]
    if body_count != 1:
        errors.append(
            f"expected exactly one top-level {{@body}} directive for the canonical prompt; found {body_count}"
        )

    for label, action_pattern in ACTION.items():
        matching = [block for block in blocks if label in block]
        if len(matching) != 1:
            errors.append(
                f"expected exactly one <button> containing {label!r}; found {len(matching)}"
            )
            continue
        action_match = action_pattern.search(matching[0])
        if action_match is None:
            errors.append(f"{label!r} button is missing its required host action")
            continue
        label_index = matching[0].find(label)
        if action_match.start() > label_index:
            errors.append(f"{label!r} host action must be on its button, not in its label text")
        prompt_variable = action_match.group(1)
        if prompt_variable not in declarations:
            errors.append(
                f"{label!r} action uses {prompt_variable!r}, not declared in a top-level {{@body}}"
            )
        other_label = (
            "Copy for new chat" if label == "Run next task" else "Run next task"
        )
        other_matches = [block for block in blocks if other_label in block]
        if len(other_matches) == 1:
            other_match = ACTION[other_label].search(other_matches[0])
            if other_match and other_match.group(1) != prompt_variable:
                errors.append(
                    "Run next task and Copy for new chat must use the same canonical prompt variable"
                )
    run_spans = [span for span in spans if "Run next task" in span[2]]
    copy_spans = [span for span in spans if "Copy for new chat" in span[2]]
    if len(run_spans) == 1 and len(copy_spans) == 1:
        run_start, run_end, _ = run_spans[0]
        copy_start, copy_end, _ = copy_spans[0]
        if run_start >= copy_start:
            errors.append("Run next task must appear before Copy for new chat")
        elif source[run_end:copy_start].strip():
            errors.append("Run next task and Copy for new chat must be adjacent with no intervening content")

    improvement_markers = ("개선 필요:", "개선 효과:", "영향 범위:")
    marker_positions = [source.find(marker) for marker in improvement_markers]
    marker_count = sum(source.count(marker) for marker in improvement_markers)
    improvement_spans = [span for span in spans if "개선하기" in span[2]]
    improvement_blocks = [block for _, _, block in improvement_spans]
    if marker_count or improvement_blocks:
        if any(source.count(marker) != 1 for marker in improvement_markers):
            errors.append("an improvement action requires each improvement marker exactly once")
        if len(improvement_blocks) != 1:
            errors.append(f"an improvement proposal requires exactly one 개선하기 button; found {len(improvement_blocks)}")
        else:
            action_match = re.search(r"GenUI\.issueNewTurn\(\s*([A-Za-z_]\w*)\s*\)", improvement_blocks[0])
            if action_match is None:
                errors.append("개선하기 button is missing its GenUI.issueNewTurn(prompt) host action")
            else:
                if action_match.start() > improvement_blocks[0].find("개선하기"):
                    errors.append("개선하기 host action must be on its button, not in its label text")
                if action_match.group(1) not in declarations:
                    errors.append("개선하기 action prompt must be declared in the same top-level {@body}")
            if len(copy_spans) == 1:
                copy_end = copy_spans[0][1]
                if any(position < copy_end for position in marker_positions):
                    errors.append("improvement explanations must follow the adjacent continuation controls")
                if any(position >= improvement_spans[0][0] for position in marker_positions):
                    errors.append("all improvement explanations must precede the 개선하기 button")
    final_span = improvement_spans[0] if len(improvement_spans) == 1 else (
        copy_spans[0] if len(copy_spans) == 1 else None
    )
    if final_span is not None:
        trailing = source[final_span[1]:]
        trailing = re.sub(r"</[A-Za-z][A-Za-z0-9_-]*\s*>", "", trailing)
        trailing = re.sub(r"</\s*>", "", trailing)
        if trailing.strip():
            errors.append("continuation controls must be the final response content (apart from closing layout tags)")
    return sorted(set(errors))


def self_test() -> int:
    valid = """{@body const nextPrompt = "continue";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
"""
    valid_with_improvement = """{@body const nextPrompt = "continue"; const improvementPrompt = "improve only the stated gap";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
개선 필요: improvement contract coverage
개선 효과: missing action is detected before sending
영향 범위: response validator and repository tests
<button onClick={() => GenUI.issueNewTurn(improvementPrompt)}>개선하기</button>
"""
    invalid_cases = {
        "missing copy control": valid.replace(
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>', ""
        ),
        "wrong host action": valid.replace(
            "GenUI.copy(nextPrompt)", "GenUI.openUrl(nextPrompt)"
        ),
        "different prompt variable": valid.replace(
            "GenUI.copy(nextPrompt)", "GenUI.copy(otherPrompt)"
        ),
        "undeclared prompt": valid.replace(
            '{@body const nextPrompt = "continue";}', ""
        ),
        "duplicate run control": valid + (
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>'
        ),
        "prompt declared only in a different body": (
            '{@body const unrelated = "first";}\n'
            '{@body const nextPrompt = "second";}\n'
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>'
        ),
        "controls reversed": (
            '{@body const nextPrompt = "continue";}\n'
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>'
        ),
        "controls separated by content": valid.replace(
            "</button>\n<button onClick={() => GenUI.copy",
            "</button>\nintervening text\n<button onClick={() => GenUI.copy",
        ),
        "trailing content after copy": valid + "trailing prose\n",
        "improvement explanation without button": valid_with_improvement.replace(
            '<button onClick={() => GenUI.issueNewTurn(improvementPrompt)}>개선하기</button>', ""
        ),
        "improvement button without explanation": valid_with_improvement.replace(
            "개선 필요:", "요청:", 1
        ),
        "undeclared improvement prompt": valid_with_improvement.replace(
            ' const improvementPrompt = "improve only the stated gap";', ""
        ),
        "wrong improvement action": valid_with_improvement.replace(
            "GenUI.issueNewTurn(improvementPrompt)", "GenUI.copy(improvementPrompt)"
        ),
    }
    if validate_response(valid):
        print("FAIL: valid fixture rejected", file=sys.stderr)
        return 1
    if validate_response(valid_with_improvement):
        print("FAIL: valid improvement fixture rejected", file=sys.stderr)
        return 1
    for name, source in invalid_cases.items():
        if not validate_response(source):
            print(f"FAIL: invalid fixture accepted: {name}", file=sys.stderr)
            return 1
    print(f"PASS: 2 valid fixtures accepted; {len(invalid_cases)} invalid fixtures rejected")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "response",
        nargs="?",
        help="captured DIL response file; use '-' to read standard input",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run deterministic valid/invalid validator fixtures",
    )
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.response:
        parser.error("provide a response file, '-' for stdin, or --self-test")
    source = sys.stdin.read() if args.response == "-" else Path(args.response).read_text(
        encoding="utf-8"
    )
    errors = validate_response(source)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: both interactive continuation controls satisfy the source contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
