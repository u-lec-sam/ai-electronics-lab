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

    def test_invalid_model_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_boost_pfc(vac_rms=0)
        with self.assertRaises(ValueError):
            simulate_three_phase_afe(v_bus=0)


if __name__ == "__main__":
    unittest.main()
