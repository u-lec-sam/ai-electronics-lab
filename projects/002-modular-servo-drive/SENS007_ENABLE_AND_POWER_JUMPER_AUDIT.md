# AEL-002 — SENS007 enable 신호·전원 점퍼 문서 감사

## 한국어 요약

- SENS007 Rev. A sheet 5에서 외부 enable 요청 nEn_uC와 내부 버퍼 enable nEnable, U4 OE, DIR 경로를 분리했다. nEn_uC는 EVM J2/J4-11이며 LaunchPad Site-1 J4/J2-11 = GPIO23이다. GPIO22는 인접 pin 12다.
- U16은 SN74LVC1G332 **3-input positive OR gate**로, IA/IB/IC comparator 출력을 결합한다. R79는 OCP 경로의 0-Ω link이므로 제거·우회하지 않는다.
- TMP302 OUT은 open-drain active-low이며 GPIO48로 연결된다. 실제 trip setting은 BOM/저항 population에 종속된다.
- MotorControl SDK 5.02와 SPRUJ26A Rev. A는 F280039C + BOOSTXL 조합을 문서화하지만, 최신 SDK 6.00.00.00의 Universal Motor Control SysConfig Lab feature list에는 F280039C가 명시되지 않는다. 6.00에서 해당 조합의 project support는 미확인이다.
- 실제 sample revision·pin-1·J5·JP1·JP2A/JP2B·J101 점퍼 상태·USB/earth/PGND 경로·펌웨어 pin ownership·OCP/OT 동적 동작은 미확인이다. **NO STACK / NO POWER 유지.**

- Date: 2026-11-27
- Evidence branch: `agent/ael-002-48v-modular-servo-brief`
- Scope: TI SENS007 Rev A (SLURAY0A), BOOSTXL-3PHGANINV assembly drawing SLURAY2 and PCB drawing SLURAY3; LAUNCHXL-F280039C schematic SPRR444A Rev A; TI product-page design-file listings.
- Status: documentary schematic/board-drawing audit only. No physical sample inspected, no continuity test, no mating, no power applied.

## 1. SENS007 sheet 5 직접 회로 추적: enable 신호 구분

The earlier text-extraction ambiguity is resolved by inspecting the rendered original schematic page 5 (PDF page index 4), not by relying on OCR token order.

| Function | SENS007 Rev A connector / IC | Directly traced net path | Conclusion |
|---|---|---|---|
| Active-low MCU request | BoosterPack signal header J2/J4 pin 11 | J2/J4-11 → `nEn_uC` → U12 SN74LVC1G32 input 1 | **Confirmed: EVM header pin 11** |
| OCP combination | Internal signal | `IComp` → U12 input 2; R79 is shown as a 0-ohm OCP link and R80 10-kΩ pull-down path | OCP is combined in hardware; do not bypass/alter R79 |
| Buffer enable | U12 output `nEnable` → U4 SN74AVC8T245 OE, package pin 22 | **Internal net only; not a separate J2/J4 connector pin** |
| Buffer direction | J2/J4 pin 19 → U4 DIR, package pin 2 | R28 10-kΩ pull-up to 3V3; schematic note DIR='1', A→B | **Confirmed: EVM header pin 19**; default direction is A→B |
| Buffer OE logic | U4 OE, package pin 22 | Schematic note nOE='0' enabled; U12 OR gate output `nEnable` drives it | Active-low output-enable; OCP can force disable |

Thus 11/12/13/18 were not four competing connector assignments. The correct separation is:
- J2/J4-11 = external `nEn_uC` request.
- `nEnable` is the internal U12 output, not a host connector signal.
- U4 pin 22 is the IC's OE pin, not header pin 22.
- U4 pins 11/12/13 are IC ground pins; U4 pin 18 is B4, a buffer data output. Confusing U4 package pins with J2/J4 header pins explains the extracted 12/13/18 candidates.
- J2/J4-19 = DIR input.

### LaunchPad 측 물리 핀 대응

