"""Regression checks for the Academy equation readability contract.

These checks cover only chapter sections explicitly marked as transformed.
They do not claim mathematical equivalence for unreviewed chapters.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHAPTER_01 = ROOT / "docs/academy/01-electricity-and-circuits.md"
CHAPTER_02 = ROOT / "docs/academy/02-mathematics-and-physics-for-engineers.md"
CHAPTER_03 = ROOT / "docs/academy/03-rc-rl-transient-response.md"
CHAPTER_04 = ROOT / "docs/academy/04-ac-circuits-and-three-phase-power.md"
CHAPTER_05 = ROOT / "docs/academy/05-magnetism-induction-and-motor-fundamentals.md"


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

    def test_chapter_03_has_no_latex_markup(self):
        text = CHAPTER_03.read_text(encoding="utf-8")
        self.assertNotIn(chr(92), text)

    def test_chapter_03_each_formula_has_all_readability_annotations(self):
        text = CHAPTER_03.read_text(encoding="utf-8")
        formulas = text.count("**수식 ")
        self.assertEqual(formulas, 19)
        self.assertEqual(text.count("**표기:**"), formulas)
        for label in ("- 읽기:", "- 기호·단위:", "- 적용 조건:", "- 의미 검토:", "- 왜 배워야 하는가:", "- AEL-002 적용:"):
            self.assertEqual(text.count(label), formulas, label)

    def test_chapter_03_covers_original_rc_rl_topics(self):
        text = CHAPTER_03.read_text(encoding="utf-8")
        for heading in ("## 1. 과도응답", "## 5. RC 직렬", "## 6. RC 방전", "## 8. RL 전류 상승", "## 9. RL 전류 감쇠", "## 10. 실제 부품", "## 11. AEL-002", "## 13. 연습문제", "## 14. 정답"):
            self.assertIn(heading, text)
        for token in ("유도성 킥", "ESR", "DCR", "NO STACK / NO POWER", "0.1034 s", "1.264 A"):
            self.assertIn(token, text)

    def test_chapter_03_preserves_key_equation_families(self):
        text = CHAPTER_03.read_text(encoding="utf-8")
        for token in ("Q = C × V_C", "i_C = dQ/dt", "E_C", "v_L = L × di_L/dt", "E_L", "τ_RC = R × C", "τ_RL = L/R", "exp(−t/τ_RC)", "exp(−t/τ_RL)", "P_Cu = I_RMS² × DCR"):
            self.assertIn(token, text)

    def test_chapter_04_uses_current_ael002_ix7_input_boundary(self):
        text = CHAPTER_04.read_text(encoding="utf-8")
        self.assertIn("LS메카피온 iX7 series", text)
        self.assertIn("단상 220 VAC", text)
        self.assertIn("삼상 380 VAC", text)
        self.assertIn("BOOSTXL", text)
        self.assertIn("정확한 모델 코드별 공식 매뉴얼", text)
        self.assertNotIn("첫 AEL-002 프로토타입", text)
        self.assertNotIn("AEL-002의 24~48 VDC 입력 저전압 인버터", text)

    def test_chapter_04_has_no_latex_and_all_display_equations_are_readable(self):
        text = CHAPTER_04.read_text(encoding="utf-8")
        self.assertNotIn(chr(92), text)
        self.assertEqual(text.count("**식:**"), 81)
        self.assertIn("∫", text)
        self.assertIn("√", text)
        self.assertIn("V̲", text)

    def test_chapter_04_core_equations_have_complete_reading_cards(self):
        text = CHAPTER_04.read_text(encoding="utf-8")
        guide = text.split("## 16. 핵심 수식 읽기", 1)[1].split("## 완료 기준", 1)[0]
        self.assertEqual(sum(guide.count(f"**{number}.") for number in range(1, 22)), 21)
        self.assertEqual(guide.count("- 읽기:"), 21)
        self.assertEqual(guide.count("- 기호·단위:"), 21)
        self.assertEqual(guide.count("- 조건·검산:"), 21)
        self.assertEqual(guide.count("- 왜 중요한가 / AEL-002:"), 21)

    def test_chapter_04_preserves_ix7_manual_uncertainty_and_safety_boundary(self):
        text = CHAPTER_04.read_text(encoding="utf-8")
        for token in ("iX700M DRIVE 400[V] 매뉴얼 Ver1.4", "iX7M DRIVE 매뉴얼 Ver1.3",
                      "iX7NH DRIVE 200[V] 매뉴얼 Ver1.7", "첨부 PDF 다운로드 요청",
                      "단상 220 VAC", "삼상 380 VAC", "BOOSTXL-3PHGANINV",
                      "NO STACK / NO POWER"):
            self.assertIn(token, text)
        self.assertIn("TBD", text)

    def test_chapter_04_recomputed_three_phase_example(self):
        import math
        apparent = math.sqrt(3) * 208 * 10
        real = apparent * 0.8
        reactive = apparent * 0.6
        self.assertAlmostEqual(apparent, 3602.66, delta=0.02)
        self.assertAlmostEqual(real, 2882.13, delta=0.02)
        self.assertAlmostEqual(reactive, 2161.60, delta=0.02)
        text = CHAPTER_04.read_text(encoding="utf-8")
        self.assertIn("S ≈ 3.603 kVA", text)
        self.assertIn("P ≈ 2.882 kW", text)
        self.assertIn("Q ≈ 2.162 kvar", text)

    def test_units_are_present_for_core_electrical_quantities(self):
        text = CHAPTER_01.read_text(encoding="utf-8")
        for unit in ("전류(A)", "전압(V)", "저항(Ω)", "전력(W)", "전하량(C)", "에너지 변화량(J)"):
            self.assertIn(unit, text)



    def test_chapter_05_has_no_latex_and_all_display_equations_are_readable(self):
        text = CHAPTER_05.read_text(encoding="utf-8")
        self.assertNotIn(chr(92), text)
        self.assertEqual(text.count("**식:**"), 47)
        self.assertIn("Φ = B × A × cos θ", text)
        self.assertIn("T_e = (3/2) × p", text)

    def test_chapter_05_core_equation_cards_are_complete(self):
        text = CHAPTER_05.read_text(encoding="utf-8")
        guide = text.split("## 17. 핵심 수식 읽기", 1)[1].split("## 완료 기준", 1)[0]
        self.assertEqual(sum(guide.count(f"**{number}.") for number in range(1, 21)), 20)
        for label in ("- 읽기:", "- 기호·단위:", "- 조건·검산:", "- 왜 중요한가 / AEL-002:"):
            self.assertEqual(guide.count(label), 20, label)

    def test_chapter_05_preserves_ix7_product_and_boostxl_boundary(self):
        text = CHAPTER_05.read_text(encoding="utf-8")
        for token in ("LS메카피온 iX7 series", "단상 220 VAC", "삼상 380 VAC",
                      "BOOSTXL-3PHGANINV", "별도 저전압 평가 경로", "한 SKU가 두 입력을 모두 지원한다고 가정하면 안 된다",
                      "12–60 VDC", "24–48 VDC", "SLUUBP1A Rev. A"):
            self.assertIn(token, text)
        self.assertNotIn("첫 AEL-002 프로토타입은 외부 **24~48 VDC**", text)
        self.assertNotIn("BOOSTXL-3PHGANINV의 24~48 VDC는", text)
        self.assertIn("공칭 48 V", text)
        self.assertIn("프로젝트 정의 저전압 평가 후보 범위", text)
        self.assertNotIn("산업용 200/400 VAC 삼상 입력은 첫 시제품의 범위가 아니다", text)

    def test_chapter_05_separates_magnetic_lorentz_force_and_codata_mu0(self):
        text = CHAPTER_05.read_text(encoding="utf-8")
        self.assertIn("전체 로렌츠 힘", text)
        self.assertIn("F = q(E + v × B)", text)
        self.assertIn("1.256 637 061 27", text)
        self.assertIn("4π × 10^(-7)", text)
        self.assertIn("정자기 또는 변위전류가 무시 가능한 준정적 조건", text)
        self.assertNotIn("boldsymbol", text)
        self.assertNotIn("frac", text)
        self.assertNotIn("sqrt2", text)
        self.assertNotIn("^circ", text)
        self.assertEqual(text.count("16. AEL-002의 iX7 제품 입력"), 1)
        self.assertEqual(text.count("### 16번"), 1)
        self.assertIn("f_r = s × f_s", text)
        self.assertIn("f_r=s×f_s=0.03×60=1.8 Hz", text)

if __name__ == "__main__":
    unittest.main()
