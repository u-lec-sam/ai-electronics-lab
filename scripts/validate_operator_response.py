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
BODY_DECLARATION = re.compile(
    r"\{@body\b[\s\S]*?\bconst\s+([A-Za-z_]\w*)\s*="
)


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
    declarations = set(BODY_DECLARATION.findall(source))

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
    return sorted(set(errors))


def self_test() -> int:
    valid = """{@body const nextPrompt = "continue";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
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
    }
    if validate_response(valid):
        print("FAIL: valid fixture rejected", file=sys.stderr)
        return 1
    for name, source in invalid_cases.items():
        if not validate_response(source):
            print(f"FAIL: invalid fixture accepted: {name}", file=sys.stderr)
            return 1
    print(f"PASS: valid fixture accepted; {len(invalid_cases)} invalid fixtures rejected")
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
