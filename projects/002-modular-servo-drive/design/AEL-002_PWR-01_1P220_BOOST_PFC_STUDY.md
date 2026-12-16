## Exact-head validation checkpoint — 2026-12-04 — `ffcb42524d8d1f516e66a567938eabdf3cbdfe0f`

- Push #2234 / run `47253248546` and PR #2235 / run `47253256037`: both exact-SHA runs completed successfully; each inspected once, no polling.
- Scaffold 156/156 passed. CTRL-03 physical-sheet tests passed for four matched differential networks, Field/MCU ground separation, four-terminal Kelvin shunt contract, physical device/every-pin nets and root ADC hierarchy. CTRL-01 symbol-to-TI SPRSP61C Rev.C CSV: 100/100 package pins matched. Four physical pinmap tests passed (AMC1300B DWV8, AMC1311B DWV8, ISO7741F DW16, OPA320 DBV5). CTRL-02 three ISO7741 instances: all 16 pin nets each, enable/power domains separate and disabled.
- PWR-01/PWR-02 switched-model 40→80 samples/switching-period convergence passed. Limits: PWR-01 inductor peak 2%, RMS 0.5%, bus min/max 0.1%; PWR-02 phase RMS 1.5%, peak 1%.
- KiCad 9.0.8 strict netlist: 260 pin-to-net assignments / 59 components, U1 pins 1..100 complete. Schematic-to-PCB check: 70 assignments / 14 footprints match. No copper routing.
- Artifact reports: ERC 141 messages (10 documented errors, 131 warnings; 24 dangling external labels, 103 off-grid warnings); DRC one C11 local-override footprint mismatch warning and 40 unconnected pads; no hard geometry/clearance/silkscreen errors. C11 requires explicit library-vs-instance geometry review; do not silently suppress. Forty unrouted pads are expected at this placement-only stage.
- Run #7 hashes preserved and re-fetched: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- No failing test was demonstrated. Firmware target compilation remains blocked on exact C2000Ware 26.02.00.00.LTS headers/package approval; no target build or hardware claim. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.



## Latest continuation — CTRL-01 package-pin audit and exact-head CI — 2026-12-04

- Branch re-fetched after each commit. Latest code commit `9b8dea3eb89418056e7d1d47cb3081b143e0e34f`; previous code commit `307361b59631534fb13a5c4e2d70e37cced789be`; power/thermal docs commit `caf499dc4848c205d2d7e87642abf708c8877b61`; test/model correction commit `103c2b2cd6f646e3e709c520576145773684e19e`.
- Exact-head CI observations (each SHA/event queried once; no polling): `103c2b2...` Push/PR returned no runs; `caf499d...` Push #2224 / run `47252466381` pending and PR run list empty; `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` in progress; `9b8dea3...` Push #2228 / `47252784731` pending and PR run list empty. Do not claim these new code changes passed until their own exact-SHA evidence is inspected; no polling.
- The initial `7ba85f4...` CI pair #2220/#2221 both failed only one scaffold test (154 tests, one source-contract mismatch) while the KiCad 9.0.8 job succeeded. All four CTRL-02/03 physical-symbol pin tests and all three initial switched-model tests passed. The four-terminal shunt netlist pin contracts themselves were confirmed correct in the exported netlist.
- Added CTRL-01 audit: all 100 pin names in `TMS320F280039C_PZ.kicad_sym` were independently compared against the 100-row SPRSP61C Rev.C package CSV and matched; a CI validator now enforces all 100 unique physical symbol pins match the CSV. The strict KiCad netlist validator now also requires U1 package pins 1..100 to all appear in the hierarchical netlist, including explicit unconnected pins.
- Switched PWR-01/PWR-02 models default to 80 samples per switching period; 40→80 timestep refinement regression added. Component loss/thermal, DC-link precharge/discharge and independent protection sensitivity calculations are in PWR-01/02 and Chapter 07, all explicitly provisional.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.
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


## 9. Device-specific loss and thermal model contract — 2026-12-04

The companion calculation module scripts/ael002_device_loss_thermal.py provides a per-device loss calculator. It accepts manufacturer-derived operating-point inputs rather than embedding an assumed switch part number.

