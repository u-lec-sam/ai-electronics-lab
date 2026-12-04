## 8. Reconciled input current, switching-state model and first-pass stress envelope

The study's efficiency/PF pair is an optimistic comparison case and is kept separate from the product-baseline sensitivity pair. Use I_line=P_out/(V_AC·η·PF): at 220 V, η=.95, PF=.99 gives 4.833 A RMS; at 198 V gives 5.370 A RMS. Baseline η=.93/PF=.98 gives 4.99 A at 220 V and 5.54 A at 198 V. The old 4.84/5.38 figures are rounded inconsistently; use 4.83/5.37.

For sinusoidal current, I_pk=√2·I_rms: at 198 V, I_pk≈7.594 A. For the illustrative L=1.5 mH, fs=65 kHz, Vbus=380 V CCM boost model, ΔI_L,pp(θ)=v_rect(θ)[1−v_rect(θ)/Vbus]/(L·fs). Its maximum occurs at v_rect=Vbus/2 and is Vbus/(4Lfs)=0.974 A. A conservative first-pass low-line crest estimate is I_L,pk≈7.594+0.974/2=8.081 A. This is an operating-point envelope, not a selected inductor saturation or switch current rating. Check L tolerance and bias roll-off, line-current distortion, startup, overload and transient current separately.

For Cbus=470 µF and Vbus=380 V, ΔVbus,pp≈P/(2πf_line Cbus Vbus): 17.82 Vpp at 50 Hz and 14.85 Vpp at 60 Hz. The low-frequency 2f capacitor current component is approximately I_C,2f,rms=P/(√2·Vbus)=1.861 A. Switching ripple, ESR, harmonic current and temperature add stress; a capacitor cannot be selected from capacitance alone. Stored energy is ½CV²=33.9 J.

### Switched boost model and limitations

The new carrier-based model uses the rectified sinusoidal source, a 65-kHz PWM carrier, the boost inductor's two switching states (switch ON: vL=vrect; switch OFF: vL=vrect−Vbus), a DC-link capacitor energy state, and a PI-shaped sinusoidal current reference. It reports line current, inductor ripple/peak and bus extrema. It is a first-pass ideal switch model: diode recovery, MOSFET output capacitance, deadtime, parasitic inductance, bridge commutation, EMI filter and thermal networks are excluded. Compare the switching model against the averaged equations and timestep refinement before treating a result as SIMULATED evidence.

### Component loss/thermal worksheet

- Bridge conduction: two diode drops in the conducting path; P_bridge≈2·V_F(Tj,I)·I_rectified,avg. Add reverse recovery/surge and temperature-dependent VF.
- Boost switch: P_cond≈I_Q,rms²·R_DS(on)(Tj) for MOSFET; P_sw≈½·V_DS·I_D·(t_r+t_f)·fs plus Coss/gate-drive loss. Use datasheet curves and double-pulse data only after exact part selection.
- Boost diode: P_cond≈V_F·I_D,avg; add Q_rr·V_R·fs for a silicon ultrafast diode. SiC Schottky reduces Qrr but still has capacitive commutation loss.
- Inductor: P_Cu≈I_L,rms²·R_DC(T)+AC winding loss; core loss from material-specific Steinmetz data at actual ΔB/fs/temperature. Check saturation at peak current and worst-case temperature.
- Capacitor: P_ESR≈I_C,rms²·ESR(f,T); life requires manufacturer ripple-current and core-temperature model.
- Thermal closure: Tj≈Ta+P_loss·Rθ,JA for a simple steady-state estimate; use the actual multi-node transient thermal impedance Zθ(t), interface and heatsink. No thermal result is claimed without exact part/package data.

### Protection and coordination worksheet

Independent input fuse/breaker and surge/EMI coordination; inrush/precharge limiting; cycle-by-cycle inductor overcurrent; independent DC-bus OVP; gate-driver UVLO and hardware inhibit; brownout/line-loss; thermal trip; controlled bus discharge and residual-voltage indication; fault latch and manual re-arm; safe behavior on MCU reset/watchdog are required design items. Thresholds, timing, energy and fault-clearing coordination remain TBD pending product envelope and selected devices. Do not equate firmware shutdown with independent protection.


# AEL-002 PWR-01 — 1P220 Bridge + Boost PFC Design Study

