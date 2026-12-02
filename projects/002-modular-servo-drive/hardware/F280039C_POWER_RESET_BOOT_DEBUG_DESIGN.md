# F280039C PZ power, reset, boot and debug design basis — preliminary

Revision: 0.2-PRELIMINARY (2026-11-30). Source-backed capture specification only; not yet wired in the native schematic.

## Power architecture

| Net | MCU pins | Role | TI-backed constraint / candidate |
|---|---|---|---|
| +3V3_MCU / VDDIO | 3, 47, 70, 88 | 3.3-V digital I/O | One externally regulated 3.3-V source; 0.1 µF typical per pin, adjacent |
| +3V3_MCU / VDDA | 34 | 3.3-V analog | TI recommends tie to VDDIO source; 2.2 µF typical at pin |
| +1V2_CORE / VDD | 4, 46, 71, 87 | Internal VREG output | VDD nominal 1.2 V; internal VREG selected; total cap 10 µF typical / 26.8 µF max. Candidate 4 × 3.3 µF nominal = 13.2 µF, verify DC-bias derating |
| GND / VSS | 5, 45, 72, 86 | Digital ground | All pins connected to low-inductance ground return |
| AGND / VSSA | 33 | Analog ground | Analog return; final connection to GND is PCB layout decision |
| VREFHI | 24, 25 | ADC reference high | Do not strap to VDDA while ADC active; reference mode TBD |
| VREFLO | 26, 27 | ADC reference low | Connect to VSSA |

VREGENZ pin 73: tie low to VSS for internal VREG. Do not feed external 1.2 V in this mode. VDDIO and VDDA should be ganged unless a justified alternative is reviewed. Signal pins must not be driven outside TI sequencing limits before their rails and XRSn are valid.

## Decoupling candidate list

| Ref | Value | Connection | Status |
|---|---:|---|---|
| C_VDDIO_1..4 | 100 nF each | Each VDDIO pin to nearest VSS | TI typical per pin |
| C_VDDA_1 | 2.2 µF | VDDA to VSSA | TI typical |
| C_VDD_1..4 | 3.3 µF each | Each VDD pin to VSS | Candidate total 13.2 µF nominal; confirm tolerance/DC bias |
| C_VREF | Per selected reference mode | VREFHI to VREFLO | Not finalized |

Capacitor ratings, dielectric, DC-bias loss, tolerance, ESR/ESL and source stability remain selection tasks. None of these components are yet placed in KiCad.

## XRSn reset

- XRSn is PZ pin 2, input/open-drain output with internal pull-up.
- Pull-up: 2.2–10 kΩ to VDDIO; candidate 4.7 kΩ.
- Optional noise capacitor: ≤100 nF to VSS; candidate 10 nF subject to timing review.
- External reset driver must be open-drain.
- Do not use raw XRSn as reset for other ICs. SPRZ496E Rev. E warns VDDIO 2.45–3.0 V may produce multiple XRSn pulses. Use a separate supervisor/reset net for other devices; supervisor MPN TBD.

## Boot mode

F28003x supports zero-pin boot and programmable boot-mode-select pins configured through USER OTP. Preliminary hardware default: preserve zero-pin Flash boot, no hardwired boot strap switches. Do not select GPIO BMSP assignments or bootloader mode until recovery/update/security requirements are defined. JTAGLOCK and zero-pin Boot-to-Flash are production security choices; permanent JTAG lock can prevent ordinary debug/programming.

## JTAG / cJTAG

- Four-wire JTAG: TCK PZ60 (input), TMS PZ62 (I/O), TDI PZ63 (input), TDO PZ61 (output/tri-state).
- Two-wire cJTAG is explicitly supported: TMS/TCK are the two wires; TDI/TDO GPIO pins may be reused in cJTAG.
- TMS external 2.2 kΩ pull-up recommended. TDI/TDO must not float when JTAG selected; pull-up policy TBD. TCK has internal pull-up.
- Header standard, target-reference/PD, TDIS, RTCK loopback and RESET support TBD pending actual debugger/cable.

## First-pass pin mux

| Function | GPIO | PZ pin | Mux | Decision |
|---|---:|---:|---:|---|
| ePWM1A/B | 0/1 | 79/78 | 1 | Candidate |
| ePWM2A/B | 2/3 | 77/76 | 1 | Candidate |
| ePWM3A/B | 4/5 | 75/89 | 1 | Candidate |
| eQEP1 A/B/INDEX | 6/7/9 | 97/84/90 | 5 | Selected |
| MCAN TX/RX | 60/61 | 44/91 | 3 | Selected |
| Phase current ADC | ADCINA0/ADCINB0/ADCINC0 | 23/41/20 | analog | Source impedance/full scale TBD |
| DC bus ADC | ADCINA1 | 22 | analog | Sensing topology TBD |
| Temperature ADC | ADCINA2 | 17 | analog | Sensor TBD |

