import math
import time
import unittest
from bisect import bisect_right

from evals.three_phase_cap_input_active_set_reference import simulate_active_set_reference
from evals.three_phase_cap_input_six_diode import (
    simulate_six_diode_cap_input,
    simulate_six_diode_cap_input_rk4_reference,
    analyze_three_phase_harmonics,
)
from evals.lian_2008_resistive_load_reference import solve_lian_2008_dcm
from evals.phase_current_events import compare_hysteretic_event_times, hysteretic_conduction_events
from evals.test_chapter07_dc_link_inverter import (
    simulate_three_phase_rectifier_dc_equivalent,
    simulate_three_phase_rectifier_phase_resolved,
)


def _relative_rms_error(actual, reference):
    scale = math.sqrt(sum(value * value for value in reference) / len(reference))
    error = math.sqrt(sum((actual[i] - reference[i]) ** 2 for i in range(len(reference))) / len(reference))
    return error / max(scale, 1e-12)


def _interpolate_lian_segment(rows, time_s, column):
    times = [row[0] for row in rows]
    index = max(0, min(bisect_right(times, time_s) - 1, len(rows) - 2))
    left, right = rows[index], rows[index + 1]
    fraction = (time_s - left[0]) / (right[0] - left[0])
    return left[column] + fraction * (right[column] - left[column])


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
        started = time.perf_counter()
        print("RK4_CROSSCHECK_START stage=coarse-midpoint cycles=3 dt_s=5e-7", flush=True)
        stage_started = time.perf_counter()
        coarse = simulate_six_diode_cap_input(cycles=3, timestep_s=0.5e-6)
        print(f"RK4_CROSSCHECK_DONE stage=coarse-midpoint wall_s={time.perf_counter()-stage_started:.3f}", flush=True)

        print("RK4_CROSSCHECK_START stage=fine-midpoint cycles=3 dt_s=2.5e-7", flush=True)
        stage_started = time.perf_counter()
        fine = simulate_six_diode_cap_input(cycles=3, timestep_s=0.25e-6, return_waveform=True)
        print(f"RK4_CROSSCHECK_DONE stage=fine-midpoint wall_s={time.perf_counter()-stage_started:.3f}", flush=True)

        print("RK4_CROSSCHECK_START stage=fine-rk4-reference cycles=3 dt_s=2.5e-7", flush=True)
        stage_started = time.perf_counter()
        reference = simulate_six_diode_cap_input_rk4_reference(
            cycles=3, timestep_s=0.25e-6, return_waveform=True,
        )
        print(f"RK4_CROSSCHECK_DONE stage=fine-rk4-reference wall_s={time.perf_counter()-stage_started:.3f}", flush=True)
        print(f"RK4_CROSSCHECK_TOTAL wall_s={time.perf_counter()-started:.3f}", flush=True)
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
        # Interpolate actual hysteresis threshold crossings; match near-simultaneous
        # phase transitions by physical identity rather than incidental list order.
        print("RESISTIVE_ZERO_TEST_STAGE reference-start", flush=True)
        t0 = time.perf_counter()
        lian = solve_lian_2008_dcm()
        print(f"RESISTIVE_ZERO_TEST_STAGE reference-done wall_s={time.perf_counter()-t0:.3f}", flush=True)
        common = dict(
            line_voltage_V=lian["line_voltage_rms_V"], frequency_Hz=lian["frequency_Hz"],
            phase_resistance_ohm=lian["phase_resistance_ohm"],
            phase_inductance_H=lian["phase_inductance_H"], capacitance_F=lian["capacitance_F"],
            load_model="equivalent_resistive", load_resistance_ohm=lian["load_resistance_ohm"],
            diode_drop_V=0.0, phase_angle_rad=-math.pi/6, cycles=1,
            initial_dc_voltage_V=lian["periodic_bus_boundary_V"], return_waveform=True,
        )
        steps = (0.125e-6, 0.0625e-6, 0.03125e-6, 0.015625e-6)
        event_sets = []
        for step in steps:
            print(f"RESISTIVE_ZERO_TEST_STAGE simulation-start dt_s={step:.9g}", flush=True)
            started = time.perf_counter()
            run = simulate_six_diode_cap_input(**common, timestep_s=step)
            events = hysteretic_conduction_events(
                run["waveform"], step, run["transition_on_A"], run["transition_off_A"]
            )
            print(
                f"RESISTIVE_ZERO_TEST_STAGE simulation-done dt_s={step:.9g} "
                f"wall_s={time.perf_counter()-started:.3f} "
                f"raw_zero_crossings={len(run['phase_current_zero_events_s'])} "
                f"hysteretic_events={len(events)}", flush=True,
            )
            event_sets.append(events)
        self.assertEqual([len(x) for x in event_sets], [24,24,24,24])
        for left,right,limit,label in (
            (event_sets[1],event_sets[3],15e-6,"coarse-to-fine"),
            (event_sets[2],event_sets[3],7e-6,"medium-to-fine"),
            (event_sets[0],event_sets[1],15e-6,"legacy-coarse-to-refined-coarse"),
        ):
            detail, maximum, same_counts = compare_hysteretic_event_times(left,right)
            delta_us = "None" if maximum is None else f"{maximum*1e6:.6g}"
            print(
                f"RESISTIVE_ZERO_EVENT_MATCH {label}: counts_match={same_counts} "
                f"max_delta_us={delta_us} per_identity={detail}", flush=True,
            )
            self.assertTrue(same_counts, f"{label}: event identity/count mismatch: {detail}")
            self.assertLess(maximum,limit,f"{label}: event timing delta exceeds tolerance")
        legacy_detail, legacy_maximum, legacy_counts = compare_hysteretic_event_times(
            event_sets[0], event_sets[2]
        )
        legacy_delta_us = "None" if legacy_maximum is None else f"{legacy_maximum*1e6:.6g}"
        print(
            f"RESISTIVE_ZERO_EVENT_LEGACY_GRID coarse_125ns_to_fine_31p25ns: "
            f"counts_match={legacy_counts} max_delta_us={legacy_delta_us} "
            f"per_identity={legacy_detail}", flush=True,
        )

    def test_resistive_load_transition_hysteresis_is_diagnostic_only(self):
        lian = solve_lian_2008_dcm()
        common = dict(
            line_voltage_V=lian["line_voltage_rms_V"],
            frequency_Hz=lian["frequency_Hz"],
            phase_resistance_ohm=lian["phase_resistance_ohm"],
            phase_inductance_H=lian["phase_inductance_H"],
            capacitance_F=lian["capacitance_F"],
            load_model="equivalent_resistive",
            load_resistance_ohm=lian["load_resistance_ohm"],
            diode_drop_V=0.0,
            phase_angle_rad=-math.pi / 6.0,
            timestep_s=0.25e-6,
            cycles=1,
            initial_dc_voltage_V=lian["periodic_bus_boundary_V"],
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


    def test_harmonic_analyzer_recovers_known_balanced_fundamental_and_dc_ripple(self):
        count = 6000
        frequency = 60.0
        timestep = 1.0 / (frequency * count)
        current_peak = 7.0
        dc_voltage = 500.0
        sixth_harmonic_peak = 4.0
        samples = []
        for index in range(count):
            angle = 2.0 * math.pi * index / count
            phases = (
                current_peak * math.sin(angle),
                current_peak * math.sin(angle - 2.0 * math.pi / 3.0),
                current_peak * math.sin(angle + 2.0 * math.pi / 3.0),
            )
            bus = dc_voltage + sixth_harmonic_peak * math.cos(6.0 * angle)
            samples.append((bus, 0.0, 0.0, phases))
        result = analyze_three_phase_harmonics(
            samples, frequency_Hz=frequency, timestep_s=timestep)
        current = result["space_vector_current_harmonics_A"]
        voltage = result["dc_voltage_harmonics_V"]
        self.assertAlmostEqual(current["1"], current_peak, places=10)
        for order in ("-17", "-11", "-5", "7", "13", "19"):
            self.assertLess(current[order], 1e-10, f"current harmonic h={order}")
        self.assertAlmostEqual(voltage["0"], dc_voltage, places=10)
        self.assertAlmostEqual(voltage["6"], sixth_harmonic_peak, places=10)
        for order in ("12", "18"):
            self.assertLess(voltage[order], 1e-10, f"DC voltage harmonic h={order}")

    def test_lian_matched_full_six_diode_waveforms_and_harmonics(self):
        # Integer samples per line cycle avoid Fourier-window leakage.
        step = 1.0 / (60.0 * 30000.0)
        lian = solve_lian_2008_dcm(integration_step_s=step, return_waveform=True)
        parameters = dict(
            line_voltage_V=lian["line_voltage_rms_V"],
            frequency_Hz=lian["frequency_Hz"],
            phase_resistance_ohm=lian["phase_resistance_ohm"],
            phase_inductance_H=lian["phase_inductance_H"],
            capacitance_F=lian["capacitance_F"],
            load_model="equivalent_resistive",
            load_resistance_ohm=lian["load_resistance_ohm"],
            diode_drop_V=0.0,
            phase_angle_rad=-math.pi / 6.0,
            timestep_s=step,
            cycles=1,
            initial_dc_voltage_V=lian["periodic_bus_boundary_V"],
            return_waveform=True,
        )
        production = simulate_six_diode_cap_input(**parameters)
        active_set = simulate_active_set_reference(**parameters)
        self.assertEqual(production["load_model"], "equivalent_resistive")
        self.assertEqual(active_set["load_model"], "equivalent_resistive")
        self.assertEqual(len(production["waveform"]), len(active_set["waveform"]))

        # Compare the full six-diode bus/rectifier/capacitor traces against
        # the independently integrated two-diode DCM segment repeated 6x.
        period6 = 1.0 / (6.0 * lian["frequency_Hz"])
        start_index = 0
        lian_rows = lian["waveform"]
        lian_waveform_errors = {}
        comparisons = []
        for column, lian_column, limit in ((0, 1, 0.01), (1, 2, 0.12), (2, 3, 0.12)):
            actual, expected = [], []
            for index, sample in enumerate(production["waveform"]):
                absolute_time = (start_index + index) * step
                local_time = (absolute_time - 1.0 / lian["frequency_Hz"]) % period6
                actual.append(sample[column])
                expected.append(_interpolate_lian_segment(lian_rows, local_time, lian_column))
            error = _relative_rms_error(actual, expected)
            lian_waveform_errors[column] = error
            comparisons.append((column, limit, error))
        print("Lian reduced DCM waveform relative RMS errors:", lian_waveform_errors)
        for column, limit, error in comparisons:
            self.assertLess(error, limit, f"Lian reduced DCM waveform column {column}")

        # Compare all phase and six diode branch traces between the production
        # midpoint solver and independently formulated active-set RK4 MNA.
        left, right = production["waveform"], active_set["waveform"]
        for column, limit in ((0, 0.01), (1, 0.12), (2, 0.12)):
            self.assertLess(_relative_rms_error(
                [row[column] for row in left], [row[column] for row in right]), limit,
                f"active-set waveform column {column}")
        for phase in range(3):
            self.assertLess(_relative_rms_error(
                [row[3][phase] for row in left], [row[3][phase] for row in right]), 0.12,
                f"active-set phase current {phase}")
        for branch in (4, 5):
            for diode in range(3):
                self.assertLess(_relative_rms_error(
                    [row[branch][diode] for row in left],
                    [row[branch][diode] for row in right]), 0.12,
                    f"active-set diode branch {branch}:{diode}")

        # Compare MNA current/voltage harmonics and the DC-link spectrum to
        # the reduced Lian DCM reference under identical electrical conditions.
        production_h = analyze_three_phase_harmonics(
            left, frequency_Hz=lian["frequency_Hz"], timestep_s=step)
        active_set_h = analyze_three_phase_harmonics(
            right, frequency_Hz=lian["frequency_Hz"], timestep_s=step)
        for order, expected in active_set_h["space_vector_current_harmonics_A"].items():
            actual = production_h["space_vector_current_harmonics_A"][order]
            self.assertLess(abs(actual - expected), max(0.05, 0.12 * expected),
                            f"current harmonic h={order}")
        for order, expected in active_set_h["dc_voltage_harmonics_V"].items():
            actual = production_h["dc_voltage_harmonics_V"][order]
            self.assertLess(abs(actual - expected), max(0.2, 0.12 * expected),
                            f"DC voltage harmonic h={order}")
        for order, expected in lian["dc_voltage_harmonics_V"].items():
            actual = production_h["dc_voltage_harmonics_V"][order]
            self.assertLess(abs(actual - expected), max(0.3, 0.12 * expected),
                            f"Lian DC voltage harmonic h={order}")


if __name__ == "__main__":
    unittest.main()
