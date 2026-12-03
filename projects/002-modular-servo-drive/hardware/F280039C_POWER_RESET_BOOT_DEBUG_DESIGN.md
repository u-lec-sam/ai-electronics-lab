# F280039C PZ power, reset, boot and debug design basis — preliminary

Revision: 0.3-PRELIMINARY (2026-12-02). Source-backed capture specification; CTRL-01 power/reset/JTAG and signal nets are in native schematic, but KiCad CLI netlist/ERC/DRC and PCB placement remain pending.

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

C1–C11 are present in the native schematic: C1–C4 100 nF, C5 2.2 µF, C6–C9 3.3 µF candidates, C10 100 nF DNP reset-filter option, C11 4.7 µF VREF candidate. Capacitor ratings, dielectric, DC-bias loss, tolerance, ESR/ESL and source stability remain selection tasks. PCB placement and copper are not released.

## XRSn reset

- XRSn is PZ pin 2, input/open-drain output with internal pull-up.
- Pull-up: 2.2–10 kΩ to VDDIO; candidate 4.7 kΩ.
- Optional noise capacitor: ≤100 nF to VSS; candidate 10 nF subject to timing review.
- External reset driver must be open-drain.
- Do not use raw XRSn as reset for other ICs. SPRZ496E Rev. E warns VDDIO 2.45–3.0 V may produce multiple XRSn pulses. Use a separate supervisor/reset net for other devices; supervisor MPN TBD.

## Boot mode

F28003x supports zero-pin boot and programmable boot-mode-select pins configured through USER OTP. Preliminary hardware default: preserve zero-pin Flash boot, no hardwired boot strap switches. Do not select GPIO BMSP assignments or bootloader mode until recovery/update/security requirements are defined. JTAGLOCK and zero-pin Boot-to-Flash are production security choices; permanent JTAG lock can prevent ordinary debug/programming.

## JTAG / cJTAG — TI 20-pin emulation header

- Four-wire JTAG: TCK PZ60 (input), TMS PZ62 (I/O), TDI PZ63 (input), TDO PZ61 (output/tri-state). cJTAG uses TMS/TCK; GPIO35/TDI and GPIO37/TDO can be reused in cJTAG.
- Native schematic contains J201, a **schematic-only** 20-pin header symbol using TI SPRSP61C Rev. C Figure 6-26 pin numbers. Physical connector MPN, pitch, keying, footprint and PCB placement remain TBD; J201 and R3–R7 are excluded from PCB/BOM pending that contract.
- Header pin mapping: 1 TMS; 2 TRST (no external connection shown); 3 TDI; 4 TDIS→GND; 5 PD←3.3 V through 100 Ω; 6 KEY (no connection); 7 TDO; 8/10/12/16/20 GND; 9 RTCK tied to pin 11 TCK; 11 TCK; 13 EMU0 and 14 EMU1 each pulled up at the header through 4.7 kΩ; 15 RESET open-drain to MCU_XRSN; 17 EMU2, 18 EMU3 and 19 EMU4 grounded.
- R2 = 2.2 kΩ is the existing TMS pull-up; TI §6.12.6 permits 2.2–4.7 kΩ and says 2.2 kΩ is typical. R3 = 10 kΩ TDI pull-up; R4 = 10 kΩ TDO pull-up; R5 = 100 Ω PD series; R6/R7 = 4.7 kΩ EMU0/EMU1 header pull-ups. R3–R7 are AEL_ASSUMPTION candidate values, not yet PCB-populated.
- TI states TDI/TDO internal pull-ups are disabled by default; external pull-ups or enabling internal pull-ups is required to avoid floating when JTAG is selected. This schematic chooses external 10-kΩ candidates.
- F28003x does not support MCU EMU0/EMU1 signals; these are header-side pull-up pins only. TI says EMU2/3/4 are unused and should be grounded.
- Typical JTAG needs no buffers when target-to-header distance is <6 in (15.24 cm) and there are no other devices on the chain. Otherwise, buffer each signal. For typical 10-MHz probe operation, series resistors are not needed; if ~35-MHz emulation is required, TI recommends 22-Ω series resistors on each JTAG signal. Current schematic does not include these optional high-speed resistors.
- Header RESET is open-drain and is tied to XRSn so the debug probe can reset the board. TRST and KEY are left without external connections per Figure 6-26.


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