GPIO50/51 (PZ9/10) can mux to MCAN_TX/RX at position 5, but also provide eQEP1_A/B at mux1. They are not used for both functions.

## Silicon errata / firmware implications (silicon revision 0)

From TI SPRZ496E Rev. E (revised August 2026):
- BOR: VDDIO 2.45–3.0 V can cause multiple XRSn pulses. Do not fan raw XRSn to other ICs.
- CMPSS/AGPIO/ADC: avoid using one AGPIO pin concurrently for CMPSS and ADC sampling unless advisory workaround is implemented.
- ePWM: review blanking-window timing and trip-zone behavior against all ePWM advisories; hardware safe-state must not depend on blanking alone.
- eQEP: avoid PCRM=0 if direction can change while index is active; evaluate IEI or another reset mode.
- MCAN: same-ID dedicated Tx buffers can invert order; use Tx FIFO or concurrent TXBAR request for ordered messages.
- ADC: check interrupt continuation, fractional divider performance and DMA stale-result advisories.

Read actual device REVID and track applicable silicon revision.

## Native CAD scope

Partially captured in the native KiCad schematic and PCB. U1 power/ground/reset/JTAG nets, C1–C10 decoupling candidates, R1 XRSn pull-up and R2 JTAG TMS pull-up are present. The exported netlist and PCB pad-net mapping passed the PR #3 exact-HEAD CI checks (43 assignments). External supply source, AGND/GND tie strategy, reset supervisor, boot policy, debug header and all external PWM/ADC/eQEP/MCAN circuits remain TBD. PCB has no copper; the 37 unconnected pads are intentional at this placement checkpoint. ERC 0/0 is not electrical sign-off.

**NO STACK / NO POWER.**

## Primary references

- TI, TMS320F28003x Real-Time Microcontrollers, SPRSP61C Rev. C: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev. C: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- TI, TMS320F28003x Real-Time MCUs Silicon Errata, SPRZ496E Rev. E, August 2026: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf
- TI C2000Ware: https://www.ti.com/tool/C2000WARE
- TI SysConfig: https://www.ti.com/tool/SYSCONFIG


## C2000Ware / SysConfig version baseline

As of 2026-11-30, TI's latest listed release is **C2000Ware 26.02.00.00.LTS** (2026-09-30). TI release notes list both F28003x device support and DriverLib at 26.02.00.00; validated toolchain minimum is CCS 21.0.1 and C2000 compiler 25.11.1.LTS. SysConfig example files in this release use modern v2CliArgs; the selected exact orderable part/package must be set in Device View (TMS320F280039C / F28003x_100PZ) rather than generic device-only defaults.

The official C2000 SysConfig guide states that SysConfig generates device initialization, validates unsupported settings and includes package-specific PinMux. DriverLib GPIO_setPinConfig() selects one mux function per pin; mapping constants are provided in device pin_map.h. Therefore, before freezing the netlist, create a real .syscfg project for TMS320F280039C / 100PZ, generate code with the pinned 26.02 LTS toolchain, and compare every selected GPIO/mux against SPRSP61C Table 5-1 and the board pin allocation. No C2000Ware installer was downloaded/installed, no .syscfg output generated and no target build performed in this checkpoint; the external TI download currently requires export approval/login.

References:
- C2000Ware 26.02.00.00.LTS release notes: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html
- C2000 SysConfig guide: https://software-dl.ti.com/C2000/docs/software_guide/c2000_sysconfig.html
- F28003x GPIO DriverLib API guide: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/gpio.html


## ADC reference pins — updated 2026-12-02

The exact PZ pin map is VREFHI pins 24 and 25, VREFLO pins 26 and 27 (TI SPRSP61C Rev. C, Table 5-1). TI requires at least 2.2 µF between VREFHI and VREFLO, placed close to the MCU in both internal and external reference modes. The internal reference can be configured for a 0–2.5 V conversion range with VREFHI ≈2.5 V or a 0–3.3 V range with VREFHI ≈1.65 V; external reference mode drives VREFHI externally and has a 2.4 V minimum per the device operating table. Do not mistake the 3.3 V ADC range for a 3.3 V VREFHI pin voltage. DriverLib ADC_setVREF configures the common reference mode across ADC instances. The native schematic now includes C11 as a 2.2 µF minimum candidate from ADC_VREFHI_TBD to AGND; the 0603 footprint and actual MPN/effective capacitance remain provisional. See F280039C_VREF_REFERENCE_DESIGN_GATE.md.

References:
- TI SPRSP61C Rev. C, Table 5-1 and §6.13.3.2.1: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI SPRACZ9A Rev. A, §3.3.3, Hardware Design Guide for F2800x C2000 Real-Time MCU Series: https://www.ti.com/lit/an/spracz9a/spracz9a.pdf
- TI F28003x DriverLib ADC API, ADC_setVREF and ADC_ReferenceMode: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html
