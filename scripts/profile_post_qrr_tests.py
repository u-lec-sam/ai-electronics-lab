#!/usr/bin/env python3
"""Time the six-diode test methods after Qrr without changing test behavior."""
from __future__ import annotations

import sys
import threading
import time
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evals.test_three_phase_cap_input_six_diode import SixDiodeCapacitorInputTests


class HeartbeatResult(unittest.TextTestResult):
    interval_s = 30.0

    def startTest(self, test):
        super().startTest(test)
        self._test_name = test.id()
        self._test_started = time.monotonic()
        self._stop_event = threading.Event()

        def heartbeat():
            while not self._stop_event.wait(self.interval_s):
                elapsed = time.monotonic() - self._test_started
                print(
                    f"POST_QRR_HEARTBEAT test={self._test_name} elapsed_s={elapsed:.1f}",
                    flush=True,
                )

        self._heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
        self._heartbeat_thread.start()
        print(f"POST_QRR_START test={self._test_name}", flush=True)

    def stopTest(self, test):
        elapsed = time.monotonic() - self._test_started
        self._stop_event.set()
        self._heartbeat_thread.join(timeout=1.0)
        print(
            f"POST_QRR_END test={self._test_name} elapsed_s={elapsed:.3f}",
            flush=True,
        )
        super().stopTest(test)


def main() -> int:
    names = unittest.defaultTestLoader.getTestCaseNames(SixDiodeCapacitorInputTests)
    qrr_name = "test_qrr_is_stress_only_and_does_not_change_electrical_waveforms"
    if qrr_name not in names:
        raise RuntimeError(f"Qrr anchor test not found: {qrr_name}")
    selected = [name for name in names[names.index(qrr_name) + 1 :] if name != "test_resistive_load_current_zero_event_timing_converges"]
    print("POST_QRR_NOTE event convergence is owned by resistive-zero-event-probe", flush=True)
    print(f"POST_QRR_SELECTED count={len(selected)} methods={selected}", flush=True)
    suite = unittest.TestSuite(SixDiodeCapacitorInputTests(name) for name in selected)
    runner = unittest.TextTestRunner(verbosity=2, resultclass=HeartbeatResult)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
