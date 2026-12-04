## 8. Reconciled input current, switched AFE model and first-pass stress envelope

Use I_line=P_out/(√3·V_LL·η·PF). At 5 kW, η=.97, PF=.99: 7.911 A RMS at 380 V L-L, 8.790 A at 342 V (−10%), and 7.192 A at 418 V (+10%). The baseline pair η=.94/PF=.95 gives 8.51 A at 380 V and 9.45 A at 342 V. Do not mix these assumption sets. The earlier high-line voltage reserve check remains separate from current stress.

For unity-displacement sinusoidal current, phase peak at 342 V is √2·8.790≈12.431 A. With L=2 mH and fs=16 kHz, a conservative initial PWM ripple envelope ΔIpp≈Vdc/(8Lfs)=2.539 A is used only as a design sensitivity; sector-dependent SVPWM ripple must be obtained from the exact switching sequence and grid angle. First-pass peak envelope≈12.431+1.270=13.701 A under this formula. A more conservative leg-state bound Vdc/(4Lfs)=5.078 App would give 14.970 A; use the latter for preliminary device/reactor peak stress until switching simulation proves a tighter bound. Neither is a semiconductor pulse rating.

At 650 V, ideal linear SVPWM line-line RMS ceiling is Vdc/√2=459.62 V. A 418-V high-line grid uses 90.94% of this ideal limit, leaving only 41.6 V line-line RMS ideal margin before filter voltage, deadtime, grid unbalance, PLL error, transient current-control voltage and modulation saturation. The AFE must demonstrate stable current control at 418 V and minimum DC bus, not just nominal 380 V. The phase-peak converter limit Vdc/√3=375.28 V; 418-V grid phase peak is 341.30 V.

The per-phase reactor copper loss for R=0.15 Ω is I²R: 9.38 W/phase at 7.91 A and 11.60 W/phase at 8.79 A, before AC winding/core loss. For Cbus=2 mF, Vdc=650 V, stored energy is 422.5 J. A 5-kW uncompensated power mismatch lasting 1 ms changes the ideal bus voltage by approximately ΔV≈ΔP·Δt/(C·V)=3.85 V; use exact energy equation for large excursions.

### Switched 2-level AFE model and limitations

The carrier model creates three 120° grid voltages and current references, computes the dq-equivalent feed-forward plus PI current-control voltage, applies min/max common-mode injection (carrier-based SVPWM), compares three duty commands with a triangular carrier, converts the three switch states to phase-neutral converter voltages, and integrates each L-R phase current. It is an ideal two-level bridge with averaged DC source: no semiconductor deadtime/drop, DC-link ripple, PLL, ADC delay/quantization, gate-driver propagation, common-mode parasitics, grid impedance or regeneration energy path. It is suitable for topology and modulation-envelope regression, not THD/grid-code certification or device SOA proof.

### Semiconductor, filter and thermal worksheet

- Each switch blocks approximately Vdc plus switching overshoot; 650 V is not the maximum bus. The 1200-V class is only a baseline class assumption. Check worst-case bus OVP, grid surge, stray inductance, clamp, repetitive peak and derating against exact device datasheet.
- Switch conduction: MOSFET Pcond≈I_rms²·RDS(on)(Tj) with topology-dependent duty/current distribution; IGBT Pcond from VCE(sat)(Ic,Tj). Switching Psw≈fs·(Eon+Eoff+Erec) at actual Vdc/current/gate resistance/Tj. Add gate-drive and output-capacitance losses.
- Reactor copper: Pcu=3·I_phase,rms²·R_phase(T); core loss from vendor material curves and actual ripple flux. Check saturation, gap, winding skin/proximity and acoustic vibration.
- DC capacitor: calculate RMS ripple from instantaneous i_C=i_rectifier−i_inverter; P_ESR=Σ I_rms,k²·ESR(f_k,T). 2-mF energy alone does not establish ripple-current life.
- Heatsink closure: sum per-device conduction/switching loss, rectifier/inductor/capacitor loss, thermal coupling and airflow; calculate Tj with transient Zθ and worst ambient. No exact semiconductor MPN means no valid thermal sign-off.

### Protection and grid-fault worksheet

Independent hardware phase overcurrent/short-circuit and gate inhibit; desaturation/short-circuit protection with device-specific soft turn-off; DC-link OVP/UVP; phase loss and sequence; grid over/undervoltage and frequency; PLL unlock; current-vector saturation; reactor thermal trip; DC-link precharge/discharge; regenerative power direction and grid-loss response; fault latch/manual re-arm. AFE bidirectionality does not itself prove anti-islanding, grid-code, safe regeneration or functional-safety compliance. All thresholds and response times remain TBD.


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


## 2026-12-04 — loss, thermal, precharge and discharge sensitivity worksheet

All values below are explicitly **AEL_ASSUMPTION / MODEL_DERIVED sensitivity examples**, not selected component ratings. They make the loss and thermal design equations numerically actionable while exact MPNs remain TBD.

### PWR-01 1P220 boost-PFC loss sensitivity

