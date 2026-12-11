# AEL-002 저전압 보조전원 아키텍처 비교

**상태:** 예비 아키텍처 비교(Preliminary). 상위 보조전원 계약이 미정이므로 입력 토폴로지·레귤레이터·퓨즈·커넥터·절연 부품·정격은 선택하지 않는다. **NO STACK / NO POWER.**

## 1. 결정 범위와 현재 확인된 기준선

이 문서는 제어 보드의 다음 전원 도메인만 비교한다.

- `+3V3_MCU`: F280039C VDDIO/VDDA에 필요한 제어측 3.3-V 레일.
- `+5V_IF`: 5-V 동작이 필요한 인터페이스 부품을 실제 채택할 때만 필요한 선택 레일.
- `+5V_BUS_ISO`: ISO1042 등 절연 통신 인터페이스를 채택할 때만 필요한 버스측 절연 5-V 레일.
- `+1V2_CORE`: VREGENZ low로 설정된 F280039C 내부 VREG가 VDDIO에서 생성하는 MCU 코어 레일. 외부 전원 입력이나 범용 보조전원 출력이 아니다.

네이티브 회로도/netlist에서 확인된 것은 `+3V3_MCU`, `+1V2_CORE`, `GND`, `AGND` 등의 연결뿐이다. +3V3_MCU의 실제 입력 커넥터·보호·레귤레이터·전원원은 구현되지 않았다. +5V_IF와 +5V_BUS_ISO도 구현되지 않았다. 3상 380 VAC / 단상 220 VAC 제품 입력 사양만으로 제어 보드의 보조전원 입력을 추론할 수 없다.

## 2. 공통 전원 도메인 구조

아래는 전원원 중립적인 기능 분할이다. 실제 입력과 절연 경계는 상위 제품 계약이 정해진 뒤에만 연결한다.

```text
상위 보조전원 계약 (종류 / 범위 / 전력 / 절연 TBD)
  -> 입력 경계 보호·필터 (소스에 맞춰 설계, 부품/정격 TBD)
  -> 제어측 전원 도메인 (GND_CTRL; HV/PE와의 관계 TBD)
       +3V3_MCU  -> F280039C VDDIO / VDDA
                    -> 내부 VREG -> +1V2_CORE -> U1 VDD decoupling
       +5V_IF    -> 선택된 5-V 인터페이스 부품만
       [선택] 절연 DC/DC -> +5V_BUS_ISO / GND_BUS
                              -> ISO1042 VCC2 등 버스측 부하
```

전원 레일의 이름은 기능을 나타낼 뿐, 전원원·전압 허용오차·전류·절연 내력을 확정하지 않는다. `GND_CTRL`과 `AGND`의 물리적 연결점/임피던스는 ADC 반환전류와 레이아웃 검토 전까지 TBD다. `GND_BUS`는 절연 경계 반대편의 독립 반환점이며, `GND_CTRL`과 구리로 연결하지 않는다. Chassis/shield/PE의 결합도 별도 시스템 EMC·안전 설계 항목이다.

## 3. 상위 입력 아키텍처 비교

