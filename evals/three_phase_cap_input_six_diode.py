"""Six-diode phase-current model for a three-phase capacitor-input bridge.

Three independent source phase-current states are integrated. The six diode
branch currents are resolved from each phase-current polarity; no single DC
current or one-group transfer lock is imposed. Upper/lower commutation can
therefore change in the same integration interval. Qrr is a separate,
decoupled triangular stress pulse, not a semiconductor charge model.
"""
from __future__ import annotations

import math


def _three_values(value, name):
    if isinstance(value, (tuple, list)):
        if len(value) != 3:
            raise ValueError(f"{name} must be a scalar or a three-element sequence")
        result = tuple(float(x) for x in value)
    else:
        result = (float(value),) * 3
    return result


def _metrics(samples, qrr_C, trr_s, current_tolerance_A):
    if not samples:
        raise RuntimeError("no measurement samples")
    n = len(samples)
    def rms(values):
        return math.sqrt(sum(x*x for x in values) / n)

    v = [s[0] for s in samples]
    rect = [s[1] for s in samples]
    icap = [s[2] for s in samples]
    phases = [[s[3][p] for s in samples] for p in range(3)]
    upper = [[max(s[3][p], 0.0) for s in samples] for p in range(3)]
    lower = [[max(-s[3][p], 0.0) for s in samples] for p in range(3)]
    upper_rms = [rms(x) for x in upper]
    lower_rms = [rms(x) for x in lower]
    diode_peak = max(max(max(x) for x in upper), max(max(x) for x in lower))
    pattern = {}
    for s in samples:
        count = sum(abs(x) > current_tolerance_A for x in s[3])
        pattern[str(count)] = pattern.get(str(count), 0) + 1

    # Qrr is reported as an isolated stress envelope. It does not alter i_phase,
    # i_rect, capacitor energy, bus voltage, or any loss/thermal calculation.
    qrr_peak = 0.0 if qrr_C == 0.0 else 2.0 * qrr_C / trr_s
    return {
        "vdc_min_V": min(v),
        "vdc_max_V": max(v),
        "vdc_mean_V": sum(v) / n,
        "vdc_ripple_pp_V": max(v) - min(v),
        "rectifier_peak_A": max(rect),
        "rectifier_rms_A": rms(rect),
        "capacitor_rms_A": rms(icap),
        "phase_rms_A": [rms(x) for x in phases],
        "upper_diode_rms_A": upper_rms,
        "lower_diode_rms_A": lower_rms,
        "diode_peak_A": diode_peak,
        "max_phase_kcl_error_A": max(abs(sum(s[3])) for s in samples),
        "conduction_pattern_samples": pattern,
        "qrr_peak_A": qrr_peak,
        "qrr_event_count": 0 if qrr_C == 0.0 else sum(s[6] for s in samples),
        "qrr_feedback_enabled": False,
        "samples": n,
        "model_scope": (
            "three phase-current states; six diode branch currents resolved by "
            "polarity; ideal constant-drop diodes; simultaneous upper/lower "
            "state changes allowed; no parasitic reverse-recovery feedback"
        ),
    }


def analyze_three_phase_harmonics(samples, *, frequency_Hz, timestep_s):
    """Analyze space-vector current and DC-link voltage harmonics over one line cycle."""
    if len(samples) < 16 or frequency_Hz <= 0.0 or timestep_s <= 0.0:
        raise ValueError("harmonic analysis requires a line-cycle waveform and positive timing")
    current_orders = (-17, -11, -5, 1, 7, 13, 19)
    voltage_orders = (6, 12, 18)
    current_sums = {order: 0j for order in current_orders}
    voltage_sums = {order: 0j for order in voltage_orders}
    voltage_dc = 0.0
    phase_b = complex(math.cos(2.0 * math.pi / 3.0), math.sin(2.0 * math.pi / 3.0))
    phase_c = phase_b.conjugate()
    for index, sample in enumerate(samples):
        angle = 2.0 * math.pi * frequency_Hz * index * timestep_s
        ia, ib, ic = sample[3]
        space = (2.0 / 3.0) * (ia + phase_b * ib + phase_c * ic)
        bus = sample[0]
        voltage_dc += bus
        for order in current_orders:
            current_sums[order] += space * complex(math.cos(order * angle), -math.sin(order * angle))
        for order in voltage_orders:
            voltage_sums[order] += bus * complex(math.cos(order * angle), -math.sin(order * angle))
    count = len(samples)
    return {
        "space_vector_current_harmonics_A": {str(h): abs(value) / count for h, value in current_sums.items()},
        "dc_voltage_harmonics_V": {"0": voltage_dc / count, **{
            str(h): 2.0 * abs(value) / count for h, value in voltage_sums.items()
        }},
        "sample_count": count,
        "sample_step_s": timestep_s,
    }


