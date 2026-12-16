# Engineering Academy 00–07 절별 AEL-002 설계 추적성

**Status:** initial traceability draft. Exact chapter section headings must be reconciled against each live chapter source before this mapping is complete.

| Chapter / learning block | Circuit sheet / product block | Firmware module | Key design variables | Worked example | Verification |
|---|---|---|---|---|---|
| 00 Engineering workflow, provenance and safety | All AEL-002 sheets; project gates | build metadata, safety_state.c | provenance, revision, assumption owner | classify 380V/650V as AEL_ASSUMPTION, not LS rating | source review, NO STACK/NO POWER audit |
| 01 Electrical quantities and references | CTRL-01 power/ground; PWR-01/02 boundaries | units.c, measurement_types.h | V, A, W, RMS/peak, polarity | 220VAC RMS → 311V ideal crest | dimensional/sign tests |
| 02 Circuit laws and networks | CTRL-03 shunt/RC; PWR filters | analog_frontend.c | R, L, C, divider ratio | 5mΩ × 9Arms = 45mVrms | KCL/KVL, tolerance, netlist |
| 03 Semiconductor switching | CTRL-02 gate interface; PWR boost/AFE | pwm_hal.c, gate_enable.c | VDS/VCE, Qg, tr/tf, deadtime, fSW | 16kHz inverter PWM = 62.5µs | datasheet loss worksheet, no switching hardware |
| 04 Rectification and DC-link energy | PWR-01 bridge/boost; PWR-02 AFE/DC link | vbus_sense.c, precharge_state.c | VDC, C, ESR, ripple, energy | ½CV² for 470µF/380V and 2mF/650V | energy balance, SIL ripple |
| 05 Protection and fault containment | CTRL-02 hardwired inhibit; PWR protection | fault_trip.c, safety_state.c | OVP, UV, OCP, delay, latch | detect→inhibit timing budget | state-machine host tests, fault-path review |
| 06 Measurement, ADC and uncertainty | CTRL-03 current/voltage AFE | current_sense.c, vbus_sense.c, adc_trigger.c | gain, offset, range, acquisition, noise | G=16, Vmid=1.65V with 5mΩ shunt | error budget, settling, saturation tests |
| 07 Product architecture | PWR-01/02 and CTRL-01/02/03 | product_config.c, power_stage_profile.c | input family, power, bus, switch class | 1P220/1kW/380V vs 3P380/5kW/650V | trade study, provenance, variant matrix |

## Mapping rules

1. Chapters 08–19 section detail is in AEL-002_TRACEABILITY_CH08_19.md.
2. Subsection headings must be checked against actual chapter files; do not fabricate exact subsection titles or page references.
3. Planned sheet IDs do not imply native sheets exist.
4. Worked-example values are AEL_ASSUMPTION or derived unless manufacturer-backed.
5. NO STACK / NO POWER remains mandatory.


## Chapter 07 companion — CTRL-02/03 상세 추적성

| Chapter 07 companion section | 회로/패키지 연결 | 펌웨어·검증 연결 | 핵심 변수와 근거 |
|---|---|---|---|
| §14 physical package pins | CTRL-02 ISO7741F DW-16; CTRL-03 AMC1300B/AMC1311B DWV-8 + OPA320 DBV-5 | physical symbol pin-map test, physical sheet coordinate test, hierarchical netlist validator | pin number, channel direction, EN1/EN2, SHTDN, field/MCU grounds |
| §15 shunt and heating | CTRL-03 shunt → AMC1300B → OPA320 | current scale/thermal review | ±250 mV/gain 8.2 are TI facts; 5 mΩ/2 W are AEL_ASSUMPTION |
| §16 bus divider | CTRL-03 divider → AMC1311B → OPA320 → CTRL-01 ADC | VBUS scale/provenance and ADC range checks | 1.8 V target and 380/650 V buses are assumptions/model examples |
| §17 differential conversion | Four OPA320 stages, each 10k/6.98k/10k/6.98k | netlist pin map, resistor-ratio and ADC settling analysis | ratio 0.698; ADC_BIAS_1V65_TBD has no source circuit |
| §18 isolation boundary | ISO7741F EN1/EN2; AMC1300B GND1/GND2; AMC1311B SHTDN | safe-state and isolation-domain review | EN LOW/high-Z is not proof of gate-driver safe-off |
| §19 worked ADC example | CTRL-03 resistor network → CTRL-01 ADC | source-coordinate tests + exported netlist + future settling tests | assumed VREF 1.65 V, differential ±0.50 V, ideal outputs 1.999/1.301 V |

These rows extend the Chapter 07 product-architecture mapping; they do not imply complete ADC reference, divider, isolation, footprint or PCB design. See SOURCE_REVIEW_REGISTER.md for exact datasheet revisions and claim limits. **NO STACK / NO POWER**.


| §20 unused isolator inputs | CTRL-02 U203 INC pin 5 / IND pin 11 | physical-sheet coordinate test; strict hierarchical netlist pin contract; staged ERC | ISO7741F unused inputs tied to their own grounds; source: TI SSZT546 | input bias is distinct from EN1/EN2 output disable and does not prove gate-driver safe-off |
