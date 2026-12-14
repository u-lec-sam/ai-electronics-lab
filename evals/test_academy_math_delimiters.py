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
    ROOT / "docs/academy/15D-current-sense-timing-and-error-budget.md",
)
BACKTICK = chr(96)


def scan_math_delimiters(source: str) -> list[str]:
    """Return line-numbered delimiter errors, ignoring fenced/inline code.

    Supported delimiters are Markdown \( ... \) and \[ ... \].
    A doubled backslash is a literal escaped backslash, not a math opener.
    """
    errors = []
    display_open_line = None
    inline_open_line = None
    fence_char = None
    fence_length = 0

    for line_number, line in enumerate(source.splitlines(), start=1):
        stripped = line.lstrip()
        if fence_char is not None:
            marker_run = len(stripped) - len(stripped.lstrip(fence_char))
            if marker_run >= fence_length and marker_run and not stripped[marker_run:].strip():
                fence_char = None
                fence_length = 0
            continue

        if stripped.startswith(BACKTICK * 3) or stripped.startswith("~~~"):
            fence_char = stripped[0]
            fence_length = len(stripped) - len(stripped.lstrip(fence_char))
            continue

        index = 0
        while index < len(line):
            if line[index] == BACKTICK:
                run_length = 1
                while index + run_length < len(line) and line[index + run_length] == BACKTICK:
                    run_length += 1
                marker = BACKTICK * run_length
                closing = line.find(marker, index + run_length)
                if closing >= 0:
                    index = closing + run_length
                    continue
                index += run_length
                continue

            if line[index] != "\\" or index + 1 >= len(line):
                index += 1
                continue

            following = line[index + 1]
            if following == "\\":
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

    def test_15d_current_sense_worksheet_has_balanced_math_delimiters(self):
        path = ROOT / "docs/academy/15D-current-sense-timing-and-error-budget.md"
        self.assertEqual(scan_math_delimiters(path.read_text(encoding="utf-8")), [])

    def test_15d_keeps_adc_and_comparator_protection_paths_distinct(self):
        path = ROOT / "docs/academy/15D-current-sense-timing-and-error-budget.md"
        source = path.read_text(encoding="utf-8")
        self.assertNotIn(chr(92) * 2 + "[", source)
        self.assertNotIn(chr(92) * 2 + "]", source)
        for token in ("t_{fault\\rightarrow off,ADC}", "t_{ADC,acq}", "t_{ADC,conv}",
                      "t_{IRQ}", "t_{schedule}", "t_{detect}", "t_{PWM-trip}",
                      "아날로그 비교기 하드웨어 경로", "모든 항은 시간 단위"):
            self.assertIn(token, source)

    def test_valid_inline_and_display_math(self):
        self.assertEqual(scan_math_delimiters("Inline \\(x+y\\).\n\\[x=y\\]"), [])

    def test_unclosed_inline_math_is_rejected(self):
        self.assertTrue(scan_math_delimiters("Value \\(x+y"))

    def test_orphan_inline_close_is_rejected(self):
        self.assertTrue(scan_math_delimiters("Value x\\)"))

    def test_orphan_display_close_is_rejected(self):
        self.assertTrue(scan_math_delimiters("x\\]"))

    def test_nested_display_open_is_rejected(self):
        self.assertTrue(scan_math_delimiters("\\[a\\[b\\]c\\]"))

    def test_code_fences_and_inline_code_are_ignored(self):
        fence = BACKTICK * 3
        tick = BACKTICK
        source = (
            fence + "text\n"
            "broken \\( and \\[ delimiters\n"
            + fence + "\n"
            "Literal token: " + tick + "\\)" + tick + "\n"
            "Valid math: \\(x\\)"
        )
        self.assertEqual(scan_math_delimiters(source), [])

    def test_escaped_backslash_does_not_start_math(self):
        self.assertEqual(scan_math_delimiters(r"literal \\( text"), [])


if __name__ == "__main__":
    unittest.main()
