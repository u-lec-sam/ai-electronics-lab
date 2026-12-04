"""Synthetic tests for PWR-01/PWR-02 trace extraction and coupled thermal response."""
import math
import unittest
from scripts.ael002_switching_event_thermal import (
    accumulate_boost_switch_trace, accumulate_three_phase_leg_currents,
    simulate_coupled_transient_thermal, simulate_coupled_transient_thermal_multipole,
    accumulate_single_phase_bridge_diode_trace,
)


class SwitchingEventThermalTests(unittest.TestCase):
    def test_pwr01_boost_switch_diode_rms_and_edges(self):
        s=[{"inductor_current_A":2.0,"switch_gate":False},
           {"inductor_current_A":4.0,"switch_gate":True},
           {"inductor_current_A":3.0,"switch_gate":True},
           {"inductor_current_A":3.0,"switch_gate":False}]
        r=accumulate_boost_switch_trace(s,1e-6)
        self.assertAlmostEqual(r["boost_switch"]["rms_A"],2.5)
        self.assertAlmostEqual(r["boost_diode"]["rms_A"],math.sqrt(13/4))
        self.assertEqual([e["transition"] for e in r["switching_events"]],["turn_on","turn_off"])
        self.assertEqual([e["event_current_A"] for e in r["switching_events"]],[4.0,3.0])


    def test_pwr01_single_phase_bridge_diode_current_histograms(self):
        samples = [
            {"line_voltage_V": 100.0, "line_current_A": 2.0},
            {"line_voltage_V": -100.0, "line_current_A": -4.0},
            {"line_voltage_V": 100.0, "line_current_A": 6.0},
            {"line_voltage_V": -100.0, "line_current_A": -8.0},
        ]
        r = accumulate_single_phase_bridge_diode_trace(samples, [0, 4, 8, 10])
        branches = r["diode_branches"]
        self.assertAlmostEqual(branches["D_A_POS"]["rms_A"], math.sqrt(10.0))
        self.assertAlmostEqual(branches["D_A_NEG"]["rms_A"], math.sqrt(20.0))
        self.assertEqual(r["current_histograms"]["D_A_POS"]["counts"], [3, 1, 0])
        self.assertEqual(r["current_histograms"]["D_A_NEG"]["counts"], [2, 1, 1])

    def test_pwr01_bridge_rejects_nonpassive_current_sign(self):
        with self.assertRaises(ValueError):
            accumulate_single_phase_bridge_diode_trace(
                [{"line_voltage_V": 100.0, "line_current_A": -1.0}], [0, 2])

    def test_pwr02_six_transistor_six_diode_sign_partition(self):
        s=[
          {"phase_currents_A":[4,-5,0],"upper_gates":[True,False,False],"lower_gates":[False,True,True]},
          {"phase_currents_A":[-2,3,-4],"upper_gates":[True,False,False],"lower_gates":[False,True,True]},
          {"phase_currents_A":[3,-2,1],"upper_gates":[False,False,False],"lower_gates":[False,True,False]}]
        b=accumulate_three_phase_leg_currents(s,2e-6)["device_branches"]
        self.assertAlmostEqual(b["U_upper_transistor"]["rms_A"],math.sqrt(16/3))
        self.assertAlmostEqual(b["U_upper_diode"]["rms_A"],math.sqrt(4/3))
        self.assertAlmostEqual(b["V_lower_transistor"]["rms_A"],math.sqrt(29/3))
        self.assertAlmostEqual(b["V_lower_diode"]["rms_A"],math.sqrt(9/3))
        self.assertAlmostEqual(b["W_lower_transistor"]["rms_A"],math.sqrt(16/3))
        self.assertAlmostEqual(b["W_lower_diode"]["rms_A"],math.sqrt(1/3))
        self.assertEqual(len(b),12)

    def test_pwr02_six_transistor_six_diode_histograms(self):
        samples = [
            {"phase_currents_A":[4,-5,0],"upper_gates":[True,False,False],"lower_gates":[False,True,True]},
            {"phase_currents_A":[-2,3,-4],"upper_gates":[True,False,False],"lower_gates":[False,True,True]},
            {"phase_currents_A":[3,-2,1],"upper_gates":[False,False,False],"lower_gates":[False,True,False]},
        ]
        result = accumulate_three_phase_leg_currents(samples, 2e-6, [0, 2, 4, 6])
        histograms = result["current_histograms"]
        self.assertEqual(len(histograms), 12)
        self.assertEqual(set(histograms), set(result["device_branches"]))
        self.assertEqual(histograms["U_upper_transistor"]["counts"], [2, 0, 1])
        self.assertEqual(histograms["U_upper_transistor"]["sample_count"], 3)
        self.assertEqual(sum(histograms["W_lower_diode"]["counts"])
                         + histograms["W_lower_diode"]["underflow_count"]
                         + histograms["W_lower_diode"]["overflow_count"], 3)
        with self.assertRaises(ValueError):
            accumulate_three_phase_leg_currents(samples, 2e-6, [0, 4, 2])

    def test_gate_edges_are_currents_not_invented_energy(self):
        s=[
          {"phase_currents_A":[4,-5,0],"upper_gates":[False]*3,"lower_gates":[False]*3},
          {"phase_currents_A":[4.5,-5.5,0],"upper_gates":[True,False,False],"lower_gates":[False,True,False]},
          {"phase_currents_A":[3.5,-4.5,0],"upper_gates":[False]*3,"lower_gates":[False]*3}]
        e=accumulate_three_phase_leg_currents(s,1e-6)["switching_events"]
        self.assertEqual(len(e),4)
        self.assertTrue(all("energy lookup not performed" in x["source"] for x in e))
        self.assertEqual({x["transition"] for x in e},{"turn_on","turn_off"})

    def test_invalid_gate_states_and_boost_current_are_rejected(self):
        bad=[{"phase_currents_A":[1,0,0],"upper_gates":[True,False,False],"lower_gates":[True,False,False]}]
        with self.assertRaises(ValueError): accumulate_three_phase_leg_currents(bad,1e-6)
        with self.assertRaises(ValueError): accumulate_boost_switch_trace([{"inductor_current_A":-1,"switch_gate":False}],1e-6)

    def test_shared_heatsink_coupling_and_decay(self):
        r=simulate_coupled_transient_thermal([[10,0],[0,10],[0,0],[0,0]],1.0,25.0,
            [[1.0,0.5],[0.5,1.0]],[[2.0,2.0],[2.0,2.0]])
        t=r["junction_temperature_C"]
        self.assertGreater(t[0][0],25.0)
        self.assertGreater(t[1][0],t[0][0])
        self.assertGreater(t[1][1],25.0)
        self.assertLess(t[3][0],t[1][0])
        self.assertEqual(len(r["peak_junction_temperature_C"]),2)

    def test_thermal_inputs_reject_nonphysical_values(self):
        with self.assertRaises(ValueError):
            simulate_coupled_transient_thermal([[1]],1.0,25.0,[[1.0]],[[0.0]])
        with self.assertRaises(ValueError):
            simulate_coupled_transient_thermal([[1,2]],1.0,25.0,[[1.0]],[[1.0]])



    def test_multi_pole_shared_heatsink_transfer(self):
        poles = [
            [
                [{"r_theta_K_per_W": 0.2, "tau_s": 0.1},
                 {"r_theta_K_per_W": 0.3, "tau_s": 1.0}],
                [{"r_theta_K_per_W": 0.05, "tau_s": 0.2}],
            ],
            [
                [{"r_theta_K_per_W": 0.04, "tau_s": 0.3}],
                [{"r_theta_K_per_W": 0.25, "tau_s": 0.1},
                 {"r_theta_K_per_W": 0.25, "tau_s": 0.8}],
            ],
        ]
        result = simulate_coupled_transient_thermal_multipole(
            [[10.0, 0.0], [10.0, 10.0], [0.0, 10.0]],
            0.1, 25.0, poles)
        self.assertEqual(result["device_count"], 2)
        self.assertGreater(result["peak_junction_temperature_C"][0], 25.0)
        self.assertGreater(result["peak_junction_temperature_C"][1], 25.0)
        self.assertEqual(result["model"], "multi-pole N×N Foster source-to-junction transfer")

    def test_multi_pole_thermal_rejects_missing_path(self):
        with self.assertRaises(ValueError):
            simulate_coupled_transient_thermal_multipole(
                [[1.0]], 0.1, 25.0, [[[]]])


if __name__=="__main__": unittest.main()
