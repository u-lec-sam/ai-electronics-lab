"""Static Markdown-math delimiter regression checks for ADC Academy lessons.

This verifies delimiter structure only. It does not render MathJax/KaTeX or
prove mathematical correctness or ChatGPT host-client rendering.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ADC_LESSONS = (
    ROOT / "docs/academy/15A-adc-sampling-and-conversion-foundations.md",
    ROOT / "docs/academy/15B-adc-aperture-skew-budget-workbook.md",
    ROOT / "docs/academy/15C-adc-source-settling-and-error-budget.md",
)


def scan_math_delimiters(source: str) -> list[str]:
    """Return line-numbered delimiter errors, ignoring fenced/inline code.

    Supported math delimiters are Markdown \\( ... \\) and
    \\[ ... \\]. A doubled backslash is treated as an escaped literal
    backslash, not as the beginning of a math delimiter.
    """
    errors = []
    display_open_line = None
    inline_open_line = None
    fence_char = None
    fence_length = 0

    for line_number, line in enumerate(source.splitlines(), start=1):
        stripped = line.lstrip()
        fence_run = 0
        if stripped.startswith("```"):
            fence_char = "`"
            fence_run = len(stripped) - len(stripped.lstrip("`"))
        elif stripped.startswith("~~~"):
            fence_char = "~"
            fence_run = len(stripped) - len(stripped.lstrip("~"))

        if fence_char is not None:
            if fence_run >= fence_length and fence_run and stripped[0] == fence_char:
                remainder = stripped[fence_run:]
                if fence_length == 0:
                    fence_length = fence_run
                elif not remainder.strip():
                    fence_char = None
                    fence_length = 0
            elif fence_length == 0:
                fence_length = fence_run
            continue

        index = 0
        while index < len(line):
            if line[index] == "`":
                run_length = 1
                while index + run_length < len(line) and line[index + run_length] == "`":
                    run_length += 1
                marker = "`" * run_length
                closing = line.find(marker, index + run_length)
                if closing >= 0:
                    index = closing + run_length
                    continue
                index += run_length
                continue

            if line[index] != "\\\\" or index + 1 >= len(line):
                index += 1
                continue

            following = line[index + 1]
            if following == "\\\\":
                index += 2
                continue
            if following == "[":
                if display_open_line is not None:
                    errors.append(f"line {line_number}: nested display-math opening")
                if inline_open_line is not None:
                    errors.append(f"line {line_number}: display math opened inside inline math")
                display_open_line = line_number
                index += 2
                continue
            if following == "]":
                if display_open_line is None:
                    errors.append(f"line {line_number}: display-math closing without opening")
                else:
                    display_open_line = None
                index += 2
                continue
            if display_open_line is None and following == "(":
                if inline_open_line is not None:
                    errors.append(f"line {line_number}: nested inline-math opening")
                inline_open_line = line_number
                index += 2
                continue
            if display_open_line is None and following == ")":
                if inline_open_line is None:
                    errors.append(f"line {line_number}: inline-math closing without opening")
                else:
                    inline_open_line = None
                index += 2
                continue
            index += 1

    if display_open_line is not None:
        errors.append(f"line {display_open_line}: display math was never closed")
    if inline_open_line is not None:
        errors.append(f"line {inline_open_line}: inline math was never closed")
    if fence_char is not None:
        errors.append("fenced code block was never closed")
    return errors


class AcademyMathDelimiterTests(unittest.TestCase):
    def test_adc_lessons_15a_to_15c_have_balanced_math_delimiters(self):
        for path in ADC_LESSONS:
            with self.subTest(path=path.name):
                self.assertEqual(
                    scan_math_delimiters(path.read_text(encoding="utf-8")),
                    [],
                )

    def test_valid_inline_and_display_math(self):
        self.assertEqual(scan_math_delimiters("Inline \\(x+y\\).\\n\\[x=y\\]"), [])

    def test_unclosed_inline_math_is_rejected(self):
        self.assertTrue(scan_math_delimiters("Value \\(x+y"))

    def test_orphan_inline_close_is_rejected(self):
        self.assertTrue(scan_math_delimiters("Value x\\)"))

    def test_orphan_display_close_is_rejected(self):
        self.assertTrue(scan_math_delimiters("x\\]"))

    def test_nested_display_open_is_rejected(self):
        self.assertTrue(scan_math_delimiters("\\[a\\[b\\]c\\]"))

    def test_code_fences_and_inline_code_are_ignored(self):
        source = (
            "```text\\n"
            "broken \\( and \\[ delimiters\\n"
            "```\\n"
            "Literal token: `\\)`\\n"
            "Valid math: \\(x\\)"
        )
        self.assertEqual(scan_math_delimiters(source), [])

    def test_escaped_backslash_does_not_start_math(self):
        self.assertEqual(scan_math_delimiters(r"literal \\( text"), [])


if __name__ == "__main__":
    unittest.main()
