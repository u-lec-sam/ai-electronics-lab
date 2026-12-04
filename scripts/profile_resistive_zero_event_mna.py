#!/usr/bin/env python3
"""Compare six-diode zero crossings with an independent active-set MNA reference."""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evals.lian_2008_resistive_load_reference import solve_lian_2008_dcm
from evals.phase_current_events import hysteretic_conduction_events
from evals.three_phase_cap_input_active_set_reference import simulate_active_set_reference
from evals.three_phase_cap_input_six_diode import simulate_six_diode_cap_input

steps = (0.50e-6, 0.25e-6, 0.125e-6, 0.0625e-6, 0.03125e-6, 0.015625e-6)
lian = solve_lian_2008_dcm()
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
eval_start = (common["cycles"] - 1.0) / common["frequency_Hz"]


def crossing_events(waveform, dt):
    if len(waveform) < 2:
        return []
    first_index = math.ceil(eval_start / dt - 1e-12)
    first_time = first_index * dt
    found = []
    for index in range(1, len(waveform)):
        previous = waveform[index - 1][3]
        current = waveform[index][3]
        for phase, (left, right) in enumerate(zip(previous, current)):
            if (left > 0.0 and right <= 0.0) or (left < 0.0 and right >= 0.0):
                fraction = 1.0 if right == 0.0 else abs(left) / (abs(left) + abs(right))
                found.append((first_time + (index - 1 + fraction) * dt,
                              phase, 1 if left > 0.0 else -1))
    return found


def summarize(label, events):
    keys = [(phase, direction) for _, phase, direction in events]
    counts = {key: keys.count(key) for key in sorted(set(keys))}
    times = [event[0] * 1e6 for event in events]
    print(
        f"{label}: count={len(events)}, key_counts={counts}, "
        f"first_us={[round(x, 6) for x in times[:12]]}, "
        f"last_us={[round(x, 6) for x in times[-12:]]}",
        flush=True,
    )
    return keys

def summarize_conduction(label, events):
    keys = [(group, phase, action) for _, group, phase, action in events]
    counts = {key: keys.count(key) for key in sorted(set(keys))}
    times = [event[0] * 1e6 for event in events]
    print(
        f"{label}: count={len(events)}, key_counts={counts}, "
        f"first_us={[round(x, 6) for x in times[:18]]}, "
        f"last_us={[round(x, 6) for x in times[-18:]]}",
        flush=True,
    )
    return keys

def nearest_waveform_sample(waveform, dt, time_s):
    index = min(max(int(round(time_s / dt)), 0), len(waveform) - 1)
    sample = waveform[index]
    return {
        "time_us": index * dt * 1e6,
        "vdc_V": sample[0],
        "phase_currents_A": sample[3],
    }


def report_upper_phase2_on_trajectory(dt, six_waveform, mna_waveform,
                                      six_events, mna_events):
    """Compare RK2 and independent RK4 samples around upper phase-2 turn-on."""
    key = ("upper", 2, "on")
    six_times = [event[0] for event in six_events if event[1:] == key]
    mna_times = [event[0] for event in mna_events if event[1:] == key]
    print(
        f"UPPER_PHASE2_ON_TRAJECTORY dt={dt:.9g}: "
        f"six_events_us={[round(x*1e6, 6) for x in six_times]}, "
        f"mna_events_us={[round(x*1e6, 6) for x in mna_times]}",
        flush=True,
    )
    if len(six_times) != len(mna_times):
        print(
            f"UPPER_PHASE2_ON_EVENT_COUNT_MISMATCH six={len(six_times)} "
            f"mna={len(mna_times)}; waveform pairing skipped",
            flush=True,
        )
        return
    for ordinal, (six_time, mna_time) in enumerate(zip(six_times, mna_times)):
        print(
            f"UPPER_PHASE2_ON_EVENT ordinal={ordinal}: "
            f"rk2_minus_rk4_event_us={(six_time-mna_time)*1e6:.6f}",
            flush=True,
        )
        for offset_us in (-5.0, -2.0, 0.0, 2.0, 5.0):
            sample_time = six_time + offset_us * 1e-6
            six = nearest_waveform_sample(six_waveform, dt, sample_time)
            mna = nearest_waveform_sample(mna_waveform, dt, sample_time)
            six_i = six["phase_currents_A"][2]
            mna_i = mna["phase_currents_A"][2]
            print(
                f"UPPER_PHASE2_ON_SAMPLE ordinal={ordinal} offset_us={offset_us:+.1f}: "
                f"sample_time_us={six['time_us']:.6f}, "
                f"rk2_phase2_A={six_i:.12g}, rk4_phase2_A={mna_i:.12g}, "
                f"delta_phase2_A={six_i-mna_i:.12g}, "
                f"rk2_vdc_V={six['vdc_V']:.12g}, rk4_vdc_V={mna['vdc_V']:.12g}, "
                f"delta_vdc_V={six['vdc_V']-mna['vdc_V']:.12g}",
                flush=True,
            )


def compare_event_times_by_key(left_events, right_events):
    left = {}
    right = {}
    for time_s, group, phase, action in left_events:
        left.setdefault((group, phase, action), []).append(time_s)
    for time_s, group, phase, action in right_events:
        right.setdefault((group, phase, action), []).append(time_s)
    comparisons = {}
    for key in sorted(set(left) | set(right)):
        a = sorted(left.get(key, []))
        b = sorted(right.get(key, []))
        if len(a) != len(b):
            comparisons[str(key)] = {"counts": (len(a), len(b)), "max_abs_delta_us": None}
        else:
            deltas_us = [abs(x-y) * 1e6 for x, y in zip(a, b)]
            comparisons[str(key)] = {
                "counts": (len(a), len(b)),
                "max_abs_delta_us": round(max(deltas_us, default=0.0), 6),
            }
    valid = [v["max_abs_delta_us"] for v in comparisons.values()
             if v["max_abs_delta_us"] is not None]
    return comparisons, max(valid, default=None)


