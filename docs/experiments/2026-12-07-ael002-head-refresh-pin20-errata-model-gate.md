# AEL-002 exact-head refresh — pin-20 alias, silicon errata, model gate

**Date:** 2026-12-07  
**Verified PR #3 HEAD:** `1afec90738cd2cb63534b85b4a330916f0e93a20`  
**Main:** `3d9c08d701631d4adb2892d56fb4308d08659c0b`  
**PR #4 HEAD:** `6b62f195643299283d094d3685bbaa2dbac9d763`  
**Scope:** documentation/research only. **NO-CHARGE. NO STACK / NO POWER.**

## 1. Exact repository and CI refresh

- PR #3 `agent/ael-002-48v-modular-servo-brief`: Open / Draft / Unmerged; 1,621 ahead / 2 behind main.
- Exact-head Push run `47731645864`: Success, 9/9 jobs.
- Exact-head PR run `47731650992`: Success, 9/9 jobs.
- PR #4 `agent/mandatory-session-closeout`: Open / Draft / Unmerged; 28 ahead / 3 behind main.
- PR #4 exact-head Push `47721468007` and PR `47721473264`: both Success, 2/2 jobs. KiCad install/ERC/DRC steps were skipped because PR #4 contains no native schematic/board; this is not a KiCad pass.
- Each exact-head workflow pair and job set was inspected once. No polling, merge, or rebase.

## 2. Native CAD identity and artifact boundary

Re-fetched at PR #3 HEAD `1afec90738cd2cb63534b85b4a330916f0e93a20`; Git blob SHA-1 identifiers:

| Native file | Git blob SHA |
|---|---|
| CTRL-01 root schematic | `e5e20988baa8b3299ce3f2c768c663b5d2c270a5` |
| CTRL-02 PWM/TRIP sheet | `866e2fe0af6741bea2ddefd99115b23367d1c1bb` |
| CTRL-03 current/voltage AFE sheet | `6f7abf612f607ce4e3a7a677f1550e196cdf900b` |
| PCB | `829e1ad6262d2393179ed3f40c51d44f942d8375` |

These are Git blob IDs, not SHA-256. The latest inspected KiCad artifact remains artifact `16019714710`, ZIP SHA-256 `7d5663c551da6f1ae5ce102c78f1188e60374c9d8ab2f0812e2179135a975df6`, produced for ancestor `1957308ee8c53e9caed448506e397735879cda29`, not this current HEAD. Its KiCad 9.0.8 report: 3 sheets / 59 components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 geometry violations / 40 unconnected pads / 0 footprint errors. Do not claim this artifact was regenerated for `1afec90738cd2cb63534b85b4a330916f0e93a20`. No CAD file was changed.

## 3. Pin-20 ADC channel alias conflict — keep C_P TBD

Primary source: TI *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev.C, Figure 5-1 / Table 5-1 (100-pin PZ pinout), Table 6-14 pp.129–130, and analog mux tables.

- Package pin 20 is explicitly `A11/B10/C0` in the 100-pin PZ pinout.
- The analog pin/mux mapping also identifies pin 20 as `A11/B10/C0`.
- Table 6-14 instead prints the C_P row as `A11/B11/C0`, 4.0 pF comparator-disabled / 6.5 pF comparator-enabled.
- Package pin 30 is separately identified as B11.
- Therefore the design's pin-20 alias `A11/B10/C0` is supported by package and mux mapping, while Table 6-14's B11 text conflicts. The 4.0/6.5-pF row is **not assigned** to pin 20 or B10 pending an authoritative correction/clarification. Keep pin-20 C_P TBD; do not edit the correct B10 pin label to B11 and do not infer the capacitance row.

Source: https://www.ti.com/lit/ds/symlink/tms320f280039.pdf

## 4. SPRZ496E Rev.E silicon-revision-0 design gates

TI errata SPRZ496E Rev.E is revised August 2026 and applies its listed advisories to silicon revision 0. It is now treated as an explicit design/firmware verification gate:

