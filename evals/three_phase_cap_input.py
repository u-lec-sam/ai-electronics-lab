"""Educational phase-resolved three-phase six-diode capacitor-input rectifier.

Bounded hybrid model: one source-current state, explicit upper/lower diode
selection, one-at-a-time three-diode commutation transfer, and an ideal DC-link
capacitor. Qrr is a separate triangular stress-only pulse and is not fed back
into the source/capacitor state equations. Not a semiconductor charge model.
"""
from __future__ import annotations
import math


def simulate_capacitor_input_rectifier(
    *, line_voltage_V=380.0, frequency_Hz=50.0, phase_resistance_ohm=0.20,
    phase_inductance_H=0.0005, capacitance_F=220e-6, load_power_W=1000.0,
    diode_drop_V=1.0, timestep_s=1e-6, cycles=8,
    qrr_C=0.0, trr_s=4e-6, initial_dc_voltage_V=None, initial_current_A=0.0,
):
    values = (line_voltage_V, frequency_Hz, phase_inductance_H,
              capacitance_F, timestep_s, cycles, trr_s)
    if any(v <= 0 for v in values) or phase_resistance_ohm < 0:
        raise ValueError("voltage, frequency, L, C, dt, cycles and trr must be positive; R >= 0")
    if load_power_W < 0 or diode_drop_V < 0 or qrr_C < 0 or initial_current_A < 0:
        raise ValueError("load power, diode drop, Qrr and initial current must be nonnegative")
    if initial_dc_voltage_V is not None and initial_dc_voltage_V <= 0:
        raise ValueError("initial DC voltage must be positive")
    if timestep_s > 1.0 / (frequency_Hz * 1000.0):
        raise ValueError("timestep is too coarse: require at least 1000 steps per line cycle")

    omega = 2.0 * math.pi * frequency_Hz
    phase_peak = math.sqrt(2.0 / 3.0) * line_voltage_V
    vdc = (math.sqrt(2.0) * line_voltage_V - 2.0 * diode_drop_V
           if initial_dc_voltage_V is None else initial_dc_voltage_V)
    current = initial_current_A
    upper = 2
    lower = 1
    transfer = None
    transfer_events = []
    recovery_events = []
    samples = []
    steps = int(round(cycles / frequency_Hz / timestep_s))
    eval_start = (cycles - 1.0) / frequency_Hz
    r_loop = 2.0 * phase_resistance_ohm
    l_loop = 2.0 * phase_inductance_H

    def phases(t):
        a = omega * t
        return [phase_peak * math.sin(a),
                phase_peak * math.sin(a - 2.0 * math.pi / 3.0),
                phase_peak * math.sin(a + 2.0 * math.pi / 3.0)]

    def triangular_qrr(t, event):
        start, diode_group, old, new = event
        elapsed = t - start
        if qrr_C == 0.0 or elapsed < 0.0 or elapsed >= trr_s:
            return 0.0
        peak = 2.0 * qrr_C / trr_s
        z = elapsed / trr_s
        return peak * (2.0 * z if z <= 0.5 else 2.0 * (1.0 - z))

    for k in range(steps):
        t = k * timestep_s
        e = phases(t)
        next_upper = max(range(3), key=lambda p: e[p])
        next_lower = min(range(3), key=lambda p: e[p])

        if transfer is None:
            if next_upper != upper:
                transfer = {"group": "upper", "old": upper, "new": next_upper, "x": 0.0}
            elif next_lower != lower:
                transfer = {"group": "lower", "old": lower, "new": next_lower, "x": 0.0}

        x = 0.0
        group = None
        old = new = None
        if transfer is not None:
            group, old, new = transfer["group"], transfer["old"], transfer["new"]
            delta = (e[new] - e[old]) if group == "upper" else (e[old] - e[new])
            # First-order equal-source-inductance transfer approximation.
            dx = max(0.0, delta) * timestep_s / (2.0 * phase_inductance_H * max(current, 0.05))
            transfer["x"] = min(1.0, transfer["x"] + dx)
            x = transfer["x"]
            if x >= 1.0:
                transfer_events.append((t, group, old, new))
                if qrr_C:
                    recovery_events.append((t, group, old, new))
                if group == "upper":
                    upper = new
                else:
                    lower = new
                transfer = None
                x = 1.0

        if transfer is None:
            upper_now, lower_now = upper, lower
            vrect_source = e[upper_now] - e[lower_now]
            phase_i = [0.0, 0.0, 0.0]
            upper_i = [0.0, 0.0, 0.0]
            lower_i = [0.0, 0.0, 0.0]
            phase_i[upper_now] = current
            phase_i[lower_now] = -current
            upper_i[upper_now] = current
            lower_i[lower_now] = -current
            conducting = 2 if current > 0 else 0
        elif group == "upper":
            vrect_source = (1.0-x)*e[old] + x*e[new] - e[lower]
            phase_i = [0.0, 0.0, 0.0]
            upper_i = [0.0, 0.0, 0.0]
            lower_i = [0.0, 0.0, 0.0]
            phase_i[old] = (1.0-x)*current
            phase_i[new] = x*current
            phase_i[lower] = -current
            upper_i[old] = (1.0-x)*current
            upper_i[new] = x*current
            lower_i[lower] = -current
            conducting = 3 if current > 0 else 0
        else:
            vrect_source = e[upper] - ((1.0-x)*e[old] + x*e[new])
            phase_i = [0.0, 0.0, 0.0]
            upper_i = [0.0, 0.0, 0.0]
            lower_i = [0.0, 0.0, 0.0]
            phase_i[upper] = current
            phase_i[old] = -(1.0-x)*current
            phase_i[new] = -x*current
            upper_i[upper] = current
            lower_i[old] = -(1.0-x)*current
            lower_i[new] = -x*current
            conducting = 3 if current > 0 else 0

        vdrive = vrect_source - vdc - 2.0 * diode_drop_V - r_loop * current
        di_dt = vdrive / l_loop
        i_next = current + timestep_s * di_dt
        if current <= 0.0 and i_next < 0.0:
            i_next = 0.0
        i_next = max(0.0, i_next)
        # Energy-state integration avoids the incorrect constant-current C*dV step.
        p_dc = vdc * current
        v2_next = vdc*vdc + (2.0*timestep_s/capacitance_F)*(p_dc-load_power_W)
        v_next = math.sqrt(max(1.0, v2_next))

        if t >= eval_start:
            qrr_peak = 0.0
            for event in recovery_events:
                qrr_peak = max(qrr_peak, triangular_qrr(t, event))
            samples.append({
                "t": t, "vdc": vdc, "irect": current, "icap": current-load_power_W/max(vdc, 1.0),
                "phase_i": tuple(phase_i), "upper_i": tuple(upper_i), "lower_i": tuple(lower_i),
                "conducting_diodes": conducting, "qrr_peak_A": qrr_peak,
                "kcl": sum(phase_i),
            })
        current, vdc = i_next, v_next

    if not samples:
        raise RuntimeError("no steady-state samples")
    n = len(samples)
    def rms(key, index=None):
        vals = [s[key] if index is None else s[key][index] for s in samples]
        return math.sqrt(sum(v*v for v in vals)/n)

    phase_rms = [rms("phase_i", p) for p in range(3)]
    upper_rms = [rms("upper_i", p) for p in range(3)]
    lower_rms = [rms("lower_i", p) for p in range(3)]
    return {
        "vdc_min_V": min(s["vdc"] for s in samples),
        "vdc_max_V": max(s["vdc"] for s in samples),
        "vdc_mean_V": sum(s["vdc"] for s in samples)/n,
        "vdc_ripple_pp_V": max(s["vdc"] for s in samples)-min(s["vdc"] for s in samples),
        "rectifier_peak_A": max(s["irect"] for s in samples),
        "rectifier_rms_A": rms("irect"),
        "capacitor_rms_A": rms("icap"),
        "phase_rms_A": phase_rms,
        "upper_diode_rms_A": upper_rms,
        "lower_diode_rms_A": lower_rms,
        "diode_peak_A": max(max(abs(v) for v in s["upper_i"]+s["lower_i"]) for s in samples),
        "max_phase_kcl_error_A": max(abs(s["kcl"]) for s in samples),
        "three_diode_sample_fraction": sum(s["conducting_diodes"] == 3 for s in samples)/n,
        "commutation_events": len(transfer_events),
        "qrr_peak_A": max(s["qrr_peak_A"] for s in samples),
        "qrr_event_count": len(recovery_events),
        "samples": n,
        "model_scope": "hybrid educational phase-resolved approximation; not a validated switching-device model",
    }
