import unittest
from evals.lian_2008_resistive_load_reference import iterate_transient_segments, solve_lian_2008_dcm

class Lian2008ResistiveLoadTests(unittest.TestCase):
    def test_published_table_i_switching_instants_and_bus_voltage(self):
        x=solve_lian_2008_dcm(integration_step_s=.25e-6)
        self.assertAlmostEqual(x["turn_on_gamma_s"],.72553e-3,delta=2e-6)
        self.assertAlmostEqual(x["conduction_eta_s"],1.6030e-3,delta=2e-6)
        self.assertAlmostEqual(x["turn_off_from_reference_s"],2.32853e-3,delta=3e-6)
        self.assertAlmostEqual(x["bus_at_turn_on_V"],284.7951,delta=.03)
        self.assertLess(abs(x["periodic_residual_V"]),1e-8)
        self.assertEqual(x["load_model"],"equivalent_resistive")

    def test_switching_events_converge_under_step_refinement(self):
        a=solve_lian_2008_dcm(integration_step_s=.50e-6)
        b=solve_lian_2008_dcm(integration_step_s=.25e-6)
        c=solve_lian_2008_dcm(integration_step_s=.125e-6)
        for k in ("turn_on_gamma_s","conduction_eta_s"):
            self.assertLess(abs(a[k]-c[k]),.5e-6,k)
            self.assertLess(abs(b[k]-c[k]),.25e-6,k)
        self.assertLess(abs(a["bus_at_turn_on_V"]-c["bus_at_turn_on_V"]),.02)

    def test_long_transient_segment_iteration_reaches_periodic_state(self):
        ref=solve_lian_2008_dcm(integration_step_s=.25e-6)
        transient=iterate_transient_segments(integration_step_s=.25e-6,max_segments=120)
        self.assertLessEqual(transient["segments"],120)
        self.assertLess(abs(transient["periodic_bus_boundary_V"]-ref["periodic_bus_boundary_V"]),2e-7)
        self.assertLess(abs(transient["turn_on_gamma_s"]-ref["turn_on_gamma_s"]),.1e-6)
        self.assertLess(abs(transient["conduction_eta_s"]-ref["conduction_eta_s"]),.1e-6)


    def test_resistive_load_steady_state_waveform_metrics_are_reported(self):
        x=solve_lian_2008_dcm(integration_step_s=.25e-6,return_waveform=True)
        self.assertGreater(len(x["waveform"]),1000)
        self.assertTrue(all(len(row)==4 for row in x["waveform"]))
        for key in ("vdc_mean_V","vdc_ripple_pp_V","rectifier_peak_A",
                    "rectifier_rms_A","capacitor_rms_A"):
            self.assertGreater(x[key],0.0,key)

if __name__=="__main__":
    unittest.main()
