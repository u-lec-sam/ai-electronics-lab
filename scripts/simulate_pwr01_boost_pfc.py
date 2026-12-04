#!/usr/bin/env python3
"""AEL-002 PWR-01 ideal single-phase boost-PFC sizing model (NO POWER)."""
from __future__ import annotations
import math
P_OUT_W, ETA, PF, VDC_V = 1000.0, 0.95, 0.99, 380.0
CDC_F, LBOOST_H, FSW_HZ = 470e-6, 1.5e-3, 65e3
FREQUENCIES_HZ, INPUTS_VAC = (50.0, 60.0), (198.0, 220.0, 242.0)

def operating_point(vac: float, frequency: float) -> dict[str, float]:
    if vac <= 0 or frequency <= 0:
        raise ValueError("AC voltage and frequency must be positive")
    crest = math.sqrt(2.0) * vac
    return {
        "vac_rms_V": vac, "frequency_Hz": frequency,
        "input_current_rms_A": P_OUT_W/(vac*ETA*PF),
        "rectified_crest_V": crest,
        "boost_duty_at_crest": 1.0-crest/VDC_V,
        "dc_bus_ripple_pp_V": P_OUT_W/(2*math.pi*frequency*CDC_F*VDC_V),
        "boost_inductor_ripple_near_half_bus_A": VDC_V/(4*LBOOST_H*FSW_HZ),
        "dc_cap_energy_J": 0.5*CDC_F*VDC_V**2,
    }

def main() -> None:
    print("AEL-002 PWR-01 IDEAL STUDY ONLY — NO POWER")
    for f in FREQUENCIES_HZ:
        for v in INPUTS_VAC:
            print(" ".join(f"{k}={x:.6g}" for k,x in operating_point(v,f).items()))
    p=operating_point(220.0,50.0)
    assert abs(p["input_current_rms_A"]-4.84)<0.03
    assert 17.0<p["dc_bus_ripple_pp_V"]<19.0
    assert 0.9<p["boost_inductor_ripple_near_half_bus_A"]<1.1
    print("PASS pwr01 analytical invariants")
if __name__=="__main__": main()
