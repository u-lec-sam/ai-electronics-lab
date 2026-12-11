# AEL-002 저전압 제어 보드 예비 설계

**상태:** CTRL-01/02/03 네이티브 후보 회로 캡처 + placement-only PCB / Preliminary (미출시)  
**주 MCU 후보:** TI TMS320F280039C, PZ 100-pin LQFP  
**전원 경계:** 외부에서 공급되는 규정된 저전압 3.3-V 제어 레일만 다룸. AC 주전원/DC-link와 물리적으로 분리.  
**안전:** **NO STACK / NO POWER**. 이 문서는 제작·전원 인가 지시가 아니다.

## 1. MCU 후보 선정 근거

TI TMS320F280039C는 120-MHz C28x CPU, 120-MHz CLA, FPU/TMU, 16 ePWM 채널, 3개의 12-bit 4-MSPS ADC, 2 eQEP, 4 CMPSS, 2 CAN 계열 인터페이스(DCAN + MCAN/CAN FD), 8 SDFM 채널을 제공한다. PMSM FOC와 fast trip 경로를 구성하기에 적합한 후보지만, AEL-002 최종 MCU로 승인된 것은 아니다.

이번 예비 회로 캡처 후보는 **TMS320F280039CPZ (PZ 100-pin LQFP, nominal package 16 × 16 mm / body 14 × 14 mm)**로 한정해 핀 매핑과 회로 검토를 진행한다. 실제 주문 코드·가용성·온도 등급·패키지 suffix는 BOM 작성 시 TI orderable table로 다시 확인한다. PZ가 아닌 PN/PM 패키지로 바뀌면 핀 수와 신호 가용성이 달라지므로 회로/PCB 변경 관리 대상이다.

## 2. 제어 보드 경계와 신호 도메인

```mermaid
flowchart TB
  SUP["외부 규정 3.3 V 저전압 공급"] --> PWR["전원 입력 보호·필터·분배"]
  PWR --> MCU["TMS320F280039C PZ"]
  MCU --> PWM["6 PWM + fault/enable"]
  MCU <-- ADC["3상 전류·DC bus·온도 ADC"]
  MCU <-- ENC["차동 A/B/Z 엔코더 수신부"]
  MCU <--> CAN["CAN FD 물리계층"]
  MCU <--> DBG["JTAG/cJTAG 디버그"]
  MCU <--> SVC["절연 서비스 인터페이스(외부 모듈)"]
  PWM --> PWRIF["전력 보드 인터페이스 커넥터"]
  ADC --> PWRIF
  ENC --> MOTOR["모터 엔코더"]
  CAN <--> HOST["상위 제어기"]
  DBG <--> TOOL["디버그 도구"]
```

**핵심 설계 규칙:** 제어 보드의 3.3-V ground와 전력 보드의 HV reference는 자동으로 공통이라고 가정하지 않는다. PWM/ADC/FAULT/ENABLE 및 통신 경계는 절연 여부, working voltage, CMTI, creepage/clearance, return path를 확정한 뒤 커넥터 핀 배열을 정의한다. 전력단 커넥터의 핀 번호는 이 문서에서 부여하지 않는다.

## 3. 전원 트리 초안

| 레일 | 출처 | MCU 연결 | 회로 캡처 요구 |
|---|---|---|---|
| 3V3_DIG | 외부 규정 저전압 전원 모듈(별도 설계) | VDDIO 및 GPIO 도메인 | 입력 역극성/과전류/ESD·필터·측정점·bulk/고주파 decoupling |
| 3V3_A | 3V3_DIG에서 필요 시 ferrite/π filter | VDDA, VREFHI 관련 analog domain | TI가 허용하는 rail ganging을 우선; 별도 필터는 noise evidence가 있을 때만 |
| 1V2_CORE | MCU internal VREG | VDD pins | VREGENZ low로 내부 VREG 사용; VDD decoupling은 데이터시트 조건 준수 |
| GND | 저전압 제어 보드 reference | VSS/VSSA | AGND/DGND 분할을 무조건 만들지 말고 datasheet layout/return-current 요구에 따름 |

