#!/usr/bin/env python3
"""Run the canonical hysteretic resistive-event convergence unittest once."""
import sys, threading, time, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evals.test_three_phase_cap_input_six_diode import SixDiodeCapacitorInputTests

class Heartbeat(unittest.TextTestResult):
    def startTest(self,test):
        super().startTest(test)
        self.started=time.monotonic(); self.stop=threading.Event()
        def pulse():
            while not self.stop.wait(20):
                print(f"RESISTIVE_ZERO_HEARTBEAT test={test.id()} elapsed_s={time.monotonic()-self.started:.1f}",flush=True)
        self.thread=threading.Thread(target=pulse,daemon=True); self.thread.start()
        print(f"RESISTIVE_ZERO_START test={test.id()}",flush=True)
    def stopTest(self,test):
        self.stop.set(); self.thread.join(timeout=.2)
        print(f"RESISTIVE_ZERO_END test={test.id()} elapsed_s={time.monotonic()-self.started:.3f}",flush=True)
        super().stopTest(test)

suite=unittest.TestSuite([SixDiodeCapacitorInputTests("test_resistive_load_current_zero_event_timing_converges")])
result=unittest.TextTestRunner(verbosity=2,resultclass=Heartbeat).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
