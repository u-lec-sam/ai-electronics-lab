# Engineering Academy 08–19 절별 설계 추적성 — AEL-002

**기준:** AEL2-PB-001 Rev.A / CTRL-02·CTRL-03 회로 설계 기준 Rev.A0  
**상태:** section-level traceability draft. Chapters 00–07은 제품 기준선 및 Chapter 07 문서에 연결한다. 회로 시트가 아직 native capture되지 않은 경우 “캡처 예정”이다.

| 장/절 | 실제 회로 시트·블록 | 펌웨어 모듈 | 설계 변수·상태 | 풀이 예제 | 검증 |
|---|---|---|---|---|---|
| 08 §1–3 부호·각도 | CTRL-01 MCU / CTRL-04 encoder | angle_units.c | pole_pairs, direction, theta_offset=TBD | θe=p·θm+offset | 단위/wrap/부호 tests |
| 08 §4 Clarke | CTRL-03 IA/IB/IC | current_transform.c | phase_order, normalization | 10,-5,-5 A → αβ | abc sum=0, inverse residual |
| 08 §5–6 Park·정규화 | CTRL-03 AFE + CTRL-02 timebase | current_transform.c | theta_e, normalization flag | 30° αβ→dq | independent fixture |
| 08 §7 PMSM dq model | PWR-03 model | motor_model.c | Rs,Ld,Lq,ψf=TBD | vd/vq dimension/sign | model unit tests |
| 08 §8 torque | PWR-03 motor interface | torque_limit.c | pole_pairs, ψf,Ld,Lq,Imax=TBD | SPMSM/IPMSM torque | analytic cross-check |
| 08 §9–10 current loop/SVPWM | CTRL-02 PWM, CTRL-03 AFE | foc_current_loop.c, pwm_modulator.c | 16kHz AEL_ASSUMPTION, Vbus | PI output/voltage saturation | SIL and anti-windup |
| 09 §1 angle conventions | CTRL-04 encoder | encoder_angle.c | counts/rev, pole_pairs, offset | 17-bit count conversion | wrap/direction tests |
| 09 §2 A/B/Z | CTRL-04 RS-422/eQEP | eqep_capture.c | line_count, x4, edge rate=TBD | 2500-line x4 resolution | synthetic quadrature |
| 09 §3 Z index | CTRL-04 encoder | index_capture.c | index window/qualification | index plausibility | missing/duplicate tests |
| 09 §4 absolute encoder | CTRL-04 serial option | abs_encoder_parser.c | protocol, bits, CRC, timeout=TBD | Gray→binary | golden/malformed frames |
| 09 §5 Hall | CTRL-04 optional Hall | hall_commutation.c | pole pairs, sector table | six-state sequence | invalid transition tests |
| 09 §6 Resolver | CTRL-04 option, not selected | resolver_if.c | excitation, SIN/COS amplitude | atan2 angle | synthetic waveform |
| 10 §1 clock tree | CTRL-01 MCU | clock_config.c | SYSCLK, EPWMCLK, ADC clock | divider/tick | static config checks |
| 10 §2 timers | CTRL-02 PWM | pwm_timebase.c | TBPRD, count mode | 16kHz center-aligned 62.5µs | period assertions |
| 10 §3 capture/compare | CTRL-02/04 | capture_compare.c | capture clock/edge | edge interval→speed | timestamp tests |
| 10 §4 QEP | CTRL-04 eQEP | eqep_capture.c | x1/x2/x4, max count rate | count delta/time→rpm | overflow/wrap |
| 10 §5 input filter | CTRL-04 digital inputs | input_qualification.c | filter depth/window | glitch rejection | pulse injection |
| 10 §6–9 interrupt/deadline | CTRL-02/03 timing | isr_scheduler.c | WCET, ADC aperture, jitter | ADC→FOC→PWM budget | analytic/host timing |
| 11 §1–3 C types/range/units | CTRL-02/03 firmware | units.h, range_check.c | fixed-width/range/units | ADC code→A | boundary/overflow |
| 11 §4 fixed point | CTRL-03 scaling/FOC | fixed_q.c | Q format/headroom | Q15 gain/saturation | golden vectors/sanitizer |
| 11 §5 floating point | CTRL-03 calibration | math_backend.c | precision, NaN policy | float/fixed error | numeric tolerance |
| 11 §6 memory/linker | CTRL-01 MCU | startup/linker | RAM/Flash/stack | section budget | map parser; target link TBD |
| 11 §7 concurrency | CTRL-02 ISR/fault | atomic_state.c | SPSC ownership | ring wrap | concurrency host tests |
| 11 §8 layered firmware | all CTRL | hal/drivers/services/app | dependency direction | mock HAL | architecture contracts |
| 12 §1–2 layers/UART | CTRL-04 service | uart_service.c | baud/frame/timeout | 8-N-1 throughput | parser vectors |
| 12 §3 RS-485 | CTRL-04 optional service | rs485_transport.c | termination/bias/cable=TBD | bias current | idle/load model |
| 12 §4 CAN/CAN-FD | CTRL-04 CAN | canfd_service.c | bitrate/sample point/load | bus utilization | frame/bit timing |
| 12 §5 error states | CTRL-04 comms | comms_fault.c | TEC/REC/bus-off | recovery transitions | fault injection |
| 12 §6 serialization/CRC | CTRL-04 protocol | protocol_codec.c | schema/length/CRC | canonical frame | fuzz/golden vectors |
| 12 §7 timeout/sequence | command ingress | command_guard.c | timeout/sequence window | stale replay rejection | wrap/timeout tests |
| 12 §8–9 services | control application | command_service.c | authority/state gate | deny while fault latched | state tests |
| 13 §1–2 requirements | all sheets | requirements_trace.py | requirement IDs/criteria | requirement→test graph | traceability contract |
| 13 §3 evidence levels | all design artifacts | evidence_manifest.py | SOURCE_CONFIRMED/AEL_ASSUMPTION/MODEL_DERIVED/SIMULATED/MEASURED | provenance classification | schema validation |
| 13 §4 timing budget | CTRL-02/03 | timing_budget.c | ADC/ISR/PWM latency | 62.5µs cycle budget | deadline inequality |
| 13 §5 interfaces | CTRL-02/03/04 | interface_contracts.h | direction/voltage/polarity/isolation | PWM/fault interface | pin-to-net |
| 13 §6 fault-to-safe | CTRL-02 Trip | fault_manager.c | detect/disable/latch/re-arm | set-dominant truth table | state-machine tests |
| 13 §7–9 test architecture | host/SIL/CAD | test_registry.py | evidence level/artifact | fault injection matrix | CI artifacts |
| 14 §1–2 switch technologies | PWR-01/02/03 | power_stage_profile.h | 650V/1200V class assumptions | bus transient margin | datasheet max ratings |
| 14 §3 gate charge | PWR-03 driver | gate_drive_model.py | Qg, Ig, Rg | Ig≈Qg/t | datasheet calculation |
| 14 §4 parasitic/Miller | PWR-03 layout constraints | none | Cgd,dv/dt,Lsource | I_Miller=Cgd·dv/dt | SPICE sensitivity |
| 14 §5 deadtime | CTRL-02/PWR-03 | deadtime_config.c | driver/switch delay | worst-case deadtime | inequality tests |
| 14 §6 bias supply | PWR-03 isolated supply | gate_supply_monitor.c | UVLO,Vbias,startup | gate energy | datasheet/model |
| 14 §7–9 protections | CTRL-02/PWR-03 | fault_trip.c | DESAT/OCP/UVLO | fault latency sum | host logic/timing |
| 15 §1–2 topology | CTRL-03 3-shunt AFE | current_sense.c | 3×5mΩ candidate | low-side/inline/DC-link compare | observability/common-mode |
| 15 §3 Kelvin/shunt | PWR-03 shunt + CTRL-03 | current_calibration.c | 5mΩ,TCR,pulse/thermal | 9Arms→45mV,0.405W | power/thermal calculation |
| 15 §4 amplifiers | CTRL-03 isolated AFE | afe_driver.c | AMC1300B-class candidate | ±250mV scaling | exact datasheet |
| 15 §5 gain/offset | CTRL-03 op-amp/ADC | adc_scale.c | G=16,Vmid=1.65V | 9Arms sine→0.63–2.67V | ADC swing |
| 15 §6–7 filter/settling | CTRL-03 ADC RC | adc_acquisition.c | 100–200kHz pole, 0.1% settle | RC/acquisition | source impedance model |
| 15 §8 PWM sampling | CTRL-02 ePWM SOC | adc_trigger.c | 16kHz center-aligned | quiet-window sample | schedule/jitter |
| 15 §9 calibration | CTRL-03 current channels | current_calibration.c | offset/gain/temp | phase sum/mismatch | uncertainty budget |
| 16 §1–2 dq model/decoupling | CTRL-03/PWR-03 | foc_model.c | Rs,Ld,Lq,ψf=TBD | cross-coupling feedforward | independent model |
| 16 §3–4 PI/discretization | CTRL-02 timebase | current_pi.c | bandwidth,Ts,Kp,Ki | Euler/Backward Euler/Tustin | coefficient vectors |
| 16 §5 voltage saturation | CTRL-02 PWM/VBUS | voltage_limiter.c | Vbus, modulation index | circle/hexagon limit | invariants |
| 16 §6 anti-windup/fault | CTRL-02 Trip | anti_windup.c,fault_trip.c | integrator reset/hold | invalid ADC while saturated | property tests |
| 16 §7–8 delay/phase margin | CTRL-02/03 | foc_scheduler.c | sample-to-actuation delay | one-cycle phase lag | discrete model |
| 17 §1–2 mechanical plant | PWR-03 motor/load | mechanical_model.c | J,B,Tc,TL,gear ratio=TBD | reflected inertia | energy/unit checks |
| 17 §3 speed loop | CTRL-02 control | speed_loop.c | bandwidth, torque/current limit | PI speed response | SIL step |
| 17 §4 position loop | CTRL-04 command/CTRL-02 | position_loop.c | encoder resolution/limits | count→position | wrap/limit tests |
| 17 §5 bandwidth/cycle | CTRL-02/03 timing | loop_scheduler.c | loop rates | cascade bandwidth ratio | discrete model |
| 17 §6 saturation | CTRL-02 command | command_limiter.c | torque/speed/position bounds | back-calculation | property tests |
| 17 §7 motion reference | CTRL-02 setpoint | trajectory.c | vmax,amax,jerk=TBD | trapezoid vs S-curve | continuity/endpoints |
| 18 §1–2 electrical identification | PWR-03 motor model | parameter_identification.c | Rs,Ld,Lq,ψf,Kt | RL time constant/Rs temp | provenance/identifiability |
| 18 §3 mechanical identification | motor/load model | inertia_estimator.c | J,B,Tc,TL=TBD | reflected inertia | synthetic fit |
| 18 §4 encoder scale | CTRL-04 encoder | encoder_calibration.c | counts/rev,offset | count/rpm | synthetic capture |
| 18 §5 uncertainty/data | measurement chain | measurement_record.c | uncertainty/calibration/time | error propagation | schema/range |
| 18 §6 identification methods | model/SIL only | offline_fit.py | offline/online/model | parameter fit | held-out synthetic data |
| 19 §1–4 record/commit/recovery | MCU Flash parameter store | param_store.c | schema,CRC,sequence,slots | torn-write recovery | host fault injection |
| 19 §5–6 payload v1 | Flash/service codec | param_payload_v1.c | 62-byte canonical LE payload | offsets/CRC | golden bytes |
| 19 §7–11 validation/provenance | all parameter consumers | param_validate.c,provenance.c | bounds/units/source class | DATASHEET_NOMINAL vs MODEL_DERIVED vs SIMULATED vs MEASURED | schema/property/rollback |

