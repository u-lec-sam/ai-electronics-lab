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


def _body_declarations(source: str) -> tuple[set[str], int]:
    """Collect const names declared inside each individual DIL @body directive.

    Scan balanced braces while ignoring quoted strings and comments so a closing
    brace inside prompt text cannot join separate @body directives.
    """
    declarations = set()
    body_count = 0
    cursor = 0
    while True:
        start = source.find(BODY_START, cursor)
        if start < 0:
            break
        body_count += 1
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
        if depth == 0:
            declarations.update(CONST_DECLARATION.findall(source[body_start:index - 1]))
            cursor = index
        else:
            break
    return declarations, body_count


def _button_blocks(source: str) -> list[str]:
    """Return button blocks by pairing each opening token with its closing tag."""
    blocks = []
    cursor = 0
    while True:
        match = BUTTON_START.search(source, cursor)
        if match is None:
            break
        end = source.find("</button>", match.end())
        if end < 0:
            blocks.append(source[match.start():])
            break
        blocks.append(source[match.start():end + len("</button>")])
        cursor = end + len("</button>")
    return blocks


def validate_response(source: str) -> list[str]:
    """Return contract violations; an empty list means the source passes."""
    errors = []
    blocks = _button_blocks(source)
    declarations, body_count = _body_declarations(source)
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
    improvement_markers = ("개선 필요:", "개선 효과:", "영향 범위:")
    marker_count = sum(source.count(marker) for marker in improvement_markers)
    improvement_blocks = [block for block in blocks if "개선하기" in block]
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
        "improvement explanation without button": valid_with_improvement.replace(
            '<button onClick={() => GenUI.issueNewTurn(improvementPrompt)}>개선하기</button>', ""
        ),
        "improvement button without explanation": valid_with_improvement.replace(
            "개선 필요: improvement contract coverage\\n개선 효과: missing action is detected before sending\\n영향 범위: response validator and repository tests\\n", ""
        ),
        "undeclared improvement prompt": valid_with_improvement.replace(
            'const improvementPrompt = "improve only the stated gap"; ', ""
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