At 198 VAC, 1 kW, η=.95 and PF=.99, the line current is 5.370 Arms. With ideal sinusoidal current and the illustrative boost duty (D=1-|v_{rect}|/380), numerical line-cycle weighting gives switch conduction RMS ≈3.286 A and boost-diode RMS ≈4.247 A. An illustrative hot MOSFET (R_{DS(on)}=80 mΩ) gives (P_{Q,cond}=I_{Q,rms}^2R≈0.86 W). A boost diode assumed (V_F=1.5 V) gives (P_D≈V_F·I_{D,avg}=4.20 W). A bridge with two conducting diode drops each assumed 1.0 V gives (P_{bridge}≈2V_F·I_{rect,avg}=9.67 W).

Switching loss remains a datasheet parameter: (P_{sw}=f_s(E_{on}+E_{off}+E_{rr})). At 65 kHz, 50/100/150 µJ per complete switching cycle corresponds to 3.25/6.50/9.75 W. Do not assume these energies without a candidate device's voltage/current/gate-resistance/temperature curves. If hot inductor DCR is provisionally 80 mΩ, (P_{L,Cu}=5.388^2·0.08≈2.32 W). If the 100-Hz capacitor ESR is provisionally 80 mΩ, the 1.861-Arms 2f component alone dissipates ≈0.28 W; switching/harmonic ripple adds.

The above partial subtotal is roughly 17.2 W before switching loss, core loss, AC winding loss, EMI filter, snubber, auxiliary supply and temperature coupling. This is not a converter efficiency prediction.

### PWR-02 3P380 AFE loss sensitivity

At 342 V L-L, 5 kW, η=.97 and PF=.99, phase current is 8.790 Arms. The 2-mH / 0.15-Ω-per-phase reactor assumption yields (P_{L,Cu}=3I^2R≈34.77 W), excluding AC copper/core loss. For a sinusoidal phase current, a first-order two-level leg split gives each switch RMS ≈(I_{phase,rms}/√2=6.22 A). An illustrative hot MOSFET (R_{DS(on)}=50 mΩ) then gives six-device conduction subtotal ≈11.58 W. An illustrative IGBT (V_{CE(sat)}=1.7 V) and half-wave average current (√2I/π≈3.95 A) gives six-device conduction subtotal ≈40.3 W. These are alternative device-family sensitivities, not simultaneously added.

At 16 kHz, aggregate six-device switching loss is (P_{sw,total}=6f_sE_{sw,device}). Per-device per-period (E_{sw}=100/250/500 µJ) gives 9.6/24/48 W. Actual Eon/Eoff/Erec depend on voltage, current, gate resistance, junction temperature and commutation layout; datasheet curves and double-pulse characterization are required. Capacitor ripple loss remains (ΣI_{C,k,rms}^2 ESR(f_k,T)), pending an actual instantaneous DC-link current waveform and capacitor data.

### Thermal closure and protection sizing

For an illustrative 50°C ambient and 125°C target junction temperature, a total device-to-ambient thermal resistance of 3/1.5/1 K/W permits only 25/50/75 W per thermal path. Use the actual (Z_{θJC}(t)), case/interface/sink resistance, shared heatsink coupling and airflow; steady-state (R_{θJA}) alone cannot validate repetitive overload or short-circuit pulses. Thermal shutdown thresholds require sensor error, thermal lag and safe shutdown margin.

PFC protection design must independently cover input fuse/surge/EMI coordination, bridge surge, cycle-by-cycle inductor/switch overcurrent, DC-bus OVP/UVP, brownout, boost diode/switch fault, precharge/inrush, thermal trip, MCU reset/watchdog gate inhibit, fault latch and discharge/residual-voltage indication. Thresholds and timing remain TBD until semiconductor SOA, magnetics saturation, fuse I²t and bus energy are reconciled.

AFE protection adds independent phase-current/short-circuit detection, device-specific desaturation/soft turn-off, phase loss/sequence, grid OV/UV/frequency and PLL-unlock, modulation saturation, DC-bus OVP/UVP, reactor thermal trip, regenerative overvoltage and grid-loss response. AFE bidirectionality is not proof of anti-islanding or grid-code compliance.

### DC-link energy, precharge and discharge examples

PWR-01's 470 µF at 380 V stores 33.93 J. A purely illustrative 100-kΩ discharge path starts at 1.44 W, has τ=47 s and takes about 86.8 s to decay from 380 V to 60 V; it must dissipate about 33.09 J over that interval. PWR-02's 2 mF at 650 V stores 422.5 J. A purely illustrative 10-kΩ path starts at 42.25 W, has τ=20 s and takes about 47.7 s to decay from 650 V to 60 V; it dissipates about 418.9 J. Resistor pulse-energy, working-voltage, series-string voltage sharing, open-circuit failure detection and safe residual-voltage measurement must be verified. These examples are not safe-to-touch claims or final resistor selections.

A 2-mF/650-V link also requires a precharge strategy sized from actual source topology and initial bus voltage. Charging from zero stores 422.5 J; a resistor's initial power and pulse energy are therefore substantial. Contactors/relays, bypass timing, weld detection, precharge timeout and discharge interlock remain design items; do not select a resistor or relay based only on the RC time constant.
