# AEL-002 F280039C native control-board capture baseline

**상태:** Native KiCad schematic + placement-only PCB checkpoint; preliminary, not released.  
**검토 기준 candidate branch SHA:** `89c4fe76ba54c48e089c5c77bf5cf93b3ad1c359`.  
**안전 경계:** **NO STACK / NO POWER**. This record is a CAD/netlist audit, not permission to assemble, power or drive a motor.

## 1. Exact native CAD artifacts

| Artifact | Repository path | Current blob SHA |
|---|---|---|
| Schematic | `hardware/AEL-002_CONTROL_BOARD.kicad_sch` | `f63c55ba3bf5e637eb0c0ddfb3cac8558289359b` |
| PCB | `hardware/AEL-002_CONTROL_BOARD.kicad_pcb` | `662b80e693c3c0debc59aaa4768cbb97e9f2dc00` |

These are the current candidate CAD blobs with C11 changed to the provisional TDK 4.7 µF / 0805 footprint. The current PCB blob has not yet received exact-head KiCad validation.

## 2. What is actually captured

The schematic contains 14 placed components: U1 (TMS320F280039C PZ symbol), C1–C11, R1 and R2. The intended capture scope is MCU supply/reference pins, reset, JTAG TMS pull-up and local decoupling. It does not contain the complete external motor-control interface.

| Reference | Value / role | Pad 1 net | Pad 2 net | Notes |
|---|---|---|---|---|
| C1 | 100 nF, VDDIO local decoupling | +3V3_MCU | GND | 0603 candidate |
| C2 | 100 nF, VDDIO local decoupling | +3V3_MCU | GND | 0603 candidate |
| C3 | 100 nF, VDDIO local decoupling | +3V3_MCU | GND | 0603 candidate |
| C4 | 100 nF, VDDIO local decoupling | +3V3_MCU | GND | 0603 candidate |
| C5 | 2.2 µF, VDDA local decoupling | +3V3_MCU | AGND | AGND/GND tie not yet defined |
| C6 | 3.3 µF candidate, VDD decoupling | +1V2_CORE | GND | DC-bias derating TBD |
| C7 | 3.3 µF candidate, VDD decoupling | +1V2_CORE | GND | DC-bias derating TBD |
| C8 | 3.3 µF candidate, VDD decoupling | +1V2_CORE | GND | DC-bias derating TBD |
| C9 | 3.3 µF candidate, VDD decoupling | +1V2_CORE | GND | DC-bias derating TBD |
| C10 | 100 nF DNP optional XRSn filter | MCU_XRSN | GND | Optional only; reset timing review required |
| C11 | 4.7 µF nominal VREF bypass candidate | ADC_VREFHI_TBD | AGND | TDK C2012X7R1A475K125AC provisional; 0805; effective C approval pending |
| R1 | 4.7 kΩ XRSn pull-up | +3V3_MCU | MCU_XRSN | Candidate value; open-drain reset behavior retained |
| R2 | 2.2 kΩ JTAG TMS pull-up | +3V3_MCU | JTAG_TMS | Candidate value |

The exported netlist showed C5's return as AGND while the other listed local decouplers return to GND. No schematic evidence establishes an AGND-to-GND tie; do not silently merge these nets. The tie/return strategy remains a PCB-layout decision requiring TI guidance and return-current review.

## 3. KiCad evidence history and current exact-head status

