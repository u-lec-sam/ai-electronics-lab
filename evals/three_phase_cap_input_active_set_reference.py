"""Independent active-set MNA reference for a three-phase capacitor-input bridge.

This solver enumerates the six individual diode conduction states and solves
the floating source-neutral potential from KCL in closed form. It does not
reuse the production solver's scalar neutral-node bisection or its RK2/RK4
reference implementation. The six branch currents remain constrained by
three-wire source KCL and diode complementarity; they are not six unconstrained
independent energy-storage states.
"""
from __future__ import annotations

import itertools
import math


def _three(value, label):
    if isinstance(value, (tuple, list)):
        if len(value) != 3:
            raise ValueError(f"{label} must be scalar or length three")
        values = tuple(float(x) for x in value)
    else:
        values = (float(value),) * 3
    return values


def _active_set_rhs(t, currents, energy, *, peak, omega, resistance, inductance,
                    capacitance, load_power, load_model, load_resistance, diode_drop, phase_angle):
    """Solve one MNA operating point by exhaustive diode-state admissibility."""
    bus = math.sqrt(max(1.0, 2.0 * energy / capacitance))
    source = (
        peak * math.sin(omega * t + phase_angle),
        peak * math.sin(omega * t + phase_angle - 2.0 * math.pi / 3.0),
        peak * math.sin(omega * t + phase_angle + 2.0 * math.pi / 3.0),
    )
    zero = 1e-8
    choices = []
    for current in currents:
        if current > zero:
            choices.append((1,))
        elif current < -zero:
            choices.append((-1,))
        else:
            choices.append((-1, 0, 1))

    admissible = []
    for states in itertools.product(*choices):
        active = [p for p, state in enumerate(states) if state]
        if len(active) < 2 or 1 not in states or -1 not in states:
            continue
        rhs = []
        conductance = []
        for p in active:
            offset = bus + diode_drop if states[p] > 0 else -diode_drop
            rhs.append((source[p] - resistance[p] * currents[p] - offset) / inductance[p])
            conductance.append(1.0 / inductance[p])
        neutral = sum(rhs) / sum(conductance)
        slopes = [0.0, 0.0, 0.0]
        for index, p in enumerate(active):
            slopes[p] = rhs[index] - neutral * conductance[index]

        valid = True
        for p, state in enumerate(states):
            current = currents[p]
            slope = slopes[p]
            if state == 0:
                if abs(current) > zero:
                    valid = False
                    break
                open_voltage = source[p] - neutral
                if open_voltage < -diode_drop - 1e-7 or open_voltage > bus + diode_drop + 1e-7:
                    valid = False
                    break
            elif state > 0:
                if current < -zero or (abs(current) <= zero and slope < -1e-6):
                    valid = False
                    break
            else:
                if current > zero or (abs(current) <= zero and slope > 1e-6):
                    valid = False
                    break
        if valid and abs(sum(slopes)) <= 1e-5:
            # At an exact boundary prefer the smallest physically conducting set.
            admissible.append((len(active), slopes))

    if not admissible:
        # All-off interval: choose any neutral potential inside the blocking window.
        low = max(source) - bus - diode_drop
        high = min(source) + diode_drop
        if low <= high:
            neutral = 0.5 * (low + high)
            slopes = [0.0, 0.0, 0.0]
        else:
            raise RuntimeError("no diode active set satisfies bridge complementarity")
    else:
        slopes = min(admissible, key=lambda item: item[0])[1]

    rectifier_current = sum(max(value, 0.0) for value in currents)
    load_watts = load_power if load_model == "constant_power" else bus * bus / load_resistance
    return slopes, bus * rectifier_current - load_watts


