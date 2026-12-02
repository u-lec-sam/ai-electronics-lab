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

At 220 VAC, 1 kW, η=0.95, PF=0.99: I_AC,rms = 1000/(220×0.95×0.99) = 4.84 A. At 198 VAC: 5.38 A. At 242 VAC: 4.40 A. These are idealized input current estimates, not fuse/connector/bridge ratings.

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
