#!/usr/bin/env python3
"""AEL-002 ideal switched power-stage probes. Simulation only; NO POWER."""
from __future__ import annotations
import math


def _require_positive_finite(**values: float) -> None:
    for name, value in values.items():
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be finite and positive")


def _require_efficiency_pf(eta: float, pf: float) -> None:
    if eta > 1.0 or pf > 1.0:
        raise ValueError("efficiency eta and power factor pf must not exceed one")


def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def simulate_boost_pfc(
    vac_rms: float = 198.0, f_line: float = 50.0, p_out: float = 1000.0,
    eta: float = 0.95, pf: float = 0.99, v_bus0: float = 380.0,
    c_bus: float = 470e-6, l_boost: float = 1.5e-3,
    f_sw: float = 65e3, samples_per_switch: int = 80,
) -> dict[str, float]:
    """Bridge + CCM boost ideal switch states, PI current shaping and bus energy."""
    _require_positive_finite(
        vac_rms=vac_rms, f_line=f_line, p_out=p_out, eta=eta, pf=pf,
        v_bus0=v_bus0, c_bus=c_bus, l_boost=l_boost, f_sw=f_sw,
    )
    _require_efficiency_pf(eta, pf)
    if samples_per_switch < 4:
        raise ValueError("samples_per_switch must be at least four")
    dt = 1.0 / (f_sw * samples_per_switch)
    steps = round(1.0 / f_line / dt)
    i_l, v_bus, integral = 0.0, v_bus0, 0.0
    i_peak = 0.0
    v_min, v_max = v_bus0, v_bus0
    i_sq_sum = 0.0
    kp, ki = 0.05, 50.0
    p_bus_load = p_out / eta
    for k in range(steps):
        t = k * dt
        vin = abs(math.sqrt(2.0) * vac_rms * math.sin(2.0 * math.pi * f_line * t))
        i_ref = math.sqrt(2.0) * p_out / (vac_rms * eta * pf) * abs(math.sin(2.0 * math.pi * f_line * t))
        error = i_ref - i_l
        candidate_integral = integral + error * dt
        duty_ff = 1.0 - vin / max(v_bus, 1.0)
        duty = clamp(duty_ff + kp * error + ki * candidate_integral, 0.0, 0.95)
        if 0.0 < duty < 0.95:
            integral = candidate_integral
        carrier = (k % samples_per_switch) / samples_per_switch
        switch_on = carrier < duty
        v_l = vin if switch_on else vin - v_bus
        i_l = max(0.0, i_l + v_l / l_boost * dt)
        i_bus = 0.0 if switch_on else i_l
        i_cap = i_bus - p_bus_load / max(v_bus, 1.0)
        v_bus += i_cap / c_bus * dt
        i_peak = max(i_peak, i_l)
        v_min, v_max = min(v_min, v_bus), max(v_max, v_bus)
        i_sq_sum += i_l * i_l
    return {
        "dt_s": dt, "steps": float(steps), "line_current_rms_A": p_out / (vac_rms * eta * pf),
        "inductor_peak_A": i_peak, "inductor_rms_A": math.sqrt(i_sq_sum / steps),
        "bus_min_V": v_min, "bus_max_V": v_max,
        "inductor_ripple_reference_A": v_bus0 / (4.0 * l_boost * f_sw),
    }


def simulate_three_phase_afe(
    v_ll_rms: float = 342.0, f_grid: float = 50.0, p_out: float = 5000.0,
    eta: float = 0.97, pf: float = 0.99, v_bus: float = 650.0,
    l_phase: float = 2e-3, r_phase: float = 0.15, f_sw: float = 16e3,
    samples_per_switch: int = 80, cycles: int = 3,
) -> dict[str, float]:
    """Ideal two-level AFE with min/max common-mode carrier SVPWM and L-R grid filter."""
    _require_positive_finite(
        v_ll_rms=v_ll_rms, f_grid=f_grid, p_out=p_out, eta=eta, pf=pf,
        v_bus=v_bus, l_phase=l_phase, f_sw=f_sw,
    )
    _require_efficiency_pf(eta, pf)
    if not math.isfinite(r_phase) or r_phase < 0:
        raise ValueError("r_phase must be finite and nonnegative")
    if samples_per_switch < 4 or cycles < 1:
        raise ValueError("samples_per_switch must be >= 4 and cycles >= 1")
    dt = 1.0 / (f_sw * samples_per_switch)
    steps_per_cycle = round(1.0 / f_grid / dt)
    steps = steps_per_cycle * cycles
    v_phase_peak = math.sqrt(2.0 / 3.0) * v_ll_rms
    i_line = p_out / (math.sqrt(3.0) * v_ll_rms * eta * pf)
    i_peak_ref = math.sqrt(2.0) * i_line * pf
    omega = 2.0 * math.pi * f_grid
    kp = 2.0 * math.pi * 500.0 * l_phase
    currents = [0.0, 0.0, 0.0]
    squares = [0.0, 0.0, 0.0]
    peak = 0.0
    clipped = 0
    last_cycle_start = steps - steps_per_cycle
    for k in range(steps):
        t = k * dt
        theta = omega * t
        ramp = min(1.0, t / (0.25 / f_grid))
        vg = [v_phase_peak * math.sin(theta - j * 2.0 * math.pi / 3.0) for j in range(3)]
        ir = [ramp * i_peak_ref * math.sin(theta - j * 2.0 * math.pi / 3.0) for j in range(3)]
        vref = []
        for j in range(3):
            di_ref = ramp * i_peak_ref * omega * math.cos(theta - j * 2.0 * math.pi / 3.0)
            vref.append(vg[j] + r_phase * ir[j] + l_phase * di_ref + kp * (ir[j] - currents[j]))
        common = -0.5 * (max(vref) + min(vref))
        duty = [0.5 + (vref[j] + common) / v_bus for j in range(3)]
        if min(duty) < 0.0 or max(duty) > 1.0:
            clipped += 1
        duty = [clamp(x, 0.0, 1.0) for x in duty]
        carrier = (k % samples_per_switch) / samples_per_switch
        states = [1.0 if carrier < duty[j] else 0.0 for j in range(3)]
        pole_mean = sum(states) / 3.0
        v_converter = [(states[j] - pole_mean) * v_bus for j in range(3)]
        for j in range(3):
            currents[j] += (v_converter[j] - vg[j] - r_phase * currents[j]) / l_phase * dt
            if k >= last_cycle_start:
                squares[j] += currents[j] * currents[j]
            peak = max(peak, abs(currents[j]))
    rms = math.sqrt(sum(squares) / (3.0 * steps_per_cycle))
    return {
        "dt_s": dt, "steps": float(steps), "line_current_reference_rms_A": i_line,
        "phase_current_rms_A_last_cycle": rms, "phase_current_peak_A": peak,
        "duty_clipped_samples": float(clipped),
        "svm_line_line_rms_limit_V": v_bus / math.sqrt(2.0),
    }


if __name__ == "__main__":
    print("AEL-002 switched-model probes — idealized simulation only / NO POWER")
    for name, result in (
        ("PWR-01", simulate_boost_pfc()),
        ("PWR-02", simulate_three_phase_afe()),
    ):
        print(name)
        for key, value in result.items():
            print(f"  {key}={value:.8g}")