The native root schematic contains U1 power/ground/reset/boot nets, C1–C11 decoupling/reference candidates, R1 XRSn pull-up, R2 TMS pull-up, J201 TI Figure 6-26 20-pin JTAG schematic symbol and R3–R7 JTAG pull-up/PD resistors. The new J201/R3–R7 symbols are schematic-only (`on_board=no`) pending connector/footprint approval and are not yet in the PCB. Root CTRL-01 additionally exposes PWM/ADC/eQEP/MCAN candidate nets and two hierarchical child sheets CTRL-02/CTRL-03. Custom authoring-time coordinate audit verified 24/24 MCU signal-pin endpoints, 18/18 connected JTAG header pins, and 10/10 JTAG resistor pin endpoints; child-sheet interface audit verified 10/10 CTRL-02 and 4/4 CTRL-03 labels. These checks are not a KiCad-exported netlist. KiCad CLI netlist, ERC and DRC are pending exact-head CI. External supply source, AGND/GND tie strategy, reset supervisor MPN, boot recovery/security policy, connector physical contract and external signal circuits remain TBD. PCB remains placement-only and unrouted; no electrical validation is implied.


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


## 2026-12-02 native JTAG capture source note

TI SPRSP61C Rev. C §6.12.6 and Figures 6-25/6-26 define the JTAG/cJTAG electrical interface, header pin assignments, pull-ups, PD series connection, TCK/RTCK loopback and RESET open-drain behavior. See https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf (especially pp. 101–102). The schematic uses the 20-pin Figure 6-26 pin numbering. Connector MPN/footprint/pitch remains TBD; no physical connector is released. The MCU does not support EMU0/EMU1, although the standard header diagram shows these pins pulled up; they are therefore header-side pull-ups only.


## 2026-12-02 source-backed release-gate review — CTRL-01

This review closes the interpretation of the existing preliminary circuit, not the hardware release. No component or power-source MPN is approved where the external supply, package/derating evidence or operating contract is missing.

| Block | Current captured design | Review conclusion / remaining gate |
|---|---|---|
| VDDIO / VDDA | Pins 3/47/70/88 and 34 on +3V3_MCU | Shared 3.3-V rail is consistent with the TI design basis; upstream regulator MPN, tolerance, ramp, current budget and sequencing are still TBD. Do not treat this as an approved external supply contract. |
| Internal core VREG | VREGENZ pin 73 to GND; VDD pins 4/46/71/87 on +1V2_CORE | Internal regulator mode selected as the schematic candidate. Four 3.3-µF nominal capacitors total 13.2 µF nominal, but effective capacitance after DC bias, tolerance, temperature and ageing must be established before approval against TI's 10-µF minimum / 26.8-µF maximum guidance. No capacitor MPN/derating pass claimed. |
| Ground/reference | VSS pins 5/45/72/86 to GND; VSSA 33 and VREFLO 26/27 to AGND | Keep domains separate in schematic. Do not add an arbitrary AGND-GND tie. Final single-point/plane return strategy requires TI layout guidance and current-return analysis. |
| XRSn | Pin 2; R1 4.7-kΩ pull-up; C10 100-nF DNP option | Open-drain reset behavior retained. C10 remains DNP pending reset timing and power-ramp analysis. External supervisor/reset distribution MPN and supply source remain TBD; do not fan raw XRSn out to other ICs. |
| Boot/security | Zero-pin Flash boot preliminary default | No strap bank. USER OTP BMSP/boot table, recovery/update path and JTAGLOCK lifecycle remain intentionally unprogrammed/unselected. No irreversible security setting. |
| VREF | Pins 24/25 VREFHI; 26/27 VREFLO; C11 candidate | ADC reference mode (internal 2.5-V, internal 3.3-V range, or external) is not selected. C11 4.7-µF nominal candidate must prove effective capacitance ≥ TI minimum under bias/temp/tolerance. Do not drive VREFHI from a guessed rail. |
| JTAG | TI SPRSP61C Rev.C Fig.6-26 20-pin mapping; J201/R3–R7 schematic-only | Header electrical mapping captured; connector MPN/pitch/keying/footprint and external debug probe target-reference contract remain TBD. R3–R7 values are candidates only and excluded from PCB/BOM. |