TI SPRSP61C Rev. C §6.12.1.2.4에 따르면 내부 VREG는 VDDIO에서 1.2 V를 생성해 VDD를 공급한다. VREGENZ를 low로 두면 내부 VREG를 사용한다. 이 모드에서도 VDD 디커플링은 필요하다. §6.12.1.4는 3.3-V VDDIO와 VDDA의 공급 레일을 함께 묶는 구성을 권고하고, §6.12.1.5는 VDDIO pin당 최소 0.1 μF, VDDA pin당 최소 2.2 μF, 내부 VREG 모드 VDD total 10 μF minimum을 제시한다. 정확한 핀별 커패시터 배치와 DC bias/temperature derating은 PCB 캡처 전 다시 계산한다.

전원 입력 모듈을 24 VDC나 AC에 직접 연결하지 않는다. 이번 제어 보드의 3.3-V 입력은 별도의 규정된 저전압 공급 장치가 제공한다는 인터페이스 가정이다. 입력 전원 모듈은 아직 AEL-002 설계 대상에서 분리되어 있다.

## 4. MCU 회로도 시트 계획

| 시트 | 포함 회로 | 반드시 포함할 내용 | 현재 상태 |
|---|---|---|---|
| 01_POWER_RESET | 3V3 input, decoupling, XRSn, VREGENZ | 모든 VDDIO/VDDA/VDD/VSS/VSSA 핀, reset pull-up, ≤100 nF reset filter, power ramp | 설계 요구 조사 |
| 02_MCU_CORE | F280039C PZ 100-pin | exact symbol pin-number mapping, boot straps, unused pin treatment, JTAG/cJTAG | pin-by-pin capture 전 |
| 03_PWM_FAULT | 6 complementary PWM, nFAULT, gate-enable | reset/boot default inhibit, hardware pull state, independent external trip return | interface contract TBD |
| 04_ANALOG | IA/IB/IC, VBUS, temperature | ADC range, input RC, anti-alias, clamp, source impedance, sample aperture | sensor/gain TBD |
| 05_ENCODER | A/B/Z differential receiver | RS-422 receiver candidate, termination/bias, cable ESD, voltage range | encoder TBD |
| 06_COMMS_DEBUG | CAN FD, JTAG/cJTAG, service | transceiver isolation, termination, connector mapping, debug access | interface TBD |

## 5. 회로 블록별 후보와 선정 보류

| 블록 | 후보/방향 | 선정 근거 | 선정 전 확인 |
|---|---|---|---|
| MCU | TMS320F280039C PZ | TI SPRSP61C Rev. C, FOC peripherals | orderable code, pin map, silicon errata, SDK release support |
| 3.3-V supply | externally regulated 3.3 V input | control domain separated from hazardous power | total rail current, tolerance, ramp rate, source isolation |
| Reset | TI datasheet recommended pull-up 2.2–10 kΩ; reset capacitor ≤100 nF | SPRSP61C §6.12.2.2.3 | actual supervisor/open-drain load and reset timing |
| Decoupling | VDDIO ≥0.1 μF per pin; VDDA ≥2.2 μF per pin; VDD total ≥10 μF in internal VREG mode | SPRSP61C §6.12.1.5 | capacitor DC-bias derating, placement, loop inductance |
| Encoder receiver | RS-422 differential receiver candidate | differential cable interface | encoder supply/output level, common-mode, max frequency, isolation |
| CAN FD | 3.3-V CAN FD transceiver candidate | MCU MCAN/CAN FD peripheral | bus topology, bitrate, common-mode, isolation, termination |
| Service/debug | JTAG/cJTAG header + isolated service adapter off-board | avoids assuming USB/PC ground is safe | exact TI debug header pinout, isolation boundary, cable |
| Hardware trip | external fault input to ePWM Trip Zone + separate gate-driver disable | software-independent inhibit path | exact gate driver, fault polarity, pulse width, latch/re-arm |