def simulate_active_set_reference(
    *, line_voltage_V=380.0, frequency_Hz=50.0,
    phase_resistance_ohm=0.20, phase_inductance_H=0.0005,
    capacitance_F=220e-6, load_power_W=1000.0, load_model="constant_power",
    load_resistance_ohm=None, diode_drop_V=1.0, phase_angle_rad=0.0,
    timestep_s=0.5e-6, cycles=2, initial_dc_voltage_V=520.0,
    return_waveform=False,
):
    """Independent six-diode active-set MNA model with classical RK4."""
    resistance = _three(phase_resistance_ohm, "phase_resistance_ohm")
    inductance = _three(phase_inductance_H, "phase_inductance_H")
    if line_voltage_V <= 0 or frequency_Hz <= 0 or capacitance_F <= 0:
        raise ValueError("voltage, frequency and capacitance must be positive")
    if timestep_s <= 0 or cycles <= 0 or initial_dc_voltage_V <= 0:
        raise ValueError("timestep, cycles and initial voltage must be positive")
    if any(x < 0 for x in resistance) or any(x <= 0 for x in inductance):
        raise ValueError("invalid source R/L")
    if load_power_W < 0 or diode_drop_V < 0:
        raise ValueError("load power and diode drop must be nonnegative")
    if load_model not in ("constant_power", "equivalent_resistive"):
        raise ValueError("load_model must be constant_power or equivalent_resistive")
    if load_model == "equivalent_resistive":
        if load_resistance_ohm is None or load_resistance_ohm <= 0:
            raise ValueError("equivalent_resistive load requires positive load_resistance_ohm")
    elif load_resistance_ohm is not None:
        raise ValueError("load_resistance_ohm is only valid for equivalent_resistive load")

    omega = 2.0 * math.pi * frequency_Hz
    peak = math.sqrt(2.0 / 3.0) * line_voltage_V
    dt = timestep_s
    count = int(round(cycles / frequency_Hz / dt))
    measure_from = (cycles - 1.0) / frequency_Hz
    current = [0.0, 0.0, 0.0]
    energy = 0.5 * capacitance_F * initial_dc_voltage_V**2
    waveform = []

    def f(t, state, stored_energy):
        return _active_set_rhs(
            t, state, stored_energy, peak=peak, omega=omega,
            resistance=resistance, inductance=inductance,
            capacitance=capacitance_F, load_power=load_power_W,
            load_model=load_model, load_resistance=load_resistance_ohm,
            diode_drop=diode_drop_V, phase_angle=phase_angle_rad,
        )

    for step in range(count):
        t = step * dt
        bus = math.sqrt(2.0 * energy / capacitance_F)
        upper = tuple(max(x, 0.0) for x in current)
        lower = tuple(max(-x, 0.0) for x in current)
        rectifier = 0.5 * (sum(upper) + sum(lower))
        load_current = (load_power_W / max(bus, 1.0) if load_model == "constant_power"
                        else bus / load_resistance_ohm)
        capacitor_current = rectifier - load_current
        if t >= measure_from:
            waveform.append((bus, rectifier, capacitor_current, tuple(current), upper, lower))

        k1, e1 = f(t, current, energy)
        x2 = [current[p] + 0.5 * dt * k1[p] for p in range(3)]
        k2, e2 = f(t + 0.5 * dt, x2, energy + 0.5 * dt * e1)
        x3 = [current[p] + 0.5 * dt * k2[p] for p in range(3)]
        k3, e3 = f(t + 0.5 * dt, x3, energy + 0.5 * dt * e2)
        x4 = [current[p] + dt * k3[p] for p in range(3)]
        k4, e4 = f(t + dt, x4, energy + dt * e3)
        current = [
            current[p] + dt * (k1[p] + 2*k2[p] + 2*k3[p] + k4[p]) / 6.0
            for p in range(3)
        ]
        drift = sum(current) / 3.0
        current = [x - drift for x in current]
        energy += dt * (e1 + 2*e2 + 2*e3 + e4) / 6.0
        if energy <= 0.0:
            raise RuntimeError("DC-link energy collapsed")

    if not waveform:
        raise RuntimeError("no waveform samples")
    n = len(waveform)

    def rms(column):
        return math.sqrt(sum(x*x for x in column) / n)

    vdc = [x[0] for x in waveform]
    rect = [x[1] for x in waveform]
    cap = [x[2] for x in waveform]
    phases = [[x[3][p] for x in waveform] for p in range(3)]
    upper_rms = [rms([x[4][p] for x in waveform]) for p in range(3)]
    lower_rms = [rms([x[5][p] for x in waveform]) for p in range(3)]
    result = {
        "vdc_min_V": min(vdc), "vdc_max_V": max(vdc),
        "vdc_mean_V": sum(vdc) / n,
        "vdc_ripple_pp_V": max(vdc) - min(vdc),
        "rectifier_peak_A": max(rect), "rectifier_rms_A": rms(rect),
        "capacitor_rms_A": rms(cap),
        "phase_rms_A": [rms(x) for x in phases],
        "upper_diode_rms_A": upper_rms, "lower_diode_rms_A": lower_rms,
        "max_phase_kcl_error_A": max(abs(sum(x[3])) for x in waveform),
        "model_scope": ("independent active-set MNA; six diode states; floating neutral; capacitor energy; " + load_model + " load"),
        "load_model": load_model,
        "load_power_W": load_power_W if load_model == "constant_power" else None,
        "load_resistance_ohm": load_resistance_ohm,
        "integrator": "classical RK4; independent active-set formulation",
        "samples": n,
        "phase_angle_rad": phase_angle_rad,
    }
    if return_waveform:
        result["waveform"] = waveform
    return result