### SysConfig/pinmux evidence status

The pinned target is TMS320F280039C / F28003x 100PZ with C2000Ware 26.02.00.00.LTS. The repository recursive tree contains no `.syscfg` project, C2000Ware install tree or generated `pin_map.h`; the prior TI installer/export flow required approval/login. Therefore exact SysConfig-generated pin mux is NOT VERIFIED. Datasheet-derived candidates remain design intent only; GPIO10–13 remain `AEL_ASSUMPTION` and must not be treated as approved functions. Do not claim a SysConfig export or target build.

### Closure evidence required

1. Exact C2000Ware 26.02 LTS and SysConfig version/build, actual selected 100PZ device/package, committed `.syscfg` and generated source, then compare generated GPIO mux constants against SPRSP61C Rev.C and the board allocation.
2. Supplier-backed effective capacitance and regulator sequencing/source data for VDDIO/VDDA/VDD.
3. Reset supervisor electrical/timing analysis and USER OTP boot/recovery/security decision.
4. Selected ADC reference mode and effective C11 evidence.
5. Approved analog/digital return strategy; no arbitrary net tie.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive or HIL.


## 2026-12-02 — JTAG netlist discrepancy requiring schematic correction

The KiCad netlist job on stale SHA `644e1490...` reported the following actual nets where the design contract expects distinct JTAG nets:

- U1.61 (GPIO37/TDO) and U1.63 (GPIO35/TDI) appeared on `+3V3_MCU`, not `JTAG_TDO_MCU` / `JTAG_TDI_MCU`.
- J201 pins 3, 5, 7 and 13 appeared on `+3V3_MCU`, not TDI, PD, TDO and EMU0 respectively.
- R3/R4/R5 pin pairs appeared on `+3V3_MCU` at both ends in the exported netlist, whereas the intended pull-up/series topology requires one side on +3V3 and the other on its named JTAG signal. R6/R7 signal-side pins were reported as JTAG_EMU0/EMU1.
- U1 TMS/TCK, J201 TMS/TCK/EMU1/XRSn/GND nets were separately visible.

The source schematic contains labels for these signal nets, so the discrepancy is not resolved by label-count auditing. The exact cause (overlapping wires, labels, pin-endpoint geometry or symbol pin mapping) must be isolated from the next uploaded KiCad netlist XML artifact before changing the CAD. Do not accept the observed +3V3 mapping as the expected design.

Expected CTRL-01 contract: U1.61=TDO, U1.63=TDI; J201.3=TDI, J201.5=PD, J201.7=TDO, J201.13=EMU0; R3/R4/R5/R6/R7 each have +3V3 on one side and their respective named JTAG signal on the other. Header pins 2 and 6 remain NC. No physical JTAG connector MPN/footprint is approved.

**Status:** unresolved netlist discrepancy; no KiCad/ERC/DRC pass. NO STACK / NO POWER.


## 2026-12-02 GPIO10–GPIO13 datasheet mux audit

