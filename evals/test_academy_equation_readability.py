"""Regression checks for the Academy equation readability contract.

These checks cover only chapter sections explicitly marked as transformed.
They do not claim mathematical equivalence for unreviewed chapters.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHAPTER_01 = ROOT / "docs/academy/01-electricity-and-circuits.md"
CHAPTER_02 = ROOT / "docs/academy/02-mathematics-and-physics-for-engineers.md"


class TestAcademyEquationReadability(unittest.TestCase):
    def test_chapter_01_has_no_latex_markup(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        self.assertNotIn(chr(92), text)

    def test_chapter_01_equations_have_readings_and_conditions(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        self.assertEqual(text.count("**수식:**"), 9)
        self.assertEqual(text.count("**읽기:**"), 9)
        self.assertEqual(text.count("적용 조건:"), 9)

    def test_chapter_01_explains_why_core_topics_matter(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        self.assertGreaterEqual(text.count("**왜 알아야 하는가:**"), 10)

    def test_chapter_02_converted_si_section_has_no_latex(self):
        text = CHAPTER_02.read_text(encoding="utf-8")
        section = text.split("## 2. SI 단위와 차원", 1)[1].split("## 3. 대수와 식 정리", 1)[0]
        self.assertNotIn(chr(92), section)

    def test_chapter_02_si_equations_have_readings(self):
        text = CHAPTER_02.read_text(encoding="utf-8")
        section = text.split("## 2. SI 단위와 차원", 1)[1].split("## 3. 대수와 식 정리", 1)[0]
        self.assertEqual(section.count("**수식"), 6)
        self.assertGreaterEqual(section.count("**읽기:**"), 6)
        self.assertEqual(section.count("**왜 알아야 하는가:**"), 4)

    def test_chapter_02_has_no_latex_markup(self):
        text = CHAPTER_02.read_text(encoding="utf-8")
        self.assertNotIn(chr(92), text)

    def test_chapter_02_equations_have_readings_and_learning_rationale(self):
        text = CHAPTER_02.read_text(encoding="utf-8")
        self.assertEqual(text.count("**수식"), 52)
        self.assertEqual(text.count("**읽기:**"), 53)
        self.assertGreaterEqual(text.count("**왜 알아야 하는가:**"), 13)

    def test_chapter_02_sections_03_to_13_are_present(self):
        text = CHAPTER_02.read_text(encoding="utf-8")
        import re
        headings = [line for line in text.splitlines() if any(line.startswith(f"## {number}.") for number in range(3, 14))]
        self.assertEqual(len(headings), 11)

    def test_units_are_present_for_core_electrical_quantities(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        for unit in ("전류(A)", "전압(V)", "저항(Ω)", "전력(W)", "전하량(C)", "에너지 변화량(J)"):
            self.assertIn(unit, text)


if __name__ == "__main__":
    unittest.main()
