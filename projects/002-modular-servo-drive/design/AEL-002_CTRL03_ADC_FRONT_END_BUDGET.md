# AEL-002 CTRL-03 — analog output and C2000 ADC interface budget

**Date:** 2026-12-07  
**Status:** source-backed analytical review; no component values approved  
**Applies to:** candidate native capture at branch HEAD a8bd4da5c49bba8842e87da576908f6241de3fff  
**Provenance:** datasheet limits are tagged `DATASHEET_NOMINAL` or `DATASHEET_LIMIT`; arithmetic is `MODEL_DERIVED`; illustrative bias/supply assumptions are `AEL_ASSUMPTION`. No physical measurement exists.

## 1. Why this review exists

The current CTRL-03 sheet contains three AMC1300B + OPA320 current channels and one AMC1311B + OPA320 bus-voltage channel. The OPA320 stages use 10 kΩ / 6.98 kΩ four-resistor difference-amplifier networks. Each ADC pin then has a 100 Ω series resistor and 1 nF shunt capacitor placeholder.

The circuit-design note separately states an initial 100–200 kHz anti-alias pole assumption. Those two statements are not numerically consistent if the 100 Ω and 1 nF are treated as the simple first-order RC pair. This note records the arithmetic discrepancy and the actual C2000 ADC source-impedance constraints. **No schematic value is changed by this review.**

## 2. Source-controlled device facts

### 2.1 AMC1300B

TI AMC1300 datasheet Rev. D, SBAS895D:
- AMC1300B high-side supply range: 3.0–5.5 V; the non-B AMC1300 is 4.5–5.5 V. Do not substitute grades.
- Differential input range: ±250 mV; nominal fixed gain: 8.2 V/V.
- AMC1300B maximum input offset: ±0.2 mV; maximum gain error: ±0.3%.
- AMC1300B output common-mode voltage: 1.39–1.49 V; typical 1.44 V.
- AMC1300B minimum CMTI: 100 kV/µs; output bandwidth minimum 250 kHz, typical 310 kHz.
- The two sides require their own supply/return domains. Isolation rating and PCB creepage/clearance are not established by the signal gain figures.

### 2.2 OPA320

TI OPAx320 datasheet Rev. F, SBOS513F:
- Supply range: 1.8–5.5 V.
- Rail-to-rail input/output; input common-mode range extends typically 100 mV beyond both rails; output swing is typically within 10 mV of rails under the datasheet test conditions.
- Typical gain-bandwidth product 20 MHz; typical slew rate 10 V/µs.
- Maximum input offset voltage 150 µV (datasheet feature specification).
- These headline values do not by themselves prove settling, output drive, stability or ADC performance for the actual resistor/capacitor load and temperature.

### 2.3 TMS320F280039C ADC

TI TMS320F28003x datasheet Rev. C, SPRSP61C:
- ADC is 12-bit and single-ended; ADCINx is measured relative to VREFLO.
- In the internal 3.3-V range, conversion range is 0–3.3 V; internal VREFHI output is 1.65 V.
- The 75 ns minimum sample-window specification is conditioned on source resistance (R_S le 50\,\Omega); the window must also be at least one ADCCLK cycle.
- For the 3.3-V internal reference, the ADC input model gives sampling switch (R_{ON}=860\,\Omega), sampling capacitor (C_H=7.5\,pF), and nominal external source impedance (R_S=50\,\Omega).
- The 100-pin PZ channel-specific parasitic input capacitance (C_P) depends on the selected ADC pin and whether its comparator mux is enabled. The final channel mapping must be known before choosing the correct value.
- TI warns that ADC input voltage above (V_{DDA}+0.3\,V) can disturb shared CMPSS mux channels and VREFHI. This is not an acceptable operating target.

TI application report SPRACT6A explicitly treats S+H settling to typically 0.5 LSB within the configured acquisition window and requires modeling both the external driver/filter and internal (R_{ON}, C_H). It warns about signal distortion and memory cross-talk when settling is inadequate.

## 3. Difference-amplifier transfer and nominal range

The current candidate uses:
- (R_{INP}=10\,k\Omega) from AMC OUTP to OPA320 non-inverting input.
- (R_{REF}=6.98\,k\Omega) from the bias node to the non-inverting input.
- (R_{INN}=10\,k\Omega) from AMC OUTN to the inverting input.
- (R_{FB}=6.98\,k\Omega) from OPA output to the inverting input.

For the ideal matched-ratio case, (R_{FB}/R_{INN}=R_{REF}/R_{INP}=k):

[
V_{OUT}=V_{BIAS}+k(V_{OUTP}-V_{OUTN})
]

[
k=6.98/10=0.698
]

At the AMC1300B nominal full-scale input:
[
V_{AMC,diff}=8.2\times0.250=\pm2.05\ V
]
[
V_{OUT}=1.65+0.698(\pm2.05)
=0.2191\ldots3.0809\ V
]

This illustrative result assumes a 1.65-V bias, 3.3-V OPA supply, zero resistor error, no amplifier error, no output load error and ideal linear operation. The nominal rail margin is 219.1 mV on each side. It is not a worst-case design guarantee or confirmation that the bias node exists.