TI SPRSP61C Rev.C Figure 5-1 and §5.2 Table 5-1 confirm the 100-PZ package pins and relevant mux alternatives. GPIO10=PZ93 (ePWM6_A mux1, eQEP1_A mux5); GPIO11=PZ52 (ePWM6_B mux1, eQEP1_B mux5); GPIO12=PZ51 (ePWM7_A mux1, MCAN_RX mux3); GPIO13=PZ50 (ePWM7_B mux1, MCAN_TX mux3). GPIO function is available at mux positions 0/4/8/12. The current candidate mapping is GPIO10=GATE_EN_MCU, GPIO11=GATE_FAULT_B_MCU, GPIO12=GATE_FAULT_A_MCU, GPIO13=TRIP_LATCH_CLEAR_MCU, all proposed at GPIO mux0. These board assignments remain AEL_ASSUMPTION until exact TMS320F280039C / 100PZ SysConfig output is generated and compared. See `F280039C_GPIO10_13_PINMUX_AUDIT.md`.


## 2026-12-02 JTAG and native netlist closure

KiCad 9.0.8 XML netlist export on SHA 81d8bbd88b8a1f1bc72ea9468dad4e922ee4092e passed 192/192 connected symbol pins after correcting overlapping JTAG pull-up wire stubs. PCB pad-net validation on SHA f75463ad1e722dded31d0dfcbd2ac3733ba9f5b1 passed 70/70 placed pads across 14 footprints. Later duplicate-label and library cleanups require exact-head rerun; no result transfers to a later SHA.


## 2026-12-02 reset-supervisor candidate review

A conditional TPS3808G33DBVR candidate was reviewed against TI datasheet SBVS050N Rev.N (Aug 2026). It is not selected: the 3.07V nominal threshold has ±1.5% max accuracy (3.024–3.116V), and fixed-version hysteresis is 1% typ / 2.5% max. The conservative maximum release threshold can approach 3.193V. A 3.3V rail with ±5% tolerance (3.135V minimum) would not guarantee release; a tighter rail specification (for example ±2%, min 3.234V) and ripple budget must be established first. If this candidate is selected, RESET is open-drain and its specified pull-up range is 10k–200k; R1=4.7k must change to 10k, which also meets the F280039C XRSn 2.2k–10k range. CT open gives 12–28ms (20ms typ); keep C10 DNP unless timing is reworked. Full pinout and calculations are in F280039C_RESET_SUPERVISOR_CANDIDATE_REVIEW.md.

## 13. Exact 100PZ pin-mux source review and SysConfig gate — 2026-12-03

### Datasheet-confirmed package pins and available muxes

TI SPRSP61C Rev. C Table 5-1 identifies the following exact 100PZ package pins and available mux functions. The package pin numbers and mux choices below are source facts; they do **not** authorize allocating these signals to AEL-002.

| GPIO | 100PZ package pin | Datasheet mux options relevant to this design | Current AEL-002 allocation |
|---|---:|---|---|
| GPIO10 | 93 | GPIO mode mux 0/4/8/12; EPWM6_A mux 1; EQEP1_A mux 5; ADCSOCB0 mux 3; other functions per Table 5-1 | **AEL_ASSUMPTION** — unassigned pending SysConfig |
| GPIO11 | 52 | GPIO mode mux 0/4/8/12; EPWM6_B mux 1; EQEP1_B mux 5; OUTPUTXBAR7 mux 3; other functions per Table 5-1 | **AEL_ASSUMPTION** — unassigned pending SysConfig |
| GPIO12 | 51 | GPIO mode mux 0/4/8/12; EPWM7_A mux 1; MCAN_RX mux 3; EQEP1_STROBE mux 5; other functions per Table 5-1 | **AEL_ASSUMPTION** — unassigned pending SysConfig |
| GPIO13 | 50 | GPIO mode mux 0/4/8/12; EPWM7_B mux 1; MCAN_TX mux 3; EQEP1_INDEX mux 5; other functions per Table 5-1 | **AEL_ASSUMPTION** — unassigned pending SysConfig |