started = time.perf_counter()
conduction_by_dt = {}
for dt in steps:
    print(f"START MNA_COMPARISON timestep_s={dt:.9g}", flush=True)
    t0 = time.perf_counter()
    six = simulate_six_diode_cap_input(**common, timestep_s=dt, return_waveform=True)
    six_elapsed = time.perf_counter() - t0
    t0 = time.perf_counter()
    mna = simulate_active_set_reference(
        **common, timestep_s=dt, return_waveform=True
    )
    mna_elapsed = time.perf_counter() - t0
    six_events = six["phase_current_zero_events_s"]
    mna_events = crossing_events(mna["waveform"], dt)
    six_keys = summarize(f"SIX_DIODE dt={dt:.9g}", six_events)
    mna_keys = summarize(f"ACTIVE_SET_MNA dt={dt:.9g}", mna_events)
    first_difference = next(
        (i for i, pair in enumerate(zip(six_keys, mna_keys))
         if pair[0] != pair[1]),
        min(len(six_keys), len(mna_keys)),
    )
    print(
        f"EVENT_SEQUENCE_COMPARE dt={dt:.9g}: "
        f"six_count={len(six_keys)}, mna_count={len(mna_keys)}, "
        f"first_difference={first_difference}, "
        f"six_context={six_keys[max(0, first_difference-2):first_difference+3]}, "
        f"mna_context={mna_keys[max(0, first_difference-2):first_difference+3]}, "
        f"six_wall_s={six_elapsed:.6f}, mna_wall_s={mna_elapsed:.6f}",
        flush=True,
    )
    print(
        f"WAVEFORM_COMPARE dt={dt:.9g}: "
        f"vdc_mean_delta_V={six['vdc_mean_V']-mna['vdc_mean_V']:.12g}, "
        f"vdc_ripple_delta_V={six['vdc_ripple_pp_V']-mna['vdc_ripple_pp_V']:.12g}, "
        f"rectifier_peak_delta_A={six['rectifier_peak_A']-mna['rectifier_peak_A']:.12g}, "
        f"rectifier_rms_delta_A={six['rectifier_rms_A']-mna['rectifier_rms_A']:.12g}, "
        f"capacitor_rms_delta_A={six['capacitor_rms_A']-mna['capacitor_rms_A']:.12g}",
        flush=True,
    )
    transition_on = six["transition_on_A"]
    transition_off = six["transition_off_A"]
    six_conduction = hysteretic_conduction_events(
        six["waveform"], dt, transition_on, transition_off, start_time_s=eval_start
    )
    mna_conduction = hysteretic_conduction_events(
        mna["waveform"], dt, transition_on, transition_off, start_time_s=eval_start
    )
    six_conduction_keys = summarize_conduction(
        f"SIX_DIODE_HYSTERETIC dt={dt:.9g}", six_conduction
    )
    mna_conduction_keys = summarize_conduction(
        f"ACTIVE_SET_MNA_HYSTERETIC dt={dt:.9g}", mna_conduction
    )
    conduction_by_dt[dt] = (six_conduction, mna_conduction)
    report_upper_phase2_on_trajectory(
        dt, six["waveform"], mna["waveform"], six_conduction, mna_conduction
    )
    timing_detail, max_timing_delta_us = compare_event_times_by_key(
        six_conduction, mna_conduction
    )
    print(
        f"HYSTERETIC_EVENT_TIME_MATCH dt={dt:.9g}: "
        f"max_abs_delta_us={max_timing_delta_us}, per_key={timing_detail}",
        flush=True,
    )
    conduction_difference = next(
        (i for i, pair in enumerate(zip(six_conduction_keys, mna_conduction_keys))
         if pair[0] != pair[1]),
        min(len(six_conduction_keys), len(mna_conduction_keys)),
    )
    print(
        f"HYSTERETIC_CONDUCTION_COMPARE dt={dt:.9g}: "
        f"six_count={len(six_conduction_keys)}, mna_count={len(mna_conduction_keys)}, "
        f"first_difference={conduction_difference}, "
        f"six_context={six_conduction_keys[max(0, conduction_difference-2):conduction_difference+3]}, "
        f"mna_context={mna_conduction_keys[max(0, conduction_difference-2):conduction_difference+3]}, "
        f"reported_switches=({six['upper_group_switches']},{six['lower_group_switches']})",
        flush=True,
    )
for coarse_dt, fine_dt in ((0.125e-6, 0.0625e-6), (0.0625e-6, 0.03125e-6), (0.03125e-6, 0.015625e-6), (0.0625e-6, 0.015625e-6), (0.125e-6, 0.03125e-6)):
    for model_index, label in ((0, "SIX_DIODE"), (1, "ACTIVE_SET_MNA")):
        coarse_events = conduction_by_dt[coarse_dt][model_index]
        fine_events = conduction_by_dt[fine_dt][model_index]
        detail, max_delta = compare_event_times_by_key(coarse_events, fine_events)
        print(
            f"HYSTERETIC_TIMESTEP_CONVERGENCE model={label}: "
            f"coarse_dt={coarse_dt:.9g}, fine_dt={fine_dt:.9g}, "
            f"max_abs_event_time_delta_us={max_delta}, per_key={detail}",
            flush=True,
        )
print(f"PASS diagnostic-only MNA comparison: wall_s={time.perf_counter()-started:.6f}", flush=True)
