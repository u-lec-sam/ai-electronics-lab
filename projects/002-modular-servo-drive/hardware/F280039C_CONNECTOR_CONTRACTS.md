# F280039C control-board connector contracts — preliminary

Status: **contract only; connector part numbers and interface circuitry not released**.

No external voltage level, isolation, transceiver, encoder standard, termination, protection component or pinout is assumed. MCU-side logic and analog limits are not permission to apply an external signal directly.

## PWM / gate-driver command interface

| MCU function | GPIO / PZ pin | Direction at MCU | Contract status |
|---|---|---|---|
| ePWM1A/B | GPIO0/1, 79/78 | Output | Gate-driver input threshold, polarity, enable, deadtime, safe state, cable, isolation and fault-return TBD |
| ePWM2A/B | GPIO2/3, 77/76 | Output | Same contract; no external power-stage direct connection |
| ePWM3A/B | GPIO4/5, 75/89 | Output | Same contract; no direct connection to high-side gate signals |
| Trip/fault inputs | GPIO assignment TBD | Input | Active level, source impedance, response latency, open-drain/wired-OR and fail-safe behavior TBD |

## ADC / sensing interface

| Signal | Candidate pin | MCU input constraint | External contract status |
|---|---|---|---|
| Phase A current | ADCINA0, PZ23 | Analog input bounded by analog supply/reference | Sensor range, offset, bandwidth, source impedance, common mode, anti-alias filter and protection TBD |
| Phase B current | ADCINB0, PZ41 | Same | TBD |
| Phase C current | ADCINC0, PZ20 | Same | TBD |
| DC bus feedback | ADCINA1, PZ22 | Same | Divider ratio, isolation/measurement topology, surge and fault withstand TBD |
| Temperature | ADCINA2, PZ17 | Same | Sensor type, range, bias and open/short diagnostic TBD |

No analog input is assumed differential. No 5-V tolerance is assumed. External analog front-end, clamp, filter and sensor isolation are not selected until source impedance and full-scale requirements are provided.

## Encoder / eQEP interface

| Function | GPIO / PZ pin | MCU mux | Contract status |
|---|---|---|---|
| eQEP1 A | GPIO6 / 97 | mux 5 | Single-ended/differential, voltage, polarity, common-mode, frequency, cable, termination and supply TBD |
| eQEP1 B | GPIO7 / 84 | mux 5 | Same |
| eQEP1 INDEX | GPIO9 / 90 | mux 5 | Same |

Do not connect an RS-422 encoder directly to MCU pins; differential receiver/isolator choice is TBD. 5-V push-pull, open-collector and 3.3-V CMOS encoders are distinct contracts.

## MCAN / CAN-FD interface

| Function | GPIO / PZ pin | MCU mux | Contract status |
|---|---|---|---|
| MCAN_TX | GPIO60 / 44 | mux 3 | MCU logic TX to future transceiver; transceiver supply/VIO, CAN-FD data rate, standby/wakeup, protection and isolation TBD |
| MCAN_RX | GPIO61 / 91 | mux 3 | Future transceiver logic RX; thresholds and timing verified against selected part |
| CANH/CANL | Not MCU pins | — | Connector bus side only after transceiver selection; termination and common-mode design TBD |

GPIO50/51 (PZ9/10) are an alternate MCAN mux but overlap eQEP1 A/B. The chosen GPIO60/61 mapping avoids that conflict. CAN bus must never connect directly to MCU pins.

## Debug / boot

- JTAG: TCK PZ60, TMS PZ62, TDI PZ63, TDO PZ61. Header footprint and target reference/PD wiring TBD.
- cJTAG: TMS/TCK two-wire mode; GPIO35/TDI and GPIO37/TDO can be reclaimed as GPIO when cJTAG is selected.
- Boot: zero-pin Flash boot is preliminary default; no external strap bank until USER OTP BMSP/boot table and recovery policy are set.
- XRSn external reset input accepts open-drain only. Reset distribution to other board ICs must use independent supervisor/reset net, not raw XRSn.

## Release gates before connector schematic capture

1. External equipment and signal voltage/range, direction, source/sink current, frequency/bandwidth and fault conditions specified.
2. Isolation working voltage, creepage/clearance and safety boundary specified where required.
3. Connector family, pin count, mating cable and pinout approved.
4. Selected transceiver/receiver/driver datasheet and errata reviewed.
5. Protection, filtering, termination and common-mode design calculated and independently reviewed.
6. Pin mux allocation generated and checked using C2000Ware/SysConfig and GPIO_setPinConfig() device pin-map constants.

**NO STACK / NO POWER.** This file defines requirements only; it is not a wiring or validation record.