For a MOSFET: \(P_{cond}=I_{D,rms}^{2}R_{DS(on)}(T_j)\). For an IGBT: \(P_{cond}=V_{CE(sat),avg}(T_j,I)I_{C,avg|\,|}\), with voltage weighted over the current waveform. For either technology:
\[
P_{sw}=f_{sw}(E_{on}+E_{off}+E_{rec}),\qquad P_{gate}=Q_gV_{drive}f_{sw}
\]
Energies must be interpolated to actual bus voltage, event current, junction temperature and gate resistance/voltage. No automatic curve scaling is attempted. If Eon/Eoff already includes diode recovery, set separate Erec to zero. Eoss/Coss and reverse-recovery energy must be counted once only.

### PWR-01 per-device worksheet

| Element | Required waveform/curve input | Loss term |
|---|---|---|
| Bridge rectifier | Two conducting diode VF(Tj,I), rectified line-current waveform | Sum of each diode's \(\int v_F(i,T)i\,dt/T\) |
| Boost switch | Switch-state current RMS, RDS(on)(Tj) or VCE(sat), Eon/Eoff at operating point, Qg | Conduction + switching + gate |
| Boost diode | Off-state inductor current waveform, VF, Qrr/Erec or SiC capacitive energy | Conduction + one commutation term |
| Boost inductor | DC/AC winding resistance, ripple spectrum, Bpk and core-loss curves | Copper + proximity/skin + core |
| DC-link capacitor | 100/120-Hz and switching-harmonic current spectrum, ESR(f,T) | \(\sum I_{k,rms}^{2}ESR(f_k,T)\) |

The current switched model does not yet export per-device switch/diode RMS and event-current histograms. That extraction is the next model step; no switch loss is inferred from line-current RMS alone.

### PWR-02 per-device worksheet

The AFE has six active switch positions and six antiparallel diode paths. Split transistor and diode conduction by switch state and current sign, then integrate RMS/average current over a complete grid cycle. Use each device's RDS(on)(Tj) or VCE(sat)(I,Tj), Eon/Eoff at its commutation current and gate charge. Add reactor copper/core and DC-link ESR losses separately. Do not multiply one phase loss by six: upper/lower duty, current polarity and commutation energy are not uniform.

### Thermal estimate and limits

The code's first-order series path is \(T_j=T_a+P_{loss}(R_{\theta JC}+R_{\theta CS}+R_{\theta SA})\). It is a single-device steady-state estimate. A common heatsink requires summing all device heat sources and a coupled thermal impedance/resistance matrix; transient overload requires Ztheta(t) or a validated Foster/Cauer network. No AEL thermal pass is claimed.

Unit tests use synthetic numbers to verify arithmetic only. They are not candidate semiconductor data and must not be promoted to a BOM or SIMULATED design result.


## 2026-12-04 — per-device current trace contract and next validation

- PWR-01 boost switch/diode current is extracted from the inductor-current trace and complementary switch state. Report per-device RMS, average absolute, peak and conduction fraction. Capture turn-on/off event current from gate edges; do not infer Eon/Eoff from current alone. Bridge rectifier diodes, Qrr, Coss and parasitic commutation remain separate.
- PWR-02 six AFE legs are separated by phase-current sign and upper/lower gate state into six transistor and six antiparallel-diode current traces. Current sign convention is positive from converter pole toward AC terminal. Both gates ON is rejected; both OFF is a deadtime state. The model is ideal and must be refined for device-specific reverse-channel behavior.
- Feed each device's extracted RMS/average/peak and event-current histogram into the loss worksheet only after exact MPN datasheet curves at the relevant Tj, VDS/VCE, current and gate conditions are available. No MPN is selected.
- Shared heatsink analysis uses a source-to-junction thermal transfer matrix, not independent per-device RthetaSA values. The one-pole model is a reduced-order starting point; manufacturer Ztheta curves and validated heatsink/interface data are still required.


## 2026-12-04 — manufacturer MPN reference pair and switching loss interpolation

These are **datasheet reference devices for calculation development only**, not approved AEL-002 BOM selections.

### PWR-01: Wolfspeed C3M0025065D + C3D16065A

