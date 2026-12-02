# F280039C VREFHI / VREFLO reference design gate

Status: source-backed preliminary capture requirement; reference mode and external reference source remain TBD.

## Exact target and package pins

Target is TMS320F280039C in the PZ 100-pin package. TI datasheet SPRSP61C Rev. C, Table 5-1, identifies VREFHI at PZ pins 24 and 25 and VREFLO at pins 26 and 27. The datasheet requires at least 2.2 µF between VREFHI and VREFLO, placed as close to the device as possible, in either internal or external reference mode.

The native schematic now connects both VREFHI pins to `ADC_VREFHI_TBD`, retains VREFLO on AGND/VSSA, and captures C11 as a 2.2 µF minimum candidate between those nets. The PCB has a corresponding placement-only footprint and pad-net assignment. Its 0603 footprint is provisional only; effective capacitance under DC bias, voltage rating, dielectric, tolerance, ESR/ESL, temperature and package size must be checked against an actual capacitor datasheet before release. No MPN is selected.

## Reference-mode options

| Mode | VREFHI behavior / nominal value | ADC conversion range | Design implications |
|---|---|---|---|
| Internal 2.5 V range | Device drives about 2.5 V on VREFHI | 0 to 2.5 V | Do not drive an external source into VREFHI |
| Internal 3.3 V range | Device drives about 1.65 V on VREFHI | 0 to 3.3 V | VREFHI voltage is not 3.3 V; it is the internal reference output |
| External reference | Drive VREFHI externally; datasheet operating table specifies 2.4 V minimum and up to VDDA, with 2.5 V or 3.0 V typical options | VREFLO to VREFHI | Requires a selected reference IC, supply/noise/accuracy/temperature analysis and startup sequencing |

TI's F28003x Hardware Design Guide SPRACZ9A, §3.3.3, states that the internal reference modes are 1.65 V output for the 0–3.3 V conversion range and 2.5 V output for the 0–2.5 V range; external mode requires an external source and the 2.2 µF capacitor between VREFHI/VREFLO. The exact target datasheet remains the authority for device limits.

## Firmware and analog front-end contract

- DriverLib `ADC_setVREF()` selects internal or external mode and the 2.5 V / 3.3 V range. The range argument is ignored in external mode.
- TI DriverLib documentation states the reference configuration is common across all ADC instances on this device; do not configure ADC modules with conflicting reference modes.
- Sensor full-scale, current/voltage divider ratios, ADC channel selection, acquisition window, source impedance, amplifier settling, clamp leakage, anti-alias filter and calibration requirements must be closed before selecting the reference mode.
- Keep VREFHI below VDDA + 0.3 V. This is an absolute functional boundary, not a design target.
- VREFLO returns to VSSA/AGND. The AGND-to-GND tie remains a separate PCB return-current decision and is not silently bridged by this capture.

## Release gates

1. Select internal or external reference only after sensor ranges, required accuracy and calibration architecture are defined.
2. For external mode, select an exact reference IC and verify output noise, initial accuracy, drift, load stability, source impedance, startup and fault behavior.
3. Select C11's actual MPN/package so effective capacitance is at least 2.2 µF at the relevant DC bias and temperature; verify its voltage and lifetime ratings.
4. Re-run schematic netlist export, pin-to-net and PCB pad-net validation, ERC and placement DRC on the exact commit.
5. Generate and inspect the exact TMS320F280039C / F28003x_100PZ SysConfig project when C2000Ware 26.02.00.00.LTS installation/export approval is available. No SysConfig generation or target build is claimed now.

**NO STACK / NO POWER.** This is a schematic/documentation checkpoint only. No physical assembly, energization, motor drive or local-device access.


## Exact KiCad capture validation

PR CI #46808670972 on SHA `0dd9c49f46c0244023503c7f8b80c5c7482904b9` verified 47/47 schematic pin-net assignments and 47/47 PCB pad-net matches across 14 footprints, ERC 0 errors/0 warnings, DRC 0 geometric violations, 40 expected unrouted pad islands and 0 footprint errors. See report artifact 15570271887. This verifies only the schematic/netlist and placement-only PCB geometry; it does not verify C11 effective capacitance, the actual capacitor MPN, routing, EMC, electrical operation or powered hardware.