- Historical Push run #46788590952 on SHA `4b248f6d550101f12405e1ed2648cddb82e7fc32`: the 13-component baseline passed its separate KiCad job with 43 schematic pin-net assignments, ERC 0/0, DRC 0 geometry violations / 37 unconnected pads / 0 footprint errors. The overall Push run was cancelled because scaffold reached 30 minutes.
- Intermediate PR CI [#46808670972](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46808670972) on SHA `0dd9c49f46c0244023503c7f8b80c5c7482904b9`: 47/47 schematic pin-net assignments across 14 components; 47/47 PCB pad-net assignments across 14 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations / 40 unconnected pad islands / 0 footprint errors. That run used the earlier C11 0603 footprint at its prior location.
- The current candidate replaces C11 with a provisional 0805 footprint and moves it adjacent to U1 VREF pins. The schematic/net mapping is unchanged, but the PCB blob and footprint geometry changed after run #46808670972. Its DRC evidence does **not** validate the current 0805 geometry.
- Exact-head KiCad CI for the current PCB blob `662b80e693c3c0debc59aaa4768cbb97e9f2dc00` is pending. Do not claim current ERC/DRC success until the new exact SHA job completes.

The prior KiCad results are limited to schematic/netlist and placement geometry. No copper routing, manufacturing release, powered validation or physical safety is claimed.

## 4. MCU-side pin/function map currently represented as design intent

| Function | MCU resource | PZ package pin | Current status |
|---|---|---:|---|
| U/V/W complementary PWM | GPIO0/1, GPIO2/3, GPIO4/5 | 79/78, 77/76, 75/89 | Candidate pinmux; external gate-driver contract TBD |
| Phase-current inputs | ADCINA0 / ADCINB0 / ADCINC0 | 23 / 41 / 20 | Sensor range, AFE, RC and sampling contract TBD |
| DC bus feedback | ADCINA1 | 22 | Measurement/isolation topology TBD; no HV connection approved |
| Temperature | ADCINA2 | 17 | Sensor and diagnostic contract TBD |
| Encoder A/B/INDEX | GPIO6 / GPIO7 / GPIO9, eQEP1 mux 5 | 97 / 84 / 90 | Receiver, voltage standard and cable TBD |
| MCAN TX/RX | GPIO60 / GPIO61, mux 3 | 44 / 91 | Transceiver and bus-side contract TBD |
| JTAG TCK/TMS/TDI/TDO | Dedicated/debug mux | 60 / 62 / 63 / 61 | Header, target reference and pull policy TBD |
| XRSn | Reset pin | 2 | Open-drain reset; independent supervisor for other ICs TBD |
| VREGENZ | Internal regulator control | 73 | Low for internal VREG; schematic tie to VSS must remain source-backed |

This table records MCU-side intent only. It does not approve external voltage levels, connector pinouts, gate-driver signals, encoder wiring, CAN bus connection or DC-bus sensing. Do not drive a MCU pin directly from an unspecified external source.

## 5. Remaining design gates

1. Reconcile C5 AGND and the digital GND return using the selected datasheet/layout strategy; do not create an arbitrary net tie.
2. Verify the provisional LQFP100 footprint pad geometry against TI's exact package drawing before footprint release.
3. Recheck all power/reference pins, VREGENZ, XRSn, boot and JTAG contracts against SPRSP61C Rev. C and applicable silicon errata.
4. Complete external PWM/fault, ADC/sensor, eQEP/encoder and MCAN connector contracts only after the external equipment electrical requirements are known.
5. Generate and review C2000Ware 26.02.00.00.LTS SysConfig output for the exact TMS320F280039C / 100PZ device. The installer/export approval was not available in the previous checkpoint; no generated .syscfg output or target build is claimed.
6. Complete schematic ERC, PCB DRC, pin-to-pad mapping, BOM, footprint audit and routing only as separate documented gates. Physical assembly and power-up remain prohibited.

## 6. Primary references

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, *TMS320F28003x Real-Time MCUs Silicon Errata*, SPRZ496E Rev. E: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf
- Project source-backed design basis: `design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md`, `hardware/F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md`, `hardware/F280039C_CONNECTOR_CONTRACTS.md`.

**Release state:** Preliminary native capture only. **NO STACK / NO POWER.**


## 7. PZ package footprint status

The current U1 footprint is `AEL_F28003x:TMS320F280039C_PZ_LQFP100_PROVISIONAL`. TI SPRSP61C Rev. C confirms PZ/LQFP/100, 16 mm × 16 mm package envelope including leads and 14 mm × 14 mm nominal body. The reviewed TI package-material A0/B0/K0 dimensions are tape-carrier cavity data, not PCB pad dimensions. A generic TI PJM / R-PQFP-G100 drawing was not proven equivalent to PZ. See `F280039C_PZ_PACKAGE_FOOTPRINT_AUDIT.md`; exact PZ land pattern remains TBD.

## 9. VREFHI / VREFLO source-backed capture update

TI SPRSP61C Rev. C Table 5-1 identifies VREFHI on PZ pins 24/25 and VREFLO on 26/27, and requires at least 2.2 µF directly between the reference pins close to the MCU in either internal or external reference mode. C11 has been added to the native schematic and placement-only PCB from `ADC_VREFHI_TBD` to `AGND`; both VREFHI pins share the TBD net. The current 0805 footprint is based on the TDK 4.7 µF candidate but remains provisional until the approval sheet and effective capacitance under bias/temperature are confirmed. Internal 2.5-V, internal 3.3-V-range, and external-reference modes remain open pending sensor range/accuracy requirements. See `F280039C_VREF_REFERENCE_DESIGN_GATE.md`. The C11 schematic/PCB change awaits exact-head KiCad CI; no ERC/DRC pass is claimed for it yet.


## 10. C11 and U1 VREFHI pad-net mapping

| Object | Pin/pad | Net |
|---|---:|---|
| U1 | 24 | ADC_VREFHI_TBD |
| U1 | 25 | ADC_VREFHI_TBD |
| U1 | 26 | AGND (VREFLO) |
| U1 | 27 | AGND (VREFLO) |
| C11 | 1 | ADC_VREFHI_TBD |
| C11 | 2 | AGND |

The 47/47 schematic and PCB pad-net mapping was validated on the prior 0603 checkpoint SHA 0dd9. U1 pads 24/25 are now assigned to net 7 ADC_VREFHI_TBD, and C11 pad 1 shares that net while pad 2 returns to AGND. The current 0805 footprint preserves the same two pad numbers and net assignments, but exact-head KiCad must revalidate the new footprint/placement.

## 12. C11 placement and footprint refinement

C11's previous placement at PCB coordinate (91,108), rotated 180°, was found to overlap the provisional U1 courtyard. The current corrective candidate is (90.5,107), rotated 90°, with pad 1 (ADC_VREFHI_TBD) facing U1 VREFHI pins 24/25. This geometry is provisional and must be confirmed by exact-head KiCad DRC. Its footprint was upgraded from 0603 to a provisional custom 0805 nominal land pattern to support a 4.7 µF candidate. The schematic and pad-net mapping are unchanged, but the PCB blob and footprint geometry changed after the prior exact KiCad run. Current exact-head KiCad netlist/ERC/DRC must re-confirm it. No copper routing was added.

## 13. C11 candidate component and footprint

TDK C2012X7R1A475K125AC is recorded as a provisional candidate: 4.7 µF ±10%, 10 VDC, X7R ±15%, 0805 (2012), 2.00×1.25×1.25 mm, production status. TDK's reference DC-bias curve is about -8% at 3.2 V (nominal typical estimate ≈4.32 µF). This curve is reference data, not a guaranteed combined worst-case. The 0805 footprint AEL_Passives:C_0805_2012Metric is now used for C11, with VREFHI pad 1 facing U1. Manufacturer approval-sheet confirmation of bias/temperature/tolerance margin above 2.2 µF remains an open release gate; MPN_STATUS remains PROVISIONAL.


TDK's product page classifies the candidate as Commercial Grade and AEC-Q200 = NO. Reflow land-pattern ranges are PA 0.90–1.20 mm, PB 0.70–0.90 mm and PC 0.90–1.20 mm. The custom 0805 footprint currently uses 1.0×1.25 mm pads and 0.9 mm gap; its geometry must be compared directly with the manufacturer PA/PB/PC drawing before release. The candidate is not suitable if an automotive-qualified component is required.


## 14. Current 0805 footprint geometry gate

The custom footprint uses the midpoint of TDK's reflow ranges: PA (pad gap) 1.05 mm, PB (pad width) 0.80 mm, PC (pad length) 1.05 mm. Each pad is 0.80×1.05 mm at ±0.925 mm center offset. Exact KiCad DRC and assembly review remain required. Current DRC must show 0 geometric violations and the expected 40 unconnected pad islands; any count or geometry difference must be investigated rather than accepted by changing thresholds.


C11의 일반 KiCad 0805 3D model은 실제 후보 부품 두께 1.25 mm와 다를 수 있어 연결하지 않았다. 제조사 exact 3D model이 확보되기 전까지 2D land pattern만 사용한다.


## 15. C11 0805 DRC failure diagnosis and corrective candidate (2026-12-02)

- PR-triggered run #1459 (workflow run ID 46812310240) on synthetic merge SHA 43f5b16668481d565375e6f5bf89362847ee900d checked out the prior PR head 3460e3c... and exported/validated 47 schematic pin-to-net assignments across 14 components; 47/47 PCB pad-net assignments matched and ERC passed.
- KiCad DRC reported exactly two violations: `courtyards_overlap` between U1 at (100,100) and C11 at (91,108), and `lib_footprint_mismatch` for C11's `AEL_Passives:C_0805_2012Metric`. The report separately listed 40 unconnected pads, which are expected at the placement-only no-copper stage. The placement validator correctly rejected the two unexpected categories; do not suppress them or change its allowed-category/40-pad assertions.
- Geometric diagnosis: U1's provisional courtyard is a 16.6 mm square (±8.3 mm around its origin). The 3.0 × 1.9 mm C11 courtyard at (91,108), 180°, intruded into U1's left/bottom courtyard corner. Corrective placement candidate: C11 at (90.5,107), 90°. With the footprint's 3.0 × 1.9 mm courtyard rotated 90°, its horizontal half-span is 0.95 mm; right edge = 91.45 mm, versus U1's left courtyard edge = 91.7 mm, leaving 0.25 mm horizontal clearance. Pad 1 remains on ADC_VREFHI_TBD and faces the U1 VREF pins. This is a CAD geometry calculation, not a manufacturing approval.
- Footprint-library diagnosis: the embedded C11 footprint's TDK-specific `descr` and `tags` differed from the custom library copy even though pad numbers and nominal pad geometry matched. The library metadata was aligned with the embedded footprint; pad geometry was not widened or reduced. Exact-head DRC must confirm whether this resolves KiCad's library mismatch warning.
- Added a repository regression test for C11's placement clearance and embedded/library metadata consistency. It has not yet been executed by exact-head CI.
- C11 remains a provisional TDK C2012X7R1A475K125AC 4.7 µF / 10 V / X7R 0805 candidate. Effective capacitance under combined bias/temperature/tolerance and exact TI package land-pattern approval remain open. No copper routing, assembly, power or hardware test is authorized.
- Current corrective PCB blob: `2a7b1a715331a927f60dc381a4a621ce8e3e5845`; exact-head KiCad DRC is pending and must be inspected before claiming the fix.

**NO STACK / NO POWER.**



## 14. Exact-head KiCad CI result and C11 silk/footprint follow-up (2026-12-02)

PR workflow run #1554 / ID `46825754407` checked out exact PR HEAD `d707205e3c69cb1a205f6b897ab911f2613756ca`. Its KiCad job (ID `143273443458`) exported the schematic netlist and matched 47/47 pin-to-net assignments across 14 footprints; ERC reported 0 errors / 0 warnings. DRC reported 3 violations and 40 unconnected pads (expected at this placement-only/no-copper checkpoint):

- `silk_overlap`: C11 reference field at (88.8500,107.0000) overlaps a C11 F.Silkscreen segment at (89.7650,107.1800).
- `silk_over_copper`: C11 reference field at (88.8500,107.0000) is clipped by solder mask.
- `lib_footprint_mismatch`: C11 `C_0805_2012Metric` differs from the AEL_Passives library copy.

The previous courtyard overlap is absent from this exact report. The 40 unconnected pads remain expected and are not being suppressed. DRC artifact ID: `15578340647` (run #1554).

Corrective candidate after this run: moved both embedded C11 reference field and library reference field from local y=-1.65 mm to y=-3.0 mm (world x≈87.5 mm after 90° rotation), away from the reported C11 silk/copper overlap. Aligned library value field to the placed candidate value `4.7uF` to remove another possible embedded/library field mismatch. The library-mismatch cause is not proven yet; exact-head DRC must determine whether this resolves it. Added contract assertions for the reference/value field alignment. This is not yet validated.

Native board is still a placement-only checkpoint: no copper routing, no manufacturing release, no assembly, no power. The C11 MPN/effective capacitance and custom land-pattern approval remain open.