- C3M0025065D: 650 V, TO-247-3; typical RDS(on)=25 mΩ at 25°C and 33 mΩ at 175°C, VGS=15 V, ID=33.5 A; Qg=108 nC; RθJC=0.46 K/W.
- External-diode switching test: VDS=400 V, ID=33.5 A, Tj=175°C, RG(ext)=2.5 Ω, VGS=-4/+15 V, L=59 µH, FWD=C3D16065A. Tabulated typical Eon=392 µJ and Eoff=238 µJ. Figure 25 chart-read 25°C point ≈440/200 µJ (±10% reading uncertainty, not a manufacturer tolerance).
- C3D16065A: 650 V SiC Schottky; at IF=16 A, typical VF=1.5 V at 25°C and 2.0 V at 175°C (max 1.8/2.4 V); RθJC=1.0 K/W; majority-carrier/no Qrr. Its p.5 model is VF(Tj,IF)=VT(Tj)+IF·RT(Tj), VT=0.94−0.001·Tj and RT=0.027+0.00028·Tj, valid 25–175°C.
- Do not add a separate Qrr/Erec term to the external C3D16065A switching test. The MOSFET intrinsic body-diode Qrr is a different deadtime/body-diode case.

### PWR-02: Wolfspeed C3M0032120K1 + C4D40120D

- C3M0032120K1: 1200 V, TO-247-4L; typical RDS(on)=32 mΩ at 25°C and 55 mΩ at 175°C, VGS=15 V, ID=38.9 A; Qg=113 nC; RθJC=0.44 K/W.
- External-diode switching test: VDS=800 V, ID=38.9 A, Tj=175°C, RG(ext)=2.5 Ω, VGS=-4/+15 V, L=99 µH, FWD=C4D40120D. Tabulated typical Eon=387 µJ and Eoff=91 µJ. Figure 26 chart-read 25°C point ≈450/80 µJ (±10% reading uncertainty).
- C4D40120D: 1200 V dual SiC Schottky, 40 A product class; at IF=20 A, typical VF=1.5 V at 25°C and 2.2 V at 175°C (max 1.8/3.0 V); RθJC=0.29 K/W per device / 0.57 K/W per leg; zero reverse-recovery current.
- C3M0032120K1 intrinsic body-diode Qrr (894 nC at 7460 A/µs, 680 nC at 1780 A/µs, Tj=175°C) is a separate commutation path; do not add it to the external C4D40120D switching-energy data.

### Bounded interpolation implementation

`scripts/ael002_datasheet_reference.py` contains exact MPN test-point metadata, bounded piecewise-linear interpolation versus Tj, the C3D16065A manufacturer VT/RT diode model, and refusal of unsupported current extrapolation. It returns Eon/Eoff separately and deliberately adds no Erec when the external-diode switching test already captures commutation.

At 20 kHz, using the datasheet test current also as an illustrative constant RMS current:
- C3M0025065D at 100°C: RDS(on)≈29 mΩ, Eon≈416 µJ, Eoff≈219 µJ; Pcond≈32.545 W, Psw≈12.700 W, Pgate≈0.041 W, total≈45.286 W.
- C3M0032120K1 at 100°C: RDS(on)≈43.5 mΩ, Eon≈418.5 µJ, Eoff≈85.5 µJ; Pcond≈65.825 W, Psw≈10.080 W, Pgate≈0.043 W, total≈75.948 W.

These are **datasheet test-point arithmetic examples**, not actual AEL-002 load predictions. Constant RMS current equal to switching test current is not a real PWM waveform. RDS(on) interpolation is a two-endpoint typical-value approximation. The code refuses a current different from the exact datasheet test point; no power rating, device selection or thermal pass is implied.


## 2026-12-04 — single-phase input bridge diode trace and histogram

`accumulate_single_phase_bridge_diode_trace` now separates the four ideal full-bridge paths using Vline=V(A)−V(B) and Iline positive from AC terminal A into the bridge:
- Vline>0, Iline>0: D_A_POS and D_B_NEG conduct.
- Vline<0, Iline<0: D_B_POS and D_A_NEG conduct.
- A nonzero line current with the opposite polarity is rejected as inconsistent with a passive diode bridge.
- Each diode returns RMS, average absolute current, peak, conduction fraction and an explicit-bin current histogram. Bin edges are caller-supplied; underflow/overflow counts are visible.
- The boost-switch/boost-diode extractor can also return histograms when explicit current-bin edges are supplied.

This is an ideal conduction allocation. It does not model bridge commutation overlap, source impedance, reverse recovery, input filter interaction or surge current. Exact bridge rectifier MPN selection and its own Vf/Zθ data remain TBD; do not automatically assign the C3D16065A boost reference diode to the bridge.