이 표의 후보는 BOM 승인이 아니다. 특히 encoder receiver/CAN transceiver는 실제 motor/host electrical specification이 정해지기 전 주문 코드를 확정하지 않는다.

## 6. 초기 MCU 핀 그룹 계획 (핀 번호 미할당)

| 기능 | 필요한 MCU 자원 | 계획 신호 수 | 핀 번호 |
|---|---|---:|---|
| 3상 상보 PWM | ePWM outputs | 6 | TBD |
| 하드웨어 Trip/Enable | ePWM Trip Zone/XBAR/GPIO | 2–4 | TBD |
| 3상 전류 | ADC | 3 | TBD |
| DC bus / temperature | ADC | 2–4 | TBD |
| 증분 엔코더 | eQEP | A/B/Z 3 | TBD |
| CAN FD | MCAN TX/RX | 2 | TBD |
| JTAG/cJTAG | debug pins | TI standard set | TBD |
| fault/ready/status | GPIO | 4–8 | TBD |

**중요:** 위 기능 그룹은 pinmux assignment가 아니다. F280039C PZ의 package pin diagram, pin attributes, pin mux, boot mode, JTAG, analog channel mapping, LaunchPad/SDK resource conflicts 및 silicon errata를 하나씩 대조한 뒤 실제 pin number를 기입한다.

## 6.1 F280039C PZ 100-pin 예비 핀 할당

전체 100-pin package map은 [TMS320F280039C_PZ_100PIN_PINMAP.csv](TMS320F280039C_PZ_100PIN_PINMAP.csv)에 별도 추적한다.

TI SPRSP61C Rev. C §5.1 Figure 5-1의 100-pin PZ package diagram과 §5.2 Table 5-1의 mux table을 대조한 **회로 설계용 후보 핀 할당**이다. 이 표는 datasheet pin assignment와 GPIO mux position을 근거로 한 설계 제안이며, SDK SysConfig/HAL, silicon errata, analog acquisition timing 및 실제 board routing과의 교차 검토 전에는 승인된 PCB netlist가 아니다.

| 기능 | TI GPIO / peripheral | PZ package pin | Mux / analog function | 설계 사용 |
|---|---|---:|---|---|
| PWM U-H/L | GPIO0 / GPIO1 | 79 / 78 | ePWM1A / ePWM1B, mux 1 | 상보 PWM 1쌍 |
| PWM V-H/L | GPIO2 / GPIO3 | 77 / 76 | ePWM2A / ePWM2B, mux 1 | 상보 PWM 1쌍 |
| PWM W-H/L | GPIO4 / GPIO5 | 75 / 89 | ePWM3A / ePWM3B, mux 1 | 상보 PWM 1쌍 |
| Phase current U | ADCINA0 | 23 | A0 | 3상 전류 ADC |
| Phase current V | ADCINB0 | 41 | B0 | 3상 전류 ADC |
| Phase current W | ADCINC0 | 20 | C0 | 3상 전류 ADC |
| DC bus voltage | ADCINA1 | 22 | A1 | DC bus ADC |
| Temperature | ADCINA2 | 17 | A2 | power-stage temperature ADC |
| Encoder A | GPIO6 | 97 | eQEP1_A, mux 5 | differential receiver output |
| Encoder B | GPIO7 | 84 | eQEP1_B, mux 5 | differential receiver output |
| Encoder index Z | GPIO9 | 90 | eQEP1_INDEX, mux 5 | index input |
| CAN FD TX | GPIO60 | 44 | MCAN_TX, mux 3 | transceiver TXD |
| CAN FD RX | GPIO61 | 91 | MCAN_RX, mux 3 | transceiver RXD |
| JTAG TCK | TCK | 60 | dedicated JTAG | debug |
| JTAG TMS | TMS | 62 | dedicated JTAG | debug |
| JTAG TDI | GPIO35/TDI | 63 | dedicated JTAG | debug |
| JTAG TDO | GPIO37/TDO | 61 | dedicated JTAG | debug |
| Reset | XRSn | 2 | reset | reset supervisor/open-drain net |
| Internal VREG enable | VREGENZ | 73 | tie low for internal VREG | 1.2-V internal core regulator |

