# AEL-002 PWR-02 — 3P380 Active Front End Design Study

**Document:** AEL2-PWR-02 Rev.A0 · **Status:** averaged-model/calculation study only  
**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware test.  
All AEL-specific power, DC-link, filter, switching and efficiency values below are AEL_ASSUMPTION/provisional unless stated as baseline.

## 1. Study boundary

| Parameter | Study value | Provenance |
|---|---:|---|
| Input | 3-phase 380 VAC line-line, 50/60 Hz | AEL2-PB-001 Rev.A |
| Input tolerance | ±10% sensitivity | AEL_ASSUMPTION |
| Output power | 5 kW | AEL2-PB-001 Rev.A |
| DC link | 650 VDC | AEL2-PB-001 Rev.A provisional |
| Topology | 2-level, 3-leg bidirectional AFE | architecture candidate |
| Switch class | 1200 V | AEL2-PB-001 Rev.A class assumption; not part approval |
| Filter inductance/resistance | 2 mH / 0.15 Ω per phase | AEL_ASSUMPTION for averaged model |
| DC-link capacitance | 2 mF equivalent | AEL_ASSUMPTION for energy study |
| Switching frequency | 16 kHz | AEL baseline PWM assumption; losses/EMI unverified |

## 2. Power path and controller partition

3P AC → input protection/EMI → three-phase line reactors/filter → six-switch active rectifier → DC-link capacitor/precharge/discharge → inverter DC bus. Bidirectional topology does not establish grid-code, anti-islanding or regenerative safety compliance.

## 3. Electrical operating point

V_ph,rms=380/√3=219.4 V; V_ph,pk=310.3 V; V_LL,pk=537.4 V.

For P_out=5 kW, η=0.97, PF=0.99:
I_line,rms=P_out/(√3·V_LL·η·PF)≈7.91 A. This is not a conductor, connector, reactor or semiconductor rating.

Ideal SVPWM maximum fundamental line-line RMS ≈ V_DC/√2 = 459.6 V at 650 VDC. The 380 V fundamental uses about 82.7% of this ideal limit. Dead-time, filter voltage, control reserve and transients reduce practical headroom.

## 4. Averaged dq filter model

For grid-voltage-oriented synchronous dq coordinates (v_gq=0):
L·d(i_d)/dt = v_conv,d − v_grid,d − R·i_d + ωL·i_q
L·d(i_q)/dt = v_conv,q − v_grid,q − R·i_q − ωL·i_d.

P_grid≈1.5·v_grid,d·i_d for the peak-valued dq convention. Unity-PF target i_q≈0. Nominal i_d,ref≈√2·I_line,rms·PF≈11.08 A peak. With L=2 mH and f=60 Hz, ωL·i_d≈8.35 V. Model R/L are assumptions. PI gains in the companion script use assumed 500 Hz bandwidth; not a validated digital controller.

## 5. DC-link energy

For C=2 mF and VDC=650 V: E_DC=½CV²=422.5 J. This illustrates need for controlled precharge, independent discharge and residual-voltage verification. It is not a service-safe declaration. Actual C depends on load transients, bus excursion, ripple current, lifetime and regenerative-energy envelope.

## 6. Companion model and limitations

scripts/simulate_pwr02_afe_averaged.py integrates dq filter equations with RK4, PI current controller, ideal grid-voltage feed-forward and vector voltage limit. It excludes PWM switching, semiconductor drops, dead-time, grid impedance variation, PLL dynamics, sampling delay, ADC quantization, DC-link dynamics and protection hardware. It is a plant sanity model, not PLECS or hardware/HIL evidence.

Future sweeps: 342/380/418 VAC, 50/60 Hz, L/R tolerance, DC bus 600–700 V, current ramps, voltage-vector saturation, PLL phase error, unbalanced grid, phase loss, regenerative power and fault inhibit. Define thresholds before pass/fail claims.

## 7. Open engineering gates

Exact switch, gate-driver supply/isolation, DESAT/OCP, short-circuit withstand, reactor saturation/loss, EMI/LCL damping, common-mode current, DC capacitor ripple/life, busbar, precharge/discharge, contactors, fuse coordination, phase-loss, grounding, creepage/clearance and standards remain unresolved. 1200 V is a class assumption, not approved component selection.