## 적용 예제

3P380 9 Arms, 5 mΩ이면 Vshunt=45 mV RMS, 손실 0.405 W다. 정현파 peak는 12.73 A, shunt peak 63.6 mV다. G=16, Vmid=1.65 V에서 ADC는 약 0.63–2.67 V다. 이는 AEL_ASSUMPTION 계산이지 승인 부품이나 실측값이 아니다. 200% overload clipping과 invalid flag를 설계에 반영한다.

16 kHz center-aligned PWM period는 62.5 µs다. ADC trigger는 ePWM timebase에 동기화하고 conversion/FOC/PWM shadow update deadline을 같은 주기에서 검증한다. ADC aperture와 ISR WCET는 TI source/host model로 확인한다.

절 제목이 변경되면 표도 같은 커밋에서 수정한다. 실제 시트가 없는 블록은 설계 매핑으로만 기록하며 회로 캡처 완료로 표시하지 않는다.


## 2026-12-07 — Chapter 15 filter design-space linkage

| Academy section | Native circuit path | Engineering note | Lesson / verification gate |
|---|---|---|---|
| 15 §15.1.10 ADC filter bandwidth vs sample memory | CTRL-03 R301–R304/C301–C304 → IA/IB/IC/VBUS ADC labels | AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md | Distinguish external RC step settling from ADC S+H charge-sharing; verify anti-alias, OPA320 stability, SOC/ACQPS, channel memory and PWM aperture before selecting C |