### 전원·아날로그 reference 핀 목록 (PZ 100-pin)

- VDDIO: pins 3, 47, 70, 88
- VDD: pins 4, 46, 71, 87
- VSS: pins 5, 45, 72, 86
- VDDA: pin 34
- VSSA: pin 33
- VREFHI: pins 24, 25
- VREFLO: pins 26, 27
- VREGENZ: pin 73
- XRSn: pin 2

각 power pin은 symbol/footprint에 빠짐없이 포함하고, VDDIO/VDDA/VSS/VSSA의 tie/return arrangement는 TI hardware design guide와 datasheet layout recommendation에 맞춰 검토한다. VREFHI/VREFLO decoupling and reference configuration must follow the selected ADC reference mode.

### Pin conflict / implementation notes

- ePWM1–3, MCAN FD (GPIO60/61), eQEP1 (GPIO6/7/9)은 위 배치에서 서로 다른 GPIO를 사용하므로 초기 peripheral collision을 피한다.
- eQEP1은 GPIO6/7/9, MCAN은 GPIO60/61로 배정한다. GPIO50/51은 MCAN alternate mux와 eQEP1 A/B가 중첩되므로 두 기능을 동시에 사용할 수 없다. SDK SysConfig generated pinmux 및 exact firmware project가 동일한지 별도 확인한다.
- ADCINA0/ADCINB0/ADCINC0의 동시 sample timing, SOC trigger source, acquisition window, source impedance, analog RC, ADC calibration 및 PWM quiet window는 Chapter 10/15 계약과 연결해 별도 계산한다.
- GPIO5 package pin 89, GPIO6 package pin 97, GPIO7 package pin 84 등은 package diagram과 pin attributes를 함께 확인한다. 숫자만 같은 다른 보드 헤더 핀과 혼동하지 않는다.
- 위 pin map을 기준으로 custom KiCad symbol을 만들 때 100개 pin number와 pin name, power pin, hidden/visible pin, electrical type을 1:1 감사한다. pin map이 바뀌면 schematic/PCB/firmware interface version을 함께 올린다.

## 7. Native KiCad 캡처 이후의 릴리스 검증 게이트

현재 native schematic과 placement-only PCB capture는 존재한다. 아래 표는 완료된 캡처 작업과 제조 가능한 설계로 승격하기 전에 남은 검증을 구분한다.

| Gate | 상태 | 근거 / 남은 일 |
|---|---|---|
| 100-pin PZ symbol 생성 및 pin number/name 구성 | **완료** | Native symbol `AEL_MCU:TMS320F280039C_PZ`에 100개 핀 정의 |
| SPRSP61C Rev. C pin attributes / electrical type 감사 | **완료** | 100-row `F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv`; GPIO와 alternate mux type 구분 |
| Schematic pin-to-net / PCB pad-net mapping | **CI 검증** | PR #3 HEAD 79537a6cdec6a148a1f7e6bb89f12ad37603d3d4, KiCad 9.0.8: 전체 계층 260 pin-to-net / 59 components; 70 schematic-to-PCB pad-net mappings / 14 footprints |
| ERC / DRC geometry | **CI 검증 — 열린 항목 존재** | 같은 exact-head: ERC 8 errors / 130 warnings (24 dangling labels, 103 off-grid); placement DRC 0 violations / 40 unconnected pads / 0 footprint errors; C11 refresh inconclusive |
| Exact PZ land pattern | **미완료** | [PZ package audit](../hardware/F280039C_PZ_PACKAGE_FOOTPRINT_AUDIT.md); package envelope only, U1 footprint remains provisional |
| VDDIO/VDD/VDDA/VSSA/VREFHI/VREFLO and VREGENZ review | **진행 중** | Current local decoupling/reset capture exists; reference pin configuration, return strategy and complete source-backed power review remain open |
| XRSn / reset / boot / JTAG final contract | **진행 중** | Preliminary reset pull-up and optional DNP filter/JTAG TMS pull-up captured; supervisor, boot-state and header contracts require final review |
| External PWM/fault, ADC/sensor, eQEP/encoder, MCAN interfaces | **후보 회로 캡처 / 계약 미완료** | CTRL-02/03 native hierarchical sheets are linked; external voltage levels, fault sources, power domains, protection, isolation, connectors and exact footprints remain TBD |
| PCB routing, BOM and manufacturing release | **미완료** | No copper routing; placement-only CAD checkpoint |
| C2000Ware/SysConfig exact-device export and target firmware build | **미완료** | No generated exact-device configuration or target build claimed |