def simulate_six_diode_cap_input(
    *,
    line_voltage_V=380.0,
    frequency_Hz=50.0,
    phase_resistance_ohm=0.20,
    phase_inductance_H=0.0005,
    capacitance_F=220e-6,
    load_power_W=1000.0,
    load_model="constant_power",
    load_resistance_ohm=None,
    diode_drop_V=1.0,
    diode_dynamic_resistance_ohm=0.0,
    timestep_s=0.5e-6,
    cycles=4,
    initial_dc_voltage_V=520.0,
    phase_angle_rad=0.0,
    qrr_C=0.0,
    trr_s=4e-6,
    current_tolerance_A=0.02,
    transition_on_A=None,
    transition_off_A=None,
    return_waveform=False,
):
    """Integrate three phase-current states with midpoint (RK2) integration.

    The three source inductors share a floating star neutral. The neutral
    potential is solved each stage so sum(i_phase)=0. Upper diode currents
    are max(i_phase, 0); lower diode currents are max(-i_phase, 0). A phase
    cannot conduct through both bridge diodes simultaneously.
    """
    r = _three_values(phase_resistance_ohm, "phase_resistance_ohm")
    inductance = _three_values(phase_inductance_H, "phase_inductance_H")
    if line_voltage_V <= 0 or frequency_Hz <= 0 or capacitance_F <= 0:
        raise ValueError("line voltage, frequency and capacitance must be positive")
    if timestep_s <= 0 or cycles <= 0 or initial_dc_voltage_V <= 0:
        raise ValueError("timestep, cycles and initial DC voltage must be positive")
    if any(x < 0 for x in r) or any(x <= 0 for x in inductance):
        raise ValueError("phase resistance must be nonnegative and inductance positive")
    if load_power_W < 0 or diode_drop_V < 0 or diode_dynamic_resistance_ohm < 0:
        raise ValueError("load power, diode drop and diode resistance must be nonnegative")
    if load_model not in ("constant_power", "equivalent_resistive"):
        raise ValueError("load_model must be constant_power or equivalent_resistive")
    if load_model == "equivalent_resistive":
        if load_resistance_ohm is None or load_resistance_ohm <= 0:
            raise ValueError("equivalent_resistive load requires positive load_resistance_ohm")
    elif load_resistance_ohm is not None:
        raise ValueError("load_resistance_ohm is only valid for equivalent_resistive load")
    if qrr_C < 0 or trr_s <= 0 or current_tolerance_A <= 0:
        raise ValueError("Qrr/tolerance must be nonnegative/positive and trr positive")
    transition_on_A = max(0.5, 10.0 * current_tolerance_A) if transition_on_A is None else float(transition_on_A)
    transition_off_A = 0.5 * transition_on_A if transition_off_A is None else float(transition_off_A)
    if transition_on_A <= 0.0 or transition_off_A < 0.0 or transition_off_A >= transition_on_A:
        raise ValueError("transition thresholds require 0 <= off < on")
    if timestep_s > 1.0 / (frequency_Hz * 1000.0):
        raise ValueError("timestep is too coarse: require at least 1000 steps per line cycle")

    omega = 2.0 * math.pi * frequency_Hz
    phase_peak = math.sqrt(2.0 / 3.0) * line_voltage_V
    dt = timestep_s
    steps = int(round(cycles / frequency_Hz / dt))
    eval_start = (cycles - 1.0) / frequency_Hz
    phase_i = [0.0, 0.0, 0.0]
    energy_J = 0.5 * capacitance_F * initial_dc_voltage_V**2
    samples = []
    previous_i = [0.0, 0.0, 0.0]
    qrr_events = 0
    phase_current_zero_events = []
    previous_upper = set()
    previous_lower = set()
    upper_switches = 0
    lower_switches = 0
    simultaneous_group_switch_samples = 0

    def rhs(time_s, currents, energy):
        vdc = math.sqrt(max(1.0, 2.0 * energy / capacitance_F))
        e = (
            phase_peak * math.sin(omega * time_s + phase_angle_rad),
            phase_peak * math.sin(omega * time_s + phase_angle_rad - 2.0 * math.pi / 3.0),
            phase_peak * math.sin(omega * time_s + phase_angle_rad + 2.0 * math.pi / 3.0),
        )

        def slopes(neutral_V):
            result = []
            for p in range(3):
                ip = currents[p]
                source_over_r = e[p] - neutral_V - r[p] * ip
                if ip > 1e-10:
                    diode_node = vdc + diode_drop_V + diode_dynamic_resistance_ohm * ip
                    result.append((source_over_r - diode_node) / inductance[p])
                elif ip < -1e-10:
                    diode_node = -diode_drop_V + diode_dynamic_resistance_ohm * ip
                    result.append((source_over_r - diode_node) / inductance[p])
                elif source_over_r > vdc + diode_drop_V:
                    result.append((source_over_r - vdc - diode_drop_V) / inductance[p])
                elif source_over_r < -diode_drop_V:
                    result.append((source_over_r + diode_drop_V) / inductance[p])
                else:
                    result.append(0.0)
            return result

        lo = min(e) - vdc - 1000.0
        hi = max(e) + 1000.0
        # Monotone scalar neutral-node equation: sum(di_phase/dt)=0.
        for _ in range(24):
            mid = 0.5 * (lo + hi)
            if sum(slopes(mid)) > 0.0:
                lo = mid
            else:
                hi = mid
        di = slopes(0.5 * (lo + hi))
        rectifier_current = sum(max(x, 0.0) for x in currents)
        load_power = (load_power_W if load_model == "constant_power"
                      else vdc * vdc / load_resistance_ohm)
        d_energy = vdc * rectifier_current - load_power
        return di, d_energy

    for k in range(steps):
        t = k * dt
        k1, e1 = rhs(t, phase_i, energy_J)
        midpoint_i = [phase_i[p] + 0.5 * dt * k1[p] for p in range(3)]
        midpoint_energy = energy_J + 0.5 * dt * e1
        km, em = rhs(t + 0.5 * dt, midpoint_i, midpoint_energy)
        next_i = [phase_i[p] + dt * km[p] for p in range(3)]
        # Enforce the three-wire source constraint against floating-point drift.
        mean_i = sum(next_i) / 3.0
        next_i = [x - mean_i for x in next_i]
        next_energy = energy_J + dt * em
        if next_energy <= 0.0:
            raise RuntimeError("DC-link energy collapsed; operating point is outside this model's validity")

        for p in range(3):
            left, right = phase_i[p], next_i[p]
            if (left > 0.0 and right <= 0.0) or (left < 0.0 and right >= 0.0):
                fraction = 1.0 if right == 0.0 else abs(left) / (abs(left) + abs(right))
                event_time = t + fraction * dt
                if event_time >= eval_start:
                    phase_current_zero_events.append((event_time, p, 1 if left > 0.0 else -1))
        if qrr_C > 0.0:
            for p in range(3):
                if (previous_i[p] > transition_on_A and next_i[p] <= transition_off_A) or (
                    previous_i[p] < -transition_on_A and next_i[p] >= -transition_off_A
                ):
                    qrr_events += 1

        active_upper = set(previous_upper)
        active_lower = set(previous_lower)
        for p, x in enumerate(phase_i):
            if p in active_upper:
                if x <= transition_off_A:
                    active_upper.remove(p)
            elif x >= transition_on_A:
                active_upper.add(p)
            if p in active_lower:
                if x >= -transition_off_A:
                    active_lower.remove(p)
            elif x <= -transition_on_A:
                active_lower.add(p)
        upper_changed = active_upper != previous_upper
        lower_changed = active_lower != previous_lower
        upper_switches += int(upper_changed)
        lower_switches += int(lower_changed)
        simultaneous_group_switch_samples += int(upper_changed and lower_changed)
        previous_upper, previous_lower = active_upper, active_lower

        if t >= eval_start:
            vdc = math.sqrt(2.0 * energy_J / capacitance_F)
            i_upper = [max(x, 0.0) for x in phase_i]
            i_lower = [max(-x, 0.0) for x in phase_i]
            i_rect = 0.5 * (sum(i_upper) + sum(i_lower))
            i_load = (load_power_W / max(vdc, 1.0) if load_model == "constant_power"
                      else vdc / load_resistance_ohm)
            samples.append((vdc, i_rect, i_rect - i_load, tuple(phase_i), tuple(i_upper), tuple(i_lower), 0))

        previous_i = phase_i[:]
        phase_i = next_i
        energy_J = next_energy

    result = _metrics(samples, qrr_C, trr_s, current_tolerance_A)
    result["load_model"] = load_model
    if load_model == "constant_power":
        result["load_power_W"] = load_power_W
    else:
        result["load_resistance_ohm"] = load_resistance_ohm
    result["qrr_event_count"] = qrr_events
    if return_waveform:
        result["waveform"] = samples
    result["upper_group_switches"] = upper_switches
    result["lower_group_switches"] = lower_switches
    result["simultaneous_group_switch_samples"] = simultaneous_group_switch_samples
    result["phase_current_zero_events_s"] = phase_current_zero_events
    result["transition_on_A"] = transition_on_A
    result["transition_off_A"] = transition_off_A
    result["integrator"] = "explicit midpoint / RK2"
    result["phase_angle_rad"] = phase_angle_rad
    result["phase_resistance_ohm"] = list(r)
    result["phase_inductance_H"] = list(inductance)
    return result


