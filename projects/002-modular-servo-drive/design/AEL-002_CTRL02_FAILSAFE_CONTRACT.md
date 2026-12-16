# AEL-002 CTRL-02 ISO7741F 고장·안전 차단 계약

**문서 ID:** AEL2-CTRL02-FAILSAFE-001 Rev.A0  
**기준 HEAD:** 2b550f8a9afe4801f60c266b05f21c5724c5f5dc  
**상태:** 데이터시트 truth-table 검토 / gate-driver 외부 계약 미확정  
**안전:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. 목적

CTRL-02는 F280039C의 PWM/enable/clear 신호를 절연해 gate-driver 쪽으로 전달하고 fault 신호를 MCU로 되돌리는 후보 계층이다. ISO7741F의 데이터시트 기본 출력 상태만으로 실제 gate-off를 보증할 수는 없다. 이 문서는 부품 자체의 동작과 AEL-002 전체 시스템의 안전 상태를 분리한다.

현재 native sheet는 ISO7741F DW-16 후보 3개(U201–U203)의 48/48 package pins를 문서화했다. 두 Enable 입력은 각 domain에서 LOW로 묶여 있다. 이 연결 상태는 출력 Hi-Z를 선택한다. 회로/전원/외부 gate-driver 계약을 임의로 바꾸지 않는다.

## 2. TI 데이터시트에서 확인한 동작

TI ISO774x datasheet SLLSEP4K Rev.K (2026-08) 기준:

- ISO7741은 3 forward + 1 reverse channel이다.
- ISO7741F는 input signal 또는 VCCI power loss 시 receiver output의 default logic state가 LOW인 grade다.
- EN1/EN2는 각 side의 output enable이다. EN이 LOW이면 해당 side 출력은 High-Z다.
- VCCI가 꺼지고 VCCO가 정상이며 EN이 HIGH/open이면 F suffix default LOW가 적용된다.
- VCCO가 꺼지면 output state는 **undetermined**다. 1.7 V < VCCI/VCCO < 2.25 V 영역도 undetermined로 명시된다.
- strongly driven input이 floating VCC를 내부 protection diode로 약하게 back-power하면 output이 undetermined일 수 있다.

### 기능 상태표

| 조건 | ISO7741F receiver output | AEL-002 안전 판정 |
|---|---|---|
| VCCI/VCCO 정상, EN HIGH/open, 입력 정상 | 입력 논리 상태 전달 | 정상 PWM 전달 후보 |
| 입력 open, VCCI 상실, VCCO 정상, EN HIGH/open | default LOW | 부품 기본 상태만 확인; gate-off는 외부 회로 확인 필요 |
| EN LOW | High-Z | LOW가 아님. 외부 gate-driver 입력의 bias/default가 정의되어야 함 |
| VCCO 상실 | Undetermined | 안전 LOW 보장 불가; 독립 gate-driver disable 필요 |
| VCCI/VCCO가 UVLO 전이 영역 | Undetermined 조건 가능 | power sequencing과 brownout fault 처리 필요 |
| MCU reset/boot 중 입력 상태 미정 | 입력/전원 상태에 따라 달라짐 | MCU pin reset state와 external driver safe state를 함께 정의해야 함 |

## 3. 시간 지연과 PWM enable

TI Rev.K switching table은 3.3-V supply 조건에서 다음을 제시한다.

- tDO: VCC가 1.7 V 아래로 내려간 시점부터 default output delay, 0.1–0.3 µs.
- ISO7741F의 high-impedance → HIGH enable delay: 3.2–8.5 µs.
- ISO7741F의 high-impedance → LOW enable delay: 17–30 ns.

이 비대칭은 gate PWM의 재-enable sequence, bootstrap/pre-driver readiness, fault clear, complementary PWM interlock에 영향을 준다. 위 숫자는 TI의 specified test conditions에 한정되며 AEL-002의 전체 shutdown latency나 dead-time 값이 아니다.

## 4. 현재 회로와 안전성 공백

현재 sheet에서 EN1/EN2가 LOW로 고정된 상태에서는 ISO7741F 출력이 Hi-Z다. 따라서 아래 항목이 증명되기 전에는 safe-off, fail-safe gate disable, fault-to-trip latency를 완료했다고 기록하지 않는다.

