#!/usr/bin/env python3
"""Isolated timing probe for six-diode resistive-load current-zero convergence."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import math
import time
from evals.lian_2008_resistive_load_reference import solve_lian_2008_dcm
from evals.three_phase_cap_input_six_diode import simulate_six_diode_cap_input

started = time.perf_counter()
ref_started = time.perf_counter()
lian = solve_lian_2008_dcm()
ref_s = time.perf_counter() - ref_started
print(f"REFERENCE wall_s={ref_s:.6f}, frequency_Hz={lian['frequency_Hz']}", flush=True)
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
    cycles=1,
    initial_dc_voltage_V=lian["periodic_bus_boundary_V"],
)
runs = []
for step in (0.50e-6, 0.25e-6, 0.125e-6):
    print(f"START timestep_s={step:.9g}", flush=True)
    t0 = time.perf_counter()
    result = simulate_six_diode_cap_input(**common, timestep_s=step)
    elapsed = time.perf_counter() - t0
    events = result["phase_current_zero_events_s"]
    print(
        f"DONE timestep_s={step:.9g}: wall_s={elapsed:.6f}, events={len(events)}, "
        f"vdc_mean_V={result['vdc_mean_V']:.12g}, "
        f"rectifier_peak_A={result['rectifier_peak_A']:.12g}, "
        f"rectifier_rms_A={result['rectifier_rms_A']:.12g}, "
        f"capacitor_rms_A={result['capacitor_rms_A']:.12g}",
        flush=True,
    )
    runs.append(result)
events = [run["phase_current_zero_events_s"] for run in runs]
assert all(len(item) >= 3 for item in events)
keys = [[(phase, direction) for _, phase, direction in item] for item in events]
for step, event_list, key_list in zip((0.50e-6, 0.25e-6, 0.125e-6), events, keys):
    counts = {key: key_list.count(key) for key in sorted(set(key_list))}
    times_us = [event[0] * 1e6 for event in event_list]
    print(
        f"EVENT_DIAGNOSTIC timestep_s={step:.9g}: key_counts={counts}, "
        f"first_events_us={[round(x, 6) for x in times_us[:12]]}, "
        f"last_events_us={[round(x, 6) for x in times_us[-12:]]}",
        flush=True,
    )
for left, right in zip(keys, keys[1:]):
    first_difference = next(
        (index for index, pair in enumerate(zip(left, right)) if pair[0] != pair[1]),
        min(len(left), len(right)),
    )
    print(
        f"EVENT_KEY_COMPARISON lengths=({len(left)},{len(right)}), "
        f"first_difference_index={first_difference}, "
        f"left={left[max(0, first_difference-2):first_difference+3]}, "
        f"right={right[max(0, first_difference-2):first_difference+3]}",
        flush=True,
    )
assert keys[0] == keys[1] == keys[2]
for coarse, medium, fine in zip(events[0], events[1], events[2]):
    assert coarse[1:] == fine[1:] and medium[1:] == fine[1:]
    assert abs(coarse[0] - fine[0]) < 0.75e-6
    assert abs(medium[0] - fine[0]) < 0.40e-6
print(f"PASS resistive-zero-event: total_wall_s={time.perf_counter()-started:.6f}", flush=True)