The individual AMC differential outputs have nominal common-mode 1.44 V, so their nominal extrema are 0.415 V and 2.465 V. The OPA non-inverting input is a weighted combination:
[
V_+=\frac{R_{REF}V_{OUTP}+R_{INP}V_{BIAS}}{R_{INP}+R_{REF}}
]
With the illustrative 1.65-V bias, this gives approximately 1.142–1.985 V. This is inside a 0–3.3-V OPA input range, but supply tolerance, output common-mode limits, input offset, resistor mismatch and transient recovery still need a corner analysis.

The F28003x 12-bit ideal code width for a 3.3-V range is:
[
LSB=3.3/4096=0.8057\ mV
]
The 219.1-mV nominal rail margin is about 272 ideal LSBs. ADC gain/offset error, reference error, OPA output swing under actual load, input protection leakage and transient overshoot are not included.

## 4. Difference-amplifier resistor mismatch is a common-mode error path

Define:
[
a=R_{FB}/R_{INN},\qquad b=R_{REF}/R_{INP}
]
The non-inverting node is:
[
V_+=(R_{REF}V_{OUTP}+R_{INP}V_{BIAS})/(R_{INP}+R_{REF})
]
and the ideal op-amp output is:
[
V_{OUT}=(1+a)V_+-aV_{OUTN}
]

For a common-mode input (V_{OUTP}=V_{OUTN}=V_{CM}), the common-mode coefficient becomes:
[
A_{CM}=(b-a)/(1+b)
]
Thus the ideal common-mode rejection of the four-resistor network depends on matching the *ratios*, not merely selecting nominally equal-value pairs. Resistor tolerance, ratio tracking over temperature, PCB contamination/leakage and bias source impedance belong in the error budget. No tolerance grade is selected.

## 5. Partial offset translation — not a complete accuracy budget

Using only the datasheet maximum offset figures and the existing 5 mΩ shunt as an explicitly unapproved assumption:

- AMC1300B input offset ±0.2 mV corresponds to (0.2\,mV/5\,m\Omega=40\,mA) input-current offset.
- OPA320 offset is amplified by the difference stage noise gain (1+k=1.698). The output offset contribution is approximately (150\,\mu V\times1.698=254.7\,\mu V).
- Referred back through (k=0.698) and AMC gain 8.2, this is approximately (44.5\,\mu V) at the shunt input, or (8.9\,mA) for the assumed 5 mΩ shunt.

These are separate maximum-offset translations at the stated datasheet conditions, not a guaranteed composite worst-case. They omit shunt tolerance/TCR/thermal EMF, AMC gain error/drift, resistor-ratio mismatch, bias error, ADC offset/gain/INL, noise bandwidth, temperature and calibration. Do not combine them into a claimed accuracy number.

## 6. ADC filter arithmetic mismatch

The native candidate contains (R_{SER}=100\,\Omega) and (C_{ADC}=1\,nF) on each ADC signal. Ignoring OPA closed-loop output impedance and parasitics, the simple pole is:
[
f_c=\frac{1}{2\pi R_{SER}C_{ADC}}
=1.592\,MHz
]

The separate 100–200 kHz initial anti-alias assumption corresponds to:
[
R_{TOTAL}C_{ADC}=\frac{1}{2\pi f_c}
=0.796\ldots1.592\,\mu s
]
The present nominal (100\,\Omega\times1\,nF=0.100\,\mu s) is 8–16 times smaller, so its ideal pole is 8–16 times higher than the stated 100–200 kHz range. The real pole also depends on OPA output impedance, load, parasitics and the sampled-data input network.

**Disposition:** record this as a demonstrated specification-to-placeholder inconsistency. Do not alter the tracked schematic or choose replacement values until the control bandwidth, noise spectrum, switching transient, ADC sample timing, source drive, capacitor charge-sharing and stability have been analyzed together.

## 7. ADC acquisition is not proven by the 75 ns datasheet floor

The 75 ns minimum applies only with (R_S\le50\,\Omega). The current candidate's 100-Ω series resistor alone exceeds that condition, before OPA output impedance and external RC dynamics. Therefore the 75 ns minimum cannot be copied as the acquisition setting.

The internal 3.3-V-reference model has (R_{ON}=860\,\Omega) and (C_H=7.5\,pF), but the complete input network also includes the external 1-nF capacitor, 100-Ω series resistor, OPA closed-loop output impedance/bandwidth, ADC pin (C_P), previous-channel voltage, acquisition switch timing and PCB parasitics. A single (R_{ON}C_H) calculation is not enough. TI's 0.5-LSB settling criterion must be checked with the full circuit and actual ACQPS/SYSCLK/ADCCLK configuration.

