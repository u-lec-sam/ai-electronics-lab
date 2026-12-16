# AEL-002 low-voltage control-board power topology options

**Status:** topology comparison only; no input rail, regulator, connector or supply is selected. **NO STACK / NO POWER.**

This document starts from the verified MCU configuration and conditional interface IC requirements. It does not design the 220/380-VAC power stage or assume an auxiliary rail is available.

## 1. Fixed facts and unknown inputs

### Verified from the current schematic and TI datasheet

- `+3V3_MCU` is the F280039C VDDIO/VDDA domain in the current schematic, but its external source/regulator is not implemented.
- U1 pin 73 VREGENZ is connected to GND. TI SPRSP61C Rev. C §6.12.1.2.4–6.12.1.2.5 says VREGENZ low enables the internal 1.2-V VREG supplied from VDDIO. Therefore `+1V2_CORE` is the internal VDD core rail and local decoupling domain, not an external output rail.
- Conditional interface parts may need +5V_IF (TCAN1044AV-Q1 VCC or ISO1042 VCC2) and, if isolation is selected, an isolated 5-V domain.
- GND and AGND are separate schematic nets; the physical tie point and return-current plan are not decided.

### Unknown upstream requirements

- Whether the control board receives an already-regulated 3.3-V, 5-V, 12-V, 24-V, 48-V or another auxiliary rail.
- Whether the auxiliary source is isolated from the high-voltage power stage.
- Available input power, current budget, startup profile, hold-up time, brownout thresholds and sequencing.
- Whether external gate-driver/sensor/encoder supplies are generated on this board or supplied by separate modules.
- Required isolation working voltage, insulation class, creepage/clearance, pollution degree and overvoltage category.

No option below assumes any of these values.

## 2. Candidate power-tree options

### Option A — externally regulated 3.3-V control supply

```text
External regulated +3V3_AUX (source TBD)
  -> input protection / reverse-current strategy
  -> +3V3_MCU
       -> F280039C VDDIO / VDDA
       -> compatible 3.3-V interface logic
  -> internal F280039C VREG
       -> +1V2_CORE (VDD pins only)
```

**Advantages:** few conversion stages; direct match for MCU and 3.3-V logic.

**Limitations:** does not supply 5-V-only interface candidates; relies on an upstream regulated source with specified tolerance, ripple, current, isolation and sequencing. The current schematic has no input connector or protection for this source.

### Option B — external 5-V auxiliary input with local 3.3-V conversion

```text
External regulated +5V_AUX (source TBD)
  -> input protection / filtering
  -> +5V_IF (if required by selected transceiver)
  -> 3.3-V regulator
       -> +3V3_MCU
            -> F280039C VDDIO / VDDA
            -> 3.3-V interface logic
       -> internal F280039C VREG -> +1V2_CORE
```

**Advantages:** can support both 5-V interface devices and 3.3-V MCU logic.

**Limitations:** needs 5-V source contract, regulator thermal/efficiency design, rail sequencing, noise isolation between digital/analog loads and worst-case current budget. No 5-V input source is currently defined.

### Option C — external higher-voltage auxiliary rail with local conversion

```text
External auxiliary rail (nominal voltage TBD)
  -> input fuse / reverse polarity / surge / EMI boundary
  -> buck stage -> +5V_IF (optional)
  -> buck or LDO stage -> +3V3_MCU
  -> internal F280039C VREG -> +1V2_CORE
```

This is a possible architecture if the product supplies a documented low-voltage auxiliary rail. Do not assume it is 24 V or 48 V. The actual input range, transient envelope, isolation, available power, safety class and thermal environment must be defined before selecting a buck regulator.

### Option D — isolated control / communication domains

```text
Documented auxiliary source (input and isolation TBD)
  -> primary-side protection / conversion
  -> isolated 3.3-V control domain -> +3V3_MCU -> F280039C
  -> isolated 5-V bus-side domain -> +5V_BUS_ISO -> ISO1042 VCC2
  -> optional separate gate-driver / sensor domains (requirements TBD)
```

