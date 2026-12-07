# AEL-002 CTRL-03 ADC SOC scheduling proposal

**Document ID:** AEL2-CTRL03-ADC-005 Rev.A0  
**Status:** source-backed timing architecture candidate; no clock/SOC/ACQPS values released  
**Scope:** F280039C 100-PZ, IA/IB/IC/VBUS acquisition  
**Safety:** **NO-CHARGE. NO STACK / NO POWER.**

## 1. Proposed acquisition architecture

Use the candidate pin/channel allocation in `AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md`:

| Signal | ADC module/channel | Candidate SOC | Trigger class | Priority |
|---|---|---:|---|---|
| IA | ADCA / A0 | SOC0 | Common ePWM current-sample event | High-priority candidate |
| IB | ADCB / B0 | SOC0 | Same common ePWM event | High-priority candidate |
| IC | ADCC / C0 | SOC0 | Same common ePWM event | High-priority candidate |
| VBUS | ADCA / A1 | SOC1 | Slower ePWM event or same event after SOC0 | Lower-priority candidate |

SOC numbers are proposed architecture labels, not generated SysConfig. The final trigger source, event phase, SOC priority, sample windows, and VBUS rate remain TBD.

## 2. Why the three phase currents can be sampled together

TI SPRSP61C Rev.C §6.13.3 describes each ADC module as having one S/H circuit and says the ADC module is duplicated multiple times on the device, allowing simultaneous sampling or independent operation of multiple ADCs. Therefore, assigning IA/IB/IC to ADCA/ADCB/ADCC and applying the same ePWM SOC trigger to each module is a valid architecture candidate for aligned phase-current acquisition.

For alignment, the three current SOCs should use:
- the same ePWM trigger source and trigger event,
- the same ADC clock prescale,
- the same ACQPS/S+H window unless a documented per-channel constraint requires otherwise,
- no pending higher-priority SOC that delays one module's current sample.

Actual aperture alignment still requires a timing review using the TRM and generated SysConfig/driverlib configuration. Do not infer zero skew from pin mapping alone.

## 3. Why VBUS must be sequenced separately

ADCA has one S/H circuit. IA on ADC-A0 and VBUS on ADC-A1 therefore cannot be sampled simultaneously by ADCA.

Two candidates remain:
1. Trigger ADCA SOC0 (IA) and SOC1 (VBUS) from the same event. TI Figure 6-45 illustrates that same-trigger SOC0/SOC1 conversions are processed sequentially; SOC0 is first under the figure's stated no-pending-conversion and round-robin-pointer assumptions. VBUS is sampled later than IA.
2. Trigger VBUS SOC1 at a separate, slower ePWM event so that bus monitoring does not consume the current-sample conversion window every PWM cycle.

No VBUS sampling rate or trigger phase is selected. If both SOCs share a trigger, the SOC priority and round-robin state must be explicitly controlled and verified.

## 4. Priority and result-latch design

TI C2000 Driverlib API Guide for F28003x documents:
- `ADC_setupSOC(base, socNumber, trigger, channel, sampleWindow)`;
- SOC sampleWindow is expressed in SYSCLK cycles and must be at least one ADCCLK cycle;
- `ADC_setSOCPriority` supports all-round-robin, all-high-priority, or SOC0 (and ranges through SOCx) high-priority with remaining SOCs round-robin.

Candidate policy:
- On ADCA, reserve SOC0 for IA and make SOC0 high priority (`ADC_PRI_SOC0_HIPRI`) if VBUS and any background channels share the module.
- Keep VBUS on a later SOC and a lower-rate trigger unless a documented control requirement demands per-cycle VBUS sampling.
- On ADCB/ADCC, reserve SOC0 for IB/IC respectively; ensure no unrelated pending high-priority conversion can delay the current samples.
- Read result registers only after their latch timing. SPRSP61C Table 6-18 warns that reading before t_LAT returns the previous conversion result. If DMA is used, apply the SPRZ496E Rev.E DMA stale-result workaround.

This is a proposal, not an approved firmware priority configuration.

## 5. ACQPS and clock constraints

- `t_SH=(ACQPS+1)×T_SYSCLK`; ACQPS is individually configurable per SOC (SPRSP61C Rev.C Table 6-18).
- The sample window must be at least one ADCCLK cycle.
- The datasheet's 75-ns minimum sample window is conditioned on source impedance R_S≤50 Ω. CTRL-03 has a 100-Ω series placeholder before OPA320 output impedance, so 75 ns cannot be adopted without a full source-settling analysis.
- SPRZ496E Rev.E says fractional ADCCLK divider values degrade ADC performance; use even PRESCALE values for integer dividers.
- Reference mode is unresolved. SPRSP61C Table 6-12 lists up to 5 ms internal-reference power-up time and up to 500 µs external-reference power-up time. The startup delay must match the selected reference mode.
- The OPA320 closed-loop model remains unavailable, so the actual ACQPS cannot be selected from the simple charge-sharing submodel.

## 6. Required timing verification

Before selecting SOC/ACQPS:
1. Establish SYSCLK and an even ADCCTL2.PRESCALE; derive ADCCLK.
2. Establish PWM frequency, center/edge alignment, switching transitions, current-sense quiet window and ePWM trigger event.
3. Confirm same-trigger phase-current sampling on ADCA/B/C with the actual clocks and no pending SOC interference.
4. Model IA/IB/IC worst-case previous-channel steps and C_P with comparator-disabled/enabled cases.
5. Determine whether VBUS SOC1 runs every current event or on a slower event; calculate its latency relative to IA.
6. Confirm t_LAT, t_EOC, ADCINT timing, DMA read timing, ISR WCET and PWM shadow-update deadline.
7. Verify startup/reference stabilization and invalid/stale/saturated sample handling.

## 7. Current disposition

- Candidate channels: IA=A0, IB=B0, IC=C0, VBUS=A1.
- Candidate SOCs: phase currents SOC0 on ADCA/B/C; VBUS SOC1 on ADCA.
- Candidate priority: ADCA SOC0 high priority; all other priorities TBD.
- No SYSCLK, ADCCLK, PWM rate, trigger phase, ACQPS, reference mode, VBUS rate or SOC priority has been approved.
- No SysConfig, firmware, schematic, PCB or BOM changes.
- Full OPA320 + switched-capacitor ADC transient remains BLOCKED / NOT RUN until official TI SBOM437G Rev.G is obtained and inspected.

## 8. Sources

1. TI SPRSP61C Rev.C, §6.13.3 (ADC module/S+H architecture), Figure 6-45 and Tables 6-18/6-19: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
2. TI C2000 Driverlib API Guide, F28003x ADC module (`ADC_setupSOC`, `ADC_setSOCPriority`, SOC triggers): https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html
3. TI SPRZ496E Rev.E, revised August 2026, ADC fractional divider and DMA stale-result advisories: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf

**Data classification:** ADC module/SOC behavior is DATASHEET_NOMINAL / API_DOCUMENTED; proposed SOC allocation and priority are AEL_ASSUMPTION. **NO-CHARGE. NO STACK / NO POWER.**