def simulate_six_diode_cap_input_rk4_reference(
    *,
    line_voltage_V=380.0,
    frequency_Hz=50.0,
    phase_resistance_ohm=0.20,
    phase_inductance_H=0.0005,
    capacitance_F=220e-6,
    load_power_W=1000.0,
    diode_drop_V=1.0,
    timestep_s=0.5e-6,
    cycles=3,
    initial_dc_voltage_V=520.0,
    return_waveform=False,
):
    """Separate RK4 integration of the same circuit equations.

    This deliberately repeats the production derivative and does not call the
    midpoint integrator. It is an integration-method cross-check only; the
    independent switching-state formulation lives in
    three_phase_cap_input_active_set_reference.py.
    """
    r = _three_values(phase_resistance_ohm, "phase_resistance_ohm")
    l = _three_values(phase_inductance_H, "phase_inductance_H")
    if any(x <= 0 for x in l) or any(x < 0 for x in r):
        raise ValueError("invalid per-phase source R/L")
    w = 2.0 * math.pi * frequency_Hz
    peak = math.sqrt(2.0 / 3.0) * line_voltage_V
    dt = timestep_s
    count = int(round(cycles / frequency_Hz / dt))
    start = (cycles - 1.0) / frequency_Hz
    current = [0.0, 0.0, 0.0]
    capacitor_energy = 0.5 * capacitance_F * initial_dc_voltage_V**2
    wave = []

    def derivative(t, state, energy):
        bus = math.sqrt(max(1.0, 2.0 * energy / capacitance_F))
        source = [
            peak * math.sin(w * t),
            peak * math.sin(w * t - 2.0 * math.pi / 3.0),
            peak * math.sin(w * t + 2.0 * math.pi / 3.0),
        ]

        def phase_derivative(vn):
            out = [0.0, 0.0, 0.0]
            for j in range(3):
                x = state[j]
                drop = r[j] * x
                terminal_drive = source[j] - vn - drop
                if x > 1e-10:
                    out[j] = (terminal_drive - bus - diode_drop_V) / l[j]
                elif x < -1e-10:
                    out[j] = (terminal_drive + diode_drop_V) / l[j]
                elif terminal_drive >= bus + diode_drop_V:
                    out[j] = (terminal_drive - bus - diode_drop_V) / l[j]
                elif terminal_drive <= -diode_drop_V:
                    out[j] = (terminal_drive + diode_drop_V) / l[j]
            return out

        left = min(source) - bus - 1000.0
        right = max(source) + 1000.0
        for _ in range(24):
            center = (left + right) / 2.0
            if sum(phase_derivative(center)) > 0.0:
                left = center
            else:
                right = center
        di = phase_derivative((left + right) / 2.0)
        dc_i = sum(x for x in state if x > 0.0)
        de = bus * dc_i - load_power_W
        return di, de

    for n in range(count):
        t = n * dt
        if t >= start:
            bus = math.sqrt(2.0 * capacitor_energy / capacitance_F)
            upper = [max(x, 0.0) for x in current]
            lower = [max(-x, 0.0) for x in current]
            dc_current = 0.5 * (sum(upper) + sum(lower))
            wave.append((bus, dc_current, dc_current - load_power_W / bus, tuple(current), tuple(upper), tuple(lower), 0))
        a1, b1 = derivative(t, current, capacitor_energy)
        x2 = [current[j] + dt * a1[j] / 2.0 for j in range(3)]
        a2, b2 = derivative(t + dt / 2.0, x2, capacitor_energy + dt * b1 / 2.0)
        x3 = [current[j] + dt * a2[j] / 2.0 for j in range(3)]
        a3, b3 = derivative(t + dt / 2.0, x3, capacitor_energy + dt * b2 / 2.0)
        x4 = [current[j] + dt * a3[j] for j in range(3)]
        a4, b4 = derivative(t + dt, x4, capacitor_energy + dt * b3)
        updated = [
            current[j] + dt * (a1[j] + 2*a2[j] + 2*a3[j] + a4[j]) / 6.0
            for j in range(3)
        ]
        offset = sum(updated) / 3.0
        updated = [x - offset for x in updated]
        capacitor_energy += dt * (b1 + 2*b2 + 2*b3 + b4) / 6.0
        current = updated

    out = _metrics(wave, 0.0, 1.0, 0.02)
    out["integrator"] = "independent classical RK4 reference"
    if return_waveform:
        out["waveform"] = wave
    return out
