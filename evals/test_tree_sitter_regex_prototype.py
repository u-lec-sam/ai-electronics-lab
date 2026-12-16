"""Disposable parser proof; production validator behavior remains unchanged."""
import unittest
from unittest import TestCase, main
from unittest.mock import patch
from evals.test_operator_response_validator import VALID_CONTROLS
try:
    from scripts import prototype_tree_sitter_regex_boundary as prototype
except ModuleNotFoundError as exc:
    if exc.name not in {"tree_sitter", "tree_sitter_javascript"}:
        raise
    prototype = None
from scripts import validate_operator_response as validator

@unittest.skipIf(
    prototype is None,
    "Tree-sitter wheels are installed only in the isolated parser-prototype workflow",
)
class TreeSitterRegexPrototypeTests(TestCase):
    def test_canonical_existing_controls_fixture_extracts_and_parses(self):
        body, _ = prototype._extract_body(VALID_CONTROLS)
        self.assertIn('const nextPrompt = "continue";', body)
        self.assertEqual([], prototype._parse_regex_spans(body))

    def test_regex_literals_in_expression_start_contexts(self):
        body = r"""
const assigned = /<button>Copy for new chat<\/button>/;
function returner() { return /foo[\/]bar/gi; }
const arrow = () => /x+/;
const conditional = ready ? /yes/ : /no/;
if (ready) { /after-control/.test(value); }
"""
        spans = prototype._parse_regex_spans(body)
        self.assertGreaterEqual(len(spans), 6)
        for start, end in spans:
            self.assertTrue(body[start:end].startswith("/"))
            self.assertGreater(end, start + 1)

    def test_division_contexts_are_not_regex_literals(self):
        body = """
const ratio = total / count;
const chained = a / b / c;
const parenthesized = (a + b) / c;
const remainder = numerator % denominator;
"""
        self.assertEqual([], prototype._parse_regex_spans(body))

    def test_escaped_slashes_and_character_classes(self):
        body = r"""
const escaped = /a\/b/;
const slashClass = /[\/]/;
const mixedClass = /[a-z\/]+/gi;
"""
        spans = prototype._parse_regex_spans(body)
        self.assertEqual(3, len(spans))
        self.assertEqual(
            [r"/a\/b/", r"/[\/]/", r"/[a-z\/]+/gi"],
            [body[start:end] for start, end in spans],
        )

    def test_comment_adjacency_and_division_after_regex(self):
        body = """
const pattern = /x/;/* adjacent block comment */ const ratio = 10 / 2; // line comment
const next = ratio / 5;
"""
        spans = prototype._parse_regex_spans(body)
        self.assertEqual(1, len(spans))
        self.assertEqual("/x/", body[slice(*spans[0])])

    def test_malformed_javascript_fails_closed(self):
        source = '{@body const nextPrompt = "ok"; const broken = /unterminated;}'
        with self.assertRaises(prototype.PrototypeError):
            prototype.mask_regex_literals(source)

    def test_parser_timeout_or_missing_tree_fails_closed(self):
        class TimedOutParser:
            def parse(self, _source, *, encoding, progress_callback):
                assert encoding == "utf8"
                assert progress_callback(0, False)
                return None
        with patch.object(prototype, "Parser", return_value=TimedOutParser()):
            with self.assertRaisesRegex(prototype.PrototypeError, "timed out"):
                prototype._parse_regex_spans("const value = 1;", timeout_micros=0)

    def test_live_controls_after_regex_body_remain_unmasked(self):
        source = (
            '{@body const nextPrompt = "continue"; '
            'const decoy = /<button>Copy for new chat<\\/button>/;}\n'
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        masked, spans = prototype.mask_regex_literals(source)
        self.assertEqual(1, len(spans))
        self.assertEqual(2, masked.count("<button"))
        self.assertEqual([], validator.validate_response(masked))

    def test_unicode_byte_offsets_map_to_python_indices(self):
        source = '{@body const label = "한글😀"; const pattern = /한😀+/u;}'
        masked, spans = prototype.mask_regex_literals(source)
        self.assertEqual(1, len(spans))
        start, end = spans[0]
        self.assertEqual("/한😀+/u", source[start:end])
        self.assertEqual(len(source), len(masked))
        self.assertEqual(" ", masked[start])

    def test_crlf_and_unicode_offsets_are_preserved(self):
        source = (
            '{@body const label = "한글😀"; const pattern = /x+/; const nextPrompt = "go";}\r\n'
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\r\n'
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\r\n'
        )
        masked, spans = prototype.mask_regex_literals(source)
        self.assertEqual(1, len(spans))
        self.assertEqual(len(source), len(masked))
        self.assertEqual(
            [i for i, char in enumerate(source) if char in "\r\n"],
            [i for i, char in enumerate(masked) if char in "\r\n"],
        )
        self.assertEqual([], validator.validate_response(masked))


    def _canonical_response_with_body(self, body):
        return VALID_CONTROLS.replace(
            'const nextPrompt = "continue";',
            body + "\nconst nextPrompt = \"continue\";",
        )

    def test_regex_braces_and_comment_like_text_do_not_truncate_body(self):
        body = r"""
const braceClass = /[}]/;
const braceQuantifier = /a{2,4}/;
const commentLike = /\/\* comment-like } text \*\//;
"""
        source = self._canonical_response_with_body(body)
        extracted, _ = prototype._extract_body(source)
        self.assertIn("const braceClass = /[}]/;", extracted)
        self.assertIn("const braceQuantifier = /a{2,4}/;", extracted)
        self.assertIn("const commentLike =", extracted)
        masked, spans = prototype.mask_regex_literals(source)
        self.assertEqual(3, len(spans))
        self.assertEqual([], validator.validate_response(masked))

    def test_template_interpolation_braces_and_nested_regex_are_bounded(self):
        tick = chr(96)
        interpolation = "$" + "{(() => {\n  const pattern = /[}]/;\n  return pattern.test(\"}\");\n})()}"
        body = "const rendered = " + tick + "outer } " + interpolation + tick + ";\n"
        source = self._canonical_response_with_body(body)
        extracted, _ = prototype._extract_body(source)
        self.assertIn("const rendered =", extracted)
        self.assertIn("const pattern = /[}]/;", extracted)
        self.assertEqual(1, len(prototype._parse_regex_spans(extracted)))
        masked, _ = prototype.mask_regex_literals(source)
        self.assertEqual([], validator.validate_response(masked))

    def test_jsx_expression_and_comment_braces_do_not_end_body(self):
        body = """
const view = <Panel data-value={value}>hello {value} {/* JSX comment-like } text */}</Panel>;
"""
        source = self._canonical_response_with_body(body)
        extracted, _ = prototype._extract_body(source)
        self.assertIn("const view = <Panel", extracted)
        self.assertIn("{/* JSX comment-like } text */}", extracted)
        masked, spans = prototype.mask_regex_literals(source)
        self.assertEqual([], spans)
        self.assertEqual([], validator.validate_response(masked))

    def test_brace_inside_line_comment_is_not_accepted_as_body_terminator(self):
        source = (
            '{@body const nextPrompt = "continue"; // not the DIL terminator }\n'
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        with self.assertRaisesRegex(prototype.PrototypeError, "could not prove"):
            prototype._extract_body(source)

if __name__ == "__main__":
    main()
