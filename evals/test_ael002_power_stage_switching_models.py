"""Regression tests for ideal switched PWR-01/PWR-02 model probes."""
from __future__ import annotations
import unittest
from scripts.ael002_power_stage_switching_models import (
    simulate_boost_pfc, simulate_three_phase_afe,
)


class AEL002PowerSwitchingModelTests(unittest.TestCase):
    def test_boost_pfc_low_line_switching_model_is_bounded(self):
        result = simulate_boost_pfc()
        self.assertGreater(result["steps"], 10000)
        self.assertGreater(result["inductor_peak_A"], result["line_current_rms_A"])
        self.assertLess(result["inductor_peak_A"], 20.0)
        self.assertGreater(result["bus_min_V"], 300.0)
        self.assertLess(result["bus_max_V"], 450.0)
        self.assertAlmostEqual(result["inductor_ripple_reference_A"], 0.97436, places=4)

    def test_three_phase_afe_switching_model_respects_voltage_and_current_envelope(self):
        result = simulate_three_phase_afe()
        self.assertGreater(result["steps"], 10000)
        self.assertGreater(result["phase_current_rms_A_last_cycle"], 5.0)
        self.assertLess(result["phase_current_rms_A_last_cycle"], 11.0)
        self.assertLess(result["phase_current_peak_A"], 25.0)
        self.assertGreater(result["svm_line_line_rms_limit_V"], 342.0)

    def test_timestep_refinement_is_convergent_for_both_power_stages(self):
        pfc_40 = simulate_boost_pfc(samples_per_switch=40)
        pfc_80 = simulate_boost_pfc(samples_per_switch=80)
        for key, tolerance in (
            ("inductor_peak_A", 0.02),
            ("inductor_rms_A", 0.005),
            ("bus_min_V", 0.001),
            ("bus_max_V", 0.001),
        ):
            relative = abs(pfc_80[key] - pfc_40[key]) / max(abs(pfc_80[key]), 1e-12)
            self.assertLess(relative, tolerance, f"PWR-01 {key} refinement={relative:.4%}")
        afe_40 = simulate_three_phase_afe(samples_per_switch=40)
        afe_80 = simulate_three_phase_afe(samples_per_switch=80)
        for key, tolerance in (
            ("phase_current_rms_A_last_cycle", 0.015),
            ("phase_current_peak_A", 0.01),
        ):
            relative = abs(afe_80[key] - afe_40[key]) / max(abs(afe_80[key]), 1e-12)
            self.assertLess(relative, tolerance, f"PWR-02 {key} refinement={relative:.4%}")

    def test_invalid_model_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_boost_pfc(vac_rms=0)
        with self.assertRaises(ValueError):
            simulate_three_phase_afe(v_bus=0)
        with self.assertRaises(ValueError):
            simulate_boost_pfc(samples_per_switch=0)
        with self.assertRaises(ValueError):
            simulate_three_phase_afe(cycles=0)

    def test_efficiency_and_power_factor_must_be_physical(self):
        for kwargs in ({"eta": 1.01}, {"pf": 1.01}, {"eta": float("nan")}):
            with self.subTest(model="PWR-01", kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_boost_pfc(**kwargs)
        for kwargs in ({"eta": 1.01}, {"pf": 1.01}, {"pf": float("inf")}):
            with self.subTest(model="PWR-02", kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_three_phase_afe(**kwargs)

    def test_afe_phase_resistance_must_be_finite_and_nonnegative(self):
        for resistance in (-0.01, float("nan"), float("inf")):
            with self.subTest(r_phase=resistance):
                with self.assertRaises(ValueError):
                    simulate_three_phase_afe(r_phase=resistance)


if __name__ == "__main__":
    unittest.main()
