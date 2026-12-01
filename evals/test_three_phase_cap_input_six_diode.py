import math
import unittest

from evals.three_phase_cap_input_active_set_reference import simulate_active_set_reference
from evals.three_phase_cap_input_six_diode import (
    simulate_six_diode_cap_input,
    simulate_six_diode_cap_input_rk4_reference,
)
from evals.test_chapter07_dc_link_inverter import (
    simulate_three_phase_rectifier_dc_equivalent,
    simulate_three_phase_rectifier_phase_resolved,
)


class SixDiodeCapacitorInputTests(unittest.TestCase):
    def test_six_branch_currents_kcl_and_simultaneous_group_transitions(self):
        result = simulate_six_diode_cap_input(cycles=3, timestep_s=1e-6, return_waveform=True)
        for key in ("vdc_min_V", "vdc_max_V", "vdc_mean_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A", "diode_peak_A"):
            self.assertTrue(math.isfinite(result[key]))
        self.assertGreater(result["vdc_min_V"], 0.0)
        self.assertGreater(result["rectifier_peak_A"], result["rectifier_rms_A"])
        self.assertLess(result["max_phase_kcl_error_A"], 1e-10)
        self.assertEqual(len(result["upper_diode_rms_A"]), 3)
        self.assertEqual(len(result["lower_diode_rms_A"]), 3)
        self.assertGreater(result["upper_group_switches"], 0)
        self.assertGreater(result["lower_group_switches"], 0)
        self.assertGreater(result["simultaneous_group_switch_samples"], 0)
        for sample in result["waveform"]:
            upper, lower = sample[4], sample[5]
            self.assertAlmostEqual(sum(upper), sum(lower), delta=1e-10)
            for phase in range(3):
                self.assertFalse(upper[phase] > 1e-12 and lower[phase] > 1e-12)

    def test_qrr_is_stress_only_and_does_not_change_electrical_waveforms(self):
        base = simulate_six_diode_cap_input(cycles=3, timestep_s=1e-6)
        stressed = simulate_six_diode_cap_input(
            cycles=3, timestep_s=1e-6, qrr_C=1e-6, trr_s=4e-6,
        )
        self.assertAlmostEqual(stressed["qrr_peak_A"], 0.5, delta=1e-12)
        self.assertGreater(stressed["qrr_event_count"], 0)
        self.assertFalse(stressed["qrr_feedback_enabled"])
        for key in ("vdc_mean_V", "rectifier_peak_A", "rectifier_rms_A", "capacitor_rms_A"):
            self.assertAlmostEqual(base[key], stressed[key], delta=1e-12)

    def test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence(self):
        coarse = simulate_six_diode_cap_input(cycles=3, timestep_s=0.5e-6)
        fine = simulate_six_diode_cap_input(cycles=3, timestep_s=0.25e-6, return_waveform=True)
        reference = simulate_six_diode_cap_input_rk4_reference(
            cycles=3, timestep_s=0.25e-6, return_waveform=True,
        )
        for key in ("vdc_mean_V", "vdc_ripple_pp_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A"):
            scale = max(abs(fine[key]), 1e-12)
            self.assertLess(abs(coarse[key] - fine[key]) / scale, 0.06, key)
            self.assertLess(abs(reference[key] - fine[key]) / scale, 0.06, key)

        midpoint_wave = fine["waveform"]
        rk4_wave = reference["waveform"]
        self.assertEqual(len(midpoint_wave), len(rk4_wave))
        for column, limit in ((0, 0.01), (1, 0.12), (2, 0.12)):
            ref_rms = math.sqrt(sum(row[column]**2 for row in rk4_wave) / len(rk4_wave))
            error_rms = math.sqrt(sum((midpoint_wave[i][column] - rk4_wave[i][column])**2
                                      for i in range(len(rk4_wave))) / len(rk4_wave))
            self.assertLess(error_rms / max(ref_rms, 1e-12), limit)
        for phase in range(3):
            ref_rms = math.sqrt(sum(row[3][phase]**2 for row in rk4_wave) / len(rk4_wave))
            error_rms = math.sqrt(sum((midpoint_wave[i][3][phase] - rk4_wave[i][3][phase])**2
                                      for i in range(len(rk4_wave))) / len(rk4_wave))
            self.assertLess(error_rms / max(ref_rms, 1e-12), 0.12)
        for branch in (4, 5):
            for diode in range(3):
                ref_rms = math.sqrt(sum(row[branch][diode]**2 for row in rk4_wave) / len(rk4_wave))
                error_rms = math.sqrt(sum((midpoint_wave[i][branch][diode] - rk4_wave[i][branch][diode])**2
                                          for i in range(len(rk4_wave))) / len(rk4_wave))
                self.assertLess(error_rms / max(ref_rms, 1e-12), 0.12)


    def test_independent_active_set_mna_reference_matches_dynamic_waveforms(self):
        # The reference enumerates six diode states and solves the floating
        # neutral algebraically; it does not reuse the production bisection RHS.
        model = simulate_six_diode_cap_input(
            cycles=2, timestep_s=0.5e-6, return_waveform=True,
        )
        reference = simulate_active_set_reference(
            cycles=2, timestep_s=0.5e-6, return_waveform=True,
        )
        self.assertEqual(model["load_model"], "constant_power")
        self.assertEqual(reference["load_model"], "constant_power")
        for key in ("vdc_mean_V", "vdc_ripple_pp_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A"):
            scale = max(abs(reference[key]), 1e-12)
            self.assertLess(abs(model[key] - reference[key]) / scale, 0.08, key)
        left, right = model["waveform"], reference["waveform"]
        self.assertEqual(len(left), len(right))
        for column, limit in ((0, 0.01), (1, 0.12), (2, 0.12)):
            ref_rms = math.sqrt(sum(row[column]**2 for row in right) / len(right))
            error = math.sqrt(sum((left[i][column] - right[i][column])**2
                                  for i in range(len(right))) / len(right))
            self.assertLess(error / max(ref_rms, 1e-12), limit, f"waveform column {column}")
        for phase in range(3):
            ref_rms = math.sqrt(sum(row[3][phase]**2 for row in right) / len(right))
            error = math.sqrt(sum((left[i][3][phase] - right[i][3][phase])**2
                                  for i in range(len(right))) / len(right))
            self.assertLess(error / max(ref_rms, 1e-12), 0.12, f"phase {phase}")
        for sample in right:
            self.assertLess(abs(sum(sample[3])), 1e-10)
            self.assertAlmostEqual(sum(sample[4]), sum(sample[5]), delta=1e-10)
            for phase in range(3):
                self.assertFalse(sample[4][phase] > 1e-12 and sample[5][phase] > 1e-12)

    def test_three_level_timestep_refinement(self):
        # Three successively halved time steps test the waveform metrics,
        # not just agreement between two integrators at one common step.
        coarse = simulate_six_diode_cap_input(cycles=1, timestep_s=0.5e-6)
        medium = simulate_six_diode_cap_input(cycles=1, timestep_s=0.25e-6)
        fine = simulate_six_diode_cap_input(cycles=1, timestep_s=0.125e-6)
        for key in ("vdc_mean_V", "vdc_ripple_pp_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A"):
            scale = max(abs(fine[key]), 1e-12)
            self.assertLess(abs(coarse[key] - fine[key]) / scale, 0.10, key)
            self.assertLess(abs(medium[key] - fine[key]) / scale, 0.06, key)

    def test_dc_side_equivalent_and_continuous_choke_models_remain_distinct(self):
        phase = simulate_six_diode_cap_input(cycles=3, timestep_s=0.5e-6)
        dc_side = simulate_three_phase_rectifier_dc_equivalent(
            timestep_s=0.5e-6, cycles=3,
        )
        choke = simulate_three_phase_rectifier_phase_resolved(
            timestep_s=2e-6, cycles=4,
        )
        dc_side_midrange_V = 0.5 * (dc_side["v_max"] + dc_side["v_min"])
        self.assertLess(abs(phase["vdc_mean_V"] - dc_side_midrange_V), 10.0)
        self.assertGreater(abs(phase["rectifier_peak_A"] - dc_side["rectifier_peak_A"]), 0.1)
        self.assertGreater(abs(phase["capacitor_rms_A"] - dc_side["capacitor_rms_A"]), 0.1)
        self.assertAlmostEqual(choke["average_dc_voltage_V"], 510.159, delta=0.05)
        self.assertGreater(choke["overlap_angle_avg_deg"], 0.0)



    def test_transition_hysteresis_is_diagnostic_and_does_not_change_waveforms(self):
        low = simulate_six_diode_cap_input(
            cycles=2, timestep_s=0.5e-6, return_waveform=True,
            transition_on_A=0.5, transition_off_A=0.25, qrr_C=1e-6,
        )
        high = simulate_six_diode_cap_input(
            cycles=2, timestep_s=0.5e-6, return_waveform=True,
            transition_on_A=50.0, transition_off_A=25.0, qrr_C=1e-6,
        )
        self.assertEqual(low["waveform"], high["waveform"])
        self.assertEqual(low["phase_current_zero_events_s"], high["phase_current_zero_events_s"])
        self.assertNotEqual(low["upper_group_switches"], high["upper_group_switches"])
        self.assertFalse(low["qrr_feedback_enabled"])
        self.assertFalse(high["qrr_feedback_enabled"])

    def test_constant_power_case_remains_the_default(self):
        result = simulate_six_diode_cap_input(cycles=2, timestep_s=1e-6)
        self.assertEqual(result["load_model"], "constant_power")
        self.assertEqual(result["load_power_W"], 1000.0)


    def test_equivalent_resistive_load_matches_independent_active_set_mna(self):
        parameters = dict(
            line_voltage_V=120.0 * math.sqrt(3.0),
            frequency_Hz=60.0,
            phase_resistance_ohm=0.001,
            phase_inductance_H=0.1e-3,
            capacitance_F=1000e-6,
            load_model="equivalent_resistive",
            load_resistance_ohm=25.0,
            diode_drop_V=0.0,
            timestep_s=1.0e-6,
            cycles=2,
            initial_dc_voltage_V=285.0,
            return_waveform=True,
        )
        model = simulate_six_diode_cap_input(**parameters)
        reference = simulate_active_set_reference(**parameters)
        self.assertEqual(model["load_model"], "equivalent_resistive")
        self.assertEqual(reference["load_model"], "equivalent_resistive")
        self.assertEqual(model["load_resistance_ohm"], 25.0)
        self.assertEqual(reference["load_resistance_ohm"], 25.0)
        self.assertIn("equivalent_resistive", reference["model_scope"])
        for key in ("vdc_mean_V", "vdc_ripple_pp_V", "rectifier_peak_A",
                    "rectifier_rms_A", "capacitor_rms_A"):
            scale = max(abs(reference[key]), 1e-12)
            self.assertLess(abs(model[key] - reference[key]) / scale, 0.15, key)
        for sample in model["waveform"]:
            self.assertLess(abs(sum(sample[3])), 1e-10)
            self.assertAlmostEqual(sum(sample[4]), sum(sample[5]), delta=1e-10)
            for phase in range(3):
                self.assertFalse(sample[4][phase] > 1e-12 and sample[5][phase] > 1e-12)
        for sample in reference["waveform"]:
            self.assertLess(abs(sum(sample[3])), 1e-10)
            self.assertAlmostEqual(sum(sample[4]), sum(sample[5]), delta=1e-10)
            for phase in range(3):
                self.assertFalse(sample[4][phase] > 1e-12 and sample[5][phase] > 1e-12)


    def test_resistive_load_current_zero_event_timing_converges(self):
        common = dict(
            line_voltage_V=120.0 * math.sqrt(3.0),
            frequency_Hz=60.0,
            phase_resistance_ohm=0.001,
            phase_inductance_H=0.1e-3,
            capacitance_F=1000e-6,
            load_model="equivalent_resistive",
            load_resistance_ohm=25.0,
            diode_drop_V=0.0,
            cycles=1,
            initial_dc_voltage_V=285.0,
        )
        runs = [
            simulate_six_diode_cap_input(**common, timestep_s=step)
            for step in (0.50e-6, 0.25e-6, 0.125e-6)
        ]
        events = [run["phase_current_zero_events_s"] for run in runs]
        self.assertTrue(all(len(item) >= 3 for item in events))
        key_lists = [
            [(phase, direction) for _, phase, direction in item]
            for item in events
        ]
        self.assertEqual(key_lists[0], key_lists[1])
        self.assertEqual(key_lists[1], key_lists[2])
        for coarse, medium, fine in zip(events[0], events[1], events[2]):
            self.assertEqual(coarse[1:], fine[1:])
            self.assertEqual(medium[1:], fine[1:])
            self.assertLess(abs(coarse[0] - fine[0]), 0.75e-6)
            self.assertLess(abs(medium[0] - fine[0]), 0.40e-6)

    def test_resistive_load_transition_hysteresis_is_diagnostic_only(self):
        common = dict(
            line_voltage_V=120.0 * math.sqrt(3.0),
            frequency_Hz=60.0,
            phase_resistance_ohm=0.001,
            phase_inductance_H=0.1e-3,
            capacitance_F=1000e-6,
            load_model="equivalent_resistive",
            load_resistance_ohm=25.0,
            diode_drop_V=0.0,
            timestep_s=0.25e-6,
            cycles=1,
            initial_dc_voltage_V=285.0,
            return_waveform=True,
            qrr_C=1e-6,
        )
        low = simulate_six_diode_cap_input(
            **common, transition_on_A=0.5, transition_off_A=0.25,
        )
        high = simulate_six_diode_cap_input(
            **common, transition_on_A=50.0, transition_off_A=25.0,
        )
        self.assertEqual(low["waveform"], high["waveform"])
        self.assertEqual(low["phase_current_zero_events_s"], high["phase_current_zero_events_s"])
        self.assertNotEqual(low["upper_group_switches"], high["upper_group_switches"])
        self.assertNotEqual(low["lower_group_switches"], high["lower_group_switches"])
        self.assertFalse(low["qrr_feedback_enabled"])
        self.assertFalse(high["qrr_feedback_enabled"])

if __name__ == "__main__":
    unittest.main()
