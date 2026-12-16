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


## 2026-12-03 source-backed comparison: 3.3-V supervisor candidates

### MCU constraints that the supervisor must satisfy

TI SPRSP61C Rev. C §6.4 and §6.12 establish:
- With internal BOR enabled (the default), VDDIO/VDDA recommended minimum is (V_{BOR-VDDIO(MAX)} + V_{BOR-VDDIO-GB}). The electrical table gives the falling BOR range 2.81–3.00 V and the recommended guardband is 0.10 V typical; use **3.10 V** as the conservative design-review boundary, not merely the 3.00-V BOR maximum.
- VDDIO/VDDA nominal is 3.3 V and maximum is 3.63 V. Power ramp-up must be 8–100 mV/µs; ramp-down 20–100 mV/µs.
- XRSn is PZ pin 2, I/OD. TI requires an external pull-up from **2.2 kΩ to 10 kΩ** to VDDIO, an optional filter capacitor no larger than 100 nF, and external reset sources must be open-drain. The 10-kΩ upper bound also preserves watchdog ability to pull XRSn low within 512 OSCCLK cycles.
- The internal POR/BOR monitors hold XRSn low until supplies are valid. The silicon erratum warns of multiple XRSn pulses in the 2.45–3.00-V region; the external supervisor is intended to assert before the 3.10-V guardband boundary.

### Candidate threshold comparison

All bounds below use the maximum full-temperature datasheet accuracy, not typical values. A reset-release comparison is made against the positive-going threshold where the datasheet provides separate VITP.

| Candidate | Falling threshold worst case | Rising/release threshold worst case | XRSn pull-up compatibility | Disposition |
|---|---:|---:|---|---|
| TPS3808G33DBVR | 3.07 V × (1 ± 1.5%) = 3.02395–3.11605 V | Conservative 3.11605 V + 2.5% × 3.07 V = 3.19280 V | RESET pull-up 10–200 kΩ; use 10 kΩ overlap | Does not guarantee assertion above 3.10 V; release needs rail minimum >3.193 V |
| TLV803E 3.08-V variant | 3.08 V × (1 ± 2%) = 3.01840–3.14160 V | Conservative 3.14160 V × (1 + 1.5%) = 3.18872 V | Open-drain; use 10 kΩ pending exact orderable variant review | Does not guarantee assertion above 3.10 V |
| **TPS389033DSET** | 3.17 V × (1 ± 1%) = **3.13830–3.20170 V** | 3.189 V × (1 + 1%) = **3.22089 V max** | RESET open-drain, 10 kΩ–1 MΩ pin-function guidance; 10 kΩ overlap | **Preferred conditional candidate**, not selected |

TPS389033DSET is listed by TI as Active / Production, WSON (DSE) 6-pin, −40 to 125 °C. It has VDD/SENSE operating range 1.5–5.5 V, open-drain RESET, 1% max threshold accuracy, 0.325–0.825% hysteresis, and programmable CT delay. RESET may be pulled up to 5.5 V; use the common MCU 3.3-V rail. Pin order for the DSE package is SENSE=1, GND=2, MR=3, VDD=4, CT=5, RESET=6.

### Rail requirement derived from the conditional TPS389033 candidate

For the preferred candidate:
- Minimum falling trip = 3.13830 V, which is **38.30 mV above** the 3.10-V review boundary.
- Maximum rising release = 3.22089 V.
- A 3.3-V rail with an all-inclusive ±1% limit would be 3.267–3.333 V; the low limit is **46.11 mV above** the maximum release threshold and the high limit is below the MCU's 3.63-V maximum.
- At ±2%, the 3.234-V low limit is only **13.11 mV above** maximum release. That margin is too small to accept without a quantified ripple/transient/noise budget.
- Therefore record **3.3 V ±1% inclusive of line, load, temperature, ripple and specified transients** as a proposed upstream rail requirement for feasibility work only. It is not an established source guarantee; no regulator MPN is selected. If the source cannot guarantee this all-inclusive window, re-evaluate the threshold or use a separately monitored tighter rail.

### Reset pull-up, loading and timing

- Current schematic R1=4.7 kΩ is within the MCU's 2.2–10-kΩ requirement, but it is below the conservative 10-kΩ minimum stated for the TPS3890 RESET pull-up. If TPS389033DSET is later selected, set the common XRSn pull-up to **10 kΩ**; this is the single overlap point between the MCU and supervisor requirements. At 3.333 V and a 0.25-V low output, the nominal worst-case pull-up current is approximately (3.333−0.25)/10k = **0.308 mA**. Recheck the watchdog low-level requirement, debugger loading and total leakage before schematic change.
- The RESET output is open-drain and can be wire-ORed with the MCU's own open-drain XRSn output and the 20-pin debug header reset source. Do not add any push-pull reset driver.
- TPS3890 CT-open SENSE-falling and SENSE-rising propagation figures (18 µs / 25 µs at 3.3 V) and startup delay (325 µs) are typical, not guaranteed min/max values. If a guaranteed minimum hold interval is required, use the CT equation with worst-case ICT(MAX)=1.35 µA and VCT(MIN)=1.17 V. TI's own worked example derives 1.149 nF minimum for a 1-ms delay; with ±20% capacitor tolerance it specifies at least 1.5 nF. That example is for F2833x and is a sizing method, **not** an F28003x-approved delay choice. Keep CT/C10 unselected until the exact power ramp, reset-release sequencing and firmware boot contract are defined.
- F28003x specifies XRSn warm-reset low pulse ≥3.2 µs and boot-mode-pin hold time 1.5 ms. The latter is a boot-pin stability requirement, not permission to replace the full reset/power-sequence review with a guessed RC. The current design preserves zero-pin Flash boot and has no external boot strap bank.
- Keep the supervisor on the same regulated +3V3_MCU/VDDIO rail and ground reference as the MCU. Do not use raw XRSn to reset other ICs; create a separate supervised reset distribution only after the external-device power domains are known.

### Decision

TPS389033DSET is now the strongest **conditional** candidate because its worst-case falling threshold exceeds the 3.10-V review boundary while its worst-case rising threshold can fit under a tightly specified 3.3-V rail. It is not selected and has not been added to KiCad. Blockers: guaranteed all-inclusive rail limits and ripple, CT delay requirement, exact reset net loading, footprint/land-pattern review, and full reset power-sequence verification. Keep R1=4.7 kΩ and C10 DNP unchanged in the native schematic until those gates close.

**NO STACK / NO POWER.**