| 아키텍처 | 제어 보드 입력 | +3V3_MCU 생성 | +5V_IF 생성 | +5V_BUS_ISO 생성 | 주요 장점 | 주요 부담 / 미확인 사항 |
|---|---|---|---|---|---|---|
| A. 외부 규정 3.3 V | 외부 regulated 3.3 V | 입력 보호·필터 뒤 직접 공급 가능(허용오차/리플 확인 필요) | 별도 5-V 입력 또는 boost 변환이 필요할 수 있음 | 별도 절연 DC/DC 필요 | 보드 변환단 최소, MCU 레일 단순 | upstream 3.3-V 정밀도·전류·시퀀스·절연 책임이 외부에 있음; 5-V 부하를 자동 지원하지 않음 |
| B. 외부 규정 5 V | 외부 regulated 5 V | 3.3-V buck 또는 LDO | 입력을 조건 확인 후 직접 사용 가능 | 5-V 입력에서 절연 DC/DC | 5-V 인터페이스와 MCU 전압을 함께 공급하기 쉬움 | 5-V 입력 공차/과도, 3.3-V 변환 손실·열, 부하 전류/리플·시퀀스 검증 필요 |
| C. 별도 저전압 DC 보조 레일 | DC 입력, 실제 범위 TBD | buck 또는 buck 후 저잡음 후단 | 필요 시 별도 buck | 입력 또는 중간 레일에서 절연 DC/DC | 모듈형 전원 공급, 보드가 입력 변동을 관리할 수 있음 | 실제 최소/최대 입력·서지·역극성·EMI·전력·열 범위 없이는 토폴로지/부품 선정 불가; 24 V/48 V 가정 금지 |
| D. 주전력 모듈의 절연 보조 출력 | 메인 전력 모듈이 제공하는 절연 저전압 출력 | 출력 사양에 맞춰 직접 또는 후단 변환 | 필요 시 생성 | CAN 절연을 선택하면 별도 절연 출력이 여전히 필요할 수 있음 | 위험 전력단의 오프라인 변환을 제어 보드 밖에 둘 수 있고 모듈 경계가 명확해질 수 있음 | upstream 모듈의 절연 working voltage, 강화/기본 절연, 출력 공차·전력·fault·시퀀스·커넥터 계약 필요 |
| E. 주전원/DC-link 파생 오프라인 절연 전원 | AC 또는 DC-link 유래 에너지 | 오프라인 절연 변환 후 후단 레귤레이션 | 필요 시 후단 변환 | 별도 절연 출력 또는 추가 절연 DC/DC | 전원 모듈 외부 의존성을 줄일 수 있는 통합 옵션 | 제어 보드가 위험 전압 전원 설계의 일부가 됨; surge/inrush/EMI/절연협조/creepage/clearance/열/고장분석/인증 부담이 가장 큼. 이 단계에서는 개념 비교만 허용 |

**판정:** 현재 정보로 A–E 중 하나를 고를 수 없다. 특히 제품 입력이 220/380 VAC라는 사실은 E를 선택했다는 뜻이 아니며, D의 절연 보조 출력이 존재한다는 뜻도 아니다.

## 4. 레일별 선택 논리

### 4.1 +3V3_MCU — 필수

- F280039C의 VDDIO/VDDA 전원 요구를 만족해야 한다.
- TI SPRSP61C Rev. C의 권장 동작 범위, ramp, decoupling, sequencing 조건과 실제 회로 부하를 기준으로 검토한다.
- 현재 native schematic의 `+3V3_MCU`는 전원 net 이름/연결일 뿐, 보드에서 생성되는 전원원이 아니다.
- +3V3_MCU가 유효하기 전에 MCU I/O가 외부에서 구동되어 back-power되는 상황을 막아야 한다.
- 전원 입력이 3.3 V가 아니면 변환단이 필요하지만, 그 변환단의 부품·정격은 입력 범위와 전력 예산이 정해지기 전에는 선택하지 않는다.

### 4.2 +5V_IF — 선택

- TCAN1044AV-Q1의 VCC는 4.5–5.5 V이며 VIO는 1.7–5.5 V다. VIO는 로직 레벨 도메인이고 절연이 아니다.
- ISO1042의 VCC1은 1.71–5.5 V, VCC2는 4.5–5.5 V다. VCC2는 절연된 버스측 공급이다.
- 따라서 +5V_IF는 정확한 비절연 5-V 인터페이스 부품이 채택될 때만 생성한다. ISO1042의 버스측 VCC2 요구를 +5V_IF와 동일한 비절연 레일로 연결해서는 안 된다.
- CAN 트랜시버 후보가 최종 선정되지 않았으므로 +5V_IF의 부하/전류/필요 여부도 확정되지 않았다.

### 4.3 +5V_BUS_ISO — 선택, 절연 통신을 채택할 때

- ISO1042처럼 분리된 VCC1/VCC2 도메인을 갖는 부품을 채택하면 버스측 VCC2용 4.5–5.5-V 공급이 필요하다.
- 이 레일은 절연 DC/DC 또는 시스템에서 명시적으로 정의된 별도 절연 출력에서 공급해야 한다. 단순히 5-V를 하나 더 만든다고 절연이 생기는 것은 아니다.
- `GND_BUS`는 `GND_CTRL`과 연결하지 않는다. 커넥터 실드·케이블 shield·chassis/PE 연결은 별도 EMC/안전 검토 사항이다.
- ISO1042의 isolation withstand/working-voltage 수치만으로 보드의 creepage/clearance, pollution degree, overvoltage category, surge, insulation coordination 또는 제품 안전성을 승인할 수 없다.
- CAN 절연을 선택하지 않는다면 +5V_BUS_ISO는 필요하지 않다.