이 상태를 “회로도/PCB 완성” 또는 제조 승인으로 부르지 않는다. 다음 개발은 남은 gate를 source-backed evidence로 닫되, 외부 전압·커넥터·절연·부품값을 임의로 확정하지 않는 것이다. **NO STACK / NO POWER**.

## 8. 검토 근거

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, 2023-12: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
  - §5.1 package pin diagrams; §5.2 pin attributes; §5.4 pin mux; §6.12.1 power; §6.12.2 reset.
- TI TMS320F280039C product page and package options: https://www.ti.com/product/TMS320F280039C
- TI, *UCC21520, UCC21520A 4A, 6A, 5.7kVRMS Isolated Dual-Channel Gate Drivers*, SLUSCJ9F Rev. F: https://www.ti.com/lit/ds/symlink/ucc21520.pdf

**검증 경계(역사적 문구 정정):** 이후 CTRL-01/02/03 네이티브 KiCad 회로도 및 placement-only PCB 캡처가 추가되었고, exact-head CI에서 netlist/ERC/DRC가 실행되었다. 단, target firmware build, hardware measurement, stack, power-up, motor test, HIL은 수행하지 않았다. **NO STACK / NO POWER**.


## 9. SPRSP61C per-pin electrical type and mux audit — 2026-11-30

See ../hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv (100 rows). GPIO pins are I/O in GPIO mode; alternate peripheral functions can be input, output or open-drain and must be checked against selected mux. XRSn is I/OD, VREGENZ input, TCK input, TMS I/O, TDI input and TDO output/tri-state. Power pins are supply/ground, not ordinary digital inputs.

**Corrected mux allocation**

| Function | GPIO | PZ pin | Mux |
|---|---:|---:|---:|
| ePWM1 A/B | 0/1 | 79/78 | 1 |
| ePWM2 A/B | 2/3 | 77/76 | 1 |
| ePWM3 A/B | 4/5 | 75/89 | 1 |
| eQEP1 A/B/INDEX | 6/7/9 | 97/84/90 | 5 |
| MCAN TX/RX | 60/61 | 44/91 | 3 |

GPIO50/51 at PZ9/10 are valid MCAN TX/RX mux 5 but also eQEP1_A/B mux 1; do not allocate both functions simultaneously. The earlier GPIO20/21/23 eQEP candidate is withdrawn.

## 10. Power/reset/boot/debug design basis

- VDDIO pins 3/47/70/88: 3.3 V, TI typical 0.1 µF per pin.
- VDDA pin 34: 3.3 V, TI typical 2.2 µF per pin; TI recommends tying 3.3-V VDDIO and VDDA rails to one source unless filtering is justified.
- VDD pins 4/46/71/87: internal VREG 1.2 V when VREGENZ pin 73 is low. TI internal-VREG VDD capacitance: 10 µF typical, 26.8 µF maximum. Proposed 4 × 3.3 µF is only a candidate pending derating.
- VSS pins 5/45/72/86; VSSA pin 33; VREFHI 24/25; VREFLO 26/27. Analog return and reference topology must be resolved in layout and reference-mode design.
- XRSn pin 2: pull-up 2.2–10 kΩ, optional capacitor ≤100 nF, external reset must be open-drain. SPRZ496E Rev. E warns raw XRSn can pulse when VDDIO is 2.45–3.0 V; do not use it directly to reset other ICs.
- TI confirms four-wire JTAG and two-wire cJTAG (TMS/TCK); TDI/TDO can be reused as GPIO in cJTAG. TMS external 2.2 kΩ pull-up recommended.
- Preserve zero-pin Flash boot until USER OTP BMSP/boot table, recovery/update policy and JTAGLOCK lifecycle are defined.