The 8.2/10/15-nF values are MODEL_DERIVED design-space examples only. They are not approved schematic values or BOM selections. Native CAD remains unchanged; full OPA320/ADC transient is BLOCKED / NOT RUN.


## 2026-12-07 — Chapter 15 ADC/CMPSS pin-level mapping linkage

| Academy section | Native circuit path | Engineering note | Lesson / verification gate |
|---|---|---|---|
| 15 §15.1.11 ADC/CMPSS package-pin mapping | CTRL-03 IA/IB/IC/VBUS → U1 pins 23/41/20/22 | AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md | ADC-A0/B0/C0/A1 candidate mapping; channel-specific C_P; CMPSS3/2/1 mux; AIO vs AGPIO erratum; SOC/ACQPS/trigger timing still TBD |

Pin 20's B10 C_P alias remains unresolved, but the candidate ADC-C0 channel has a documented 4.0/6.5-pF C_P row. No SysConfig or native CAD assignment was changed.


| Academy section | Native circuit path | Engineering note | Lesson / verification gate |
|---|---|---|---|
| 15 §15.1.12 simultaneous phase-current / sequential VBUS sampling | CTRL-03 IA/IB/IC/VBUS → ADCA/B/C | AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md | One S+H per ADC module; same-trigger SOC0 across A/B/C is candidate; VBUS on ADCA SOC1 is sequential; verify SOC priority, ACQPS, result latch, DMA and PWM deadline |


