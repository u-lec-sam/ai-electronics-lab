"""Focused tests for interpolated hysteresis events."""
import unittest
from evals.phase_current_events import compare_hysteretic_event_times, hysteretic_conduction_events

class HystereticEventTests(unittest.TestCase):
    def test_linear_threshold_crossings_are_interpolated(self):
        waveform=[(0,0,0,[0,0,0]),(1,0,0,[4,-4,0]),(2,0,0,[0,0,0])]
        events=hysteretic_conduction_events(waveform,1,2,1)
        by_key={(g,p,a):t for t,g,p,a in events}
        self.assertEqual(by_key[("upper",0,"on")],.5)
        self.assertEqual(by_key[("lower",1,"on")],.5)
        self.assertEqual(by_key[("upper",0,"off")],1.75)
        self.assertEqual(by_key[("lower",1,"off")],1.75)

    def test_matching_ignores_cross_phase_order(self):
        left=[(1.0,"lower",0,"off"),(1.000001,"upper",1,"off")]
        right=[(1.0000015,"upper",1,"off"),(1.0000005,"lower",0,"off")]
        detail,maximum,same=compare_hysteretic_event_times(left,right)
        self.assertTrue(same)
        self.assertEqual(len(detail),2)
        self.assertAlmostEqual(maximum,.5e-6,places=12)

if __name__=="__main__": unittest.main()
