#!/usr/bin/env python3
"""AEL-002 PWR-02 averaged grid-following AFE dq current-loop model (NO POWER)."""
from __future__ import annotations
import math
P_OUT_W, ETA, PF, VLL_RMS_V = 5000.0, 0.97, 0.99, 380.0
F_GRID_HZ, VDC_V, L_H, R_OHM, BW_HZ = 60.0, 650.0, 2e-3, 0.15, 500.0
DT_S, T_END_S = 10e-6, 0.08

def operating_point():
    vph=VLL_RMS_V/math.sqrt(3.0); vgd=math.sqrt(2.0)*vph
    iline=P_OUT_W/(math.sqrt(3.0)*VLL_RMS_V*ETA*PF)
    return {"v_phase_rms_V":vph,"v_grid_d_peak_V":vgd,"line_current_rms_A":iline,
            "id_reference_peak_A":math.sqrt(2.0)*iline*PF,
            "svm_line_line_rms_limit_V":VDC_V/math.sqrt(2.0),
            "dc_link_energy_J":0.5*2e-3*VDC_V**2}

def derivative(y, ref, vgd, omega):
    id_,iq,xi_d,xi_q=y; wc=2*math.pi*BW_HZ
    kp,ki=L_H*wc,R_OHM*wc; ed,eq=ref-id_,-iq
    vd=vgd+R_OHM*id_-omega*L_H*iq+kp*ed+ki*xi_d
    vq=R_OHM*iq+omega*L_H*id_+kp*eq+ki*xi_q
    vmax=VDC_V/math.sqrt(3.0); mag=math.hypot(vd,vq)
    if mag>vmax: vd,vq=vd*vmax/mag,vq*vmax/mag
    return ((vd-vgd-R_OHM*id_+omega*L_H*iq)/L_H,
            (vq-R_OHM*iq-omega*L_H*id_)/L_H,ed,eq)

def add(a,b,s): return tuple(x+s*z for x,z in zip(a,b))
def rk4_step(y,h,ref,vgd,omega):
    k1=derivative(y,ref,vgd,omega)
    k2=derivative(add(y,k1,h/2),ref,vgd,omega)
    k3=derivative(add(y,k2,h/2),ref,vgd,omega)
    k4=derivative(add(y,k3,h),ref,vgd,omega)
    return tuple(y[i]+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6 for i in range(4))

def simulate():
    p=operating_point(); omega=2*math.pi*F_GRID_HZ; y=(0.,0.,0.,0.)
    for _ in range(round(T_END_S/DT_S)):
        y=rk4_step(y,DT_S,p["id_reference_peak_A"],p["v_grid_d_peak_V"],omega)
    return {**p,"final_id_A":y[0],"final_iq_A":y[1],
            "id_error_A":p["id_reference_peak_A"]-y[0],"iq_abs_A":abs(y[1])}

def dc_link_energy_j(capacitance_f, voltage_v):
    """Stored capacitor energy in joules; ideal capacitor only."""
    if not math.isfinite(capacitance_f) or capacitance_f <= 0:
        raise ValueError("capacitance must be finite and positive")
    if not math.isfinite(voltage_v) or voltage_v < 0:
        raise ValueError("voltage must be finite and non-negative")
    return 0.5 * capacitance_f * voltage_v ** 2


def dc_link_energy_headroom_j(capacitance_f, initial_voltage_v, max_voltage_v):
    """Usable ideal capacitor energy between two non-negative bus voltages."""
    if not math.isfinite(initial_voltage_v) or not math.isfinite(max_voltage_v):
        raise ValueError("bus voltages must be finite")
    if max_voltage_v < initial_voltage_v:
        raise ValueError("maximum voltage must not be below initial voltage")
    return (dc_link_energy_j(capacitance_f, max_voltage_v)
            - dc_link_energy_j(capacitance_f, initial_voltage_v))


def regenerative_energy_balance(regen_power_w, duration_s, capacitance_f,
                                initial_voltage_v, max_voltage_v):
    """Capacitor-only upper-bound balance; no grid return/load/sink."""
    if any(not math.isfinite(x) or x < 0 for x in (regen_power_w, duration_s)):
        raise ValueError("regenerative power and duration must be finite and non-negative")
    headroom = dc_link_energy_headroom_j(capacitance_f, initial_voltage_v, max_voltage_v)
    incoming = regen_power_w * duration_s
    cap_absorbed = min(incoming, headroom)
    excess = max(0.0, incoming - headroom)
    final_voltage = math.sqrt(initial_voltage_v ** 2 + 2.0 * incoming / capacitance_f)
    return {
        "regenerative_energy_J": incoming,
        "capacitor_headroom_J": headroom,
        "capacitor_absorbed_J": cap_absorbed,
        "energy_excess_beyond_voltage_window_J": excess,
        "unmanaged_cap_only_voltage_V": final_voltage,
        "model_scope": "ideal capacitor only; excludes AFE grid return, load, brake chopper and losses",
    }


def main():
    print("AEL-002 PWR-02 AVERAGED MODEL ONLY — NO POWER")
    p=simulate()
    for k,v in p.items(): print(f"{k}={v:.8g}")
    assert 7.5<p["line_current_rms_A"]<8.5
    assert p["svm_line_line_rms_limit_V"]>VLL_RMS_V
    assert abs(p["id_error_A"])<0.05 and p["iq_abs_A"]<0.05
    print("PASS pwr02 averaged dq loop invariants")
if __name__=="__main__": main()
