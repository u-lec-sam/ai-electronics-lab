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
if __name__=="__main__": unittest.main()