- AGPIO + simultaneous ADC sampling + CMPSS comparator input can create a transient comparator glitch. Workarounds documented by TI include use an AIO pin for combined ADC/CMPSS use, CMPSS digital filter >=50 ns, or ADC sample-capacitor preconditioning/dummy conversion. Do not choose one until exact pin and latency trade-offs are analyzed.
- CMPSS COMPxLATCH may reassert after clear if digital-filter output has not resolved low. Wait the documented latency, confirm COMPSTS, or reinitialize/flush filter as applicable; calculate latency from configured FILTER_PRESCALE and FILTER_THRESH. Do not treat a software clear or PWMSYNC alone as proof of reset.
- Fractional SYSCLK-to-ADCCLK divider settings can degrade ADC performance; TI workaround is even PRESCALE values (integer divider). Actual divider remains TBD.
- ADC DMA may read stale ADCRESULT when late interrupt, divider/timing, idle DMA and immediate result-read conditions align. TI workaround uses a first dummy DMA transaction then a second result-read channel. Firmware/latency proof remains outstanding.
- ePWM trip remaining active until less than three ePWM clocks after blanking-window expiry can produce an undesired output glitch. Trip/blanking sequencing must be analyzed; no blanking or trip latency is approved.

Sources: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf (Table 1-2; pp.17–19, 22–23) and SPRSP61C Rev.C Table 6-18/6-19.

## 5. Resistor-ratio tracking — analytical sensitivity only

For nominal ratio (k=6.98/10=0.698), let the two difference-amplifier ratios be (a=R_2/R_1) and (b=R_4/R_3). Ideal common-mode coefficient is (A_{CM}=(b-a)/(1+b)). For small relative ratio mismatch (delta=(b-a)/a), (|A_{CM}|approx k|delta|/(1+k)). Ratio drift over temperature is approximately (delta(T)approx(mathrm{TCR}_b-mathrm{TCR}_a)Delta T), where TCR terms represent the effective ratio TCRs of the two resistor pairs, not individual absolute TCR alone.

For illustration only, with one ratio held at k and the other at k(1+δ), VCM=1.49 V, and differential gain 0.698:

| Relative ratio mismatch | |A_CM| | Network CMRR | Output CM error |
|---:|---:|---:|---:|
| 1 ppm | 4.111e-7 | 124.60 dB | 0.612 µV |
| 10 ppm | 4.111e-6 | 104.60 dB | 6.125 µV |
| 100 ppm | 4.111e-5 | 84.60 dB | 61.25 µV |
| 1000 ppm | 4.109e-4 | 64.60 dB | 612.25 µV |

These are MODEL_DERIVED ratio-mismatch sensitivities, not a chosen tolerance, actual network specification, full error budget, or guaranteed circuit accuracy. No resistor MPN, absolute tolerance, ratio tolerance, tracking grade, TCR, power rating, or temperature range is selected. Keep all TBD.

## 6. Official OPAx320 PSpice Rev.G acquisition gate

TI's OPA320 product page explicitly lists **OPAx320 PSpice Model (Rev.G), SBOM437G.ZIP**. The TI download link resolves to `https://www.ti.com/lit/zip/SBOM437`, but web retrieval and direct ZIP download were inaccessible in this session. No archive was acquired, inspected, hashed, or imported.

Source: https://www.ti.com/product/OPA320

Accordingly, the full OPA320 + F28003x switched-capacitor ADC transient has **not** been run. Do not substitute SBOM438F/TINA, OPA320S Rev.A, a generic macromodel, or a one-pole approximation. Resume only after the exact official SBOM437G archive is obtained and its contents/revision/pin mapping are verified.

## 7. Safety and unresolved items

System safe-off and fault reporting remain **UNVERIFIED**. ISO7741F EN LOW supports the two-bank Hi-Z behavior only while relevant supplies are valid; VCCO unpowered behavior remains undetermined. Keep mux, CMPSS selectors, ACQPS, bias, resistor MPN/tolerance/TCR, shunt, VBUS divider, gate driver, supply/return, fault polarity, latency, connector, footprint, and isolation values TBD.

No arbitrary sources, pull-ups/down, PWR_FLAGs, or ground ties. No local-device access, external contact, charges, assembly, copper routing, energization, motor drive, flashing, HIL, or hardware testing.
