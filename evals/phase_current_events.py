"""Physically meaningful hysteretic phase-conduction event extraction."""

from __future__ import annotations

import math


def hysteretic_conduction_events(
    waveform,
    timestep_s: float,
    transition_on_A: float,
    transition_off_A: float,
    *,
    start_time_s: float = 0.0,
):
    """Return upper/lower diode group on/off transitions from phase-current samples.

    Raw sign changes around zero are retained separately as diagnostics. This
    extractor uses the model's on/off hysteresis thresholds to suppress
    numerical zero-current chatter and returns (time_s, group, phase, action).
    """
    if timestep_s <= 0.0:
        raise ValueError("timestep_s must be positive")
    if transition_on_A <= 0.0 or transition_off_A < 0.0 or transition_off_A >= transition_on_A:
        raise ValueError("require 0 <= transition_off_A < transition_on_A")
    first_index = math.ceil(start_time_s / timestep_s - 1e-12)
    first_time = first_index * timestep_s
    active_upper = set()
    active_lower = set()
    events = []
    for index, sample in enumerate(waveform):
        time_s = first_time + index * timestep_s
        for phase, current in enumerate(sample[3]):
            if phase in active_upper:
                if current <= transition_off_A:
                    active_upper.remove(phase)
                    events.append((time_s, "upper", phase, "off"))
            elif current >= transition_on_A:
                active_upper.add(phase)
                events.append((time_s, "upper", phase, "on"))
            if phase in active_lower:
                if current >= -transition_off_A:
                    active_lower.remove(phase)
                    events.append((time_s, "lower", phase, "off"))
            elif current <= -transition_on_A:
                active_lower.add(phase)
                events.append((time_s, "lower", phase, "on"))
    return events