## 5. 시스템 절연 경계에서 구분해야 할 두 문제

1. **주전력단 ↔ 제어 보드 절연:** 메인 모듈이 절연 보조전원을 제공하는지, 제어 보드가 HV/DC-link에서 직접 에너지를 취하는지의 문제다.
2. **제어 보드 ↔ 외부 통신 버스 절연:** CAN/외부 케이블을 MCU 제어 도메인에서 갈바닉 절연할지의 문제다.

D 아키텍처의 upstream isolated auxiliary는 1번을 해결할 수 있지만, 그 자체로 2번을 해결하지 않는다. 반대로 ISO1042 + isolated DC/DC는 CAN 버스 경계를 만들 수 있지만, 주전력단과 제어 보드 사이의 전체 시스템 절연 설계를 대신하지 않는다. 두 경계를 하나의 “절연 전원 있음” 문장으로 합치지 않는다.

## 6. 보호·시동·고장 상태 비교 항목

| 항목 | A: 3.3-V 입력 | B: 5-V 입력 | C: DC auxiliary | D: isolated module output | E: offline AC/DC |
|---|---|---|---|---|---|
| 입력 보호 | source current limit, reverse/backfeed, transient | 5-V 공차·역류·과도 | 입력 범위 기반 fuse/reverse/surge/EMI | upstream module 보호와 board-side interface 보호의 책임 경계 | mains/DC-link fuse, surge, inrush, discharge 등 별도 안전 설계 |
| 전력 변환 열 | 최소일 수 있으나 실제 부하/입력 조건 필요 | 5→3.3 변환 방식/부하에 좌우 | 입력 범위와 출력전력에 좌우 | upstream module과 local post-regulator 손실 분담 | 제어 보드 내 전원 변환·절연·필터 열부하 가장 큼 |
| startup/brownout | 외부 3.3-V source의 ramp/hold-up 의존 | 5-V source와 3.3-V regulator 순서 | 입력 범위/UVLO/hold-up 정의 필요 | module startup/fault/hold-up contract 필요 | offline converter startup, brownout, discharge/fault analysis 필요 |
| EMI/노이즈 | 외부 source 품질과 board filter | switching regulator coupling/return current | 입력 케이블 및 변환단 EMI | module converter switching/noise 전달 | conducted/radiated EMI와 HV switching coupling 검토 범위 확대 |
| 절연 | source가 제공하는 수준에 종속 | source가 제공하는 수준에 종속 | source가 제공하는 수준에 종속 | upstream barrier 사양을 시스템 기준으로 검증 | 설계자가 전체 offline barrier를 책임져야 함 |
| 검증 전제 | source spec + MCU rail validation | 5-V source + converter thermal/sequence | full DC input envelope | module isolation/supply interface contract | 별도 offline power safety/EMC design review |

위 표는 필요한 검토 항목이며, 어떤 옵션의 보호 회로·정격·열 성능이 이미 검증되었다는 뜻이 아니다.

## 7. 현재 단계의 권장 설계 방침

**부품을 고르지 않고 레일 경계만 먼저 고정하는 것이 합리적이다.**

1. `+3V3_MCU`를 필수 제어측 레일로 유지한다. 공급원은 upstream contract가 정해질 때까지 TBD.
2. `+5V_IF`는 선택된 인터페이스 부품의 실제 VCC 요구가 있을 때만 추가한다.
3. `+5V_BUS_ISO`는 ISO1042 등 절연 버스 인터페이스가 선택되고 시스템 isolation review가 끝날 때만 별도 절연 도메인으로 추가한다.
4. `+1V2_CORE`는 내부 VREG 전용으로 유지한다.
5. `GND_CTRL`, `AGND`, `GND_BUS`, chassis/shield/PE의 결합을 net 이름만으로 결정하지 않는다.
6. 상위 보조전원 입력은 별도 제품 인터페이스 계약으로 관리하고, 입력 커넥터·보호·레귤레이터·퓨즈·정격을 추정하지 않는다.

