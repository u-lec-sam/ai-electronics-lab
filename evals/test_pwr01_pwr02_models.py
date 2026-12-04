import unittest
from scripts.simulate_pwr01_boost_pfc import operating_point as pfc_point
from scripts.simulate_pwr02_afe_averaged import operating_point as afe_point, simulate as afe_sim

class PWR01Tests(unittest.TestCase):
    def test_nominal_current_and_bus_ripple(self):
        p=pfc_point(220.0,50.0)
        self.assertAlmostEqual(p["input_current_rms_A"],4.84,delta=0.03)
        self.assertAlmostEqual(p["dc_bus_ripple_pp_V"],17.8,delta=0.2)
    def test_voltage_sensitivity_monotonic(self):
        self.assertGreater(pfc_point(198.0,50.0)["input_current_rms_A"],
                           pfc_point(242.0,50.0)["input_current_rms_A"])
class PWR02Tests(unittest.TestCase):
    def test_operating_point(self):
        p=afe_point()
        self.assertGreater(p["svm_line_line_rms_limit_V"],380.0)
        self.assertAlmostEqual(p["dc_link_energy_J"],422.5,places=6)
    def test_averaged_current_loop(self):
        p=afe_sim()
        self.assertLess(abs(p["id_error_A"]),0.05)
        self.assertLess(p["iq_abs_A"],0.05)


class PWR02RegenerativeEnergyTests(unittest.TestCase):
    def test_capacitor_headroom_and_excess_energy(self):
        from scripts.simulate_pwr02_afe_averaged import regenerative_energy_balance
        r = regenerative_energy_balance(5000.0, 0.1, 2e-3, 650.0, 700.0)
        self.assertAlmostEqual(r["regenerative_energy_J"], 500.0, places=9)
        self.assertAlmostEqual(r["capacitor_headroom_J"], 67.5, places=9)
        self.assertAlmostEqual(r["capacitor_absorbed_J"], 67.5, places=9)
        self.assertAlmostEqual(r["energy_excess_beyond_voltage_window_J"], 432.5, places=9)
        self.assertGreater(r["unmanaged_cap_only_voltage_V"], 700.0)
        self.assertIn("ideal capacitor only", r["model_scope"])

    def test_zero_regeneration_has_no_energy_excess(self):
        from scripts.simulate_pwr02_afe_averaged import regenerative_energy_balance
        r = regenerative_energy_balance(0.0, 0.1, 2e-3, 650.0, 700.0)
        self.assertEqual(r["regenerative_energy_J"], 0.0)
        self.assertEqual(r["energy_excess_beyond_voltage_window_J"], 0.0)

    def test_invalid_bus_window_is_rejected(self):
        from scripts.simulate_pwr02_afe_averaged import regenerative_energy_balance
        with self.assertRaises(ValueError):
            regenerative_energy_balance(5000.0, 0.1, 2e-3, 700.0, 650.0)

    def test_negative_regeneration_is_rejected(self):
        from scripts.simulate_pwr02_afe_averaged import regenerative_energy_balance
        with self.assertRaises(ValueError):
            regenerative_energy_balance(-1.0, 0.1, 2e-3, 650.0, 700.0)

if __name__ == "__main__":
    unittest.main()