SPRR444A Rev A sheet 2 identifies BoosterPack Site-1 as J1/J3 (pins 1–30) plus J4/J2 (pins 11–40):
- SENS007 J2/J4-11 mates with LaunchPad Site-1 J4/J2-11. LaunchPad schematic labels the GPIO route at this position as GPIO22/GPIO23; the exact selectable MCU route/configuration must be checked against the actual board population/routing before firmware assignment. Do not silently collapse this to one GPIO.
- SENS007 J2/J4-19 DIR mates with LaunchPad Site-1 J4/J2-19, GPIO5_BP.
- J2/J4-20 GND mates with Site-1 J4/J2-20 GND.
- The already audited PWM pins 40..35 and OT pin 33 remain as previously recorded.

## 2. EVM J5, 보드 revision과 pin-1 근거

- SENS007 sheet 2 labels J5 as a 2-pin connector and names its signal `3V3_LaunchPad_IN`; its stated purpose is the option to power the LaunchPad from the EVM's 3.3-V rail.
- SENS007 sheet 2 explicitly documents the board's 3.3-V/5-V rail generation. The J5 shunt/link fitted state is a property of the actual sample, not something proven by the schematic.
- TI SLURAY2 assembly drawing shows SENS007 board # and **Rev A**, with separate component-side and bottom-side views. The underside BoosterPack headers are visible in the bottom-side drawing. It does not provide sufficient unambiguous physical pin-1/square-pad marking evidence to certify the actual sample's connector orientation from the PDF alone.
- TI SLURAY3 PCB drawing is published; its existence does not establish that the user's actual EVM is the same revision/assembly variant.
- LAUNCHXL-F280039C SPRR444A is **Rev A**, drawing MCU103, 8 sheets. TI product page lists design archive SPRR445.ZIP and schematic SPRR444A.PDF. The official schematic identifies connector numbering/site but does not establish the physical sample's populated revision or visible pin-1 marker.
- Therefore both schematic revision identifiers are known (SENS007 Rev A and LaunchPad MCU103 Rev A); actual hardware revision/assembly match and pin-1 pad/mark inspection remain **sample-specific and unverified**. Do not mate boards based only on inferred view orientation.

## 3. LaunchPad JP1·JP2A/JP2B·JP4–JP7 기능 정정

SPRR444A Rev A distinguishes the parts by function:

- **JP1** is the 4-contact USB-to-XDS110 power/ground isolation boundary. Its documented paths are USB-side +5V0_USB and USB_GND to XDS110-side +5V0_XDS110 and GND when bridged. The installed shunt arrangement determines whether those domains are connected. The schematic alone does not tell the as-received jumper population.
- **JP2A/JP2B**, not JP4–JP7, are the 5-V and 3.3-V XDS110-to-target-MCU isolation links: +5V0_XDS110 ↔ +5V0_MCU and +3V3_XDS110 ↔ +3V3_MCU.
- **JP4, JP5, JP6, JP7** are documented as 3-pin power headers, not the USB/MCU isolation links. Their pin pairs are:
  - JP4: pins 1/2 +3V3_MCU, pin 3 GND.
  - JP5: pins 1/2 +5V0_MCU, pin 3 GND.
  - JP6: pins 1/2 +3V3_MCU, pin 3 GND.
  - JP7: pins 1/2 +5V0_MCU, pin 3 GND.
  These are power-access headers; do not call them a jumper configuration selector.
- Actual JP1 and JP2A/JP2B shunt population, any attached accessories, and the USB cable/host grounding path are unknown. JP4–JP7 connector population/accessory wiring is also not inspected.

## 4. 전원 공급원·접지 보류 조건

- Do not fit EVM J5 while also powering the LaunchPad from USB/another 3.3-V source unless a revision-matched TI power configuration explicitly authorizes that exact combination.
- Do not infer that removing J5 alone resolves LaunchPad USB/XDS110 isolation. JP1 and JP2A/JP2B are distinct boundaries and must be checked separately.
- SENS007 schematic shows TP1=GND and TP2=PGND; R54 is the default TMP302 ground reference to GND and R53 is DNP for PGND. Do not assume signal GND, PGND, USB_GND and instrument earth are interchangeable.
- The EVM guide's J6/J5 naming differs across older notes; the original SENS007 Rev A schematic labels the 2-pin LaunchPad-feed connector **J5**. Use the schematic designator J5 for this SENS007 revision and do not perpetuate the earlier J6 label.
- No physical inspection, power-source measurement, continuity check, stack, or energization occurred.

