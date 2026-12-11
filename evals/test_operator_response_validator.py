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
        source = "Example only:\n\n```dil\n" + VALID_CONTROLS + "```\n"
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(errors)
        self.assertTrue(any("expected exactly one top-level" in item for item in errors))

    def test_fenced_code_decoy_does_not_duplicate_real_controls(self):
        source = (
            VALID_CONTROLS
            + "\nIllustrative source, not another control:\n\n"
            + "```dil\n"
            + VALID_CONTROLS
            + "```\n"
        )
        self.assertEqual([], VALIDATOR.validate_response(source))

    def test_fenced_body_declaration_cannot_authorize_real_buttons(self):
        source = (
            "```dil\n{@body const nextPrompt = \"fake\";}\n```\n"
            + '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
            + '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
        )
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(any("expected exactly one top-level" in item for item in errors))
        self.assertTrue(any("not declared" in item for item in errors))

    def test_unterminated_fence_masks_the_remaining_source(self):
        source = VALID_CONTROLS + "\n```dil\n" + VALID_CONTROLS
        errors = VALIDATOR.validate_response(source)
        self.assertTrue(errors)
        self.assertTrue(any("continuation controls must be the final" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