## 2026-12-07 — Chapter 15 §15.1.13 ADC timing-source review

| Academy section | Native circuit path | Engineering note | Lesson / verification gate |
|---|---|---|---|
| 15 §15.1.13 ADC S+H, SOC arbitration, tLAT and DMA freshness | CTRL-03 IA/IB/IC/VBUS → F280039C ADCA/B/C | AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md; experiment 2026-12-07-ael002-head-refresh-pin20-errata-model-gate.md | Separate simultaneous multi-module acquisition from sequential same-module SOCs; Figure 6-45 ordering assumptions; correct PRESCALE register encoding; conditional DMA erratum; TRM PDF retrieval still open |

No firmware/SysConfig/native CAD setting was approved. Do not describe the timing review as TRM-complete until SPRUIW9 Rev.C is retrieved and its ADC synchronization/arbitration sections are checked.


## 2026-12-14 — Session 149 CTRL power-domain traceability

| Academy topic | Design owner / source artifact | Required learning outcome and trace | Evidence boundary |
|---|---|---|---|
| Ch.07 DC-link variants | PWR-01 1P220 bridge+boost PFC; PWR-02 3P380 AFE; product baseline | Distinguish power-stage input/DC-link architecture from control-board auxiliary supply | 220/380-VAC inputs do not identify a CTRL-01 supply |
| Ch.13 §3–5 system boundaries / evidence / interfaces | CTRL-01/02/03 domain matrix in AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md | For every rail, name source, return, owner, isolation boundary, sequencing and evidence class | SOURCE_CONFIRMED only with exact authoritative document; AEL_ASSUMPTION remains separate |
| Ch.14 §6–8 gate bias / UVLO / protection | CTRL-02 PWM, GATE_EN, fault-return contract | Trace gate-driver supply, default-off, UVLO, independent inhibit and fault path | Gate-driver MPN and isolated-side source remain BLOCKED |
| Ch.15 §3–7 shunt / amplifier / bias / filter | CTRL-03 AMC1300B field side, MCU side, OPA320 and ADC | Distinguish shunt outer-lead reference from inner Kelvin sense; separate floating VDD1/GND1 from VDD2/GND2 and AGND | AMC1300 grounding/reference gates unchanged; bias and OPA320 Rev.G model remain open |
| Ch.15 §8 PWM-synchronous sampling | CTRL-02 ePWM SOC → CTRL-03 AFE → CTRL-01 ADC | Build one timebase and acquisition budget only after ADC clock/reference/mux/source impedance are known | SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF |
| Ch.15 DC-link sensing | CTRL-03 AMC1311B + variant-specific divider | Derive divider only from bus maximum/fault/transient envelope and resistor string ratings | Divider values and field reference remain TBD |

