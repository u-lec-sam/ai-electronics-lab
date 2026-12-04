"""Manufacturer-datasheet reference points and bounded interpolation for AEL-002.

The listed MPNs are study references, not approved BOM selections. The switching
energy temperature endpoints at 25 C are chart-digitized estimates (±10% reading
uncertainty); 175 C endpoints are tabulated typical values. All current, voltage,
gate and diode test conditions are fixed and enforced: no current/voltage
extrapolation is performed.
"""
from __future__ import annotations
import math

# Values transcribed from manufacturer PDFs. Chart-read values are explicitly
# marked approximate; do not treat them as guaranteed limits or final design data.
_REFERENCE = {
    "C3M0025065D": {
        "manufacturer": "Wolfspeed",
        "role": "PWR-01 boost-switch reference only",
        "datasheet": "C3M0025065D Rev. 04, 2024-09, Tables p.2-3, Fig.25 p.8",
        "switching_test": {
            "vds_V": 400.0, "current_A": 33.5, "tj_points_C": [25.0, 175.0],
            "rg_ext_ohm": 2.5, "vgs_off_V": -4.0, "vgs_on_V": 15.0,
            "inductance_uH": 59.0, "freewheel_diode_mpn": "C3D16065A",
            "eon_J": [440e-6, 392e-6], "eoff_J": [200e-6, 238e-6],
            "chart_read_uncertainty_fraction": 0.10,
            "175C_table_values_are_typical": True,
        },
        "rds_on": {"tj_points_C": [25.0, 175.0], "ohm": [25e-3, 33e-3],
                   "current_A": 33.5, "vgs_V": 15.0, "values_are_typical": True},
        "gate_charge_C": 108e-9,
        "r_theta_jc_K_per_W": 0.46,
        "internal_body_diode_qrr_C": 309e-9,
        "internal_body_diode_qrr_test": "Isd=33.5 A, Vr=400 V, Tj=175 C, diF/dt=745 A/us",
    },
    "C3M0032120K1": {
        "manufacturer": "Wolfspeed",
        "role": "PWR-02 AFE-switch reference only",
        "datasheet": "C3M0032120K1 Rev.2, 2024-10, Tables p.2-3, Fig.26 p.8",
        "switching_test": {
            "vds_V": 800.0, "current_A": 38.9, "tj_points_C": [25.0, 175.0],
            "rg_ext_ohm": 2.5, "vgs_off_V": -4.0, "vgs_on_V": 15.0,
            "inductance_uH": 99.0, "freewheel_diode_mpn": "C4D40120D",
            "eon_J": [450e-6, 387e-6], "eoff_J": [80e-6, 91e-6],
            "chart_read_uncertainty_fraction": 0.10,
            "175C_table_values_are_typical": True,
        },
        "rds_on": {"tj_points_C": [25.0, 175.0], "ohm": [32e-3, 55e-3],
                   "current_A": 38.9, "vgs_V": 15.0, "values_are_typical": True},
        "gate_charge_C": 113e-9,
        "r_theta_jc_K_per_W": 0.44,
        "internal_body_diode_qrr_C": 894e-9,
        "internal_body_diode_qrr_test": "Isd=38.9 A, Vr=800 V, Tj=175 C, diF/dt=7460 A/us",
    },
}


def interpolate_bounded(points_x: list[float], points_y: list[float], x: float) -> float:
    """Piecewise-linear interpolation; strictly refuses extrapolation."""
    if len(points_x) != len(points_y) or len(points_x) < 2:
        raise ValueError("curve needs matching x/y arrays with at least two points")
    if not math.isfinite(x) or any(not math.isfinite(v) for v in points_x + points_y):
        raise ValueError("curve and query values must be finite")
    if any(points_x[i] >= points_x[i + 1] for i in range(len(points_x) - 1)):
        raise ValueError("curve x coordinates must be strictly increasing")
    if x < points_x[0] or x > points_x[-1]:
        raise ValueError("query is outside datasheet curve range; extrapolation forbidden")
    for i, xp in enumerate(points_x):
        if x == xp:
            return points_y[i]
    for i in range(len(points_x) - 1):
        x0, x1 = points_x[i], points_x[i + 1]
        if x0 < x < x1:
            ratio = (x - x0) / (x1 - x0)
            return points_y[i] + ratio * (points_y[i + 1] - points_y[i])
    raise AssertionError("bounded interpolation interval not found")


def get_reference_dataset(mpn: str) -> dict:
    try:
        return _REFERENCE[mpn]
    except KeyError as exc:
        raise ValueError(f"no sourced reference dataset for {mpn}") from exc