Detailed candidate netlist and TBD component selections: ../hardware/F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md.

## 11. Silicon errata / software review

TI SPRZ496E Rev. E (revised August 2026), silicon revision 0: BOR/XRSn 2.45–3.0 V multiple pulses; CMPSS/AGPIO/ADC interaction; ePWM trip/blanking edge cases; eQEP index/direction counter reset; MCAN same-ID Tx order inversion; ADC interrupt/fractional-divider/DMA advisories. Check actual REVID and apply documented firmware workarounds. C2000Ware DriverLib and SysConfig generated pin mapping still need to be checked against the selected mux; this repository has not generated SysConfig output or run a firmware target build.

## 12. Native CAD scope

Historical 2026-11-30 CAD snapshot: CTRL-01-only capture and 13 footprints. Current 2026-12-07 root schematic integrates CTRL-01/02/03 as three hierarchical sheets; exact KiCad 9.0.8 netlist on SHA `0868e6c6925c75f64c3e145b5d6628b937a6c92a` lists 59 components and 141 nets. Candidate ERC baseline is 8 errors / 130 warnings; pre-C11-correction DRC baseline is 1 C11 library mismatch / 40 unconnected pads / 0 footprint errors. The C11 +90° pad-angle-only tracked change is now applied; post-change exact-head KiCad verification remains pending. The PZ footprint is provisional, external contracts remain incomplete, PCB has no copper, and this is not a routed or released board. **NO STACK / NO POWER**.


## 2026-12-07 CAD implementation status correction

The previous §12 snapshot is historical. The current native KiCad root schematic now integrates three sheets (CTRL-01, CTRL-02 PWM/TRIP, CTRL-03 current/VBUS AFE). KiCad 9.0.8 netlist from exact candidate SHA `0868e6c6925c75f64c3e145b5d6628b937a6c92a` contains 59 components and 141 nets. CTRL-02/03 are functional candidate captures; selected part suffixes, power/return domains, external signal contracts, connectors and footprints are not released. Their candidate symbols/components are not evidence of approved BOM or production design.

The exact-head KiCad 9.0.8 evidence at the last fully verified code-bearing baseline reports ERC 8 errors / 130 warnings and placement DRC 0 violations / 40 expected unconnected pads / 0 footprint errors. C11 library-refresh parity remains **inconclusive**: a disposable-copy refresh changes the mismatch marker 0→1, DRC-mode FootprintNeedsUpdate is false, but the detailed reporter API is unavailable. The original PCB and library SHA-256 values remain unchanged. No tracked +90° C11 pad-angle or other C11 CAD change is claimed by this diagnostic. PCB remains placement-only with no copper, no approved stack-up, and provisional PZ package land pattern. **NO STACK / NO POWER**.



## 2026-12-07 — native capture scope and validation correction

The earlier historical CTRL-01-only snapshot is superseded for schematic capture scope: the current root KiCad project hierarchically links CTRL-01, CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE. KiCad 9.0.8 netlist evidence on SHA `0868e6c6925c75f64c3e145b5d6628b937a6c92a` reports 3 sheets, 59 components and 141 nets. CTRL-02 contains ISO7741F-class isolator candidate paths; CTRL-03 contains phase-shunt/AMC1300B/OPA320 candidate channels and AMC1311B/OPA320 VBUS sensing. These are functional candidate captures, not an approved BOM or finished interface design.

The exact KiCad artifact on SHA `5990230b6925f4bf32b029b8278b3170f4d97453` reports DRC 0 violations / 40 unconnected pads / 0 footprint errors, C11 mismatch 0, and `FootprintNeedsUpdate=false`. ERC remains 8 errors / 130 warnings. External fault sources, field-side supplies/returns, phase reference, HV divider, connectors, exact package suffixes and land patterns remain TBD. PCB remains placement-only with no copper; F280039C PZ footprint remains provisional pending land-pattern evidence. No release/fabrication readiness is claimed. **NO STACK / NO POWER**.