**Session 149 design outcome:** architecture and evidence ownership are clearer; no supply, ground tie, connector, component rating, ADC setting or PCB route is newly approved. The IA=A0 / IB=B0 / IC=C0 / VBUS=A1 assignments remain candidate-only.


## 2026-12-14 — Session 150 source-bounded CTRL-02/03 traceability

| Academy section | Actual design sheet / signal path | Firmware ownership | Learning and evidence boundary |
|---|---|---|---|
| Ch.13 §5 interface contract | CTRL-01 ePWM1A/B–3A/B → CTRL-02 ISO7741F candidate → gate-driver interface | `hal_pwm.c`, `gate_enable.c` | Separate MCU logic, digital isolator and gate-driver electrical contracts. ISO774x Rev.K is an isolator source, not a gate-driver source. Exact gate-driver MPN absent; VIH/VIL, polarity, UVLO, minimum pulse and default behavior remain TBD. |
| Ch.13 §6 fault-to-safe | CTRL-02 reverse fault path → async Trip Zone + independent hardwired inhibit/latch | `fault_trip.c`, `safety_state.c` | Separate fault detection, isolation, hardware inhibit, software capture and re-arm. Fault output type/polarity/pulse/timing and short-circuit withstand cannot be inferred without exact driver. Host state-machine tests are not hardware timing certification. |
| Ch.14 §3–5 gate charge / Miller / dead-time | CTRL-02 PWM outputs and PWR gate-driver/switch interface | `deadtime_config.c`, `gate_drive_model.py` | Qg, source/sink current, Miller immunity and dead-time require selected switch+driver datasheets and operating conditions. Existing timing goals remain AEL_ASSUMPTION, not driver guarantees. |
| Ch.14 §6–9 bias / UVLO / DESAT / protection | CTRL-02 gate-driver isolated supply, EN and fault returns | `gate_supply_monitor.c`, `fault_trip.c` | No isolated rail, UVLO threshold, DESAT blanking, soft-turn-off or SCWT is approved. Build a source matrix before numeric examples. |
| Ch.15 §3 Kelvin shunt | CTRL-03 U/V/W four-terminal shunts → AMC1300B INP/INN | `current_calibration.c`, `current_sense.c` | Force terminals carry phase current; Kelvin pair measures differential shunt voltage. Each phase placement must satisfy the device's input DC-current-path-to-GND1 requirement without creating an unintended AGND/DC-link/phase bond. |
| Ch.15 §4–5 isolated AFE / gain / offset | CTRL-03 AMC1300B VDD1/GND1 ↔ isolation ↔ VDD2/GND2 → OPA320 difference stage | `afe_driver.c`, `adc_scale.c` | Keep field-side and MCU-side supplies/references distinct. Exact amplifier suffix, output common-mode/headroom and matched resistor network remain unapproved. |
| Ch.15 DC-link sensing | CTRL-03 variant-specific resistor string → AMC1311B IN; SHTDN referenced to GND1; OUTP/OUTN → MCU side | `vbus_sense.c`, `fault_trip.c` | 2-V input range is not bus range. Divider derives from max bus + transient envelope and element stress. SHTDN's internal pull-up means floating is not an enabled state. Existing ratios remain model-derived examples only. |
| Ch.15 §6–8 filter / ADC acquisition | CTRL-03 OPA320 output/RC → F280039C ADC A0/B0/C0/A1 candidates | `adc_acquisition.c`, `adc_trigger.c` | Preserve SPRUIW9C Rev.C Ch.16 OPEN / NOT SIGNED OFF; channel mapping candidate-only; SOC/ACQPS/clock/source impedance/settling remain TBD. |