이는 **rail partitioning recommendation**이지 A–E 중 상위 전원원을 선택한 결정이 아니다.

## 8. 다음 설계 단계에 필요한 최소 입력 계약

필수 입력:
- upstream source type: regulated 3.3 V / regulated 5 V / separate DC auxiliary / isolated output from main module / mains or DC-link derived / other;
- nominal, minimum and maximum voltage;
- continuous and peak available power/current;
- isolation relationship to HV DC link, PE/chassis and external connectors;
- startup ramp, hold-up, brownout and power-off behavior;
- transient/surge/ripple/EMI envelope and ambient/cooling assumptions.

별도 선택 입력:
- non-isolated 5-V interface load가 필요한 부품/기능인지;
- isolated CAN/other isolated bus interface가 실제 요구되는지;
- isolated bus-side load current/power budget.

위 정보가 없으면 regulator VIN, topology, inductor, fuse, connector, creepage/clearance 또는 thermal margin 계산은 진행하지 않는다.

## 9. 출처 및 관련 설계 문서

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §6.12.1.2.4–6.12.1.2.5: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, *TCAN1044A-Q1 / TCAN1044AV-Q1*, SLLSFJ3D Rev. D: https://www.ti.com/lit/ds/symlink/tcan1044a-q1.pdf
- TI, *ISO1042*, SLLSF09F Rev. F: https://www.ti.com/lit/ds/symlink/iso1042.pdf
- Repository evidence: `AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md`, `AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md`, `AEL-002_LOW_VOLTAGE_POWER_TOPOLOGY_OPTIONS.md`, `AEL-002_UPSTREAM_AUX_POWER_SOURCE_DECISION.md`.
- Native design boundary: `hardware/AEL-002_CONTROL_BOARD.kicad_sch`, `hardware/AEL-002_CONTROL_BOARD.kicad_pcb`; exact-head CI artifact [46381290175](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46381290175/artifacts/15357994403).

**결론:** +3V3_MCU는 필수, +5V_IF와 +5V_BUS_ISO는 선택적 부하/절연 요구에 따라 추가한다. 실제 upstream source, voltage envelope, power budget, isolation relationship가 정해지지 않아 A–E 중 최종 선택과 전원 회로 부품 선정은 보류한다. **NO STACK / NO POWER.**


## Reference product correction and research direction (2026-11-30)

**Reference family: LS Mecapion iX7 series** — explicitly confirmed by the user. AEL-002 target input remains three-phase 380 VAC and single-phase 220 VAC as previously specified. Do not ask the user to repeat the reference family.

Official LS Mecapion product-family information distinguishes iX700M (AC 380–480 V), iX7M (AC 200–240 V), and iX7NH (AC 100–120/200–240 V). Official iX7NH manual extracts show separate main-power and control-power input terminals and model-dependent AC control-power ranges. Treat this as a precedent for separate main/control power domains, not as a universal iX7-family spec or a direct AEL-002 component contract. Research the exact variant and revision before importing any voltage/current/power/isolation rating. Auxiliary source type, output power, hold-up/transient envelope and isolation boundary for the AEL-002 controller remain to be established from the applicable iX7 manuals or explicitly left TBD.

Official references found in this research pass:
- LS Mecapion servo-drive product family page: https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive
- Official LS Mecapion manual library (iX7M and iX7NH manuals): https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo
- iX7NH Korean manual PDF: https://asseti.ls-electric.com/uploads/document/16401412453260/%5BLSMecapion%5D%2BiX7NH_KOR_Ver1.1_210830.pdf

Do not infer the exact iX7NH control-power ratings apply to iX700M or iX7M. Do not infer galvanic isolation merely from separate C1/C2 control-power terminals. NO STACK / NO POWER.


## 10. iX7 reference-family evidence — separate AC control-power precedent, not an AEL input decision

The exact iX7 variant matters. The official LS Mecapion **iX7NH Korean manual Ver.1.1 (2021-08-30)** provides a useful, bounded precedent:

- The product-configuration drawing identifies separate main-power terminals L1/L2/L3 and control-power terminals C1/C2. The manual labels C1/C2 as control-power input terminals.
- For the documented **100 W–3.5 kW / 200-V class** wiring diagram, the main-power wiring is AC 200–240 V. The manual's internal block diagram for the 100–400 W / 200-V class separately shows AC 200–240 V applied to the C1/C2 control-power input path.
- Alarm AL-43 (control-power failure) specifies checking the voltage **between C1 and C2** within 200–240 Vac. This is model/manual-specific evidence, not a rating for every iX7NH size or every iX7-family model.
- The manual's iX7NH family product information lists AC 100–120 V and AC 200–240 V input variants. Do not combine those family-level input variants with the narrower C1/C2 table entry and claim all variants share one control-power range.

**What this evidence does and does not mean:**

1. It confirms that at least the cited iX7NH 200-V configurations use a distinct AC control-power input interface in addition to the main-power terminal group. This is a useful product architecture precedent for separately defining main and control power.
2. It does **not** establish that C1/C2 is a SELV/PELV low-voltage output, a DC auxiliary rail, or a galvanically isolated supply. The cited terminal and alarm evidence alone does not establish the isolation barrier, insulation class, working voltage, creepage/clearance or internal power-conversion topology.
3. It does **not** authorize using 200–240 Vac on the AEL-002 control board. AEL-002 still has no approved upstream auxiliary source contract or mains-derived control-power design.
4. Do not transfer iX7NH values to iX7M or iX700M. Retrieve the exact applicable model/revision manual before making any variant-specific comparison. The product-family distinction is a research boundary, not a source of AEL-002 ratings.

**AEL-002 implication:** add “separate AC control-power input, iX7NH-specific precedent” as a documented system-level alternative to the existing external regulated DC, separate DC auxiliary, isolated main-module auxiliary, and offline AC/DC concepts. Keep it outside the low-voltage control-board implementation scope until a product-level decision explicitly chooses it and a separate safety-reviewed power architecture is authorized. No AC input connector, fuse, rectifier, converter, isolation rating or protection component is selected here.

Sources (official LS Mecapion / LS Electric material):
- iX7NH Korean manual Ver.1.1, product configuration / C1-C2 terminal description: https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf (printed §1, product configuration).
- Same manual, §3.3.1 internal block diagram, 100–400 W / 200-V class: https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf#page=67.
- Same manual, §3.4.1 power wiring diagram, 100 W–3.5 kW / 200-V class: https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf#page=70.
- Same manual, AL-43 control-power failure check (C1-C2 200–240 Vac): https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf#page=364.
- LS Mecapion iX7NH product family listing: https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive&wr_id=11.

**Conclusion unchanged:** this precedent improves the comparison but does not resolve the AEL-002 upstream source. Preserve +3V3_MCU as mandatory, +5V_IF as conditional, +5V_BUS_ISO as conditional on isolated bus loads, and +1V2_CORE as internal VREG. No upstream source is selected. **NO STACK / NO POWER.**


### 10.1 iX7M 230-V class — official single-phase technical-data evidence

The official LS ELECTRIC technical data sheet **“Derating iX7M with Single Phase 230 VAC” (2025-03-11)** states that the iX7M multi-drive is designed for three-phase 220/230-V operation and documents model-dependent maximum-torque derating when used from single-phase 230 Vac. Its wiring note explicitly distinguishes the two input groups:

- Single-phase 230 Vac L/N to L1/L3 for main power.
- Single-phase 230 Vac L/N to C1/C2 for control power.

This is direct model-family evidence that iX7M single-phase 230-V operation uses separately wired main-power and control-power inputs. It does not state that C1/C2 is an isolated low-voltage output; the documented C1/C2 supply is AC 230 V. The maximum-torque values are model-specific and must not be collapsed into a single family rating or applied to AEL-002 without an exact model/load contract.

Source: LS ELECTRIC, *Technical Data Sheet: Derating iX7M with Single Phase 230 VAC*, 2025-03-11: https://sol.ls-electric.com/uploads/document/17416883819620/Technical%2BData%2Bfor%2BiX7%2BSeries%2Bwith%2B230VAC%2Bsingle%2BPhase%2B2025.03.11.pdf#page=3.