## 13. 2026-12-07 — actual native CTRL-02/CTRL-03 capture and exact-head status

The current KiCad project is an actual hierarchical candidate circuit, not only a block diagram:

| Sheet | Captured circuit | Explicitly unresolved |
|---|---|---|
| CTRL-01 | F280039C PZ 100-pin symbol, MCU power/reference/reset/boot/JTAG, candidate PWM/ADC/eQEP/MCAN nets | exact package land pattern, ADC/SOC allocation, B10 C_P alias only if B10 is selected, VREF mode, power-source contract, SysConfig |
| CTRL-02 | U201–U203 ISO7741F DW-16 package-mapped candidate symbols; six PWM forward paths, fault/return paths, enable and isolated-domain labels | field-side supply/return, fault source/polarity, gate-driver input truth table, isolation working voltage/CMTI/creepage, connector and footprints |
| CTRL-03 | U3U/U3V/U3W AMC1300B DWV-8 + U4U/U4V/U4W OPA320 DBV-5 phase-current channels; U3VBUS AMC1311B DWV-8 + U4VBUS OPA320 DBV-5 bus channel; candidate four-resistor ratios and ADC RC labels | shunt location/current direction/MPN/thermal rating, isolated supplies, bias source, ratio tolerance/tracking/TCR, VBUS divider, ADC mapping/ACQPS, amplifier dynamics, footprints |

CTRL-03 visible candidate values include 5 mΩ / 2 W shunt labels, 10 kΩ / 6.98 kΩ difference-amplifier resistor pairs, and 100 Ω / 1 nF ADC filter placeholders. These are AEL_ASSUMPTION / placeholders, not approved component selections. The nominal resistor ratio 6.98k/10k=0.698 is a transfer-function starting point only. Do not convert these values into an orderable BOM or assert a measurement accuracy without the full tolerance, bias, dynamic and thermal budget.

The four current/voltage channels are physically represented in the schematic hierarchy, but the external phase-current path, field-side supply/return and VBUS high-voltage divider are not fully contracted. A symbol or net label is not proof of a complete sensor chain.

### Exact-head CI evidence

- PR #3 HEAD 01d7c18461d594cde66a1e08ea827996c1eef746; main 3d9c08d701631d4adb2892d56fb4308d08659c0b.
- Exact-head Push run 47751004753 and PR-event run 47751012277: both success, 9/9 jobs.
- Scaffold: 194 Python tests passed in 84.243 s; 100-pin symbol/electrical audit and pin-map validators passed; parameter-store and canonical payload C host tests passed.
- PWR-02 averaged dq loop invariants passed; final id error −0.00060919584 A; PWR-01/PWR-02 model suite 8 tests passed.
- KiCad 9.0.8: 260 full-hierarchy pin-to-net assignments / 59 components; 70 schematic-to-PCB pad-net assignments / 14 footprints. ERC 138 messages: 8 errors / 130 warnings (24 dangling labels, 103 off-grid). Placement DRC 0 violations / 40 unconnected pads / 0 footprint errors. No copper routing.
- C11 limited parity result: DRC-mode pcbnew FootprintNeedsUpdate=false; normalized local pad geometry and all 11 graphics match; disposable candidate DRC mismatch count 0; original board/library SHA-256 values unchanged. The separate 0→1 mismatch from the naive replacement script is not a valid parity result because it copies library-local geometry into board coordinates without applying the placement transform; script now labels it diagnostic-only. Reporter API unavailable.
- KiCad artifact 16029929007; ZIP SHA-256 3968301ddedabf726548ce0df10d3837b8e3755c363d5b72907e02a5816bdd97.
- The exact-head ERC errors remain open-interface/power items; this is not ERC-clean, a routed PCB, or manufacturing sign-off.

This is a valid native schematic-capture and placement checkpoint, not a complete, routed, manufacturable or electrically signed-off board. **NO STACK / NO POWER**.