**Advantages:** can separate controller and external bus domains when required by the system safety/EMC architecture.

**Limitations:** isolation barrier, isolated converter, working voltage, creepage/clearance, common-mode transient immunity, surge and power budget must be designed as one system. ISO1042's isolation rating alone does not define the board's safe isolation boundary. No isolation topology or supply is selected.

## 3. Interface rail dependency map

| Rail | Consumers / candidate needs | Source state | Required design checks |
|---|---|---|---|
| +3V3_MCU | F280039C VDDIO/VDDA; SN74LVC244A; AM26LV32E; INA240 if chosen; ISO1042 VCC1 / TCAN1044AV VIO if chosen | Not implemented | Input range, current, ripple, sequencing, regulator thermal, analog noise, reset release |
| +1V2_CORE | F280039C VDD pins | Internal VREG from VDDIO when VREGENZ low | VDD decoupling and VREG stability; no external loads assumed |
| +5V_IF | TCAN1044AV VCC or other 5-V interface candidate | Not implemented | Current budget, tolerance, transients, sequencing, noise and source |
| +5V_BUS_ISO | ISO1042 VCC2 if isolated CAN chosen | Not implemented | Isolated converter power, isolation class, working voltage, creepage/clearance, CMTI and fault behavior |
| Sensor excitation | External sensor/encoder, if supplied by board | Unknown | Exact sensor supply, current, cable, fault and isolation requirements |
| Gate-driver supply | Driver-side logic or isolated gate-driver domain | Outside this board definition / TBD | Exact gate-driver architecture, supply and safety boundary |

## 4. Power and reset sequencing requirements

1. All MCU supply rails must satisfy TI recommended operating conditions and ramp requirements before XRSn releases.
2. Do not drive digital or analog pins beyond rail-relative limits during power-up, power-down or when the MCU is unpowered.
3. Prevent back-power through CAN, encoder, sensor, debug and fault pins; verify Ioff and powered-off behavior for every selected IC.
4. Gate-driver enable must have a hardware-defined inactive state independent of MCU firmware.
5. A brownout or loss of any required interface supply must force the relevant interface to a defined safe state and report/latched fault behavior.
6. Isolated bus-side power must not create an unintended DC return path across the isolation barrier.
7. Define whether AGND/GND is a single-point connection, impedance-controlled connection or separate domain only after current-return and ADC-noise analysis.

## 5. What cannot be calculated yet

- Regulator VIN range, duty cycle, inductor, switch current, compensation and thermal rise.
- +3V3_MCU / +5V_IF / +5V_BUS_ISO worst-case current and margin.
- Startup/inrush and hold-up capacitance.
- Input fuse, reverse-polarity, surge and EMI filter values.
- Isolated converter power, creepage/clearance and insulation coordination.
- AGND/GND/chassis/shield connection and return-path impedance.
- Power-good/reset thresholds and sequencing timing.

These require a known upstream rail and selected interface parts. Do not choose values from a hypothetical 24-V or 48-V input.

## 6. Next selection gate

Before choosing the supply topology, the product-level control-board input contract must state:
- source type and nominal/minimum/maximum voltage;
- continuous and peak available power/current;
- isolation relationship to the high-voltage DC link, chassis/PE and external connectors;
- allowed ripple/noise and startup/brownout behavior;
- ambient temperature and cooling assumptions;
- required external interface rails and loads.

**Decision:** keep Option A–D as architecture candidates only. The current design has no implemented power source. **NO STACK / NO POWER.**

## 7. Sources

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §6.12.1.2.4–6.12.1.2.5: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI interface candidates and exact supply ranges: [AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md](AEL-002_INTERFACE_IC_CANDIDATE_SHORTLIST.md)
- Current rail and isolation dependencies: [AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md](AEL-002_INTERFACE_POWER_DOMAIN_PLAN.md)
