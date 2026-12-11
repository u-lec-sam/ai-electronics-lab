# AEL-002 external low-voltage interface block architecture

**Status:** architecture candidate / requirements incomplete. **NO STACK / NO POWER.** No external part numbers, connector pinouts, voltage standards, isolation ratings or component values are approved by this document.

This document separates the known F280039C MCU-side electrical boundary from the still-unknown external equipment contract. It is not a schematic or BOM.

## 1. Design rule

For each connector, design from both ends:

1. MCU-side pins, mux, logic/analog limits and power domain are source-verified.
2. External-side voltage, direction, source/sink current, bandwidth, cable, fault range, isolation and connector are specified independently.
3. A translation/protection/AFE block is selected only when the two contracts can be shown compatible.
4. The schematic must show the boundary explicitly; never draw a direct MCU-to-connector connection just because the MCU pin is available.

MCU-side constraints are recorded in [F280039C_CONNECTOR_CONTRACTS.md](../hardware/F280039C_CONNECTOR_CONTRACTS.md), based on TI SPRSP61C Rev. C §6.4, §6.6 and §6.13.3.2.3.

## 2. System-level signal boundary

```mermaid
flowchart LR
  subgraph EXT["External equipment / cable side — requirements TBD"]
    GD["Gate-driver logic input"]
    FAULT["Fault / ready outputs"]
    SENS["Current / voltage / temperature sensors"]
    ENC["Encoder A/B/Z"]
    CAN["CANH / CANL bus"]
    DBG["Debug adapter"]
  end
  subgraph IF["AEL-002 interface boundary — candidate blocks"]
    PWMIF["PWM buffer / isolator / safe-enable"]
    FLTIF["Fault receiver / filter / hardware-trip"]
    AFE["Analog AFE / divider / filter / protection"]
    ENCIF["Differential receiver or single-ended translator"]
    CANIF["CAN-FD transceiver / optional isolation / bus protection"]
    DBGIF["JTAG/cJTAG header / target reference"]
  end
  subgraph MCU["TMS320F280039C — 3.3-V I/O and analog domain"]
    PWM["ePWM outputs"]
    TRIP["GPIO / ePWM X-BAR / Trip Zone"]
    ADC["ADC inputs"]
    QEP["eQEP inputs"]
    MCAN["MCAN TX/RX"]
    JTAG["JTAG / cJTAG"]
  end
  PWM --> PWMIF --> GD
  FAULT --> FLTIF --> TRIP
  SENS --> AFE --> ADC
  ENC --> ENCIF --> QEP
  MCAN --> CANIF --> CAN
  DBG --> DBGIF --> JTAG
```

The diagram shows functional boundaries only. It does not imply the external equipment uses a particular voltage or protocol.

## 3. Interface block definitions

### 3.1 PWM command and hardware enable

**MCU allocation:** ePWM1A/B GPIO0/1 PZ79/78; ePWM2A/B GPIO2/3 PZ77/76; ePWM3A/B GPIO4/5 PZ75/89.

**Candidate signal path:**

```text
F280039C ePWM outputs
  -> optional logic buffer / digital isolator
  -> gate-driver logic inputs
  -> gate-driver power stage (outside this control-board interface scope)
```

Required functions:
- Defined inactive state during reset, boot, brownout and MCU unpowered states.
- Independent hardware enable/interlock, not firmware PWM alone.
- Propagation delay, channel-to-channel skew, pulse-width distortion and deadtime compatibility.
- Fault feedback into a hardware trip path with a documented response-time budget.
- Isolation only if the system safety boundary and working voltage require it.

**Not yet known:** gate-driver part, input thresholds, active polarity, input current, PWM frequency, minimum pulse width, deadtime, enable polarity, fault output type, isolation requirement, cable length and power sequencing. No buffer/isolator is selected.

### 3.2 Trip and fault return

**Candidate signal path:**

```text
Gate-driver / power-stage fault output
  -> input protection and receiver matched to output type
  -> hardware trip input (ePWM X-BAR / Trip Zone) and/or GPIO diagnostic
  -> latched safe state + firmware diagnosis
```

The fast shutdown path should not depend on a non-deterministic software interrupt alone. The exact hardware route and latch/reset behavior must be selected against the gate-driver and safety architecture.

**Not yet known:** fault output open-drain/push-pull, voltage, active level, source impedance, pulse width, required shutdown latency, wired-OR behavior, isolation and restart policy.

### 3.3 ADC sensing: phase current, DC bus and temperature

**Candidate signal path:**

```text
Sensor / divider / isolated transducer
  -> gain and offset stage (if required)
  -> anti-alias / settling network
  -> low-leakage over/under-voltage protection
  -> F280039C ADC input
```

Keep separate channel requirements for:
- Phase current A/B/C: sensor technology, polarity, offset, gain, bandwidth and simultaneous-sampling needs.
- DC bus: voltage measurement topology, fault/surge withstand and isolation boundary.
- Temperature: thermistor/RTD/analog sensor type, bias method, open/short diagnostics and thermal placement.

TI's ADC input model means the amplifier output impedance, series resistor, shunt capacitor, per-channel pin capacitance, reference mode, acquisition window and sample schedule must be evaluated together. A generic RC value cannot be copied across channels without calculation.

**Not yet known:** sensor output span, common mode, source impedance, bandwidth, overload/transient, ADC full-scale/reference selection, sampling rate, allowed phase delay, isolation and fault-diagnostic requirements. No divider ratio, amplifier, clamp or RC values are selected.

### 3.4 Encoder / eQEP

**MCU allocation:** eQEP1 A/B/INDEX on GPIO6/7/9, PZ97/84/90, mux 5.

