#!/usr/bin/env python3
"""Disposable Tree-sitter proof; deliberately not imported by the production validator."""
from __future__ import annotations
from importlib.metadata import version
import time
from tree_sitter import Language, Parser
import tree_sitter
import tree_sitter_javascript
from scripts import validate_operator_response as validator

EXPECTED_BINDING = "0.27.0"
EXPECTED_GRAMMAR = "0.25.0"
PARSE_TIMEOUT_MICROS = 500_000

class PrototypeError(RuntimeError):
    """The prototype cannot establish a complete, trustworthy JavaScript parse."""

def _extract_body(source: str) -> tuple[str, int]:
    """Extract exactly one unambiguous top-level DIL {@body} JavaScript payload."""
    fenced, unclosed_fence = validator._mask_fenced_code(source)
    if unclosed_fence:
        raise PrototypeError("unclosed Markdown fence")
    _, count, spans = validator._body_declarations(fenced)
    if count != 1 or len(spans) != 1:
        raise PrototypeError(f"expected one top-level {{@body}}; found {count}")
    _, ambiguous_inline = validator._mask_inline_code(fenced, spans)
    if ambiguous_inline:
        raise PrototypeError("ambiguous Markdown inline-code boundary")
    start, end = spans[0]
    if end <= start + len(validator.BODY_START) or fenced[end - 1] != "}":
        raise PrototypeError("ambiguous or incomplete {@body} extraction")
    body_start = start + len(validator.BODY_START)
    return fenced[body_start:end - 1], body_start

def _byte_to_codepoint_map(source: str) -> dict[int, int]:
    """Map valid UTF-8 byte boundaries to Python code-point indices."""
    mapping = {0: 0}
    byte_offset = 0
    for char_index, char in enumerate(source):
        byte_offset += len(char.encode("utf-8"))
        mapping[byte_offset] = char_index + 1
    if byte_offset != len(source.encode("utf-8")):
        raise PrototypeError("UTF-8 offset map does not cover the encoded source")
    return mapping

def _parse_regex_spans(body: str, timeout_micros: int = PARSE_TIMEOUT_MICROS) -> list[tuple[int, int]]:
    """Return regex-literal Python-string spans; reject every incomplete parse."""
    if version("tree-sitter") != EXPECTED_BINDING:
        raise PrototypeError("unexpected tree-sitter binding version")
    if version("tree-sitter-javascript") != EXPECTED_GRAMMAR:
        raise PrototypeError("unexpected tree-sitter-javascript grammar version")
    try:
        language = Language(tree_sitter_javascript.language())
        parser = Parser(language)
        encoded = body.encode("utf-8")
        deadline = time.monotonic() + timeout_micros / 1_000_000
        timed_out = False

        def read_source(byte_offset: int, _position: object) -> bytes:
            return encoded[byte_offset:]

        def should_cancel(_byte_offset: int, _has_error: bool) -> bool:
            nonlocal timed_out
            if time.monotonic() >= deadline:
                timed_out = True
                return True
            return False

        tree = parser.parse(
            read_source,
            encoding="utf8",
            progress_callback=should_cancel,
        )
    except Exception as exc:
        if "timed_out" in locals() and timed_out:
            raise PrototypeError("JavaScript parse timed out") from exc
        raise PrototypeError(f"parser unavailable or ABI-incompatible: {exc}") from exc
    if timed_out:
        raise PrototypeError("JavaScript parse timed out")
    if tree is None:
        raise PrototypeError("parser returned no syntax tree")
    root = tree.root_node
    if root.has_error:
        raise PrototypeError("JavaScript parse contains ERROR or missing syntax")
    stack = [root]
    byte_spans: list[tuple[int, int]] = []
    while stack:
        node = stack.pop()
        if node.type == "ERROR" or node.is_missing:
            raise PrototypeError("JavaScript parse contains ERROR or missing node")
        if node.type == "regex":
            byte_spans.append((node.start_byte, node.end_byte))
        stack.extend(reversed(node.children))
    byte_map = _byte_to_codepoint_map(body)
    char_spans = []
    for start_byte, end_byte in byte_spans:
        if start_byte not in byte_map or end_byte not in byte_map:
            raise PrototypeError("parser range splits a UTF-8 code point")
        start_char, end_char = byte_map[start_byte], byte_map[end_byte]
        if not (0 <= start_char < end_char <= len(body)):
            raise PrototypeError("parser returned an invalid source range")
        char_spans.append((start_char, end_char))
    return sorted(char_spans)

def mask_regex_literals(source: str) -> tuple[str, list[tuple[int, int]]]:
    """Blank only parser-confirmed regex nodes while preserving all source offsets."""
    body, body_start = _extract_body(source)
    spans = _parse_regex_spans(body)
    output = list(source)
    for start, end in spans:
        for index in range(body_start + start, body_start + end):
            if source[index] not in "\r\n":
                output[index] = " "
    masked = "".join(output)
    if len(masked) != len(source):
        raise PrototypeError("mask changed Python source length")
    if [i for i, c in enumerate(masked) if c in "\r\n"] != [
        i for i, c in enumerate(source) if c in "\r\n"
    ]:
        raise PrototypeError("mask changed CR/LF positions")
    return masked, [(body_start + start, body_start + end) for start, end in spans]

def runtime_report() -> str:
    language = Language(tree_sitter_javascript.language())
    return (
        f"Python Tree-sitter binding={version('tree-sitter')} "
        f"grammar={version('tree-sitter-javascript')} "
        f"runtime_language_max_abi={tree_sitter.LANGUAGE_VERSION} "
        f"grammar_abi={language.abi_version}"
    )

if __name__ == "__main__":
    print(runtime_report())