These four package-pin identities and alternate functions are verified against TI SPRSP61C Rev. C Table 5-1 (GPIO10–GPIO13 groups, pp. 24–25). The project has **not** selected any of these mux functions. In particular, do not silently consume GPIO10/11 as EPWM6 or eQEP1, nor GPIO12/13 as EPWM7 or MCAN, because that would affect resource conflicts and connector contracts.

### Toolchain / generated-artifact status

- TI's current C2000Ware listing is **26.02.00.00.LTS**, released 2026-09-30. Its release notes list F28003x device support/DriverLib 26.02.00.00 and call out updated SysConfig example v2CliArgs, including selection of exact orderable part/package through Device View.
- TI SysConfig 1.28.1 (build 4785, release notes dated 2026-08-25) supports selecting the exact device, part and package for low-level PinMux use. TI's C2000 Software Guide states that C2000 SysConfig generates board.c, board.h and Pinmux.csv, and exposes package-specific pin visualization and conflict detection.
- The C2000Ware 26.02 installer is listed as a 327 MB download requiring TI export approval. It has not been downloaded/installed in this workflow; no exact-device .syscfg, generated board.c/.h, or Pinmux.csv exists in this checkpoint. Therefore the SysConfig gate remains **NOT VERIFIED**, despite the datasheet-level package-pin/mux source review above.
- Required next evidence: exact selected part TMS320F280039C and package 100PZ in SysConfig Device View; generated .syscfg, board.c, board.h, Pinmux.csv; a machine-checkable comparison against the 100-row package CSV and current PWM/eQEP/MCAN assignments; no pinmux conflicts; then exact-head CI.

### CTRL-01 power/reset/boot status boundary

The existing CTRL-01 schematic and this design basis remain preliminary. Source-backed pin identity and TI electrical recommendations are not the same as final implementation approval. Outstanding items remain: external regulated 3.3-V source contract and rail sequencing; capacitor MPN/tolerance/DC-bias derating and placement; VREFHI/VREFLO mode; AGND/VSSA return and GND tie; external reset-supervisor MPN and XRSn interaction; USER OTP boot-mode-select/recovery/security policy; JTAG connector physical contract; exact SysConfig and target firmware generation. No physical assembly or power application is authorized. **NO STACK / NO POWER**.

### Primary references

- TI, TMS320F28003x Real-Time Microcontrollers, SPRSP61C Rev. C, Table 5-1, GPIO10–GPIO13, pp. 24–25: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, C2000Ware 26.02.00.00.LTS Release Notes: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html
- TI, SysConfig 1.28.1 Release Notes: https://software-dl.ti.com/ccs/esd/sysconfig/docs/release_notes.html
- TI, C2000 Software Guide, SysConfig project outputs and package PinMux workflow: https://software-dl.ti.com/C2000/docs/software_guide/_static/pdf/C2000_Software_Guide.pdf




## Exact-head CI and KiCad report interpretation — 2026-12-03

At source SHA 8114b0e541f8f9fd94e0a4f7e75bcc9d6730449, Push #1784 (47008394429) and PR #1786 (47008398639) both completed successfully. The KiCad job artifact contains:
- Exported hierarchical netlist from KiCad 9.0.8.
- ERC: 191 messages total — 13 errors and 178 warnings.
- DRC: 1 footprint-library mismatch warning (C11 local override), 40 unconnected pads, 0 footprint errors.

Interpretation: KiCad CLI export and the repository's preliminary-stage validators passed. The PCB is intentionally not yet routed; 40 unconnected pads and ERC errors remain open work. Do not describe this as clean ERC/DRC, electrically complete, or fabrication-ready. This remains documentation/placement-stage only. NO STACK / NO POWER.