Keep these alternatives distinct:

- **Differential incremental encoder (e.g. RS-422):** A+/A−, B+/B−, Z+/Z− -> differential line receiver -> MCU-side logic. Termination belongs at the correct cable/receiver endpoint and depends on the cable and driver.
- **Single-ended CMOS/push-pull:** input buffer/translator and protection matched to its specified voltage and output stage.
- **Open-collector/open-drain:** pull-up voltage/current, rise time, cable capacitance and fail-safe state must be designed as a separate contract.

Do not combine these into a single assumed connector circuit. Do not connect an RS-422 pair directly to MCU GPIO.

**Not yet known:** encoder output standard, supply voltage, logic levels, line driver, common mode, cable length, maximum edge frequency, termination, index polarity, isolation and connector.

### 3.5 MCAN / CAN-FD

**MCU allocation:** MCAN_TX GPIO60 PZ44 mux 3; MCAN_RX GPIO61 PZ91 mux 3.

**Candidate signal path:**

```text
F280039C MCAN_TX/RX logic
  -> CAN / CAN-FD transceiver (VIO and bus-side supply)
  -> optional digital isolation + isolated supply
  -> CANH/CANL protection and termination network
  -> external bus connector
```

CANH/CANL are transceiver-side bus signals, never direct MCU pins. Termination is a network-level property; do not populate a fixed resistor until topology and node position are known.

**Not yet known:** nominal/data-phase bitrate, bus length/topology, transceiver VIO/supply, standby/wakeup, common-mode range, ESD/surge class, isolation working voltage, termination/split termination and connector.

### 3.6 JTAG / cJTAG

**MCU allocation:** TCK PZ60, TMS PZ62, TDI PZ63, TDO PZ61. cJTAG uses TMS/TCK and may reclaim TDI/TDO GPIO functions.

Candidate boundary:
- Header carries target reference, ground, reset and required debug signals.
- Pull states and target-reference sourcing must match the selected debug adapter.
- Isolation is not assumed; if required, review signal integrity, timing and target-reference behavior.
- USER OTP/JTAGLOCK and recovery/security policy must be defined before freezing the debug connector.

**Not yet known:** header family/pinout, adapter, target reference behavior, cable length, isolation, debug security lifecycle and recovery process.

## 4. MCU-side limits that constrain every block

| Item | TI source-backed limit / fact | Design consequence |
|---|---|---|
| Digital input | VIH ≥ 2.0 V; VIL ≤ 0.8 V | External receiver output must satisfy both thresholds across voltage/temp |
| Digital output | VOH ≥ 0.8 × VDDIO at −4 mA; VOL ≤ 0.4 V at 4 mA | Treat as logic I/O, not a generic power driver |
| Digital input voltage | VSS−0.3 to VDDIO+0.3 V boundary | No direct 5-V assumption; protection must respect power sequencing |
| Analog input voltage | VSSA−0.3 to VDDA+0.3 V absolute limit | Keep normal signal within analog rails; clamp/protection leakage matters |
| ADC sample network | R_on/C_h depend on reference mode; per-channel C_p differs | Calculate source impedance and acquisition-window settling per channel |
| ADC overvoltage | Above VDDA+0.3 V can disturb shared CMPSS mux paths | AFE must protect the MCU and consider cross-channel disturbance |

Absolute maximum limits are not operating targets. Follow the datasheet sequencing note: do not drive pins beyond the rail-relative limits before the device is powered and released from reset.

## 5. Requirement-gap register

| Required external input | PWM/fault | ADC/sensing | Encoder | CAN-FD | Debug |
|---|---|---|---|---|---|
| External voltage / logic levels | TBD | TBD | TBD | Transceiver bus-side spec TBD | Adapter target reference TBD |
| Direction / output stage | Gate-driver input and fault output TBD | Sensor output type TBD | Differential / CMOS / open-collector TBD | CAN bus / transceiver TBD | Debug adapter TBD |
| Bandwidth / rate | PWM frequency / edge timing TBD | Sensor bandwidth / sample rate TBD | Edge frequency / cable TBD | Nominal/data bitrate TBD | JTAG clock / cable TBD |
| Cable / connector | TBD | TBD | TBD | Bus topology / connector TBD | Header / cable TBD |
| Isolation / safety | System boundary TBD | Sensor topology TBD | Encoder isolation TBD | Bus isolation TBD | Debug isolation TBD |
| Fault / transient | Gate-driver fault and enable state TBD | Overrange / short / open TBD | ESD / common-mode TBD | ESD / surge / common-mode TBD | ESD / ground offset TBD |

## 6. Release gates before schematic capture

1. Complete the external signal requirement rows for the selected product/motor/encoder/sensor/gate-driver.
2. Select candidate parts only after exact data sheets, recommended operating conditions, absolute maximum ratings and errata are reviewed.
3. Calculate resistor networks, filter settling, source impedance, protection leakage, thermal loss, propagation delay and fault response.
4. Define connector pinout, power domains, return paths, shield/chassis connection and isolation boundary.
5. Review the interface architecture independently before creating native schematic symbols/footprints.
6. Run KiCad ERC/DRC and record exact-head CI; do not add copper until stack-up, AGND/GND tie and return-current plan are approved.

**Current decision:** MCU-side constraints are known; external-side requirements are not. Architecture blocks may be drawn, but exact IC selection and values remain blocked by missing external specifications. **NO STACK / NO POWER.**


## Candidate IC research

The source-backed candidate comparison is maintained separately in [AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md](AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md). The shortlist is conditional and does not authorize any part or footprint selection.


Power-domain requirements and candidate rail options are maintained in [AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md](AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md). No rail source or isolation domain is approved yet.