**Document:** AEL2-PWR-01 Rev.A0 · **Status:** calculation/model study only  
**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware test.  
**Ratings provenance:** all AEL-specific power, voltage-range, capacitance, switching-frequency and thermal values below are AEL_ASSUMPTION unless explicitly stated as a mathematical consequence.

## 1. Study boundary

| Parameter | Study value | Provenance |
|---|---:|---|
| AC input | 1-phase 220 VAC, 50/60 Hz | AEL2-PB-001 Rev.A baseline |
| Input tolerance | 198–242 VAC (±10%) | AEL_ASSUMPTION, sensitivity only |
| Output power | 1.0 kW | AEL2-PB-001 Rev.A baseline |
| DC link target | 380 VDC | AEL2-PB-001 Rev.A provisional |
| Rectifier | single-phase full bridge | topology selection |
| PFC | non-isolated boost, single/interleaved phase undecided | study topology |
| Efficiency / PF | 0.95 / 0.99 | AEL_ASSUMPTION for sizing illustration |
| PFC switching | 65 kHz | AEL_ASSUMPTION; distinct from 16 kHz inverter PWM |
| DC link capacitor | 470 µF equivalent | AEL_ASSUMPTION; not a selected part |

This is a conceptual high-voltage topology and calculation study. It is not an instruction to build or energize a mains circuit.

## 2. Power path and control boundaries

AC_L/N → input fuse/surge/EMI (ratings TBD) → bridge rectifier → boost inductor + controlled switch + boost diode → 380 V DC link → precharge/discharge and inverter interface.

Control partitions: PFC current loop (rectified-line feed-forward + inductor-current inner loop); DC-link voltage outer loop; independent hardware OV trip/gate inhibit. Single-phase power pulsation at 2f_line must be carried by DC-link energy storage; do not use a three-phase ripple assumption.

## 3. Nominal and tolerance calculations

I_AC,rms = P_out / (V_AC,rms × η × PF).

At 220 VAC, 1 kW, η=0.95, PF=0.99: I_AC,rms = 1000/(220×0.95×0.99) = 4.83 A. At 198 VAC: 5.37 A. At 242 VAC: 4.40 A. These are idealized input current estimates, not fuse/connector/bridge ratings.

Ideal bridge crest: 198 VAC → 280.0 V; 220 VAC → 311.1 V; 242 VAC → 342.2 V. Ideal boost duty at line crest, D=1−V_in,crest/V_DC: 0.263, 0.181 and 0.100 respectively. Crest-point duty is not a full-cycle controller design; near line zero crossings, current shaping, minimum on/off time and conduction-mode transitions dominate.

## 4. DC-link 2×line energy ripple

For unity-PF single-phase input and small ripple:
ΔV_DC,pp ≈ P_DC / (ω_line × C_DC × V_DC), where ω_line=2πf_line.

Using P_DC=1,000 W, C=470 µF, VDC=380 V: 50 Hz → 17.8 Vpp; 60 Hz → 14.8 Vpp. Neglects ESR, control dynamics, tolerance, aging, harmonic current and load transients. C is not approved. E=½CV²≈33.9 J; this is not a safe-touch criterion.

## 5. Boost inductor ripple illustration

For ideal CCM boost: ΔI_L,pp≈V_in·D/(L·f_sw). Near V_in≈V_DC/2: ΔI_L,pp≈V_DC/(4Lf_sw). With L=1.5 mH and f_sw=65 kHz (both AEL_ASSUMPTION), ripple≈0.974 A near 190 V. Inductor RMS/peak, saturation, core/copper loss, thermal, EMI and loop bandwidth remain unverified. The 16 kHz baseline is inverter PWM and must not be silently reused as PFC switching frequency.

## 6. Required simulation cases

198/220/242 VAC at 50/60 Hz; bus capacitance/ESR sweep; abstract precharge energy state; 10→100% and 100→10% load steps; input sag, zero-crossing distortion, current limit, PFC disable; tolerance and uncertainty sweeps. PF/THD, bus ripple, overshoot, current limit, losses and thermal acceptance thresholds remain to be defined.

## 7. Open engineering gates

Bridge surge/inrush, fuse coordination, surge/EMI, PFC switch/diode SOA, inductor core/saturation, capacitor ripple/lifetime, current sensor range, isolated gate driver, independent OVP, discharge/precharge, creepage/clearance, environment and standards remain TBD. No final MPN or connector pinout is approved.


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