## 5. 전원 인가 금지 판정

**NO POWER / NO STACK HOLD REMAINS.** Although the schematic ambiguity is now resolved at the documentary level, do not mate or energize until a qualified person verifies actual sample revision, physical pin-1/square-pad marks, SENS007 J5 shunt state, LaunchPad JP1 and JP2A/JP2B shunt state, and all external USB/earth/ground connections. Motor, encoder, supply current limit and sink capability, regenerative energy, load inertia, motion profile, and cooling remain unspecified. No current rating or test authorization is inferred.

## 6. TI 공식 근거

- SENS007 Rev A original schematic SLURAY0A, sheet 2 (EVM J5) and sheet 5 (J2/J4, U4, U12, PWM Enable): https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
- SENS007 assembly drawing SLURAY2 (component-side and bottom-side views, board # SENS007 Rev A): https://www.ti.com/lit/df/sluray2/sluray2.pdf
- SENS007 PCB drawing SLURAY3: https://www.ti.com/lit/df/sluray3/sluray3.pdf
- LAUNCHXL-F280039C schematic SPRR444A Rev A, especially sheet 2 and sheet 6: https://www.ti.com/lit/df/sprr444a/sprr444a.pdf
- TI LAUNCHXL-F280039C product page and SPRR445 design archive listing: https://www.ti.com/tool/LAUNCHXL-F280039C
- TI BOOSTXL-3PHGANINV product page and published EVM design files: https://www.ti.com/tool/BOOSTXL-3PHGANINV

## 7. 검증 경계

This is a documentary schematic tracing result, not confirmation of the user's physical board. No electrical tests, firmware changes, native CAD edits, tests, or CI definitions were modified.


## 8. 후속 감사 — GPIO23 매핑, SDK 소프트웨어 경계, OCP·열 동작 (2026-11-29)

### 8.1 LaunchPad 헤더 해석 정정

A direct reading of TI SPRR444A Rev A sheet 2 (Site-1 J4/J2 header) and the MCU signal-to-connector table on sheet 6 resolves the prior ambiguous shorthand:

| Physical Site-1 header | MCU signal | SPRR444A connector mapping | SENS007 function when stacked |
|---|---|---|---|
| J4/J2-11 | GPIO23 | GPIO23 → J2_11 | `nEn_uC` request |
| J4/J2-12 | GPIO22 | GPIO22 → J2_12 | Not the SENS007 `nEn_uC` net |
| J4/J2-19 | GPIO5_BP | GPIO5 → J2_19 | U4 DIR |

Thus **SENS007 J2/J4-11 mates to LaunchPad Site-1 J4/J2-11 = GPIO23**, not a GPIO22/GPIO23 selectable route. GPIO22 is on the adjacent physical pin 12. Earlier notes describing a GPIO22/GPIO23 selection at pin 11 are superseded and incorrect.

### 8.2 SDK pin-mux 근거와 미해결 펌웨어 충돌

TI MotorControl SDK guide SPRUJ26A Rev A §3.2.12 documents the F280039C + BOOSTXL-3PHGANINV evaluation pairing and stack sites. The same guide's §3.2.2 identifies C2000Ware board files under `boards/LaunchPads/LAUNCHXL_F280039C` and says to install LaunchPad jumpers JP1, JP2 and J101 for power/debug; it does **not** publish the actual BOOSTXL `nEn_uC` GPIO output configuration or its exact generated SysConfig/HAL files in the guide.

The guide's command-switch example separately shows `MTR1_CMD_SWITCH_GPIO 23` with `GPIO_setPinConfig(GPIO_23_GPIO23)`, input direction, pull-up and 3-sample qualification. This is an example for an optional command switch, not proof that the inverter enable is configured that way. Because the physical SENS007 enable request is also on GPIO23, enabling that command-switch example unchanged would create a same-pin direction/function conflict (input vs required output). **Do not enable/reuse that optional command-switch GPIO until the exact installed MotorControl SDK project, build symbols, HAL source and SysConfig output are inspected.**

The official public MotorControl SDK documentation establishes board pairing and a generic GPIO23 example, but the exact project-specific pin-mux and runtime ownership of GPIO23 for this EVM pairing remains **unverified**. No firmware source was available in the repository and no SDK installer/project was locally accessed. GPIO22 is not an alternate for SENS007 pin 11 based on the published LaunchPad schematic.

### 8.3 하드웨어 OCP 경로

SENS007 Rev A sheet 4 documents three current comparator channels:
- IA/IB/IC each enter a filtered comparator input path (20-ohm input resistor, 2.2-nF filter capacitor, 10-kΩ series resistor, 332-kΩ positive-feedback resistor).
- U13/U14/U15 comparator outputs ICompA/B/C feed U16, an SN74LVC1G332 three-input positive-OR gate, whose output is `IComp`. U12 is an SN74LVC1G32 two-input positive-OR gate; U4 is an SN74AVC8T245 octal bus transceiver with active-low OE and DIR-controlled A/B direction.
- The comparator reference is `CompRef`, derived from VREF through R78=54.9-kΩ and R77=274-kΩ, with C71=2.2-nF.
- Schematic annotation gives comparator thresholds 2.75-V and 2.85-V (100-mV hysteresis window). The EVM guide separately states a nominal 12-A trip threshold and 1-A hysteresis. These are source-described protection values, not a continuous motor-current rating; the guide value should not be extrapolated to arbitrary board revision, thermal conditions or motor operating limits.
- On sheet 5, U12 ORs `nEn_uC` and `IComp` to produce `nEnable`; U12 output drives U4 active-low OE. In normal logic, host request low and no OCP output low permit buffer enable; either host disable high or OCP high forces U12 output high and disables the PWM buffer. R79 is the 0-ohm OCP path; TI's schematic note says removing R79 disables OCP. **Do not remove/bypass R79.**

This is a documentary logic trace only. Comparator polarity, analog trip calibration against real phase current, propagation timing, fault persistence/recovery and actual hardware shutdown under switching conditions have not been measured. The EVM guide's 12-A/1-A figure and schematic's voltage thresholds are retained as different levels of evidence.

### 8.4 TMP302 과열 경보

SENS007 Rev A sheet 2 identifies U6 as TMP302BQDRLRQ1; OUT pin 3 drives net OT with R48=10-kΩ pull-up to 3V3. The LaunchPad Site-1 J4/J2-33 route is GPIO48. TMP302-Q1 datasheet SLOS889C Rev. C specifies open-drain, active-low OUT and selectable trip points/hysteresis. The schematic's TRIPSET0/TRIPSET1 resistor network and HYSTSET configuration must be checked against the released BOM/as-built resistor population before claiming the actual board trip temperature/hysteresis. The schematic also states R54 (GND) is default and R53 (PGND) is DNP for the TMP302 ground reference; sample population remains unverified.

Firmware should treat OT low as a latched thermal fault and inhibit PWM; clearing must require the alert to deassert plus an explicit safe reset policy. This is a proposed control requirement, not behavior proven in the supplied TI firmware. TMP302 itself returns high only after the configured hysteresis window is crossed on cooling; the MCU latch/restart policy is not established by the sensor datasheet.

### 8.5 전원 절연·점퍼 교차 검증 갱신

The SPRUJ26A F280039C setup section says JP1, JP2 and J101 are to be installed for the TI Universal Lab power/debug setup. SPRR444A Rev A details the split JP2A/JP2B power paths between XDS110 and target MCU; JP1 separates USB-side and XDS110-side power/ground. These published setup instructions do not establish the as-received shunt population and are not a substitute for a sample-specific no-power inspection. Keep the existing separate EVM J5 feed warning, and do not infer USB, XDS110, MCU GND, PGND or instrument earth isolation from a jumper label alone.

## 9. 후속 검토 공식 출처

- SPRR444A Rev A, Site-1 header table and MCU-to-connector signal map: https://www.ti.com/lit/df/sprr444a/sprr444a.pdf
- MotorControl SDK Universal Project and Lab SPRUJ26A Rev A, §3.2.2, §3.2.12 and GPIO23 command-switch example: https://www.ti.com/lit/ug/spruj26a/spruj26a.pdf
- C2000Ware core SDK official repository (F28003x driverlib and board metadata): https://github.com/TexasInstruments/c2000ware-core-sdk
- SENS007 Rev A sheets 2/4/5: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
- BOOSTXL-3PHGANINV User Guide SLUUBP1A Rev A: https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf
- TMP302-Q1 datasheet SLOS889C Rev. C: https://www.ti.com/lit/ds/symlink/tmp302.pdf
- SN74LVC1G332 Single 3-Input Positive-OR Gate datasheet SCES489F Rev. F (2026-11): https://www.ti.com/lit/ds/symlink/sn74lvc1g332.pdf
- SN74LVC1G32 Single 2-Input Positive-OR Gate datasheet SCES219W Rev. W (2026-08): https://www.ti.com/lit/ds/symlink/sn74lvc1g32.pdf
- SN74AVC8T245 8-Bit Dual-Supply Bus Transceiver datasheet SCES517K Rev. K (2023-11): https://www.ti.com/lit/ds/symlink/sn74avc8t245.pdf
- MotorControl SDK 6.00.00.00 current product/release information (2026-03-31): https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK
- TLV3201 datasheet SBOS561C Rev C: https://www.ti.com/lit/ds/symlink/tlv3201.pdf

**Updated decision:** physical SENS007 enable mapping is confirmed as LaunchPad GPIO23 at Site-1 pin 11; exact SDK application pin ownership/configuration is not confirmed. OCP logic and TMP302 active-low electrical behavior are documented, but dynamic protection/recovery is not validated. No stack or power.


## 10. SDK 소스 가용성, ePWM Trip Zone, OCP·OT 복구 감사 (2026-11-29)

### SDK 버전과 소스 범위
TI's 5.02 release notes list the F28003x Universal Lab pairing with LAUNCHXL-F280039C and BOOSTXL-3PHGANINV. TI's latest advertised MotorControl SDK 6.00.00.00 (2026-03-31) feature list says Universal Motor Control SysConfig Lab supports F280013x, F280015x, F28P55x, F28P65x and F28E12x; F280039C is not named in that specific support statement. This does not prove removal or total incompatibility, but exact F280039C + BOOSTXL project support in SDK 6.00 is unconfirmed. The installer requires export approval and was not downloaded or inspected. The two release contexts must not be conflated.

The full recursive tree of TI's public `TexasInstruments/motor-control-sdk` default branch was inspected. It contains a newer AM263x universal motor-control example but no F28003x `universal_motorcontrol_lab` project/HAL/SysConfig tree. The public C2000Ware core repository contains device/driverlib material, not the missing MotorControl SDK application project. Therefore the exact selected F280039C project's GPIO23 pinmux, command-switch ownership, ePWM setup and recovery ISR are **not verifiable from the inspected public source**. Generic Driverlib documentation is not proof of application configuration.

### GPIO23 충돌 판정
The physical route is confirmed: SENS007 `nEn_uC` at EVM J2/J4-11 mates to LaunchPad Site-1 J4/J2-11 = GPIO23; GPIO22 is adjacent pin 12. SPRUJ26A's optional command-switch example configures GPIO23 as an input. That configuration conflicts with the SENS007 host enable output if both are enabled. The software conflict is **not resolved** because the exact target project source is unavailable. Design constraint for any future reviewed firmware: reserve GPIO23 exclusively for SENS007 `nEn_uC`; relocate or disable the optional command-switch input. Initialize it to the disable state before changing direction to output. This is a requirement, not a claim about TI's shipped binary.

### ePWM Trip Zone 동작
TI SPRAD12A documents generic CBC and OST behavior. CBC can clear at a configured counter event; OST remains latched until the source is inactive and software clears the OST flag. The guide shows output action configuration, OSHT enable, interrupt and flag-clear ISR. It does **not** prove the actual F280039C Universal Lab TZ input routing, six PWM output safe-state, CBC/OST selection, interrupt handler, deadband behavior, or operator re-arm policy. All target-project-specific settings remain unverified. Do not assume SENS007's internal OCP signal is routed to an MCU TZ input; the documented EVM OCP chain ends at the PWM buffer OE path.

### OCP 래치·복구
SENS007 schematic: IA/IB/IC comparators → U16 OR → `IComp`; U12 combines `IComp` with `nEn_uC`; U12 output `nEnable` drives U4 active-low OE. R79 is the 0-ohm OCP path and must remain fitted. This is a **combinational inhibit**, not a documented set-dominant latch. When comparator output deasserts, the OCP input to U12 may deassert too; if host `nEn_uC` remains active, the buffer may re-enable without an MCU-visible OCP reset. The connector crosswalk exposes no dedicated OCP status signal to the MCU. Treat automatic re-enable as a hazard: hold host disable after any suspected OCP event and require supervised explicit fault clear/re-arm after verifying PWM state. No dynamic trip/restart test was performed.

### TMP302 OT 래치·복구
TMP302 OUT is open-drain active-low and remains low after threshold crossing until temperature falls through the selected 5°C or 10°C hysteresis window. Sensor hysteresis is **not** an MCU software fault latch. OT routes to GPIO48, but no inspected F280039C app source establishes GPIO48 configuration, ISR/polling, software latch, PWM disable, or restart policy. Proposed controller requirement: latch OT low as a fault, force all PWM outputs safe and assert host disable; do not auto-restart when OUT returns high. Require temperature recovery, explicit acknowledgement and controlled re-arm. This is a design requirement pending source review and hazard analysis, not a verified TI firmware behavior.

### 검증 경계
- Exact SDK app/HAL/SysConfig and ePWM TZ setup: **unverified**.
- Generic GPIO mux and ePWM CBC/OST mechanisms: documented only.
- No SDK installer, local filesystem, private repo or user device accessed.
- No firmware, tests or CI definitions changed; no build, hardware test, OCP injection, thermal test, board stack or power-up.
- **NO STACK / NO POWER remains mandatory** pending sample revision, pin-1, EVM J5, LaunchPad JP1/JP2A/JP2B/J101 and ground/earth checks plus an approved current-limited procedure.

### 공식 참고 자료
- MotorControl SDK 5.02 release notes (F28003x Universal Lab + F280039C + BOOSTXL-3PHGANINV): https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware_sdk/motorcontrolsdk/5_02_00_00/release_notes.html
- MotorControl SDK 6.00 product/release info (2026-03-31; installer export approval): https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK
- TI public motor-control-sdk repository/tree: https://github.com/TexasInstruments/motor-control-sdk
- TI C2000Ware core SDK: https://github.com/TexasInstruments/c2000ware-core-sdk
- F28003x GPIO Driverlib API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/gpio.html
- ePWM Developer's Guide SPRAD12A (CBC/OST): https://www.ti.com/lit/an/sprad12a/sprad12a.pdf
- TMP302-Q1 datasheet SLOS889C Rev. C: https://www.ti.com/lit/ds/symlink/tmp302-q1.pdf
- SN74LVC1G332 Single 3-Input Positive-OR Gate datasheet SCES489E: https://www.ti.com/lit/ds/symlink/sn74lvc1g332.pdf
- SENS007 Rev A schematic: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf
- BOOSTXL-3PHGANINV User Guide: https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf


## 11. Chapter 16 전류 루프·재무장 요구사항과의 교차 검토

- SENS007의 OCP chain은 IA/IB/IC comparator → U16 3-input OR → IComp → U12 2-input OR with nEn_uC → internal nEnable → U4 active-low OE다. 이 문서상 경로는 조합형 PWM-buffer inhibit이며 MCU-visible OCP latch/status가 아니다.
- Comparator가 deassert되고 host nEn_uC가 enable 상태로 남으면 U4 buffer가 다시 enable될 가능성이 있다. Controller requirement: suspected OCP 이후 host disable 유지, software FAULT_LATCH 기록, PWM safe-state 확인, 원인 제거 및 supervised explicit re-arm. 실제 자동 재활성화/응답시간은 동적 시험하지 않았다.
- Chapter 16의 current-loop invalid-sample/overcurrent logic은 이 보드 OCP chain을 대체하지 않는다. ePWM CBC/OST routing·output action·ISR·flag clear·re-arm은 F280039C target project source에서 확인되지 않았으며 generic SPRAD12A 설명만으로 설정을 추정하지 않는다.
- R79 0-Ω OCP link는 제거·우회하지 않는다. TMP302 OT(GPIO48)는 별도 active-low thermal alert이며 sensor hysteresis는 software fault latch가 아니다.
- No board inspection, continuity check, comparator injection, thermal test, PWM output observation, stacking or power-up was performed. **NO STACK / NO POWER**.