1. 실제 gate-driver MPN/datasheet와 IN+/IN−/PWM input truth table.
2. gate-driver 입력이 Hi-Z일 때의 guaranteed state, internal bias, input leakage, noise immunity.
3. gate-driver의 독립 hardware disable/enable 핀과 power-up/brownout default.
4. isolated gate-side supply/return의 실제 topology, UVLO thresholds, sequencing and discharge behavior.
5. PWM polarity, complementary channel mapping, dead-band ownership, asynchronous trip behavior.
6. fault source polarity/type (open-drain, push-pull, active-high/low), voltage levels, pulse width, source impedance, latching and reset conditions.
7. fault return path의 MCU-side GPIO/Trip Zone mapping, synchronizer/filter delay, latch and recovery policy.
8. MCU reset, watchdog, clock failure, brownout, isolator input power loss, output power loss, broken wire 및 short-to-rail case의 fault matrix.
9. hardware overcurrent source/comparator/driver shutdown propagation path. Software ADC diagnosis is not a substitute.
10. isolation working voltage, transient category, creepage/clearance, package/PCB geometry and system-level insulation coordination.

## 5. 필수 시스템 요구사항 (아직 미충족)

안전 차단 계약은 최소한 다음을 모두 만족해야 한다.

- PWM 전달 경로와 별개인 hardware disable path가 존재하고, 해당 경로의 unpowered/open-wire state가 gate-driver datasheet 기준으로 safe-off여야 한다.
- MCU reset/boot/firmware crash/clock loss 동안 gate-driver가 PWM activity 없이 disabled state에 머물러야 한다.
- VCCI/VCCO/isolated supply의 모든 startup/brownout/shutdown 조합에서 output state와 driver state를 truth-table로 설명할 수 있어야 한다.
- fault 발생 시 asynchronous hardware shutdown latency의 worst-case 상한을 계산해야 한다.
- fault latch는 원인 진단 및 안전한 recovery preconditions가 충족되기 전까지 자동 재시작하지 않아야 한다.
- enable sequence는 driver ready, supply valid, fault clear, PWM pins known state, interlock verified 순서를 명시해야 한다.
- external bias 또는 pull-up/down은 정확한 gate-driver MPN 및 input specification에 따라 선정해야 한다. 현재는 값을 정하거나 schematic에 추가하지 않는다.

## 6. 미확정 사항

- Gate-driver MPN, input logic thresholds/polarity, input bias, enable polarity and timing.
- Isolated supply MPN/topology/UVLO and local return.
- Fault output type/polarity/pulse/latched behavior and source impedance.
- F280039C exact PWM/Trip Zone GPIO allocation and software/boot/reset state.
- Hardware OCP/short-circuit/overtemperature signal source and propagation budget.
- ISO7741F exact orderable suffix and package approval; current DW-16 footprint remains blank.
- Isolation geometry, PCB creepage/clearance and working voltage.
- External pull-up/down/bias values, if any.

**임의의 pull-up/down, supply, fault source, PWR_FLAG, ground tie 또는 gate-driver input value를 추가하지 않는다.** 각 항목은 정확한 부품 문서와 시스템 요구사항이 확보될 때까지 TBD다.

## 7. 출처

1. TI, *ISO774x High-Speed, Robust-EMC Reinforced and Basic Quad-Channel Digital Isolators*, SLLSEP4K Rev.K (Aug. 2026), Table 4-1 pp.4–5, §5.16 p.20, §7.4/Table 7-2 pp.29–30: https://www.ti.com/lit/ds/symlink/iso7741.pdf
2. TI, *What Is the Logic State of a Digital Isolator with No Input Signal?*, SSZT546: https://www.ti.com/document-viewer/lit/html/sszt546

**분류:** ISO7741F logic/timing은 DATASHEET_LIMIT / DATASHEET_NOMINAL. AEL-002 safe-off status는 아직 UNVERIFIED이며, 실제 gate-driver truth table 없이는 닫을 수 없다.


## 2026-12-07 addendum — silicon errata constraints on the hardware trip path

TI SPRZ496E Rev.E (Aug. 2026), silicon revision 0, adds constraints before CTRL-02 safety closure:
- CMPSS AGPIO + ADC sampling the same pin can cause a false event up to 50 ns due to S+H prior-voltage disturbance on a shared low-capacitance node through an extra 53-Ω AGPIO switch (§3.2, pp.18–19). Pin type/mux must be known before simultaneous ADC/CMPSS use. AIO, ≥50-ns CMPSS filtering, or polarity-aware S+H preconditioning are options, not selected settings.
- CMPSS latch latency is 1 + FILTER_PRESCALE + FILTER_THRESH × FILTER_PRESCALE CMPSS module clocks (§3.2, pp.17–18). A clear can relatch if digital-filter output remains 1; require output 0 before clear. For PWMSYNC clear, require the trip condition absent for at least the calculated latency before sync. Parameters and clock TBD.
- F28003x ePWM errata (§3.2, pp.22–23) document a possible output glitch near blanking-window expiration, no blanking for the first three cycles after blanking-window start, and an asynchronous forced one-shot/CBC trip caveat. Exact trip path, sync/async selection, blanking timing and hardware gate-disable path remain unverified.
- These MCU-side errata are independent of ISO7741F behavior. ISO7741F EN=LOW is Hi-Z, not LOW; VCCO unpowered is undetermined. The isolator truth table alone does not prove gate-driver safe-off or bound total shutdown latency.

