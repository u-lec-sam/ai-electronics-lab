"""Manufacturer reference-curve interpolation and provenance boundary tests."""
import math
import unittest
from scripts.ael002_datasheet_reference import (
    interpolate_bounded, calculate_reference_switch_loss,
    c3d16065a_forward_model, c3d16065a_trace_conduction_loss,
    c4d40120d_forward_voltage_reference, c3d16065a_trace_conduction_loss_at_times,
)


class DatasheetReferenceTests(unittest.TestCase):
    def test_bounded_interpolation_and_exact_endpoints(self):
        self.assertAlmostEqual(interpolate_bounded([25, 175], [1.0, 2.0], 100), 1.5)
        self.assertEqual(interpolate_bounded([25, 175], [1.0, 2.0], 25), 1.0)
        with self.assertRaises(ValueError):
            interpolate_bounded([25, 175], [1.0, 2.0], 176)

    def test_curve_requires_strictly_increasing_points(self):
        with self.assertRaises(ValueError):
            interpolate_bounded([25, 25], [1.0, 2.0], 25)

    def test_pwr01_c3m0025065d_external_diode_test_point(self):
        r = calculate_reference_switch_loss("C3M0025065D", 33.5, 33.5, 20000, 175)
        self.assertAlmostEqual(r["conduction_W"], 33.5**2 * 0.033)
        self.assertAlmostEqual(r["switching_W"], 12.6)
        self.assertAlmostEqual(r["gate_drive_W"], 0.04104)
        self.assertEqual(r["external_diode_mpn"], "C3D16065A")
        self.assertFalse(r["separate_recovery_energy_added"])

    def test_pwr02_c3m0032120k1_external_diode_test_point(self):
        r = calculate_reference_switch_loss("C3M0032120K1", 38.9, 38.9, 20000, 175)
        self.assertAlmostEqual(r["conduction_W"], 38.9**2 * 0.055)
        self.assertAlmostEqual(r["switching_W"], 9.56)
        self.assertAlmostEqual(r["gate_drive_W"], 0.04294)
        self.assertEqual(r["external_diode_mpn"], "C4D40120D")

    def test_current_mismatch_is_not_extrapolated(self):
        with self.assertRaises(ValueError):
            calculate_reference_switch_loss("C3M0025065D", 20, 20, 20000, 100)

    def test_c3d16065a_datasheet_vt_rt_model(self):
        m = c3d16065a_forward_model(25, 16)
        self.assertAlmostEqual(m["vf_V"], 1.459)
        m = c3d16065a_forward_model(175, 16)
        self.assertAlmostEqual(m["vf_V"], 1.981)
        with self.assertRaises(ValueError):
            c3d16065a_forward_model(20, 16)

    def test_c3d16065a_trace_averages_waveform_power(self):
        r = c3d16065a_trace_conduction_loss([0, 8, 16], 25)
        expected = (0 + (0.915*8 + 0.034*64) + (0.915*16 + 0.034*256)) / 3
        self.assertAlmostEqual(r["average_conduction_W"], expected)

    def test_c3d16065a_trace_integrates_nonuniform_timestamps_exactly(self):
        r = c3d16065a_trace_conduction_loss_at_times(
            [0.0, 1.0, 3.0], [0.0, 2.0, 4.0], 25.0)
        self.assertAlmostEqual(r["average_current_A"], 7.0 / 3.0)
        self.assertAlmostEqual(r["rms_current_A"], math.sqrt(20.0 / 3.0))
        self.assertAlmostEqual(r["conduction_energy_J"], 7.085)
        self.assertAlmostEqual(r["average_conduction_W"], 7.085 / 3.0)
        self.assertAlmostEqual(r["conduction_fraction"], 1.0)
        with self.assertRaises(ValueError):
            c3d16065a_trace_conduction_loss_at_times([0.0, 0.0], [1.0, 2.0], 25.0)
        with self.assertRaises(ValueError):
            c3d16065a_trace_conduction_loss_at_times([0.0, 1.0], [1.0, -1.0], 25.0)

    def test_c4d40120d_only_interpolates_its_20a_test_current(self):
        self.assertAlmostEqual(c4d40120d_forward_voltage_reference(100, 20), 1.85)
        with self.assertRaises(ValueError):
            c4d40120d_forward_voltage_reference(100, 12)


if __name__ == "__main__":
    unittest.main()
