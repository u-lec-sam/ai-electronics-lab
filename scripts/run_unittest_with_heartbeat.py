#!/usr/bin/env python3
"""Run the unchanged unittest discovery suite with per-test start/end heartbeats."""
from __future__ import annotations

import sys
from pathlib import Path
import threading
import time
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT))


class HeartbeatTextResult(unittest.TextTestResult):
    heartbeat_interval_s = 30.0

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
        print(f"TEST_START test={test_id}", flush=True)

    def stopTest(self, test):
        self._heartbeat_stop.set()
        self._heartbeat_thread.join(timeout=0.1)
        elapsed = time.monotonic() - self._test_started
        print(f"TEST_END test={test.id()} elapsed_s={elapsed:.3f}", flush=True)
        super().stopTest(test)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.discover(
        str(REPOSITORY_ROOT / "evals"),
        pattern="test_*.py",
        top_level_dir=str(REPOSITORY_ROOT),
    )
    runner = unittest.TextTestRunner(
        verbosity=2, resultclass=HeartbeatTextResult
    )
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