No trip filter, blanking value, external bias, gate-driver MPN, independent disable, supply, return or timing value is chosen. Do not use ADC software diagnosis as a substitute for independent hardware overcurrent shutdown. NO STACK / NO POWER.


## 2026-12-07 exact-head netlist audit — EN1/EN2 pin-level evidence

The KiCad 9.0.8 netlist exported by exact-head Push run 47728950627 for commit 1957308ee8c53e9caed448506e397735879cda29 was inspected directly. For all three ISO7741F candidate instances U201–U203:

| Device pin | Function | Netlist net | Interpretation |
|---|---|---|---|
| 1 | VCC1 | +3V3_MCU | MCU-side supply label; implementation/validity not proven by net name |
| 2, 8 | GND1 | GND | MCU-side local reference |
| 7 | EN1 | GND | EN1 tied LOW relative to MCU-side local reference |
| 9, 15 | GND2 | GND_GATE_ISO_TBD | Gate-side local reference remains TBD |
| 10 | EN2 | GND_GATE_ISO_TBD | EN2 tied to the gate-side local reference |
| 16 | VCC2 | +3V3_GATE_ISO_TBD | Gate-side supply remains TBD |

Thus the schematic/netlist expresses both enables LOW in their respective local domains. This is only a net-connectivity observation. Per TI ISO774x Rev.K, EN LOW selects a high-impedance output state; it does not force a logic LOW. If the associated output-side supply is absent or outside its specified operating region, output behavior is not thereby proven and must be treated according to the datasheet's undetermined/unpowered conditions. The GND_GATE_ISO_TBD label is not evidence of a completed isolated return or a tie to MCU GND.

**Safe-off remains UNVERIFIED.** The gate-driver MPN/input truth table and Hi-Z behavior, independent hardware disable, gate-side supply/return implementation, UVLO/brownout sequencing, fault path and total shutdown latency are still missing. Do not add bias/pull-up/down, PWR_FLAG, supply, return or ground tie to resolve this. No schematic or PCB was modified by this audit.


## 2026-12-07 addendum — EN1/EN2 disable both direction banks

TI ISO774x Rev.K, Figure 4-2 and Table 4-1 (pp.4–5) identify the ISO7741 direction split: EN1 (pin 7) controls the side-1 output bank, which is the single reverse-direction OUTD output at pin 6; EN2 (pin 10) controls the side-2 output bank, OUTA/OUTB/OUTC at pins 14/13/12. The function table in §7.4/Table 7-2 p.29 states that EN LOW makes the corresponding output bank high impedance (Z).

Combining that pinout with the exact-head netlist means the present U201–U203 candidate instances have **both output banks disabled**: EN1 is tied to GND and EN2 to GND_GATE_ISO_TBD. Therefore, when the respective supplies are valid, the three forward PWM/enable/clear outputs on side 2 and the reverse fault-return output on side 1 are all Hi-Z. In particular, the current state also suppresses the reverse fault-return channel; it is not a working fault-reporting path. The ISO7741F F-suffix default LOW does not override EN LOW: the default-low mode is described for an open input or VCCI loss with output enable high/open and VCCO powered. If VCCO is unpowered, Table 7-2 states output is undetermined; outputs are also undetermined in the stated 1.7-V to 2.25-V supply interval.

This is a precise description of the present schematic state, not a proposed change. Do not change EN wiring, add pull-ups/downs, or assume the Hi-Z state is safe for the external driver. Gate-driver MPN/input bias, independent disable, isolated supplies/returns and fault semantics remain TBD. System safe-off remains **UNVERIFIED**.

Source: TI SLLSEP4K Rev.K (Aug. 2026), ISO7741 Figure 4-2, Table 4-1 pp.4–5 and §7.4/Table 7-2 p.29: https://www.ti.com/lit/ds/symlink/iso7741.pdf
