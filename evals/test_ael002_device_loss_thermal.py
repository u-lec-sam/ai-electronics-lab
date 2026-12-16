"""Synthetic-only tests for AEL-002 device loss/thermal arithmetic."""
import math
import unittest
from scripts.ael002_device_loss_thermal import (
    SwitchLossInput, calculate_switch_losses, steady_state_junction_temperature,
)


class DeviceLossThermalTests(unittest.TestCase):
    def test_synthetic_mosfet_loss_terms(self):
        data = SwitchLossInput(
            "MOSFET", 8.0, 6.0, 65_000.0, 125.0, 0.045, None,
            0.0004, 0.0003, 0.0001, 35e-9, 12.0, 380.0, 8.0,
            "SYNTHETIC_TRAINING_ONLY; not a device datasheet",
        )
        result = calculate_switch_losses(data)
        self.assertTrue(math.isclose(result["conduction_W"], 2.88, rel_tol=1e-12))
        self.assertTrue(math.isclose(result["switching_W"], 52.0, rel_tol=1e-12))
        self.assertTrue(math.isclose(result["gate_drive_W"], 0.0273, rel_tol=1e-12))
        self.assertTrue(math.isclose(result["total_W"], 54.9073, rel_tol=1e-12))

    def test_synthetic_igbt_conduction_uses_average_absolute_current(self):
        data = SwitchLossInput(
            "IGBT", 6.0, 5.0, 10_000.0, 100.0, None, 1.7,
            0.0004, 0.0005, 0.0001, 200e-9, 15.0, 650.0, 10.0,
            "SYNTHETIC_TRAINING_ONLY; not a device datasheet",
        )
        result = calculate_switch_losses(data)
        self.assertAlmostEqual(result["conduction_W"], 8.5)
        self.assertAlmostEqual(result["switching_W"], 10.0)
        self.assertAlmostEqual(result["gate_drive_W"], 0.03)
        self.assertAlmostEqual(result["total_W"], 18.53)

    def test_single_device_thermal_path(self):
        result = steady_state_junction_temperature(10.0, 40.0, 1.2, 0.3, 2.5)
        self.assertAlmostEqual(result["delta_t_jc_K"], 12.0)
        self.assertAlmostEqual(result["junction_temperature_C"], 80.0)

    def test_rejects_missing_device_specific_conduction_data(self):
        data = SwitchLossInput("MOSFET", 1.0, 1.0, 10_000.0, 100.0, None, None,
                               0.0, 0.0, 0.0, 0.0, 10.0, 100.0, 1.0, "test")
        with self.assertRaises(ValueError):
            calculate_switch_losses(data)

    def test_rejects_ambiguous_or_invalid_device_data(self):
        base = dict(technology="MOSFET", current_rms_A=1.0, current_avg_abs_A=1.0,
                    switching_frequency_Hz=10_000.0, junction_temperature_C=100.0,
                    rds_on_ohm_at_tj=0.1, vce_sat_avg_V_at_tj=None,
                    eon_J=0.0, eoff_J=0.0, erec_J=0.0, gate_charge_C=0.0,
                    gate_voltage_V=10.0, switching_voltage_V=100.0,
                    switching_event_current_A=1.0, source_reference="test")
        with self.assertRaises(ValueError):
            calculate_switch_losses(SwitchLossInput(**{**base, "technology": "GaN"}))
        with self.assertRaises(ValueError):
            calculate_switch_losses(SwitchLossInput(**{**base, "switching_frequency_Hz": 0.0}))
        with self.assertRaises(ValueError):
            calculate_switch_losses(SwitchLossInput(**{**base, "rds_on_ohm_at_tj": float("nan")}))
        with self.assertRaises(ValueError):
            steady_state_junction_temperature(10.0, 25.0, -1.0, 0.0, 0.0)


if __name__ == "__main__":
    unittest.main()
