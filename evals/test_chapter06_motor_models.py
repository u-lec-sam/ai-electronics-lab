import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Chapter06MotorModelContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chapter = (ROOT / "docs/academy/06-motor-electrical-mechanical-and-thermal-models.md").read_text(encoding="utf-8")

    def test_all_display_and_inline_equations_are_readable(self):
        self.assertEqual(self.chapter.count("**식:**"), 86)
        self.assertNotIn(chr(92) + "(", self.chapter)
        self.assertNotIn(chr(92) + ")", self.chapter)
        self.assertNotIn(chr(92) + "[", self.chapter)
        self.assertNotIn(chr(92) + "]", self.chapter)
        self.assertEqual(self.chapter.count("**읽기 카드 "), 17)
        self.assertNotIn(chr(92) + "frac", self.chapter)
        self.assertNotIn(chr(92) + "sqrt", self.chapter)
        for bad in ("R_si_d", "R_si_q", "λ_di_q", "λ_qi_d", "E_phas × e,p × k", "I_phas × e,rm × s"):
            with self.subTest(bad=bad):
                self.assertNotIn(bad, self.chapter)
        for item in ("ω_e", "λ_m", "T_e", "R_θ", "C_θ", "√(3 / 2)", "dω_m/dt"):
            with self.subTest(item=item):
                self.assertIn(item, self.chapter)
        for item in ("E_phase,pk", "I_phase,rms", "K_t,q,pk", "I_rms,cycle"):
            with self.subTest(item=item):
                self.assertIn(item, self.chapter)

    def test_pmsm_convention_and_ke_kt_definition_are_explicit(self):
        for item in ("진폭 불변(amplitude-invariant)", "상전류 첨두값", "K_t,q,pk", "MathWorks DQ0 모델", "original, non-orthogonal Park transform", "전체 토크식에 3/2 계수를 별도로 곱한다", "선간 RMS", "극쌍수"):
            with self.subTest(item=item):
                self.assertIn(item, self.chapter)

    def test_mechanical_and_thermal_assumptions_are_explicit(self):
        for item in ("J_L,ref", "J_linear,ref", "P_cu", "R_θ", "C_θ", "다중 열 노드", "권선 핫스팟", "63.2%", "5τ"):
            with self.subTest(item=item):
                self.assertIn(item, self.chapter)

    def test_ael002_product_boundary_and_safety_are_preserved(self):
        for item in ("LS메카피온 iX7 series", "단상 220 VAC 입력 변형", "삼상 380 VAC 입력 변형", "한 SKU가 두 입력을 모두 지원한다고 가정하지 않는다", "12–60 VDC", "24–48 VDC", "NO STACK / NO POWER", "TBD"):
            with self.subTest(item=item):
                self.assertIn(item, self.chapter)
        self.assertNotIn("첫 단계는 외부 24–48 VDC 버스를 사용하는", self.chapter)
        self.assertNotIn("산업용 200/400 VAC 입력단", self.chapter)
        self.assertIn("η = 300 / 375 = 0.8 = 80%", self.chapter)
        self.assertIn("τ_θ = 1.5 × 120 = 180 s", self.chapter)
        self.assertIn("I_rms = √[(4² × 0.5 + 8² × 0.5) / 1.0]", self.chapter)
        self.assertIn("1.8 N·m", self.chapter)


if __name__ == "__main__":
    unittest.main()