**Session 150 synchronization rule:** this table maps Academy topics to the existing CTRL-02/CTRL-03 design blocks and named firmware modules; it does not assert that every listed module is fully implemented or that a native sheet has passed hardware validation. Exact driver and phase-reference decisions remain blocked. No grounding, source-net, resistor, divider or ADC setting changed.


## Session 151 — native CTRL-02/03 contract reconciliation and shunt-placement evidence (2026-12-14)

### Native capture review — source contract drift, no CAD edits

Re-fetched native child sheets at PR #3 HEAD `3de900a18e65c8369554eea654b9a26a3aef1aab`:
- `hardware/CTRL-02_PWM_TRIP.kicad_sch` Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`.
- `hardware/CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch` Blob `587145e424de7bc4075516bf0af03cb3151755d8`.
- Root hierarchical sheet `hardware/AEL-002_CONTROL_BOARD.kicad_sch` Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`.

CTRL-02: U201–U203 are three ISO7741F DW-16 candidate symbols, each with explicit pin labels; channel labels allocate PWM, fault returns, gate-enable and trip-latch-clear candidates. EN1 pin 7 is on MCU GND; EN2 pin 10 is on GND_GATE_ISO_TBD. This matches the package pin map and declared disabled/Hi-Z command, but does not prove gate-driver input bias, gate-driver truth table, or safe-off behavior. The gate-driver MPN and electrical interface remain BLOCKED. No physical footprints.

CTRL-03: native sheet contains three AMC1300B DWV-8 candidates (U3U/U3V/U3W), one AMC1311B DWV-8 candidate (U3VBUS), four OPA320 DBV-5 stages, and three four-terminal Kelvin shunt placeholders. Source contract in `scripts/validate_ael002_netlist.py` maps each shunt pins 1/2 to PHASE_x_IN/OUT_TBD and pins 3/4 to SHUNT_x_P/N; AMC1300B pins 2/3 to SHUNT_x_P/N; pin 4 GND1 to GND_FIELD_AFE_TBD; pin 5 GND2 to AGND. This verifies named pin contracts, not the physical Kelvin terminal geometry or correct phase common-mode.

**Material capture/documentation gap:** TI AMC1300 Rev.D SBAS895D §9.2.2 and §10 / Fig.10-1 require the four-terminal shunt's INP/INN to connect to inner sense leads, with GND1 brought by a separate trace to the outer lead on the INN side. The current net contract leaves GND1 as the independent `GND_FIELD_AFE_TBD` net and does not identify or connect that net to the INN-side outer force terminal. The generic `SHUNT_x_N` label does not prove outer-lead mapping. Do not short GND1 to INN at the IC, merge it to AGND/DC-link negative/PE, or infer a phase bond. Keep each phase unresolved until the exact shunt drawing, terminal orientation, phase placement and high-side supply/reference are defined. No schematic, validator, pin/net, ground or PCB changes in this session.

