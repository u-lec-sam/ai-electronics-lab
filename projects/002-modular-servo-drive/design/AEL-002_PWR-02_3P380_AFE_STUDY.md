## Exact-head validation checkpoint — 2026-12-04 — `ffcb42524d8d1f516e66a567938eabdf3cbdfe0f`

- Push #2234 / run `47253248546` and PR #2235 / run `47253256037`: both exact-SHA runs completed successfully; each inspected once, no polling.
- Scaffold 156/156 passed. CTRL-03 physical-sheet tests passed for four matched differential networks, Field/MCU ground separation, four-terminal Kelvin shunt contract, physical device/every-pin nets and root ADC hierarchy. CTRL-01 symbol-to-TI SPRSP61C Rev.C CSV: 100/100 package pins matched. Four physical pinmap tests passed (AMC1300B DWV8, AMC1311B DWV8, ISO7741F DW16, OPA320 DBV5). CTRL-02 three ISO7741 instances: all 16 pin nets each, enable/power domains separate and disabled.
- PWR-01/PWR-02 switched-model 40→80 samples/switching-period convergence passed. Limits: PWR-01 inductor peak 2%, RMS 0.5%, bus min/max 0.1%; PWR-02 phase RMS 1.5%, peak 1%.
- KiCad 9.0.8 strict netlist: 260 pin-to-net assignments / 59 components, U1 pins 1..100 complete. Schematic-to-PCB check: 70 assignments / 14 footprints match. No copper routing.
- Artifact reports: ERC 141 messages (10 documented errors, 131 warnings; 24 dangling external labels, 103 off-grid warnings); DRC one C11 local-override footprint mismatch warning and 40 unconnected pads; no hard geometry/clearance/silkscreen errors. C11 requires explicit library-vs-instance geometry review; do not silently suppress. Forty unrouted pads are expected at this placement-only stage.
- Run #7 hashes preserved and re-fetched: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- No failing test was demonstrated. Firmware target compilation remains blocked on exact C2000Ware 26.02.00.00.LTS headers/package approval; no target build or hardware claim. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.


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


## 9. Six-switch AFE loss and protection coordination contract — 2026-12-04

The shared per-device calculator is scripts/ael002_device_loss_thermal.py. Its inputs are per-switch RMS current, average absolute current, temperature-corrected MOSFET RDS(on) or waveform-weighted IGBT VCE(sat), and Eon/Eoff/Erec/Qg at the exact operating point. Calculate all six bridge positions individually. A single average phase current multiplied by six is invalid because current sign, upper/lower conduction interval and switching event current differ.

Required accounting: transistor conduction by current sign and PWM state; antiparallel diode conduction and recovery/capacitive commutation energy without Erec double counting; Eon/Eoff at actual bus voltage/event current/Tj/gate conditions; gate-charge loss per device; reactor copper/core loss; DC-link ESR spectrum; shared-heatsink and transient thermal coupling.

### Protection coordination matrix

| Fault class | Independent primary path | MCU observation/action | Release condition |
|---|---|---|---|
| Phase short / severe OCP | Device DESAT or fast comparator → hardware latch → gate inhibit | GPIO11/12 fault return; FAULT_LATCHED; request ePWM OST | Source inactive and independent latch reset confirmed; separate manual arm |
| Cycle current limit | Hardware comparator/CMPSS candidate → trip fabric | Capture ADC/current diagnostic and fault code | No automatic retry until approved retry policy |
| DC-link OVP/UVP | Independent threshold monitor and gate inhibit; discharge path separate | CTRL-03 isolated bus channel; reject stale/out-of-range sample | Bus inside approved window and divider/reference diagnostics valid |
| Grid phase loss/sequence/PLL unlock | Input monitor plus control inhibit | Latch grid fault; zero current reference and gate inhibit | Stable qualified grid and explicit re-arm |
| Overtemperature | Device/heatsink sensor and independent thermal switch as required | Latched thermal fault; preserve peak/last temperature | Cooling/recovery condition and explicit acknowledgement |
| MCU reset/watchdog/brownout | Hardware default-OFF path independent of MCU | BOOT_SAFE; OST before peripheral initialization | Full diagnostics, external latch healthy, separate arm |
| DC-link residual energy | Rated discharge path plus independent voltage indication | Never infer safe state from elapsed time | Verified voltage below separately approved safe threshold |

