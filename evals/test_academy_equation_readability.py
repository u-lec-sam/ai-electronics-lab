"""Regression checks for the Academy equation readability contract.

This test deliberately covers only chapters explicitly marked as transformed.
It does not claim mathematical equivalence for unreviewed chapters.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHAPTER_01 = ROOT / "docs/academy/01-electricity-and-circuits.md"


class TestAcademyEquationReadability(unittest.TestCase):
    def test_chapter_01_has_no_latex_markup(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\\[A-Za-z]+|\\\[|\\\]|\\\(|\\\)", text))

    def test_each_display_equation_has_reading_and_conditions(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        self.assertEqual(text.count("**수식:**"), 9)
        self.assertEqual(text.count("**읽기:**"), 9)
        self.assertEqual(text.count("적용 조건:"), 9)

    def test_units_are_present_for_core_electrical_quantities(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        for unit in ("전류(A)", "전압(V)", "저항(Ω)", "전력(W)", "전하량(C)", "에너지 변화량(J)"):
            self.assertIn(unit, text)


if __name__ == "__main__":
    unittest.main()
