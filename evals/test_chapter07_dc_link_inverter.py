import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Chapter07DcLinkInverterContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chapter = (ROOT / "docs/academy/07-dc-link-and-three-phase-inverter.md").read_text(encoding="utf-8")

    def test_equations_are_plain_text_and_reading_cards_are_present(self):
        for token in (chr(92) + "(", chr(92) + ")", chr(92) + "[", chr(92) + "]",
                      chr(92) + "frac", chr(92) + "sqrt", chr(92) + "begin",
                      chr(92) + "end", "$$", "$"):
            with self.subTest(token=token):
                self.assertNotIn(token, self.chapter)
        self.assertEqual(self.chapter.count("**읽기 카드 "), 18)
        self.assertIn("**식:** E_C = ½ × C × V²", self.chapter)
        self.assertIn("**식:** V_LL,rms,max,SVPWM = V_DC / √2", self.chapter)
        self.assertIn("**읽기 카드 18 — 삼상 6펄스 정류 평균 DC 전압**", self.chapter)
        self.assertIn("V_DC,avg=(3√2/π)×V_LL≈1.3505×V_LL", self.chapter)

    def test_separate_ix7_ac_input_variants_and_boostxl_boundary(self):
        for token in ("LS메카피온 iX7 series", "단상 220 VAC 입력 변형", "삼상 380 VAC 입력 변형",
                      "한 SKU가 두 입력을 모두 지원한다고 가정하지 않는다",
                      "12–60 VDC", "24–48 VDC", "NO STACK / NO POWER"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("220 VAC 단상은 약 311 V", self.chapter)
        self.assertIn("380 VAC 선간 삼상은 약 537 V", self.chapter)

    def test_rectifier_topologies_and_ripple_frequencies_are_distinguished(self):
        for token in ("단상 전파 브리지", "삼상 6펄스 브리지", "1.35 × V_LL",
                      "100 Hz", "300 Hz", "PFC", "AFE"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("V_peak,3ph = √2 × V_LL", self.chapter)

    def test_dc_link_sizing_examples_are_reproducible(self):
        for token in ("931 µF", "237 µF", "8.564 ms", "3.333 ms",
                      "295.57 V", "523.97 V", "3.383 A", "1.909 A"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("C ≥ 2 × ΔE / (V_high² − V_low²)", self.chapter)

    def test_two_level_inverter_and_modulation_limits_are_explicit(self):
        for token in ("000", "100", "110", "010", "011", "001", "101", "111",
                      "0.6124 × V_DC", "0.7071 × V_DC", "2 / √3 ≈ 1.1547",
                      "T₁ + T₂ + T₀ = T_s"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)

    def test_deadtime_loss_precharge_discharge_and_regeneration_are_covered(self):
        for token in ("|ΔV_avg| ≈ V_DC × t_dead × f_s", "P_cond", "P_sw",
                      "P_gate", "τ = R × C", "E_charge = ½ × C × V_bus²",
                      "V(t) = V_0 × e^(−t/(R×C))",
                      "ΔE_mech = ½ × J × (ω₁² − ω₂²)",
                      "P_R = V_bus² / R_brake", "SLVAF66"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)

    def test_vendor_examples_are_not_misrepresented_as_ael002_ratings(self):
        self.assertIn("DRV8302는 본 장에서 기능 설명용 저전압 부품 사례일 뿐 iX7 제품 부품 후보가 아니다", self.chapter)
        self.assertIn("AEL-002의 부품 선정값이 아니다", self.chapter)
        self.assertIn("TBD", self.chapter)


if __name__ == "__main__":
    unittest.main()
