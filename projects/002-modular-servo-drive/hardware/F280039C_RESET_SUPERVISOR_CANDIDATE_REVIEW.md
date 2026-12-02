# F280039C reset-supervisor candidate review

**Status:** conditional candidate only; not selected and not yet placed in the native schematic.  
**Target:** supervise the 3.3V MCU/VDDIO rail and pull the F280039C XRSn net low before the device enters the 2.45–3.0V erratum region.

## Candidate: TI TPS3808G33DBVR

Official sources:
- [TPS3808 datasheet SBVS050N Rev.N, August 2026](https://www.ti.com/lit/ds/symlink/tps3808.pdf)
- [TPS3808 product page](https://www.ti.com/product/TPS3808)
- Exact orderable candidate: TPS3808G33DBVR, DBV (6-pin SOT-23), 2.90mm × 1.60mm nominal package.

Datasheet facts:
- Fixed 3.3V-rail variant, nominal negative-going SENSE threshold VIT = 3.07V (Table 4-1).
- For fixed versions with VIT ≤ 3.3V, threshold accuracy is -1.5% / +1.5% maximum and ±0.5% typical over -40°C to 125°C (Table 6-5).
- Fixed-version hysteresis is 1% typical and 2.5% maximum of VIT.
- RESET is active-low open-drain. TI specifies a 10kΩ to 200kΩ pull-up resistor.
- CT left open gives 12ms minimum / 20ms typical / 28ms maximum reset delay. A CT capacitor allows a programmable delay; do not add one without timing analysis.
- MR is active-low with an internal 90kΩ pull-up.
- VDD operating range is 1.7V to 6.5V; TI recommends a 0.1µF ceramic bypass capacitor close to VDD.
- DBV pin map: 1 RESET, 2 GND, 3 /MR, 4 CT, 5 SENSE, 6 VDD.

## Threshold and margin calculation

Nominal VIT = 3.07V.

Worst-case threshold bounds from ±1.5%:
- VIT(min) = 3.07 × 0.985 = **3.02395V**
- VIT(max) = 3.07 × 1.015 = **3.11605V**

Worst-case hysteresis maximum:
- VHYS(max) = 3.07 × 0.025 = **76.75mV**
- Conservative upper release level ≈ 3.11605V + 0.07675V = **3.1928V**

This is above the F280039C erratum's 3.0V boundary on the falling threshold (minimum assert threshold ≈3.024V), but the release margin depends on the actual MCU rail minimum:
- If the 3.3V rail is ±5%, minimum = 3.135V, below the conservative 3.193V release level. Reset release is not guaranteed at the low rail limit.
- If the 3.3V rail is ±2%, minimum = 3.234V, leaving about 41mV above the conservative release level before ripple/noise allowance.

Therefore this candidate is **not approved** until the 3.3V regulator's full line/load/temperature tolerance, transient droop and ripple are specified. A ±2% rail and a separately budgeted ripple limit are an AEL design target only, not an established hardware fact.

## Proposed connection if later approved

| TPS3808 pin | Candidate connection |
|---|---|
| 1 RESET | MCU_XRSN, open-drain wired-AND with MCU reset and JTAG reset |
| 2 GND | GND_MCU |
| 3 /MR | Leave open (internal pull-up) or connect to a deliberate active-low service reset |
| 4 CT | Leave open for nominal 20ms delay |
| 5 SENSE | +3V3_MCU |
| 6 VDD | +3V3_MCU with 0.1µF local bypass |

**R1 impact:** current schematic R1 = 4.7kΩ. This meets the F280039C XRSn pull-up recommendation but is below the TPS3808 RESET pull-up recommendation. If TPS3808G33DBVR is selected, use **10kΩ** (the overlap between the two device requirements) and recheck reset rise time, debugger loading and leakage.

**C10:** retain DNP until the supervisor's CT delay and the MCU's reset timing are reviewed together. Do not add a large XRSn RC delay on top of the supervisor delay.

## Decision and blockers

- Candidate is electrically plausible but not selected due to the unresolved MCU rail tolerance/ripple and conservative release-threshold margin.
- Exact distributor availability and lifecycle must be checked at BOM release; no stock assumption is made.
- No supervisor symbol/footprint has been added. The existing R1=4.7k and C10 DNP remain unchanged.
- Next: define the +3V3_MCU regulator tolerance, ripple/transient budget and startup ramp; compare alternate supervisors if ±2% cannot be guaranteed; then add the exact reviewed symbol/footprint and rerun ERC/DRC.

**Safety:** NO STACK / NO POWER. This review authorizes no assembly or energization.
