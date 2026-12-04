"""Data-driven AEL-002 semiconductor loss and single-device thermal estimates.

No device is selected by this module. Energies and conduction parameters must be
interpolated from the exact manufacturer's datasheet at the stated operating
condition before this calculation is used for a design decision.
"""
from __future__ import annotations
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class SwitchLossInput:
    """Per-switch operating point; energy values are joules per event.

    Eon/Eoff/Erec must already match switching voltage, event current, Tj and
    gate conditions. No automatic datasheet scaling is attempted.
    """
    technology: str
    current_rms_A: float
    current_avg_abs_A: float
    switching_frequency_Hz: float
    junction_temperature_C: float
    rds_on_ohm_at_tj: float | None
    vce_sat_avg_V_at_tj: float | None
    eon_J: float
    eoff_J: float
    erec_J: float
    gate_charge_C: float
    gate_voltage_V: float
    switching_voltage_V: float
    switching_event_current_A: float
    source_reference: str

    def validate(self) -> None:
        if self.technology not in {"MOSFET", "IGBT"}:
            raise ValueError("technology must be MOSFET or IGBT")
        values = (self.current_rms_A, self.current_avg_abs_A, self.eon_J,
                  self.eoff_J, self.erec_J, self.gate_charge_C, self.gate_voltage_V,
                  self.switching_voltage_V, self.switching_event_current_A)
        if any(not math.isfinite(x) or x < 0 for x in values):
            raise ValueError("currents, energies, charge and voltages must be finite and nonnegative")
        if self.current_avg_abs_A > self.current_rms_A + 1e-12:
            raise ValueError("average absolute current cannot exceed RMS current")
        if not math.isfinite(self.switching_frequency_Hz) or self.switching_frequency_Hz <= 0:
            raise ValueError("switching_frequency_Hz must be finite and positive")
        if not math.isfinite(self.junction_temperature_C) or not self.source_reference.strip():
            raise ValueError("finite Tj and a source reference are required")
        if self.technology == "MOSFET":
            if (self.rds_on_ohm_at_tj is None or not math.isfinite(self.rds_on_ohm_at_tj)
                    or self.rds_on_ohm_at_tj < 0):
                raise ValueError("MOSFET requires finite nonnegative RDS(on) at Tj")
            if self.vce_sat_avg_V_at_tj is not None:
                raise ValueError("MOSFET must not specify IGBT VCE(sat)")
        else:
            if (self.vce_sat_avg_V_at_tj is None or not math.isfinite(self.vce_sat_avg_V_at_tj)
                    or self.vce_sat_avg_V_at_tj < 0):
                raise ValueError("IGBT requires finite waveform-weighted VCE(sat)")
            if self.rds_on_ohm_at_tj is not None:
                raise ValueError("IGBT must not specify MOSFET RDS(on)")


def calculate_switch_losses(data: SwitchLossInput) -> dict[str, float]:
    """Return per-device conduction, switching, gate-drive and total watts."""
    data.validate()
    if data.technology == "MOSFET":
        p_cond = data.current_rms_A**2 * float(data.rds_on_ohm_at_tj)
    else:
        p_cond = float(data.vce_sat_avg_V_at_tj) * data.current_avg_abs_A
    p_switch = data.switching_frequency_Hz * (data.eon_J + data.eoff_J + data.erec_J)
    p_gate = data.gate_charge_C * data.gate_voltage_V * data.switching_frequency_Hz
    return {"conduction_W": p_cond, "switching_W": p_switch,
            "gate_drive_W": p_gate, "total_W": p_cond + p_switch + p_gate}


def steady_state_junction_temperature(power_loss_W: float, ambient_C: float,
        r_theta_jc_K_per_W: float, r_theta_cs_K_per_W: float,
        r_theta_sa_K_per_W: float) -> dict[str, float]:
    """Single-device series thermal path; shared-heatsink coupling excluded."""
    values = (power_loss_W, r_theta_jc_K_per_W, r_theta_cs_K_per_W, r_theta_sa_K_per_W)
    if any(not math.isfinite(x) or x < 0 for x in values) or not math.isfinite(ambient_C):
        raise ValueError("power, ambient and thermal resistances must be finite; power/Rtheta nonnegative")
    dt_jc = power_loss_W * r_theta_jc_K_per_W
    dt_cs = power_loss_W * r_theta_cs_K_per_W
    dt_sa = power_loss_W * r_theta_sa_K_per_W
    return {"delta_t_jc_K": dt_jc, "delta_t_cs_K": dt_cs,
            "delta_t_sa_K": dt_sa,
            "junction_temperature_C": ambient_C + dt_jc + dt_cs + dt_sa}
