# AEL-002 F280039C native control-board capture baseline

**상태:** Native KiCad schematic + placement-only PCB checkpoint; preliminary, not released.  
**검토 기준 branch SHA:** `02eeeed724e890ea9bd0cdce13467270ff7fc28a` (the schematic and PCB blobs below are unchanged from the earlier exact-head KiCad CI candidate).  
**안전 경계:** **NO STACK / NO POWER**. This record is a CAD/netlist audit, not permission to assemble, power or drive a motor.

## 1. Exact native CAD artifacts

| Artifact | Repository path | Blob SHA at reviewed HEAD |
|---|---|---|
| Schematic | `hardware/AEL-002_CONTROL_BOARD.kicad_sch` | `b5df1e42e4a435ed6a669d79b593090a74f1183b` |
| PCB | `hardware/AEL-002_CONTROL_BOARD.kicad_pcb` | `6aab3dfc07743f5180d77fda08b6a20f0571b421` |

The schematic and PCB blob SHAs are identical at the earlier validated candidate `4b248f6d550101f12405e1ed2648cddb82e7fc32` and the documentation descendant `02eeeed724e890ea9bd0cdce13467270ff7fc28a`. Therefore the KiCad CI evidence below applies to these unchanged CAD file contents; it is not a new KiCad run on a later documentation-only commit.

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

## 3. Exact-head KiCad CI evidence inherited by unchanged CAD blobs

Push run #46788590952 on candidate SHA `4b248f6d550101f12405e1ed2648cddb82e7fc32` completed overall as Cancelled because the scaffold job hit its 30-minute limit. Its separate KiCad job succeeded:

- 43 intended schematic pin-to-net assignments across 13 components.
- 47 corresponding PCB pad-net assignments across 14 footprints (validated on prior 0603 placement SHA 0dd9; new 0805 footprint/placement revalidation pending).
- ERC: 0 errors, 0 warnings.
- Prior 13-component baseline DRC: 0 geometric violations, 37 unconnected pads, 0 footprint errors.
- C11 adds two unconnected placement-only pads. The new 14-component checkpoint therefore expects 40 unrouted pads; exact-head KiCad CI must re-confirm 0 geometry violations, 40 expected unrouted pads and 0 footprint errors after the 0805 footprint update.

The KiCad job result is successful for the stated checks only. It does not mean the board is routed, manufacturable, electrically complete, powered, thermally validated or safe. The overall Push run is not green because scaffold was cancelled.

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


## 10. C11 and U1 VREFHI pad-net mapping — pending exact-head KiCad validation

| Object | Pin/pad | Net |
|---|---:|---|
| U1 | 24 | ADC_VREFHI_TBD |
| U1 | 25 | ADC_VREFHI_TBD |
| U1 | 26 | AGND (VREFLO) |
| U1 | 27 | AGND (VREFLO) |
| C11 | 1 | ADC_VREFHI_TBD |
| C11 | 2 | AGND |

The initial C11 KiCad run confirmed 47 schematic pin-to-net assignments across 14 components, but PCB comparison correctly failed because U1 footprint pads 24/25 were still net 0. Both pads have now been assigned to `ADC_VREFHI_TBD`. The previous 0603 checkpoint predicted and then verified **40** unconnected pad islands after the new three-pad VREF net and C11 AGND pad were accounted for. The subsequent 0805 footprint/placement change requires a fresh exact-head DRC run.


## 12. C11 placement refinement after the verified checkpoint

After the exact KiCad run on SHA 0dd9c49f46c0244023503c7f8b80c5c7482904b9, C11 was moved to (91, 108, 180°) so VREFHI pad 1 faces U1 pins 24/25. The footprint was then upgraded from 0603 to a provisional 0805 nominal land pattern for the TDK 4.7 µF candidate. The schematic and pad-net mapping remain the same, but the PCB blob and footprint geometry changed; the earlier DRC result does not validate the current 0805 placement. Exact-head KiCad netlist/ERC/DRC must re-confirm it. No copper routing was added.


## 13. C11 candidate component and footprint

TDK C2012X7R1A475K125AC is recorded as a provisional candidate: 4.7 µF ±10%, 10 VDC, X7R ±15%, 0805 (2012), 2.00×1.25×1.25 mm, production status. TDK's reference DC-bias curve is about -8% at 3.2 V (nominal typical estimate ≈4.32 µF). This curve is reference data, not a guaranteed combined worst-case. The 0805 footprint AEL_Passives:C_0805_2012Metric is now used for C11, with VREFHI pad 1 facing U1. Manufacturer approval-sheet confirmation of bias/temperature/tolerance margin above 2.2 µF remains an open release gate; MPN_STATUS remains PROVISIONAL.


TDK's product page classifies the candidate as Commercial Grade and AEC-Q200 = NO. Reflow land-pattern ranges are PA 0.90–1.20 mm, PB 0.70–0.90 mm and PC 0.90–1.20 mm. The custom 0805 footprint currently uses 1.0×1.25 mm pads and 0.9 mm gap; its geometry must be compared directly with the manufacturer PA/PB/PC drawing before release. The candidate is not suitable if an automotive-qualified component is required.
