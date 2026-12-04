"""Hysteretic phase-conduction event extraction and identity-aware matching."""
from __future__ import annotations
import math

def _linear_crossing_time(t0, t1, y0, y1, threshold):
    if t0 is None or y0 == y1:
        return t1
    fraction = min(1.0, max(0.0, (threshold-y0)/(y1-y0)))
    return t0 + fraction*(t1-t0)

def hysteretic_conduction_events(waveform, timestep_s, transition_on_A, transition_off_A, *, start_time_s=0.0):
    """Return interpolated (time_s, group, phase, action) threshold crossings."""
    if timestep_s <= 0.0:
        raise ValueError("timestep_s must be positive")
    if transition_on_A <= 0.0 or transition_off_A < 0.0 or transition_off_A >= transition_on_A:
        raise ValueError("require 0 <= transition_off_A < transition_on_A")
    first = math.ceil(start_time_s/timestep_s - 1e-12)
    upper, lower, events = set(), set(), []
    for index in range(first, len(waveform)):
        t1 = index*timestep_s
        t0 = (index-1)*timestep_s if index else None
        previous = waveform[index-1][3] if index else None
        for phase, current in enumerate(waveform[index][3]):
            prior = previous[phase] if previous is not None else None
            if phase in upper:
                if current <= transition_off_A:
                    upper.remove(phase)
                    events.append((_linear_crossing_time(t0,t1,prior,current,transition_off_A),"upper",phase,"off"))
            elif current >= transition_on_A:
                upper.add(phase)
                events.append((_linear_crossing_time(t0,t1,prior,current,transition_on_A),"upper",phase,"on"))
            if phase in lower:
                if current >= -transition_off_A:
                    lower.remove(phase)
                    events.append((_linear_crossing_time(t0,t1,prior,current,-transition_off_A),"lower",phase,"off"))
            elif current <= -transition_on_A:
                lower.add(phase)
                events.append((_linear_crossing_time(t0,t1,prior,current,-transition_on_A),"lower",phase,"on"))
    return events

def compare_hysteretic_event_times(left_events, right_events):
    """Match by diode group/phase/action and compare chronological occurrences."""
    left, right = {}, {}
    for t,g,p,a in left_events: left.setdefault((g,p,a),[]).append(t)
    for t,g,p,a in right_events: right.setdefault((g,p,a),[]).append(t)
    details, deltas = {}, []
    counts_match = set(left) == set(right)
    for key in sorted(set(left)|set(right)):
        a, b = sorted(left.get(key,[])), sorted(right.get(key,[]))
        same = len(a)==len(b)
        counts_match = counts_match and same
        ds = [abs(x-y) for x,y in zip(a,b)] if same else []
        if same: deltas.extend(ds)
        details[key] = {"left_count":len(a),"right_count":len(b),
                        "max_abs_delta_s":max(ds,default=0.0) if same else None}
    return details, (max(deltas,default=0.0) if counts_match else None), counts_match