AMC1311B: pin 3 SHTDN is explicitly tied LOW to GND_FIELD_AFE_TBD in the native sheet, matching the documented measurement-enable state for this capture. This is not a safety shutdown; the high-side divider reference, supply and bus transient envelope remain unresolved.

### Exact B-grade orderable evidence — source status vs stock

TI official package-option addenda dated 2026-02-06 list:
- `AMC1300BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking AMC1300B.
- `AMC1311BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking 1311B.

Official records: [AMC1300 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1300_oa.pdf) and [AMC1311 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1311_oa.pdf). TI product detail pages currently identify the exact orderables as ACTIVE and DWV/8-pin, but report out-of-stock/not available at this inspection: [AMC1300BDWV](https://www.ti.com/product/AMC1300/part-details/AMC1300BDWV), [AMC1311BDWV](https://www.ti.com/product/AMC1311/part-details/AMC1311BDWV). Therefore exact B-grade suffix/package identity and production status are source-supported; immediate purchase availability is NOT established. “Active / Production” is not equivalent to inventory available. No substitution or BOM release.

The grade distinction is material: AMC1300B supports VDD1 3.0–5.5 V, –55°C to +125°C and minimum 100 kV/µs CMTI; non-B AMC1300 has a 4.5–5.5-V VDD1 requirement, –40°C to +125°C and 15-kV/µs minimum CMTI (SBAS895D Rev.D, device comparison table). AMC1311B has its own B-grade accuracy, 3.3-V high-side operation and 100-kV/µs minimum CMTI distinctions in SBAS786C Rev.C. Keep B suffix explicit; no family-name-only substitution.

### Low-side versus in-line phase shunt — authoritative comparison, no topology selection

TI Analog Design Journal SLYT762, “Selecting amplifiers for shunt-based current sensing in 3-phase motor drives” (2019), Figure 1 and Table 1, distinguishes shunts between each bottom switch and GND from in-line motor phase shunts:
- **Low-side:** near-zero common-mode makes a non-isolated amplifier easier/cheaper; can detect shoot-through. The phase-current observation is indirect/discontinuous and available only while the low-side switch is ON; it cannot detect phase-to-GND shorts and cannot average phase current across the entire PWM period for twice-per-PWM current-loop updates.
- **In-line:** direct continuous phase current; supports averaging across the PWM period and detection of phase-to-phase and phase-to-GND shorts. It requires high common-mode input range and high CMRR; TI notes AC-line-fed inverters typically use an isolated approach.
- SLYT762 describes isolated amplifier/delta-sigma approaches for AC-line-fed inverters with 300–1200 VDC links (pp.4–5), while its low-side cost argument assumes the MCU is non-isolated and connected to power GND. These are architecture trade-offs, not a direct approval for this AEL design.

Source: [TI SLYT762 Rev. 1Q 2019](https://www.ti.com/lit/an/slyt762/slyt762.pdf). The AMC1300B datasheet independently specifies ±250-mV differential input, 100-kV/µs minimum CMTI for B grade, and the GND1/INN-side Kelvin-reference arrangement (SBAS895D Rev.D §§6, 9.2.2, 10–11). This makes an isolated in-line arrangement a credible study candidate, not a selected topology or proof that the AEL transient/common-mode envelope is met. Low-side remains a comparison candidate only. No phase shunt placement, DC-link tie, phase-to-ground tie or isolated supply selected.

### Preserved open gates

No gate driver, shunt MPN/rating, divider resistor, resistor ratio, analog bias, ADC schedule, ADC register, footprint, PCB copper or isolation geometry is released. SPRUIW9C Rev.C Chapter 16 remains OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 field/MCU reference boundaries unresolved; CTRL-02 GND expected count 13; malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b` preserved. L1/L2 source/repository evidence is not L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED. NO-CHARGE / NO STACK / NO POWER.
