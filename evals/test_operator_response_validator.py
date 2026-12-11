"""Regression tests for captured DIL response-control source validation."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = spec_from_file_location(
    "validate_operator_response", ROOT / "scripts/validate_operator_response.py"
)
VALIDATOR = module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)

VALID_CONTROLS = """{@body const nextPrompt = "continue";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
"""


class FencedCodeExclusionTests(unittest.TestCase):
    def test_controls_only_in_fenced_code_are_rejected(self):
        fence = chr(96) * 3
        source = "Example only:\n\n" + fence + "dil\n" + VALID_CONTROLS + fence + "\n"
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(errors)
        self.assertTrue(any("expected exactly one top-level" in item for item in errors))

    def test_fenced_code_decoy_does_not_duplicate_real_controls(self):
        fence = chr(96) * 3
        source = (
            "Illustrative source, not another control:\n\n"
            + fence + "dil\n" + VALID_CONTROLS + fence + "\n"
            + VALID_CONTROLS
        )
        self.assertEqual([], VALIDATOR.validate_response(source))

    def test_fenced_body_declaration_cannot_authorize_real_buttons(self):
        fence = chr(96) * 3
        source = (
            fence + "dil\n{@body const nextPrompt = \"fake\";}\n" + fence + "\n"
            + '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            + '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(any("expected exactly one top-level" in item for item in errors))
        self.assertTrue(any("not declared" in item for item in errors))

    def test_unterminated_fence_masks_remaining_source(self):
        fence = chr(96) * 3
        source = VALID_CONTROLS + "\n" + fence + "dil\n" + VALID_CONTROLS
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(errors)
        self.assertTrue(any("unclosed Markdown fenced code block" in item for item in errors))


class InlineCodeExclusionTests(unittest.TestCase):
    def test_controls_and_body_opener_only_inside_inline_code_are_rejected(self):
        tick = chr(96)
        source = (
            "Example: " + tick + "{@body const nextPrompt = 'fake'; "
            "<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>" + tick + "\n"
            + tick + '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>' + tick + "\n"
        )
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(any("expected exactly one top-level" in item for item in errors))
        self.assertTrue(any("expected exactly one <button>" in item for item in errors))

    def test_inline_code_decoys_do_not_duplicate_real_controls(self):
        tick = chr(96)
        source = (
            "Examples: "
            + tick + "{@body const fakePrompt = 'not live';}" + tick + " "
            + tick + '<button onClick={() => GenUI.issueNewTurn(fakePrompt)}>Run next task</button>' + tick + "\n"
            + VALID_CONTROLS
        )
        self.assertEqual([], VALIDATOR.validate_response(source))

    def test_longer_delimiter_protects_inner_single_backticks(self):
        tick = chr(96)
        decoy = (
            tick * 2 + "an inline example containing " + tick + "inner ticks" + tick
            + " and <button onClick={() => GenUI.copy(fake)}>Copy for new chat</button>" + tick * 2
        )
        masked_fences, unclosed = VALIDATOR._mask_fenced_code(decoy)
        declarations, _, body_spans = VALIDATOR._body_declarations(masked_fences)
        masked, ambiguous = VALIDATOR._mask_inline_code(masked_fences, body_spans)
        self.assertFalse(unclosed)
        self.assertFalse(declarations)
        self.assertFalse(ambiguous)
        self.assertNotIn("<button", masked)
        self.assertEqual(len(masked_fences), len(masked))

    def test_javascript_template_literal_inside_body_is_byte_for_byte_preserved(self):
        tick = chr(96)
        template_body = (
            "{@body const nextPrompt = " + tick
            + "continue } and $" + "{" + '"value"} with '
            + chr(92) + tick + "literal tick" + chr(92) + tick + tick + ";}"
        )
        source = (
            template_body
            + "\n"
            + '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            + '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        masked_fences, unclosed = VALIDATOR._mask_fenced_code(source)
        declarations, count, body_spans = VALIDATOR._body_declarations(masked_fences)
        masked, ambiguous = VALIDATOR._mask_inline_code(masked_fences, body_spans)
        self.assertFalse(unclosed)
        self.assertEqual(1, count)
        self.assertIn("nextPrompt", declarations)
        self.assertFalse(ambiguous)
        self.assertEqual(template_body, masked[:len(template_body)])
        self.assertEqual([], VALIDATOR.validate_response(source))

    def test_inline_delimiter_crossing_into_template_literal_is_rejected_without_masking_body(self):
        tick = chr(96)
        template_body = (
            "{@body const nextPrompt = " + tick
            + "prompt body stays intact" + tick + ";}"
        )
        source = (
            "An unmatched prose opener " + tick + " followed by live body:\n"
            + template_body
            + "\n"
            + '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            + '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        masked_fences, _ = VALIDATOR._mask_fenced_code(source)
        declarations, count, body_spans = VALIDATOR._body_declarations(masked_fences)
        masked, ambiguous = VALIDATOR._mask_inline_code(masked_fences, body_spans)
        self.assertEqual(1, count)
        self.assertIn("nextPrompt", declarations)
        self.assertTrue(ambiguous)
        self.assertEqual(template_body, masked[masked.index("{@body"):masked.index("{@body") + len(template_body)])
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(any("crosses a {@body} boundary" in item for item in errors))

    def test_masking_preserves_crlf_and_source_offsets(self):
        tick = chr(96)
        decoy = tick + '<button onClick={() => GenUI.copy(fake)}>Copy for new chat</button>' + tick
        source = decoy + "\r\n" + VALID_CONTROLS.replace("\n", "\r\n")
        masked_fences, _ = VALIDATOR._mask_fenced_code(source)
        _, _, body_spans = VALIDATOR._body_declarations(masked_fences)
        masked, ambiguous = VALIDATOR._mask_inline_code(masked_fences, body_spans)
        self.assertFalse(ambiguous)
        self.assertEqual(len(source), len(masked))
        self.assertEqual(
            [i for i, char in enumerate(source) if char == "\n"],
            [i for i, char in enumerate(masked) if char == "\n"],
        )
        actual_button = source.index('<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>')
        self.assertEqual(
            source[actual_button:actual_button + 20],
            masked[actual_button:actual_button + 20],
        )

    def test_escaped_backtick_is_not_an_inline_code_opener(self):
        source = "Escaped delimiter: " + chr(92) + chr(96) + " and ordinary prose."
        masked, ambiguous = VALIDATOR._mask_inline_code(source, [])
        self.assertFalse(ambiguous)
        self.assertEqual(source, masked)


class BodyJavaScriptLiteralExclusionTests(unittest.TestCase):
    LIVE_BUTTONS = VALID_CONTROLS.split("\n", 1)[1]

    def _source_with_example(self, example: str) -> str:
        return (
            '{@body const nextPrompt = "continue"; const example = '
            + example
            + ';}\n'
            + self.LIVE_BUTTONS
        )

    def test_single_quoted_button_example_is_not_counted_as_live_control(self):
        decoy = (
            '<button onClick={() => GenUI.copy(nextPrompt)}>'
            'Copy for new chat</button>'
        )
        source = self._source_with_example("'" + decoy + "'")
        raw_blocks = VALIDATOR._button_blocks(source)
        self.assertEqual(2, sum("Copy for new chat" in block for block in raw_blocks))
        self.assertEqual([], VALIDATOR.validate_response(source))

        _, _, body_spans = VALIDATOR._body_declarations(source)
        masked, ambiguous = VALIDATOR._mask_body_literals(source, body_spans)
        self.assertFalse(ambiguous)
        self.assertNotIn("<button", masked[body_spans[0][0]:body_spans[0][1]])
        actual = source.rindex("<button")
        self.assertEqual(source[actual:actual + 20], masked[actual:actual + 20])

    def test_template_literal_button_example_is_not_counted_as_live_control(self):
        tick = chr(96)
        decoy = (
            '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>'
            'Run next task</button>'
        )
        source = self._source_with_example(tick + decoy + tick)
        raw_blocks = VALIDATOR._button_blocks(source)
        self.assertEqual(2, sum("Run next task" in block for block in raw_blocks))
        self.assertEqual([], VALIDATOR.validate_response(source))

        _, _, body_spans = VALIDATOR._body_declarations(source)
        masked, ambiguous = VALIDATOR._mask_body_literals(source, body_spans)
        self.assertFalse(ambiguous)
        self.assertNotIn("<button", masked[body_spans[0][0]:body_spans[0][1]])

    def test_template_interpolation_with_nested_template_boundary_fails_closed(self):
        tick = chr(96)
        decoy = (
            '<button onClick={() => GenUI.copy(nextPrompt)}>'
            'Copy for new chat</button>'
        )
        nested = tick + "outer $" + "{" + tick + decoy + tick + "}" + tick
        source = self._source_with_example(nested)
        _, _, body_spans = VALIDATOR._body_declarations(source)
        masked, ambiguous = VALIDATOR._mask_body_literals(source, body_spans)
        self.assertTrue(ambiguous)
        self.assertEqual(len(source), len(masked))
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(any("boundary inside {@body} is ambiguous" in item for item in errors))

    def test_masking_preserves_crlf_and_real_button_offsets(self):
        decoy = '<button>Copy for new chat</button>'
        source = (
            self._source_with_example("'" + decoy + "'")
            .replace("\n", "\r\n")
        )
        _, _, body_spans = VALIDATOR._body_declarations(source)
        masked, ambiguous = VALIDATOR._mask_body_literals(source, body_spans)
        self.assertFalse(ambiguous)
        self.assertEqual(len(source), len(masked))
        self.assertEqual(
            [i for i, char in enumerate(source) if char == "\n"],
            [i for i, char in enumerate(masked) if char == "\n"],
        )
        actual = source.rindex("<button")
        self.assertEqual(
            source[actual:actual + 20],
            masked[actual:actual + 20],
        )


class BodyJavaScriptRegexLiteralBoundaryTests(unittest.TestCase):
    def test_regex_literal_button_text_is_outside_supported_masking(self):
        regex_literal = (
            "/<button>Copy for new chat<"
            + chr(92)
            + "/button>/"
        )
        source = BodyJavaScriptLiteralExclusionTests()._source_with_example(
            regex_literal
        )
        raw_blocks = VALIDATOR._button_blocks(source)
        self.assertEqual(
            2, sum("Copy for new chat" in block for block in raw_blocks)
        )
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(
            any(
                "expected exactly one <button> containing 'Copy for new chat'"
                in error
                for error in errors
            )
        )


if __name__ == "__main__":
    unittest.main()
