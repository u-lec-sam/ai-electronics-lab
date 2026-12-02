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
