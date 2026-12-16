#!/usr/bin/env python3
"""Run the unchanged unittest discovery suite with per-test start/end heartbeats."""
from __future__ import annotations

import os
import sys
from pathlib import Path
import threading
import time
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT))


class HeartbeatTextResult(unittest.TextTestResult):
    heartbeat_interval_s = 30.0
    test_timeout_s = float(os.environ.get("AEL_UNITTEST_TIMEOUT_S", "180"))

    def startTest(self, test):
        super().startTest(test)
        self._test_started = time.monotonic()
        self._heartbeat_stop = threading.Event()
        test_id = test.id()

        def heartbeat():
            while not self._heartbeat_stop.wait(self.heartbeat_interval_s):
                elapsed = time.monotonic() - self._test_started
                print(
                    f"TEST_HEARTBEAT test={test_id} elapsed_s={elapsed:.1f}",
                    flush=True,
                )

        self._heartbeat_thread = threading.Thread(
            target=heartbeat, name="unittest-heartbeat", daemon=True
        )
        self._heartbeat_thread.start()

        def watchdog():
            if not self._heartbeat_stop.wait(self.test_timeout_s):
                elapsed = time.monotonic() - self._test_started
                print(
                    f"TEST_TIMEOUT test={test_id} elapsed_s={elapsed:.1f} "
                    f"limit_s={self.test_timeout_s:.1f}",
                    flush=True,
                )
                os._exit(124)

        self._watchdog_thread = threading.Thread(
            target=watchdog, name="unittest-timeout-watchdog", daemon=True
        )
        self._watchdog_thread.start()
        print(f"TEST_START test={test_id} timeout_s={self.test_timeout_s:.1f}", flush=True)

    def stopTest(self, test):
        self._heartbeat_stop.set()
        self._heartbeat_thread.join(timeout=0.1)
        self._watchdog_thread.join(timeout=0.1)
        elapsed = time.monotonic() - self._test_started
        print(f"TEST_END test={test.id()} elapsed_s={elapsed:.3f}", flush=True)
        super().stopTest(test)


if __name__ == "__main__":
    discovered = unittest.defaultTestLoader.discover("evals", pattern="test_*.py")

    def without_dedicated_resistive_event(tests):
        filtered = unittest.TestSuite()
        for test in tests:
            if isinstance(test, unittest.TestSuite):
                filtered.addTests(without_dedicated_resistive_event(test))
            elif test.id().endswith(".test_resistive_load_current_zero_event_timing_converges"):
                print(f"TEST_DELEGATED test={test.id()} owner=resistive-zero-event-probe", flush=True)
            else:
                filtered.addTest(test)
        return filtered

    suite = without_dedicated_resistive_event(discovered)
    runner = unittest.TextTestRunner(
        verbosity=2, resultclass=HeartbeatTextResult
    )
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
