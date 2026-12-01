import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]



def simulate_three_phase_rectifier_dc_equivalent(
    capacitance_uF=220.0, phase_resistance_ohm=0.20, phase_inductance_mH=0.50,
    diode_drop_V=1.0, load_power_W=1000.0, line_voltage_V=380.0,
    line_frequency_Hz=50.0, timestep_s=2e-6, cycles=8,
):
    """Ideal six-pulse envelope with a lumped line-pair R-L and constant-power load.

    This is a DC-side equivalent model, not a phase-resolved six-diode commutation model.
    """
    capacitance_F = capacitance_uF * 1e-6
    r_eq = 2.0 * phase_resistance_ohm
    l_eq = 2.0 * phase_inductance_mH * 1e-3
    v_peak = line_voltage_V * math.sqrt(2.0)
    omega = 2.0 * math.pi * line_frequency_Hz
    steps = int(cycles / line_frequency_Hz / timestep_s)
    v_dc = v_peak - 2.0 * diode_drop_V
    i_rect = 0.0
    v_samples, i_samples, i_cap_samples = [], [], []

    for index in range(steps):
        time_s = index * timestep_s
        angle = (omega * time_s + math.pi / 6.0) % (math.pi / 3.0) - math.pi / 6.0
        v_rect = v_peak * math.cos(angle)
        di_dt = (v_rect - v_dc - 2.0 * diode_drop_V - r_eq * i_rect) / l_eq
        if i_rect <= 0.0 and di_dt < 0.0:
            di_dt = 0.0
        i_next = max(0.0, i_rect + timestep_s * di_dt)
        v_next = max(1.0, v_dc + timestep_s * (i_next - load_power_W / max(v_dc, 1.0)) / capacitance_F)
        i_rect, v_dc = i_next, v_next

        if time_s >= (cycles - 1.0) / line_frequency_Hz:
            v_samples.append(v_dc)
            i_samples.append(i_rect)
            i_cap_samples.append(i_rect - load_power_W / v_dc)

    count = len(v_samples)
    rms = lambda values: math.sqrt(sum(value * value for value in values) / count)
    i_rect_rms = rms(i_samples)
    i_cap_rms = rms(i_cap_samples)
    return {
        "v_max": max(v_samples),
        "v_min": min(v_samples),
        "ripple_pp": max(v_samples) - min(v_samples),
        "rectifier_peak_A": max(i_samples),
        "rectifier_rms_A": i_rect_rms,
        "diode_rms_A": i_rect_rms / math.sqrt(3.0),
        "line_phase_rms_A": i_rect_rms * math.sqrt(2.0 / 3.0),
        "capacitor_rms_A": i_cap_rms,
        "esr_loss_W": i_cap_rms * i_cap_rms * 0.020,
        "rectifier_average_A": sum(i_samples) / count,
    }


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
        self.assertEqual(self.chapter.count("**읽기 카드 "), 26)
        self.assertIn("**식:** E_C = ½ × C × V²", self.chapter)
        self.assertIn("**식:** V_LL,rms,max,SVPWM = V_DC / √2", self.chapter)
        self.assertIn("**읽기 카드 18 — 삼상 6펄스 정류 평균 DC 전압**", self.chapter)
        self.assertIn("**읽기 카드 22 — 커패시터 ESR 열손실**", self.chapter)
        self.assertIn("**읽기 카드 23 — 연속전류 6펄스 정류 commutation overlap 각도**", self.chapter)
        self.assertIn("**읽기 카드 24 — 다중 주파수 ESR 발열**", self.chapter)
        self.assertIn("**읽기 카드 25 — 제조사 기준 주파수 리플전류 환산**", self.chapter)
        self.assertIn("**읽기 카드 26 — 리플전류에 따른 코어 온도 상승 근사**", self.chapter)
        self.assertIn("P_ESR,total ≈ Σ_k [ I_C,rms,k² × ESR(f_k,T_core) ]", self.chapter)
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


    def test_three_phase_rectifier_envelope_capacitor_model(self):
        v_peak = 380.0 * math.sqrt(2.0)
        frequency = 50.0
        power = 1000.0
        dt = 2e-6
        duration = 0.12
        steps = int(duration / dt)

        def ripple_for_capacitance(cap_uF):
            capacitance = cap_uF * 1e-6
            v_cap = v_peak
            v_min = float("inf")
            v_max = 0.0
            for index in range(steps):
                time_s = index * dt
                angle = (2.0 * math.pi * frequency * time_s + math.pi / 6.0) % (math.pi / 3.0) - math.pi / 6.0
                v_rectified = v_peak * math.cos(angle)
                v_discharge = math.sqrt(max(v_cap * v_cap - 2.0 * power * dt / capacitance, 0.0))
                v_cap = max(v_rectified, v_discharge)
                if time_s >= duration - 0.02:
                    v_min = min(v_min, v_cap)
                    v_max = max(v_max, v_cap)
            return (v_max - v_min) / v_max, v_min, v_max

        low, high = 100.0, 220.0
        for _ in range(20):
            middle = (low + high) / 2.0
            ripple, _, _ = ripple_for_capacitance(middle)
            if ripple > 0.05:
                low = middle
            else:
                high = middle

        ripple, v_min, v_max = ripple_for_capacitance(high)
        self.assertAlmostEqual(high, 157.0, delta=0.15)
        self.assertAlmostEqual(ripple, 0.05, delta=1e-5)
        self.assertAlmostEqual(v_max, 537.40, delta=0.02)
        self.assertAlmostEqual(v_min, 510.53, delta=0.05)


    def test_finite_source_impedance_rectifier_model_current_and_esr_metrics(self):
        result = simulate_three_phase_rectifier_dc_equivalent()
        self.assertAlmostEqual(result["v_max"], 538.4293, delta=0.03)
        self.assertAlmostEqual(result["v_min"], 521.0827, delta=0.03)
        self.assertAlmostEqual(result["rectifier_peak_A"], 7.1097, delta=0.03)
        self.assertAlmostEqual(result["rectifier_rms_A"], 3.2189, delta=0.03)
        self.assertAlmostEqual(result["diode_rms_A"], 1.8584, delta=0.03)
        self.assertAlmostEqual(result["line_phase_rms_A"], 2.6282, delta=0.03)
        self.assertAlmostEqual(result["capacitor_rms_A"], 2.6065, delta=0.03)
        self.assertAlmostEqual(result["esr_loss_W"], 0.1359, delta=0.005)

    def test_source_impedance_and_diode_drop_sensitivity(self):
        base = simulate_three_phase_rectifier_dc_equivalent()
        low_inductance = simulate_three_phase_rectifier_dc_equivalent(phase_inductance_mH=0.10)
        high_inductance = simulate_three_phase_rectifier_dc_equivalent(phase_inductance_mH=1.00)
        low_resistance = simulate_three_phase_rectifier_dc_equivalent(phase_resistance_ohm=0.05)
        high_resistance = simulate_three_phase_rectifier_dc_equivalent(phase_resistance_ohm=0.50)
        higher_diode_drop = simulate_three_phase_rectifier_dc_equivalent(diode_drop_V=1.50)

        self.assertGreater(low_inductance["rectifier_peak_A"], base["rectifier_peak_A"])
        self.assertGreater(low_inductance["capacitor_rms_A"], base["capacitor_rms_A"])
        self.assertLess(high_inductance["rectifier_peak_A"], base["rectifier_peak_A"])
        self.assertGreater(low_resistance["rectifier_peak_A"], high_resistance["rectifier_peak_A"])
        self.assertLess(higher_diode_drop["v_max"], base["v_max"])
        self.assertAlmostEqual(3.0 * (2.0 * math.pi * 50.0) * 0.0005 / math.pi * base["rectifier_average_A"], 0.2833, delta=0.005)
        overlap_cos = 1.0 - (2.0 * (2.0 * math.pi * 50.0) * 0.0005 * base["rectifier_average_A"]) / (math.sqrt(2.0) * 380.0)
        overlap_angle_deg = math.degrees(math.acos(overlap_cos))
        self.assertAlmostEqual(overlap_angle_deg, 2.6927, delta=0.01)

    def test_vendor_examples_are_not_misrepresented_as_ael002_ratings(self):
        self.assertIn("DRV8302는 본 장에서 기능 설명용 저전압 부품 사례일 뿐 iX7 제품 부품 후보가 아니다", self.chapter)
        self.assertIn("AEL-002의 부품 선정값이 아니다", self.chapter)
        self.assertIn("TBD", self.chapter)


if __name__ == "__main__":
    unittest.main()