The final acquisition design must:
1. identify exact F280039C PZ ADC pins and their (C_P) values / CMPSS mux state;
2. identify ADC reference mode and actual ADCCLK/SYSCLK;
3. model OPA320 macromodel, 4-resistor network, 100-Ω series placeholder and shunt capacitor;
4. simulate worst-case full-scale channel-to-channel steps and repeated-channel sampling;
5. demonstrate settling to the allocated error (TI's 0.5-LSB benchmark or a stricter system allocation) inside the configured acquisition window;
6. verify amplifier stability, output current, noise, protection leakage, channel skew and PWM quiet-window timing;
7. retain explicit invalid/stale/saturated sample handling in firmware.

## 8. Unresolved contracts — remain TBD

- Exact ADC pin assignments for IA/IB/IC/VBUS and comparator mux state.
- Actual OPA320 supply and output load; exact AMC output-side supply/return.
- Bias generator/reference/buffer, accuracy, noise, impedance, startup and fault behavior.
- Shunt MPN, resistance tolerance/TCR, power/pulse curve, Kelvin geometry and current envelope.
- Resistor network tolerance and ratio tracking; exact MPN/footprint.
- RC values and target bandwidth; OPA stability and ADC settling.
- PWM switching waveform, common-mode transient, required CMTI margin and amplifier recovery.
- AMC1311B input divider, voltage rating, fault behavior, isolation geometry and bus variant.
- Connector/cable contracts and fast hardware overcurrent path.

Do not add arbitrary bias sources, supplies, pull-ups, PWR_FLAGs, divider values or ground ties. Keep the ERC-open field-side supplies/returns and VBUS divider input unresolved until source topology is selected and reviewed.

**NO-CHARGE. NO STACK / NO POWER.** No local-device access, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.

## 9. Primary references

1. Texas Instruments, *AMC1300 Precision, ±250-mV Input, Reinforced Isolated Amplifier*, SBAS895D, Rev. D, Table 5 (device-grade comparison), §7.9 electrical characteristics (output common mode, gain, offset, CMTI and bandwidth): https://www.ti.com/lit/ds/symlink/amc1300.pdf
2. Texas Instruments, *OPAx320x Precision, 20-MHz, 0.9-pA, Low-Noise, RRIO CMOS Operational Amplifier*, SBOS513F, Rev. F, §1 features and electrical characteristics: https://www.ti.com/lit/ds/symlink/opa320.pdf
3. Texas Instruments, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C, Rev. C, §6.13.3.2.1–6.13.3.2.3, Tables 6-13/6-14, pp. 127–130: https://www.ti.com/lit/ds/symlink/tms320f280039.pdf
4. Texas Instruments, *ADC Input Circuit Evaluation for C2000 MCUs (using TINA-TI simulation tool)*, SPRACT6A, Rev. A, §1.1 and §2, pp. 3, 6–12: https://www.ti.com/lit/an/spract6a/spract6a.pdf
5. Texas Instruments, *AMC1311x High-Impedance, 2-V Input, Reinforced Isolated Amplifiers*, SBAS786C, Rev. C, §§7.3/7.9: https://www.ti.com/lit/ds/symlink/amc1311.pdf


## 2026-12-07 — Source-backed ADC channel candidate mapping

The exact native netlist maps IA/IB/IC/VBUS to U1 100-PZ package pins 23/41/20/22. A candidate ADC channel assignment is IA→ADC-A0, IB→ADC-B0, IC→ADC-C0, VBUS→ADC-A1. Table 6-10 and Table 6-14 C_P values are recorded in [AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md](AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md).

The pin-20 documentation conflict is narrower than previously recorded: Table 6-10 says A11/B10/C0, Table 6-14 says A11/B11/C0. B10 C_P remains unresolved; C0 and A11 are explicitly named in the C_P row (4.0 pF disabled / 6.5 pF enabled). Candidate ADC-C0 avoids using B10. The four selected analog pins are AIO-type per Table 6-10; SPRZ496E Rev.E Table 3-2 does not require the AGPIO-specific ADC/CMPSS workaround for AIO-type pins.

This is a channel allocation candidate only. ADC SOC order/priority, same-trigger timing across ADC-A/B/C, ADC-A0 vs ADC-A1 sequencing, SYSCLK/ADCCLK, reference mode, ACQPS, CMPSS threshold/filter/latch, and PWM aperture remain TBD. No SysConfig or native CAD change.


## 2026-12-07 — ADC SOC scheduling architecture candidate

Added [AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md](AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md).

- Candidate phase-current architecture: IA/A0, IB/B0, IC/C0 each use SOC0 on ADCA/B/C with a common ePWM trigger. TI SPRSP61C §6.13.3 says each ADC has one S+H and duplicated ADC modules permit simultaneous sampling.
- VBUS/A1 shares ADCA with IA/A0 and cannot be sampled simultaneously on that module. Candidate VBUS SOC1 is sequential after IA SOC0 or uses a separate slower ePWM event.
- SOC0 high-priority on ADCA is a candidate only; pending SOC, round-robin state, ADCINT, DMA and result-latch timing must be checked.
- SYSCLK, even ADCCLK divider, PWM rate/trigger phase, ACQPS, reference mode, VBUS cadence and all SOC numbers remain unapproved. No firmware or native CAD changes.
