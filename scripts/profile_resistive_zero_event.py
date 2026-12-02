#!/usr/bin/env python3
"""Isolated timing probe for hysteretic resistive-load conduction-event convergence."""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evals.lian_2008_resistive_load_reference import solve_lian_2008_dcm
from evals.phase_current_events import hysteretic_conduction_events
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
    return_waveform=True,
)
steps = (0.125e-6, 0.0625e-6, 0.03125e-6)
runs = []
for step in steps:
    print(f"START timestep_s={step:.9g}", flush=True)
    t0 = time.perf_counter()
    result = simulate_six_diode_cap_input(**common, timestep_s=step)
    elapsed = time.perf_counter() - t0
    raw = result["phase_current_zero_events_s"]
    events = hysteretic_conduction_events(
        result["waveform"], step, result["transition_on_A"],
        result["transition_off_A"], start_time_s=0.0,
    )
    print(
        f"DONE timestep_s={step:.9g}: wall_s={elapsed:.6f}, "
        f"raw_zero_crossings={len(raw)}, hysteretic_events={len(events)}, "
        f"vdc_mean_V={result['vdc_mean_V']:.12g}, "
        f"rectifier_peak_A={result['rectifier_peak_A']:.12g}, "
        f"rectifier_rms_A={result['rectifier_rms_A']:.12g}, "
        f"capacitor_rms_A={result['capacitor_rms_A']:.12g}",
        flush=True,
    )
    runs.append((result, events))
event_sets = [item[1] for item in runs]
keys = [[(group, phase, action) for _, group, phase, action in events] for events in event_sets]
for step, (result, events), key_list in zip(steps, runs, keys):
    counts = {key: key_list.count(key) for key in sorted(set(key_list))}
    times_us = [event[0] * 1e6 for event in events]
    print(
        f"HYSTERETIC_EVENT_DIAGNOSTIC timestep_s={step:.9g}: key_counts={counts}, "
        f"times_us={[round(x, 6) for x in times_us]}",
        flush=True,
    )
assert [len(events) for events in event_sets] == [24, 24, 24]
assert keys[0] == keys[1] == keys[2]
for coarse, medium, fine in zip(event_sets[0], event_sets[1], event_sets[2]):
    assert coarse[1:] == medium[1:] == fine[1:]
    assert abs(coarse[0] - fine[0]) < 15.0e-6
    assert abs(medium[0] - fine[0]) < 7.0e-6
print(
    f"PASS hysteretic resistive conduction events: count=24, "
    f"coarse_fine_max_us<15, medium_fine_max_us<7, "
    f"total_wall_s={time.perf_counter()-started:.6f}",
    flush=True,
)
