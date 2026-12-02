#!/usr/bin/env python3
"""Bounded, isolated timing probe for the Qrr stress-only/no-feedback regression.

This runs the same two model calls and invariance assertions as
SixDiodeCapacitorInputTests.test_qrr_is_stress_only_and_does_not_change_electrical_waveforms.
It reports wall time per call; it does not alter solver settings or tolerances.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import math
import time

from evals.three_phase_cap_input_six_diode import simulate_six_diode_cap_input


def timed(label: str, **kwargs):
    print(f"START {label}: {kwargs}", flush=True)
    started = time.perf_counter()
    result = simulate_six_diode_cap_input(**kwargs)
    elapsed = time.perf_counter() - started
    print(
        f"DONE {label}: wall_s={elapsed:.6f}, samples={result['samples']}, "
        f"vdc_mean_V={result['vdc_mean_V']:.12g}, "
        f"rectifier_peak_A={result['rectifier_peak_A']:.12g}, "
        f"rectifier_rms_A={result['rectifier_rms_A']:.12g}, "
        f"capacitor_rms_A={result['capacitor_rms_A']:.12g}, "
        f"qrr_events={result['qrr_event_count']}, "
        f"qrr_peak_A={result['qrr_peak_A']:.12g}, "
        f"qrr_feedback_enabled={result['qrr_feedback_enabled']}",
        flush=True,
    )
    return result, elapsed


common = {"cycles": 3, "timestep_s": 1e-6}
total_started = time.perf_counter()
base, base_s = timed("base-no-Qrr", **common)
stressed, stressed_s = timed(
    "Qrr-stress-only", **common, qrr_C=1e-6, trr_s=4e-6
)

assert math.isclose(stressed["qrr_peak_A"], 0.5, rel_tol=0.0, abs_tol=1e-12)
assert stressed["qrr_event_count"] > 0
assert stressed["qrr_feedback_enabled"] is False
for key in ("vdc_mean_V", "rectifier_peak_A", "rectifier_rms_A", "capacitor_rms_A"):
    assert math.isclose(base[key], stressed[key], rel_tol=0.0, abs_tol=1e-12), key

total_s = time.perf_counter() - total_started
print(
    f"PASS qrr-no-feedback-invariance: base_s={base_s:.6f}, "
    f"stressed_s={stressed_s:.6f}, total_s={total_s:.6f}, "
    f"assertions=preserved",
    flush=True,
)