### 10.2 iX700M 400-V modular family — official DC24V control-power evidence; Ver.1.4 manual still inaccessible

The official LS Mecapion product presentation **“서보 드라이브 신제품 소개(iX7M, iX700M)”** (presentation metadata dated 2024-04-01) gives a more specific iX700M architecture reference than the manual-index metadata alone:

- The iX700M connection-view labels the control-power input **DC24V / DC24G**; it does not label this interface C1/C2 in the shown connection diagram.
- The Converter (Power) Unit description says the main supply is 3-phase AC 380–480 V, rectified to a DC bus of 535–675 V, while a separate DC24V control input is passed through the bus-bar to the Drive Unit.
- The Drive Unit description says it uses the DC24V control-power bus and has a motor-brake output rated DC24V, 2 A maximum. That brake-output rating is not the input-current or power rating of the control supply.

This supports only the **nominal DC24V control-power architecture shown in that official presentation**. It does not establish the permitted DC input range/tolerance, input current or continuous/peak power, polarity/reverse protection, sequencing/hold-up/brownout, transient/EMI limits, temperature range, or galvanic-isolation relationship to the AC/DC power stage. The presentation does not provide C1/C2 input specifications; do not relabel DC24V/DC24G as C1/C2.

The official LS Mecapion manual library separately lists **iX700M DRIVE 400[V] Manual Ver.1.4**, uploaded 2026-09-16. The detail page identifies attachment `[LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf`, but following the official attachment link returned an error page stating “잘못된 접근입니다”. The Ver.1.4 manual body therefore remains uninspected. Its exact model/order-code input tolerance, startup sequence, protection and isolation details remain **TBD**.

Do not transfer iX7NH C1/C2 200–240 Vac or iX7M C1/C2 230 Vac values to iX700M. Equally, do not transfer the iX700M presentation's DC24V architecture to iX7NH, iX7M, or AEL-002 without exact product evidence.

Official sources:
- LS Mecapion, *서보 드라이브 신제품 소개(iX7M, iX700M)*, presentation dated 2024-04-01, iX700M connection-view and Converter/Drive Unit description: https://sol.ls-electric.com/uploads/document/17120093352290/%5BLS%2BELECTRIC%2B%EC%98%A4%ED%94%88%EC%84%B8%EB%AF%B8%EB%82%98%5D%2B%EC%84%9C%EB%B3%B4%2B%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C%2B%EC%8B%A0%EC%A0%9C%ED%92%88%2B%EC%86%8C%EA%B0%9C%2BiX7M_iX700M_LS%EB%A9%94%EC%B9%B4%ED%94%BC%EC%98%A8.pdf (PDF slides headed “iX700M Series_Modular Servo Drive”).
- LS Mecapion Servo manual library: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo.
- iX700M Ver.1.4 detail page and attachment metadata: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12652 (attachment download currently returns “잘못된 접근입니다”).

### 10.3 Reference-family synthesis for AEL-002

The official comparator evidence now demonstrates that control-power architecture is variant-specific: the cited iX7NH 200-V configuration and iX7M 230-V single-phase operation use separate AC control-power input arrangements, while the iX700M presentation shows a separate DC24V/DC24G control-power input alongside its 3-phase 380–480-V main converter input. These are distinct model-family examples, not interchangeable ratings or a universal iX7 design rule. None of these documents establishes galvanic isolation merely from separate terminals or supply paths.

For AEL-002's 3-phase 380-V and single-phase 220-V product variants, maintain variant-specific front-end and control-power requirements. A common low-voltage control-board rail partition may be reusable only after each AEL product variant's actual source, input range, power budget, isolation boundary, startup/fault behavior and EMC environment are defined. The iX700M DC24V evidence is a benchmark fact only; it does **not** authorize assuming a 24-V AEL-002 input. No C1/C2 AC wiring or DC24V input is added to the native KiCad controller board in this documentation-only phase. The AEL-002 upstream source contract remains TBD: do not set its source type, minimum/nominal/maximum voltage, continuous/peak power, isolation relationship, startup/hold-up/brownout, transient/EMI or ambient requirements from this iX700M comparator.