Exact F280039C 100PZ SysConfig generation remains NOT VERIFIED: no exact-device .syscfg or generated board.c/.h/Pinmux.csv artifacts are present. GPIO10–GPIO13 remain AEL_ASSUMPTION and unallocated.



## SysConfig toolchain correction — 2026-12-03

A new TI source review removes the assumption that C2000Ware 26.02 must be installed just to perform PinMux:
- TI's standalone SysConfig is publicly listed at version 1.29.1.4896, released 2026-11-24; the Linux installer is 169672 KB and is not marked as requiring export approval.
- TI explicitly states standalone SysConfig can be used independently for PinMux configuration. C2000 SysConfig's PinMux view supports package visualization and conflict detection.
- TI's F2800x Hardware Design Guide shows the SysConfig Device/Part selection F28003x / F28003x_100PZ, and the F28003x datasheet describes standalone or cloud SysConfig.
- C2000Ware 26.02.00.00.LTS is separately listed as export-approval-gated; it may be required for the full C2000Ware SDK / driver generation workflow, but should not be treated as a prerequisite for standalone PinMux without confirming the specific tool package dependencies.
- This identifies a lower-friction next route: test the standalone SysConfig 1.29.1 package/device data for F28003x_100PZ. No installer was run and no generated .syscfg, board.c/.h or Pinmux.csv is present yet. Exact pinmux remains NOT VERIFIED.
- References: https://www.ti.com/tool/download/SYSCONFIG ; https://software-dl.ti.com/C2000/docs/software_guide/c2000_sysconfig.html ; https://www.ti.com/lit/an/spracz9a/spracz9a.pdf ; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf


## 2026-12-03 reset and package-allocation verification update

The exact 100PZ CSV is now guarded by `scripts/validate_f280039c_100pz_pinmap.py`, invoked from the scaffold CI. It checks all 100 unique contiguous package rows and every current allocation used by CTRL-01: power/reference, XRSn/VREGENZ, JTAG, ePWM1–3, ADCINA0/ADCINB0/ADCINC0/ADCINA1/ADCINA2, eQEP1 A/B/INDEX and MCAN TX/RX. GPIO10–13 are explicitly asserted to retain `AEL_ASSUMPTION`. This is a package-CSV integrity/allocation check, **not** a substitute for SysConfig-generated validation or a complete independent re-transcription of all 100 TI datasheet pin names.

Reset-supervisor source comparison is in `F280039C_RESET_SUPERVISOR_CANDIDATE_REVIEW.md`. TPS389033DSET is the preferred conditional candidate over TPS3808G33DBVR and TLV803E 3.08-V variants because its worst-case falling threshold is 3.1383 V (>3.10-V review boundary) and worst-case rising threshold is 3.22089 V. It only fits with a proposed 3.3-V rail all-inclusive ±1% window (3.267–3.333 V); this rail guarantee is not yet provided by a selected upstream source. R1 remains 4.7 kΩ and C10 remains DNP; if TPS389033DSET is approved, use 10 kΩ (intersection of MCU 2.2–10-kΩ and supervisor 10-kΩ minimum pull-up ranges). No supervisor MPN is selected and no schematic change is authorized by this study.


## 2026-12-03 package mux source correction

The GPIO mux table reference is SPRSP61C Rev.C §5.4.1 / Table 5-6 (not Table 5-1). The selected CTRL-01 candidate assignments are now explicitly recorded in the package CSV and checked by the scaffold validator: GPIO0–5 mux1 = ePWM1A/B, ePWM2A/B, ePWM3A/B; GPIO6/7/9 mux5 = eQEP1 A/B/INDEX; GPIO60/61 mux3 = MCAN_TX/RX. The corresponding 100PZ pins are 79/78/77/76/75/89, 97/84/90, and 44/91. GPIO10–13 mux0 facts and alternate functions are also captured in Table 5-6 notes, but their board use remains AEL_ASSUMPTION pending project-specific SysConfig generation.