def calculate_reference_switch_loss(mpn: str, current_rms_A: float,
        switching_event_current_A: float, switching_frequency_Hz: float,
        junction_temperature_C: float) -> dict:
    """Calculate only at the datasheet's fixed test current/voltage/gate condition.

    This is a manufacturer test-point worksheet, not an AEL-002 operating-point
    prediction. Eon/Eoff are from the external-SiC-diode test and already include
    the commutation observed in that test; do not add a separate Erec term.
    """
    d = get_reference_dataset(mpn)
    sw, rds = d["switching_test"], d["rds_on"]
    for value, name in ((current_rms_A, "current_rms_A"),
                        (switching_event_current_A, "switching_event_current_A"),
                        (switching_frequency_Hz, "switching_frequency_Hz"),
                        (junction_temperature_C, "junction_temperature_C")):
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and nonnegative")
    if switching_frequency_Hz <= 0:
        raise ValueError("switching_frequency_Hz must be positive")
    test_current = sw["current_A"]
    if not math.isclose(current_rms_A, test_current, rel_tol=0, abs_tol=1e-9):
        raise ValueError("RMS current differs from datasheet test point; no current interpolation available")
    if not math.isclose(switching_event_current_A, test_current, rel_tol=0, abs_tol=1e-9):
        raise ValueError("switching event current differs from datasheet test point")
    t = sw["tj_points_C"]
    eon = interpolate_bounded(t, sw["eon_J"], junction_temperature_C)
    eoff = interpolate_bounded(t, sw["eoff_J"], junction_temperature_C)
    rds_value = interpolate_bounded(rds["tj_points_C"], rds["ohm"], junction_temperature_C)
    p_cond = current_rms_A ** 2 * rds_value
    p_switch = switching_frequency_Hz * (eon + eoff)
    gate_swing = sw["vgs_on_V"] - sw["vgs_off_V"]
    p_gate = d["gate_charge_C"] * gate_swing * switching_frequency_Hz
    return {
        "mpn": mpn, "role": d["role"], "junction_temperature_C": junction_temperature_C,
        "test_current_A": test_current, "test_vds_V": sw["vds_V"],
        "rds_on_ohm_typ_interpolated": rds_value,
        "eon_J_interpolated": eon, "eoff_J_interpolated": eoff,
        "chart_read_uncertainty_fraction": sw["chart_read_uncertainty_fraction"],
        "conduction_W": p_cond, "switching_W": p_switch, "gate_drive_W": p_gate,
        "total_W": p_cond + p_switch + p_gate,
        "switching_energy_per_cycle_J": eon + eoff,
        "gate_charge_C": d["gate_charge_C"], "gate_swing_V": gate_swing,
        "r_theta_jc_K_per_W": d["r_theta_jc_K_per_W"],
        "external_diode_mpn": sw["freewheel_diode_mpn"],
        "separate_recovery_energy_added": False,
        "datasheet": d["datasheet"],
        "limitations": [
            "reference MPN pair only; not selected as AEL-002 BOM",
            "switching energy at 25 C is chart-digitized ±10%; 175 C is tabulated typical",
            "only the fixed datasheet current, bus voltage, gate swing and Rg are supported",
            "RDS(on) interpolation is a two-point typical-value approximation",
            "no current/voltage/gate-resistor extrapolation; no parasitic or deadtime correction",
        ],
    }


def c3d16065a_forward_model(tj_C: float, forward_current_A: float) -> dict[str, float]:
    """Wolfspeed C3D16065A datasheet diode model, valid Tj=25..175 C."""
    if not math.isfinite(tj_C) or not 25 <= tj_C <= 175:
        raise ValueError("C3D16065A diode model is valid only from Tj=25 to 175 C")
    if not math.isfinite(forward_current_A) or forward_current_A < 0:
        raise ValueError("forward current must be finite and nonnegative")
    vt = 0.94 - 1.0e-3 * tj_C
    rt = 0.027 + 2.8e-4 * tj_C
    return {"vt_V": vt, "rt_ohm": rt, "vf_V": vt + forward_current_A * rt}


def c3d16065a_trace_conduction_loss(currents_A: list[float], tj_C: float) -> dict[str, float]:
    """Average diode conduction power from equal-time-spaced nonnegative samples."""
    if not currents_A:
        raise ValueError("at least one current sample is required")
    model = c3d16065a_forward_model(tj_C, 0.0)
    samples = []
    for current in currents_A:
        if not math.isfinite(current) or current < 0:
            raise ValueError("diode forward-current samples must be finite and nonnegative")
        samples.append(model["vt_V"] * current + model["rt_ohm"] * current * current)
    return {"average_conduction_W": sum(samples) / len(samples),
            "average_current_A": sum(currents_A) / len(currents_A),
            "rms_current_A": math.sqrt(sum(x*x for x in currents_A) / len(currents_A)),
            "peak_current_A": max(currents_A), "junction_temperature_C": tj_C,
            "r_theta_jc_K_per_W": 1.0,
            "datasheet_model": "C3D16065A Rev.3, p.5, VFT=VT+IF*RT"}


def c4d40120d_forward_voltage_reference(tj_C: float, forward_current_A: float) -> float:
    """Interpolate Wolfspeed C4D40120D tabulated VF at its 20 A test current."""
    if not math.isclose(forward_current_A, 20.0, rel_tol=0, abs_tol=1e-9):
        raise ValueError("C4D40120D tabulated VF supports only its 20 A test point")
    return interpolate_bounded([25.0, 175.0], [1.5, 2.2], tj_C)
