import math
import unittest
from evals.three_phase_cap_input import simulate_capacitor_input_rectifier


class CapacitorInputPhaseResolvedTests(unittest.TestCase):
    def test_nominal_case_conserves_phase_kcl_and_has_finite_states(self):
        r = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6)
        for key in ("vdc_min_V", "vdc_max_V", "vdc_mean_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A"):
            self.assertTrue(math.isfinite(r[key]))
        self.assertGreater(r["vdc_min_V"], 0.0)
        self.assertGreaterEqual(r["rectifier_peak_A"], r["rectifier_rms_A"])
        self.assertLess(r["max_phase_kcl_error_A"], 1e-10)
        self.assertGreater(r["commutation_events"], 0)


    def test_three_diode_overlap_in_current_carrying_commutation_case(self):
        r = simulate_capacitor_input_rectifier(
            line_voltage_V=380.0, frequency_Hz=50.0,
            phase_resistance_ohm=1.0, phase_inductance_H=0.005,
            capacitance_F=2200e-6, load_power_W=1000.0,
            timestep_s=2e-6, cycles=1,
            initial_dc_voltage_V=520.0, initial_current_A=2.0,
        )
        self.assertGreater(r["commutation_events"], 0)
        self.assertGreater(r["three_diode_sample_fraction"], 0.0)
        self.assertLess(r["max_phase_kcl_error_A"], 1e-10)

    def test_qrr_is_bounded_triangular_stress_only_input(self):
        base = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6)
        qrr = 1e-6
        trr = 4e-6
        with_qrr = simulate_capacitor_input_rectifier(
            cycles=3, timestep_s=2e-6, qrr_C=qrr, trr_s=trr,
        )
        self.assertAlmostEqual(with_qrr["qrr_peak_A"], 2*qrr/trr, delta=1e-12)
        self.assertEqual(with_qrr["qrr_event_count"], with_qrr["commutation_events"])
        # Qrr is deliberately decoupled from the ideal source/capacitor state.
        self.assertAlmostEqual(with_qrr["vdc_mean_V"], base["vdc_mean_V"], delta=1e-12)
        self.assertAlmostEqual(with_qrr["rectifier_peak_A"], base["rectifier_peak_A"], delta=1e-12)

    def test_more_source_inductance_limits_current_slew_and_changes_ripple(self):
        low = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6, phase_inductance_H=0.00025)
        high = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6, phase_inductance_H=0.001)
        self.assertGreater(low["rectifier_peak_A"], high["rectifier_peak_A"])
        self.assertGreater(low["capacitor_rms_A"], 0.0)
        self.assertGreater(high["capacitor_rms_A"], 0.0)

    def test_capacitance_and_input_variants_are_independent_parameters(self):
        small = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6, capacitance_F=150e-6)
        large = simulate_capacitor_input_rectifier(cycles=3, timestep_s=2e-6, capacitance_F=330e-6)
        self.assertGreater(small["vdc_ripple_pp_V"], 0.0)
        self.assertGreater(large["vdc_ripple_pp_V"], 0.0)
        self.assertNotAlmostEqual(small["vdc_ripple_pp_V"], large["vdc_ripple_pp_V"], delta=1e-6)

    def test_invalid_physical_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_capacitor_input_rectifier(capacitance_F=0)
        with self.assertRaises(ValueError):
            simulate_capacitor_input_rectifier(qrr_C=-1e-6)
        with self.assertRaises(ValueError):
            simulate_capacitor_input_rectifier(timestep_s=1e-9, cycles=1, frequency_Hz=50,
                                               line_voltage_V=380, phase_inductance_H=0.0005,
                                               capacitance_F=220e-6, load_power_W=1000,
                                               diode_drop_V=1, trr_s=0)