Trip thresholds, propagation limits, blanking/deglitch times, SOA margins, fuse coordination, discharge energy and reset timing remain TBD until exact device, comparator, gate-driver and protection-network data are selected. This matrix is an architecture contract, not a functional-safety or grid-code claim.


## 2026-12-04 — six-switch / six-diode loss allocation

PWR-02 loss allocation is specified per phase leg and per semiconductor path. For phase current positive from converter pole to AC terminal:
- upper transistor: positive current while upper gate is ON;
- upper antiparallel diode: negative current while upper path is clamped and lower transistor is not ON;
- lower transistor: negative current while lower gate is ON;
- lower antiparallel diode: positive current while lower path is clamped and upper transistor is not ON.

The six transistor and six diode traces each need their own RMS, average absolute, peak and conduction fraction. Gate-edge event currents are collected separately for transistor turn-on/off; no event energy is invented. Both gates ON is an invalid shoot-through sample. This ideal partition is a first-order trace classifier, not a validated IGBT/MOSFET reverse-channel or deadtime model.

A shared heatsink is treated as a coupled thermal system. The model input is an N×N transfer resistance matrix Rtheta(i,j) and time-constant matrix tau(i,j), where source j power contributes to observed junction i. The current code uses one exponential pole per transfer path; exact datasheet Ztheta(t), interface and heatsink measurements are still required. No thermal pass is claimed.


## 2026-12-04 — device-specific AFE switching and diode reference data

The first manufacturer test-point reference is C3M0032120K1 with C4D40120D external SiC Schottky diode (not a BOM decision). The 800 V / 38.9 A / 175°C / 2.5 Ω gate-resistor test point gives Eon=387 µJ and Eoff=91 µJ. Figure 26 identifies the external diode. C4D40120D has typical VF=1.5 V at 20 A/25°C and 2.2 V at 20 A/175°C, RθJC=0.29 K/W per device and 0.57 K/W per leg, with no reverse-recovery current. C3M0032120K1 has RDS(on) typical 32 mΩ at 25°C and 55 mΩ at 175°C at the 38.9 A test current, Qg=113 nC and RθJC=0.44 K/W.

The intrinsic MOSFET body-diode Qrr values (894 nC at 7460 A/µs and 680 nC at 1780 A/µs, Tj=175°C) describe a different commutation path. Do not add them to the external C4D40120D switching-energy data. Six transistor and six diode current histograms remain the necessary waveform inputs; the reference test point does not prove actual drive current capacity.

The candidate 1200 V part's voltage margin, current rating at actual case temperature, parallel count, switching overshoot, short-circuit withstand, gate-driver compatibility, package cooling and protection coordination remain unapproved/TBD.


## 10. Regenerative-energy headroom — MODEL_DERIVED envelope, not a component rating

The usable energy between an initial bus voltage and a selected upper comparison voltage is \(\Delta E_C=\frac12 C(V_{MAX}^2-V_{INITIAL}^2)\). For the study assumption C=2 mF, VINITIAL=650 V and a 700 V comparison ceiling, stored energy changes from 422.5 J to 490 J; capacitor headroom is 67.5 J. A hypothetical 5 kW regenerative input lasting 100 ms contributes 500 J, leaving 432.5 J beyond this capacitor-only headroom if no energy is returned to the grid, consumed by loads or dissipated elsewhere.

The 700 V ceiling and 5 kW / 100 ms event are sensitivity assumptions, not approved OVP or motor/load requirements. The averaged dq model still has no DC-link dynamic state or regenerative current controller. This is an energy-balance bound only.

Required follow-up: derive mechanical energy from actual inertia/speed profile; define repeated braking duty; verify AFE grid-return operation and behavior on grid loss; or size a brake chopper/resistor from pulse energy, average power and thermal impedance. Coordinate independent OVP, gate inhibit, discharge and residual-voltage verification. No chopper, resistor, contactor, threshold or energy sink is selected. **NO STACK / NO POWER**.
