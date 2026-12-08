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


## 8. Resistor-ratio temperature tracking — derived sensitivity extension

**Purpose:** separate initial ratio matching from temperature tracking. This is a symbolic sensitivity study, not a resistor selection or accuracy guarantee.

For the four-resistor difference amplifier:

- (a(T)=R_{FB}(T)/R_{INN}(T))
- (b(T)=R_{REF}(T)/R_{INP}(T))
- (A_{CM}(T)=[b(T)-a(T)]/[1+b(T)])
- (k=6.98/10=0.698) is the nominal candidate ratio only.

For small temperature excursions and approximately linear resistor TCR:

[
a(T)approx a_0[1+(alpha_{FB}-alpha_{INN})Delta T]
]
[
b(T)approx b_0[1+(alpha_{REF}-alpha_{INP})Delta T]
]

If the two ratios are nominally equal at reference temperature, the first-order *relative ratio mismatch* is:

[
delta(T)approxdelta_0+
{(alpha_{REF}-alpha_{INP})-(alpha_{FB}-alpha_{INN})}Delta T
]

Here (delta_0) is the initial relative mismatch between the two resistor ratios. The bracketed term is the difference between the two pair-ratio TCRs. It is not the absolute TCR of one resistor and not necessarily the maximum individual-resistor TCR.

For (b=a(1+delta)), (a=k), the exact ideal resistor-network common-mode coefficient is:

[
A_{CM}=rac{kdelta}{1+k(1+delta)}
]

and the corresponding ideal network CMRR is (20log_{10}(k/|A_{CM}|)). The common-mode output error is (|V_{CM}A_{CM}|).

Illustrative temperature-only sensitivity, assuming (delta_0=0), (V_{CM}=1.49,V), (Delta T=100,^{circ}C), differential gain (k=0.698), and a 3.3-V/12-bit ADC LSB of 0.8057 mV:

| Difference between pair-ratio TCRs | Resulting ratio mismatch | Network CMRR | Output CM error | Ideal ADC LSB |
|---:|---:|---:|---:|---:|
| 1 ppm/°C | 100 ppm | 84.60 dB | 61.25 µV | 0.076 LSB |
| 2 ppm/°C | 200 ppm | 78.58 dB | 122.49 µV | 0.152 LSB |
| 5 ppm/°C | 500 ppm | 70.62 dB | 306.19 µV | 0.380 LSB |
| 10 ppm/°C | 1000 ppm | 64.60 dB | 612.25 µV | 0.760 LSB |

This table deliberately excludes initial tolerance mismatch, resistor self-heating, unequal PCB thermal gradients, voltage coefficient, long-term drift, OPA320 intrinsic CMRR/offset/drift, AMC1300B gain/offset/drift, bias-source error, ADC reference/gain/offset/INL, noise and calibration. Those terms cannot be collapsed into the ratio-TCR number.

### Required component evidence before any ratio grade can be approved

1. Exact manufacturer and orderable part number for all four resistors, including package/land pattern.
2. Individual absolute tolerance and the manufacturer's guaranteed ratio tolerance for the selected network (if supplied as a matched network).
3. Guaranteed ratio tracking TCR over the intended temperature interval, not merely typical individual-resistor TCR.
4. Whether the four elements share a substrate/package and the guaranteed thermal coupling/gradient limits.
5. Power dissipation per element at the actual signal and fault envelope; self-heating and power coefficient.
6. Voltage coefficient, aging/load-life drift, humidity/contamination sensitivity and solder/reflow shift where specified.
7. Worst-case propagation of the initial ratio mismatch and pair-ratio TCR mismatch into (A_{CM}), ADC error and current-equivalent error using the finally selected shunt and amplifier conditions.

**Disposition:** do not infer that a four-resistor network is matched merely because its four nominal values are 10 kΩ / 6.98 kΩ. Do not choose a 0.1%, 0.05%, 0.01% or ppm/°C grade from this sensitivity table. Keep MPN, tolerance, ratio tolerance, tracking TCR, package and power rating TBD. No native CAD value changes.

## 9. Official SBOM437G retrieval attempt — still blocked

The official TI OPA320 product page was rechecked and lists **OPAx320 PSpice Model (Rev. G), SBOM437G.ZIP, 30 KB**. The product page is reachable, but the direct official archive endpoint `https://www.ti.com/lit/zip/SBOM437` returned an inaccessible/error response in the web retrieval route; a direct download attempt also failed. No archive bytes were received, so no ZIP integrity test, SHA-256, contents listing, model revision/pin inspection or import can honestly be reported.

Official listing: https://www.ti.com/product/OPA320  
Official archive endpoint: https://www.ti.com/lit/zip/SBOM437

The full OPA320 + F28003x switched-capacitor ADC transient remains **BLOCKED / NOT RUN**. No alternate PSpice, TINA, Rev.A, Rev.F or third-party model is substituted.


## 10. 2026-12-07 exact-head CI, resistor worst-case corners, and C11 diagnostics

### Exact-head CI

- Exact PR #3 HEAD: `13bb00522c1c571356cee63346248553c0499096`.
- Push run `47734365767` and PR-event run `47734374238`: both completed **success**, all 9/9 jobs passed. Each run was looked up once; no polling.
- Push KiCad job `146350853659`, KiCad CLI 9.0.8: schematic netlist export passed; hierarchical ERC completed with 138 messages (8 errors / 130 warnings). CI's explicit contract accepts only the 8 documented open-interface/power errors; 24 dangling external labels and 103 off-grid warnings remain documented. This is not a clean ERC.
- Placement-only PCB DRC: 0 hard DRC violations, 0 footprint errors, 40 unconnected pads (expected at this no-copper/no-routing checkpoint). No claim of a routed or manufacturable PCB.
- Artifact `16022243567`, SHA-256 `7b3a2ac3260940e4ad2f5c45248e98754794995131f7ea3a03732b82f5ff4620`, exact-head KiCad reports.
- C11 disposable-copy refresh comparison: baseline mismatch count 0; refreshed candidate mismatch count 1 (`lib_footprint_mismatch`); before DRC 0 violations, after DRC 1. The read-only `pcbnew FootprintNeedsUpdate` DRC-mode result was false, but the optional detailed reporter API was unavailable. Treat refresh parity as **INCONCLUSIVE / WARNING REMAINS**, not as a clean refresh.
- Separate disposable-copy pad-orientation normalization passed its stated checks: baseline and candidate DRC both 0 violations / 40 unconnected pads; local pad geometry and graphics matched; `FootprintNeedsUpdate=false`. Original board SHA-256 `b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063` and library SHA-256 `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27` were unchanged. No tracked CAD/library edits.
- Therefore the two C11 experiments answer different questions: orientation normalization is geometrically equivalent on disposable copies; library refresh still creates one mismatch marker. Do not alter tracked C11 until the exact differing property is proven.

### Initial ratio mismatch and thermal-gradient worst case

For `a=R2/R1`, `b=R4/R3`, and `delta=b/a-1`, the first-order temperature model for four independently heated resistors is:

```text
delta(T) ≈ delta0
          + alpha4*DeltaT4 - alpha3*DeltaT3
          - alpha2*DeltaT2 + alpha1*DeltaT1
```

Here delta0 is the initial *ratio-to-ratio* mismatch, not an individual resistor's tolerance. For a common uniform temperature rise, this reduces to the difference between the two pair-ratio TCRs multiplied by DeltaT. With unequal local temperatures, the four signed terms must be evaluated individually; a single common-temperature tracking number does not bound PCB thermal gradients unless the manufacturer's matched-network thermal coupling and the actual thermal field are known.

A conservative bound is:

```text
|delta(T)| <= |delta0|max
              + |alpha4*DeltaT4| + |alpha3*DeltaT3|
              + |alpha2*DeltaT2| + |alpha1*DeltaT1|
```

This bound is intentionally conservative because it assumes all contributions align in the error-worsening direction. The exact network common-mode coefficient remains:

```text
A_CM = k*delta / (1 + k*(1+delta))
V_ERROR,CM = |V_CM*A_CM|
```

Illustrative ideal-network results for k=0.698, V_CM=1.49 V and a 3.3-V/12-bit ADC (0.8057 mV/LSB):

| Direct ratio mismatch | Ideal network CMRR | CM output error | Ideal ADC LSB |
|---:|---:|---:|---:|
| 100 ppm | 84.60 dB | 61.25 µV | 0.076 |
| 200 ppm | 78.58 dB | 122.49 µV | 0.152 |
| 500 ppm | 70.62 dB | 306.19 µV | 0.380 |
| 600 ppm | 69.04 dB | 367.41 µV | 0.456 |
| 1000 ppm | 64.60 dB | 612.25 µV | 0.760 |

If four resistors are merely specified as independent absolute-tolerance parts at ±t, with no matched ratio guarantee, the opposite ratio corners give:

```text
|delta0|max = ((1+t)/(1-t))^2 - 1
```

| Independent absolute tolerance per resistor | Worst opposite-corner ratio mismatch | Ideal CM error at 1.49 V | Ideal ADC LSB |
|---:|---:|---:|---:|
| ±0.10% | 4008 ppm | 2.451 mV | 3.042 |
| ±0.05% | 2002 ppm | 1.225 mV | 1.521 |
| ±0.01% | 400 ppm | 245.0 µV | 0.304 |

These are ideal resistor-only calculations, not a total CTRL-03 accuracy budget or a component recommendation. The 600-ppm example is only an arithmetic illustration of 100-ppm initial ratio mismatch plus 500-ppm temperature-induced mismatch (e.g. 5-ppm/°C pair-ratio TCR difference over 100°C) with aligned signs; it does not include additional per-resistor thermal gradients. Do not assume independent absolute-tolerance parts provide matched ratio tracking. Manufacturer guaranteed ratio tolerance, tracking TCR, thermal coupling, package, power coefficient, voltage coefficient, aging and actual thermal map are still required. MPN, tolerance, ratio grade, TCR, package and power remain TBD.

### OPAx320 Rev.G retrieval recheck

- Re-opened TI's official OPA320 product page and followed its Rev.G model download link. The page confirms `OPAx320 PSpice Model (Rev. G)`, `SBOM437G.ZIP`, 30 KB.
- The official click resolves to `https://www.ti.com/lit/zip/SBOM437`, but the web retrieval route reports it inaccessible; direct download retries of both uppercase and lowercase paths failed. No ZIP bytes or SHA-256 were obtained.
- No Rev.A, Rev.F, TINA-TI, OPA320S-only or third-party substitute was used. Full OPA320 + F28003x switched-capacitor transient remains **BLOCKED / NOT RUN**.

### Unchanged design gates

Pin 20 remains ADCIN A11/B10/C0 by the package/mux evidence; Table 6-14's A11/B11/C0 C_P row remains conflicting and is not assigned to pin 20. Keep pin-20 C_P TBD. Apply SPRZ496E Rev.E AGPIO/CMPSS false-event, CMPSS latch, ADC fractional-divider/DMA stale-result, ADCINT and ePWM blanking/trip advisories. No mux, ACQPS, bias, resistor part, shunt, VBUS divider, gate-driver, rail/return, fault polarity or trip-latency selection is approved. System safe-off and fault reporting remain UNVERIFIED. No native CAD changes; NO-CHARGE; NO STACK / NO POWER.


## 11. 2026-12-07 exact-head CI checkpoint — 27507de

- Actual PR #3 branch and PR metadata both identify exact HEAD `27507de8877920bef5374aae9fbd76142b2d4616`; main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 Open/Draft/Unmerged, 1,633 ahead / 2 behind. PR #4 Open/Draft/Unmerged at `6b62f195643299283d094d3685bbaa2dbac9d763`, 28 ahead / 3 behind.
- Exact-head Push run `47736872161` and PR-event run `47736878059` were each inspected once. Both were **in progress** at inspection; no polling. Push: four jobs in progress, four completed success, one queued (9 jobs total). PR: three jobs in progress, six completed success (9 jobs total). No failure observed in the returned job snapshot; do not claim full workflow success.
- KiCad 9.0.8 job completed success in both runs. Netlist export and strict mapping validator: **70 schematic pin-to-net assignments match native PCB pad nets across 14 footprints; no copper routing**.
- Hierarchical ERC: **138 messages = 8 errors / 130 warnings**. The CI source contract accepts the 8 documented open-interface/power errors; **24 dangling external labels and 103 off-grid warnings remain**. This is not a clean ERC.
- Placement PCB DRC: **0 violations**. This does not mean routed/manufacturable: 40 pads remain unconnected at the placement-only checkpoint.
- Push artifact `16024755836`, 16,196 bytes, ZIP SHA-256 `4d234dc7b2da095235e4224bcedb38826faaa906b1a236100d125e11e83f0d40`: [exact-head KiCad report](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/47736872161/artifacts/16024755836).
- PR artifact `16024810222`, 16,196 bytes, ZIP SHA-256 `27596bd77288e2a76a41ba3732ea9a8af15a7d33021280533cb139153b3e5ca1`: [exact-head KiCad report](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/47736878059/artifacts/16024810222).
- C11 refresh diagnostic is unchanged: disposable library refresh produces 0 mismatch markers before / 1 after; DRC-mode `FootprintNeedsUpdate=false`, optional detailed reporter unavailable. Keep refresh disposition inconclusive. Pad-orientation normalization separately passes geometry/graphics parity on disposable copies. Original PCB and library SHA-256 remain unchanged: `b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063` and `40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27`.
- Official TI OPAx320 Rev.G PSpice listing remains `SBOM437G.ZIP` (30 KB). Direct official archive retrieval remains inaccessible; no ZIP/hash/model inspection/import. Full OPA320 + F28003x transient remains BLOCKED / NOT RUN. No substitute.
- No design change: pin-20 C_P TBD; SPRZ496E Rev.E silicon revision 0 errata remain gates; ratio-tolerance/TCR/thermal-gradient calculations remain analytical; no resistor selection. System safe-off/fault reporting UNVERIFIED. Preserve CAD and all other TBDs.
- No merge/rebase, local-device access, external contact, charges, assembly, routing, power, motor drive, flashing, HIL or hardware tests. NO-CHARGE. NO STACK / NO POWER.

## 12. Final documentation-head checkpoint — 2026-12-07

The four durable records were updated and re-fetched successfully. Their commits advanced PR #3 from the engineering parent `27507de8877920bef5374aae9fbd76142b2d4616` to documentation HEAD `f6ec2d5491f0df2d2138519cc66bf04d76ed8686` (1,637 ahead / 2 behind main). Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #4 remains Open/Draft/Unmerged at `6b62f195643299283d094d3685bbaa2dbac9d763`, 28 ahead / 3 behind. PR #3 remains Open/Draft/Unmerged.

Exact final documentation HEAD Push run `47737147545` was returned as pending; the one-time jobs lookup returned an empty list. Exact-head PR-event lookup returned no run. No polling. Do not infer any result from parent SHA CI. The engineering parent `27507de...` had Push `47736872161` and PR `47736878059` both in progress at one-time inspection, while both KiCad 9.0.8 jobs were complete-success as detailed in §11. The documentation commits do not alter CAD.

The four native CAD Git blob SHA-1s were re-fetched at `f6ec2d54...` and are unchanged: root `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`; CTRL-02 `866e2fe0af6741bea2ddefd99115b23367d1c1bb`; CTRL-03 `6f7abf612f607ce4e3a7a677f1550e196cdf900b`; PCB `829e1ad6262d2393179ed3f40c51d44f942d8375`.

No new component values or CAD changes. SBOM437G retrieval remains blocked; no substitute. Pin-20 C_P TBD; SPRZ496E Rev.E gates remain. Resistor MPN/tolerance/ratio/TCR TBD. System safe-off and fault reporting UNVERIFIED. NO-CHARGE. NO STACK / NO POWER. No merge/rebase or physical/hardware activity.


## 13. 2026-12-07 exact-head CI completion and four-element thermal-gradient bound

### Exact branch refresh

- PR #3 actual branch agent/ael-002-48v-modular-servo-brief and PR metadata both point to e83f8c6907f4a5edd7765d9cd7c0ef791177ab87. PR #3 remains Open / Draft / Unmerged. GitHub's refreshed metadata now reports mergeable=true (the earlier mergeable=false value is stale); no merge was attempted.
- Main remains 3d9c08d701631d4adb2892d56fb4308d08659c0b. Compare: PR #3 1,641 ahead / 2 behind. PR #4 agent/mandatory-session-closeout remains Open / Draft / Unmerged at 6b62f195643299283d094d3685bbaa2dbac9d763, 28 ahead / 3 behind.
- Exact-commit Push run 47737235317 and PR-event run 47737242115 were each inspected once; both completed success, all 9/9 jobs success. No polling.
- PWR validation passed in both events. PWR-01 ideal analytical invariants passed. PWR-02 averaged dq-loop invariants passed (id_error_A=-0.00060919584). Eight host regression tests passed: nominal current/bus ripple, voltage sensitivity, capacitor headroom/excess energy, invalid bus-window rejection, negative-regeneration rejection, zero-regeneration energy, averaged current loop, and operating point. These are analytical/model/host tests only, not physical or switched-capacitor validation.
- KiCad 9.0.8 exact Push artifact 16024617109, ZIP SHA-256 76930172639707e5d070e25dca6debc8473758d21c0ff75c5aa945c9b434740b: https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/47737235317/artifacts/16024617109. Full hierarchy: 260 pin-to-net assignments across 59 components, U1 package pins 1–100 present. PCB mapping: 70 exported schematic assignments match PCB pad nets across 14 footprints; no copper routing.
- ERC: 138 total = 8 errors / 130 warnings. Warning categories include 24 dangling global labels and 103 off-grid endpoints; do not describe this as clean ERC. Placement PCB DRC: 0 DRC violations, 40 unconnected pads, 0 footprint errors. It is still unrouted and not manufacturable.
- C11 disposable refresh remains inconclusive: lib_footprint_mismatch 0 before / 1 after; pcbnew DRC-mode FootprintNeedsUpdate=false, but optional WX_STRING_REPORTER is unavailable. Orientation normalization separately passes pad geometry and all 11 graphics parity on disposable copies. Original PCB SHA-256 b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063 and library SHA-256 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27 remain unchanged. No tracked CAD edits.

### Four-independent-resistor local-temperature worst case

Let a=R2/R1, b=R4/R3, and delta=b/a-1. For four independently heated resistors, first-order ratio mismatch is:

~~~text
delta(T) ≈ delta0
          + alpha4*DeltaT4 - alpha3*DeltaT3
          - alpha2*DeltaT2 + alpha1*DeltaT1
~~~

For a conservative symmetric bound |alpha_i| <= alpha_max and |DeltaT_i| <= DeltaT_max, the first-order thermal contribution is bounded by 4*alpha_max*DeltaT_max. An exact independent-corner bound for each fractional resistance change x=alpha_max*DeltaT_max is:

~~~text
delta_thermal,max = ((1+x)/(1-x))^2 - 1
~~~

If the initial ratio mismatch delta0 aligns with the thermal error, combine exactly as delta_total=(1+delta0)*(1+delta_thermal)-1. The following are sensitivity examples only: assume alpha_max=25 ppm/°C, delta0=100 ppm, k=0.698, V_CM=1.49 V, and a 3.3-V / 12-bit ADC (0.8057 mV/LSB). Each resistor's local temperature offset is independently allowed to reach ±DeltaT_max; this is deliberately more conservative than a matched, thermally coupled network.

| Per-element |ΔT| bound | Thermal-only mismatch | Total mismatch incl. 100 ppm initial | Ideal CM output error | Ideal ADC LSB |
|---:|---:|---:|---:|---:|
| ±10°C | 1,000.5 ppm | 1,100.6 ppm | 673.8 µV | 0.836 |
| ±25°C | 2,503.1 ppm | 2,603.4 ppm | 1.593 mV | 1.977 |
| ±50°C | 5,012.5 ppm | 5,113.0 ppm | 3.125 mV | 3.879 |

The network coefficient is A_CM=k*delta/[1+k*(1+delta)]; error is |V_CM*A_CM|. These figures do not assert that the design sees these temperature differences or that 25 ppm/°C is the chosen resistor TCR. The bound assumes independent worst-sign TCR/temperature corners and ignores thermal coupling. Replace it only with manufacturer-guaranteed ratio tolerance/tracking TCR and a defensible per-element thermal map. Keep MPN, tolerance, ratio grade, TCR, package, power and thermal field TBD. This remains resistor-only ideal math, not a total AFE error budget.

### Official model and design gates

- Rechecked TI's official OPA320 page: it lists OPAx320 PSpice Model (Rev. G), SBOM437G.ZIP, 30 KB. The official Download link resolves to https://www.ti.com/lit/zip/SBOM437, but the retrieval route and direct download still fail. No ZIP bytes, archive hash, model inspection or import. No substitute. Full OPA320 + F28003x switched-capacitor transient remains BLOCKED / NOT RUN.
- Pin-20 C_P remains TBD: do not resolve the SPRSP61C Rev.C package/mux vs Table 6-14 alias conflict without authoritative TI evidence. SPRZ496E Rev.E silicon-revision-0 ADC/CMPSS/DMA/ePWM errata remain design and firmware gates.
- System safe-off and fault reporting remain UNVERIFIED. Preserve native CAD and all TBDs. NO-CHARGE. NO STACK / NO POWER. No merge/rebase, local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 14. 2026-12-07 — refresh of final docs HEAD 79537a6c

### Repository and exact-head CI

- Main HEAD confirmed by recent commit lookup: 3d9c08d701631d4adb2892d56fb4308d08659c0b.
- PR #3 agent/ael-002-48v-modular-servo-brief: HEAD 79537a6cdec6a148a1f7e6bb89f12ad37603d3d4, Open/Draft/Unmerged, 1,645 ahead / 2 behind; refreshed metadata mergeable=true.
- PR #4 agent/mandatory-session-closeout: HEAD 6b62f195643299283d094d3685bbaa2dbac9d763, Open/Draft/Unmerged, 28 ahead / 3 behind; refreshed metadata mergeable=true.
- Exact-head Push 47738111704 and PR 47738119024 both completed success; 9/9 jobs in each. Inspected once; no polling.
- PWR-01 ideal analytical invariants pass. PWR-02 averaged dq-loop invariants pass (id_error_A=-0.00060919584). Eight PWR model host tests pass. These are not switched-capacitor or physical power-stage tests.
- Scaffold: 194 Python tests pass. C11 parameter-store and 62-byte parameter-payload C host tests both pass.
- KiCad 9.0.8: 260 hierarchical pin-to-net assignments / 59 components; 70 schematic-to-PCB pad-net assignments / 14 footprints. ERC 138 messages = 8 errors / 130 warnings (24 dangling external labels, 103 off-grid). Placement DRC 0 violations / 40 unconnected pads / 0 footprint errors; no copper routing.
- C11 disposable refresh: lib_footprint_mismatch 0 before / 1 after; DRC-mode FootprintNeedsUpdate=false; WX_STRING_REPORTER unavailable. Result remains inconclusive. Original PCB SHA-256 b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063 and library SHA-256 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27 remain unchanged.
- Push KiCad artifact 16025375150; ZIP SHA-256 4a62a0279c4b4fd83f599920f3be73149a63a0b12550a7fb974b6a3c98ad7e45.

### Native circuit and academy integration

- Re-fetched CTRL-01 root, CTRL-02 PWM/TRIP, CTRL-03 current/VBUS AFE and placement PCB at exact HEAD. All four Git blob SHA values are unchanged: root e5e20988baa8b3299ce3f2c768c663b5d2c270a5, CTRL-02 866e2fe0af6741bea2ddefd99115b23367d1c1bb, CTRL-03 6f7abf612f607ce4e3a7a677f1550e196cdf900b, PCB 829e1ad6262d2393179ed3f40c51d44f942d8375.
- CTRL-02 contains three ISO7741F DW-16 candidate symbols; external supply/return, gate-driver truth table, fault source/polarity, insulation and connectors remain unresolved.
- CTRL-03 contains three AMC1300B + OPA320 phase-current candidates and one AMC1311B + OPA320 VBUS candidate. 5 mΩ/2 W, 10 kΩ/6.98 kΩ and 100 Ω/1 nF labels are assumptions/placeholders, not approved BOM values.
- Chapter 15 §15.1.9 now maps these actual schematic paths to shunt/Kelvin, isolation, ratio, ADC acquisition and fast-trip lessons. The Academy traceability matrix maps Chapters 07/10/14/15/16/19 to implementation and verification gates.
- Preliminary control-board design status was corrected from stale pre-capture / 43-pin / clean ERC-DRC statements to exact current 260/70 mappings, ERC 8/130 and DRC 0/40 status. No native CAD edit.

### Open gates

TI OPAx320 PSpice Rev.G SBOM437G.ZIP remains listed on TI's official page, but archive retrieval is still unavailable; no substitute or model import. Full OPA320 + F28003x switched-capacitor transient BLOCKED / NOT RUN. SPRSP61C Rev.C pin-20 C_P conflict remains TBD. Apply SPRZ496E Rev.E ADC/CMPSS/DMA/ePWM errata. System safe-off/fault reporting UNVERIFIED. Preserve NO-CHARGE and NO STACK / NO POWER.


## 15. Documentation-head CI snapshot — 2026-12-07

After the seven documentation commits, PR #3 branch HEAD is ff2dd14d0cf8e3da7b10264e2c58399f673d7e41; compare to main 3d9c08d701631d4adb2892d56fb4308d08659c0b: 1,652 ahead / 2 behind. PR #3 and PR #4 remain Open/Draft/Unmerged. Exact-head Push run 47740625545 was queued at the one-time lookup; its job snapshot showed 7 jobs in progress and 2 completed successfully. Exact-head PR run 47740631856 was pending and returned no jobs at the one-time snapshot. No polling. This final documentation HEAD is therefore NOT yet CI-verified.

TI official product page was re-opened and still lists OPAx320 PSpice Model (Rev. G), SBOM437G.ZIP (30 KB). Clicking the official Download link resolves to https://www.ti.com/lit/zip/SBOM437, which is inaccessible through the retrieval path. No archive bytes/hash/import; no substitute. Full transient remains BLOCKED / NOT RUN.


## 16. Follow-on documentation checkpoint

The previous four-file closeout checkpoint was parent HEAD 25f33ce5c248cbb7b094bb60e875a11eab9d2b84. A one-time exact-head lookup at that SHA returned no Push or PR workflow runs. This entry records that absence without polling. The present closeout adds documentation only; inspect its resulting branch HEAD and exact-head CI once in the next operator cycle.


## 17. 2026-12-07 — CTRL-03 ADC filter design-space calculation

Added `projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md` after re-reading the ADC settling note and current CTRL-03 design contract.

- The current 100 Ω / 1 nF placeholder gives a simple 1.592-MHz RC pole; this does not match the separately stated initial 100–200-kHz anti-alias design assumption.
- Holding 100 Ω only as a calculation input, 8.2/10/15 nF give 194.1/159.2/106.1 kHz. No capacitor is selected.
- The existing charge-memory submodel predicts the initial previous-channel disturbance falls from about 22.8–24.5 mV at 1 nF to about 1.65–3.0 mV at 8.2–15 nF. In contrast, the separate ideal external-RC full-scale-to-0.5-LSB settling estimate increases to about 7.39–13.52 µs. These are two distinct settling phenomena and must not be conflated.
- A 100-nF comparison reduces the ideal charge-sharing disturbance below 0.5 LSB in the stated model, but its 15.9-kHz simple pole and 90.1-µs external step-settling estimate make it unsuitable to treat as an automatic fix.
- No OPA320 closed-loop dynamics, actual pin C_P assignment for pin 20, SOC order, ACQPS, PWM aperture, or system phase budget is closed. Full SPICE remains BLOCKED / NOT RUN. No schematic or PCB changes.
- This is MODEL_DERIVED sensitivity only. Keep all C values as AEL_ASSUMPTION; no BOM, no net changes, no power. **NO-CHARGE. NO STACK / NO POWER**.


## 18. 2026-12-07 — exact-head CI artifact, ADC channel mapping and C11 method correction

### Exact-head CI and artifact

At PR #3 HEAD `01d7c18461d594cde66a1e08ea827996c1eef746`:

- Push run `47751004753`: success, 9/9 jobs.
- PR-event run `47751012277`: success, 9/9 jobs.
- Scaffold: 194 Python tests passed in 84.243 s; 100-pin pin-type/package allocation validators passed; C parameter-store and canonical payload host tests passed.
- PWR-02 averaged dq loop invariants passed (`id_error_A=-0.00060919584`); PWR-01/PWR-02 model suite 8/8 passed.
- KiCad 9.0.8: 260 full-hierarchy pin-to-net assignments / 59 components; 70 schematic-to-PCB pad-net assignments / 14 footprints. ERC 138 messages = 8 errors / 130 warnings (24 dangling labels, 103 off-grid). Placement DRC 0 violations / 40 unconnected pads / 0 footprint errors. No copper routing.
- Artifact `16029929007`, ZIP SHA-256 `3968301ddedabf726548ce0df10d3837b8e3755c363d5b72907e02a5816bdd97`. Exact artifact contains the ERC/DRC/netlist and C11 reports.

### Source-backed ADC channel candidate

Added `projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md`.

- Native netlist maps IA/IB/IC/VBUS to U1 package pins 23/41/20/22.
- Candidate channels: IA→ADC-A0, IB→ADC-B0, IC→ADC-C0, VBUS→ADC-A1.
- SPRSP61C Rev.C Table 6-10 lists pin 20 as A11/B10/C0; Table 6-14 lists its C_P row as A11/B11/C0 (4.0 pF disabled / 6.5 pF enabled). B11 is separately pin 30. Therefore B10 C_P remains unresolved, but ADC-C0 or ADC-A11 on pin 20 has a documented C_P value. The candidate selects C0 and avoids B10.
- The four selected pins are identified as AIO inputs in Table 6-10. Current TI SPRZ496E Rev.E (revised August 2026) Table 3-2 says AIO + ADC + CMPSS does not require the AGPIO-specific workaround; the 53-Ω / up-to-50-ns glitch is specific to the AGPIO path. This is conditional on retaining AIO pin configuration.
- SOC index/order, cross-module trigger alignment, ADC-A0/A1 sequencing, ACQPS, SYSCLK/ADCCLK, reference mode and CMPSS filter/latch remain TBD. No SysConfig or native CAD assignment was changed.

### C11 evidence correction

The exact artifact shows:
- C11 DRC-mode `FootprintNeedsUpdate=false`.
- Pad numbers and normalized local pad geometry match; all 11 graphics match after accounting for board placement coordinates vs library-local coordinates.
- The disposable normalized candidate has 0 library-mismatch DRC markers and the same 40 unconnected pads; original board/library hashes remain unchanged.
- The separate 0→1 mismatch from `experiment_c11_disposable_copy.py` is not a valid parity result. Its helper copied library-local graphics/pads directly into the board-coordinate footprint while retaining the board placement transform, without applying the required rotation/translation. This naive replacement creates a mismatch. The script was corrected to label the run diagnostic-only and explain the coordinate-frame limitation.
- Limited conclusion: **current C11 parity passes the available DRC-mode FootprintNeedsUpdate + normalized-geometry checks**. WX_STRING_REPORTER is unavailable, so this is not a blanket library-update/manufacturing sign-off.

### Official OPA320 Rev.G model

TI OPA320 product page still lists OPAx320 PSpice Model Rev.G, `SBOM437G.ZIP` (30 KB). The official download link resolves to `https://www.ti.com/lit/zip/SBOM437`, which remains inaccessible through web retrieval; direct download attempts to both the resolved URL and the SBOM437G variant failed. No bytes, archive SHA, model pin/revision inspection or import. Full OPA320 + switched-capacitor ADC transient remains **BLOCKED / NOT RUN**. No Rev.F TINA or third-party substitute.

### Safety / disposition

No native schematic/PCB changes. No component values, SOC/ACQPS, supply, bias, ground tie or footprint selected. PR #3 and PR #4 remain Open/Draft/Unmerged; no merge/rebase. **NO-CHARGE. NO STACK / NO POWER.** No local access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 19. 2026-12-07 — ADC SOC scheduling proposal

Added AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md.

- TI SPRSP61C §6.13.3 says each ADC module has one S+H and multiple duplicated ADC modules permit simultaneous sampling. Candidate phase-current mapping therefore places IA/A0, IB/B0, IC/C0 on ADCA/B/C SOC0 with the same ePWM trigger.
- VBUS/A1 shares ADCA with IA/A0 and cannot be sampled simultaneously. Candidate VBUS ADCA SOC1 is sequential after SOC0 if same-triggered, or uses a slower separate ePWM event.
- SOC0 high-priority on ADCA is only a proposal; pending SOC and round-robin state must be checked. Result-latch/DMA stale-result timing, even ADCCLK divider, ACQPS and PWM deadline remain gates.
- No clock, PWM, SOC, ACQPS, trigger, reference mode or VBUS cadence selected. No firmware or CAD changed.


## 20. Current documentation HEAD and one-shot CI status

- After the ADC channel/SOC mapping and Academy updates, current PR #3 docs HEAD is `b29d5195efcb7b8e635c5543e19d472a5408cae2`; main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 is 1,694 ahead / 2 behind, Open/Draft/Unmerged. PR #4 remains `6b62f195643299283d094d3685bbaa2dbac9d763`, 28 ahead / 3 behind, Open/Draft/Unmerged.
- One-time exact-head run lookup: Push `47767816021` and PR `47767823088` both in progress. Push jobs: 4/9 success, 5 in progress, no failures. PR jobs: 3/9 success, 6 in progress, no failures. No polling.
- This HEAD includes the ADC SOC scheduling proposal and Chapter 15 §15.1.12. The previous code-bearing HEAD `01d7c184...` has fully completed 9/9 Push and PR runs; the current docs HEAD is not yet CI-complete.
- No CAD/firmware values changed. Do not infer CI success for `b29d5195...` from the previous HEAD.


## 21. Final docs checkpoint before next one-shot CI

- Current PR #3 docs HEAD `b67b5b7ff8b704cc98a1e057549dca0195fbb506`; main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 1,699 ahead / 2 behind. PR #4 remains `6b62f195643299283d094d3685bbaa2dbac9d763`, 28 ahead / 3 behind. Both Open/Draft/Unmerged.
- Exact-head Push `47767991772` and PR `47767998907`: both in progress at one-time inspection. Each had 3/9 jobs completed success and 6 in progress; no failures observed. No polling.
- Re-fetched all 15 active changed files at this branch ref, including the ADC channel/SOC notes, Chapter 15, traceability/source register, C11 diagnostic script, experiment note, project state, closeout and operator loop.
- Next state-record commit will record this one-shot result; inspect the resulting final HEAD once and do not poll.


## 22. 2026-12-07 — exact-head CI and ADC timing-source correction

### Exact-head CI snapshot

- PR #3 branch agent/ael-002-48v-modular-servo-brief HEAD: 13fe251101189f1615a467cdd48b89be68efbf83; main: 3d9c08d701631d4adb2892d56fb4308d08659c0b; PR #3 Open/Draft/Unmerged, 1,703 ahead / 2 behind.
- PR #4 HEAD 6b62f195643299283d094d3685bbaa2dbac9d763, Open/Draft/Unmerged, 28 ahead / 3 behind.
- Exact-head Push run 47768214404: **completed success, 9/9 jobs**. Jobs: resistive-zero-event-probe, pwr-model-validation, post-qrr-test-slice, rk4-crosscheck-probe, KiCad, Lian regression, resistive-zero-event-MNA comparison, scaffold, Qrr runtime probe — all success.
- Exact-head PR-event lookup for the same SHA returned no workflow run. PR CI is **not verified**; no polling/retry.
- KiCad artifact 16037885134, downloaded and inspected; ZIP SHA-256 62bed0a71d66acbba6dc3b8d18fb4d037d07a8730f1118f4912ceaf94cc4ffd8.
  - KiCad 9.0.8 ERC: **8 errors / 130 warnings**.
  - Placement DRC: **0 geometric violations / 40 unconnected pads / 0 footprint errors**. The 40 unconnected pads remain an expected placement-only, unrouted checkpoint; this is not a routed-board sign-off.
  - C11 FootprintNeedsUpdate in DRC mode: **false**. Reporter API unavailable. Raw getter fields include coordinate-frame/version differences and are supplementary, not a parity verdict.
  - The naive temporary replacement experiment still reports 0→1 lib_footprint_mismatch, but it copies library-local geometry without board rotation/translation; it is **diagnostic-only and invalid as a parity test**.
  - Original board SHA-256 before/after: b267d6f247b3d587fb77933366099b8fa8e481aebefc8612883206bb99815063; original library SHA-256 before/after: 40fe6e8be24f3e05986206d14d217a87e039fb2ff806a27155c47bc5275fed27. Both preserved unchanged.

### ADC timing-source findings

- SPRSP61C Rev.C §6.13.3 supports the A/B/C separate-module common-trigger candidate, but no zero-skew claim is justified without TRM/register/clock-path verification.
- Figure 6-45's SOC0-before-SOC1 sequence is conditional on no other pending/converting SOC and a round-robin pointer selecting SOC0. Treat it as an example, not an unconditional order.
- Driverlib defines sampleWindow in SYSCLK cycles (1–512) and requires at least one ADCCLK cycle. t_SH=(ACQPS+1)×T_SYSCLK; t_LAT gates result freshness.
- Errata “even PRESCALE” means even register encodings. Driverlib integer divider enumerators DIV1..DIV8 map to register values 0,2,4,6,8,10,12,14. Do not confuse encoding parity with numerical divide ratio parity.
- DMA stale-result advisory is conditional on late ADC interrupt, PRESCALE>2, ADCINT-triggered immediate DMA result read, and DMA idle at trigger. Dummy-then-real two-channel DMA is the workaround only when that conjunction applies; CPU ISR/CLA/poll paths are stated unaffected.
- Official SPRUIW9 Rev.C TRM is listed by TI, but direct PDF retrieval failed in this session. The review is based on the accessible datasheet, Driverlib API and silicon errata; TRM-level synchronization/arbitration review remains OPEN.

### Design disposition

No SOC, priority, trigger, SYSCLK, ADCCLK/PRESCALE, ACQPS, PWM timing, VBUS cadence, reference mode, DMA/ISR strategy or firmware configuration selected. No SysConfig, firmware, schematic, PCB, BOM, C11 board or library modification. Full OPA320 + switched-capacitor ADC transient remains **BLOCKED / NOT RUN** until official OPAx320 SBOM437G Rev.G is obtained and inspected; no substitute model. Preserve **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-07 continuation — TRM discovery and exact-head CI correction

- Re-read the actual PR #3 branch HEAD and current PR #3/#4 metadata. PR #3 HEAD `9bea72cdaaa79da30ff69c5cb10340da0745afb1`, Open/Draft/Unmerged, 1,712 ahead / 2 behind main `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #4 HEAD `6b62f195643299283d094d3685bbaa2dbac9d763`, Open/Draft/Unmerged, 28 ahead / 3 behind.
- Corrected the previous session's incomplete CI report: exact-head Push run **47770823398** and PR run **47770831056** both completed successfully with **9/9 jobs**. All nine job names were independently inspected on each run: rk4-crosscheck-probe, pwr-model-validation, resistive-zero-event-mna-compare, lian-regression, kicad, resistive-zero-event-probe, qrr-runtime-probe, post-qrr-test-slice, scaffold.
- New primary-source discovery: official TI **TMS320F28003x Technical Reference Manual SPRUIW9C Rev.C**, direct TI PDF URL `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF is now discoverable and indexed by the web retrieval service. Its contents identify ADC Chapter 16 (p.1849 onward), including §16.5 conversion priority (p.1861), §16.7 EOC/interrupt (p.1866), §16.12 timing diagrams (p.1875), §16.13.1 synchronous operation (p.1878), §16.13.2 acquisition-window duration (p.1881), and §16.13.3 simultaneous sampling (p.1883).
- **Evidence boundary:** this session confirmed the official document identity, revision, PDF endpoint, and precise section/page map. The extracted PDF text available in this session exposed the table of contents but not yet the body text for those ADC sections. Therefore the register-level synchronizer/lockstep rules are **not yet signed off**. The former statement that the document could not be found is superseded; the remaining task is body-text extraction and section-by-section review, not document discovery.
- No ADC clocks, SOC indices, priority policy, ACQPS, trigger phase, VBUS cadence, reference mode, DMA/ISR topology or PWM deadlines selected. No firmware/SysConfig/CAD/BOM changes. IA=A0 / IB=B0 / IC=C0 and VBUS=A1 remain candidates only.
- OPAx320 SBOM437G Rev.G remains unavailable for model validation; no substitute. Full OPA320/ADC transient remains **BLOCKED / NOT RUN**. Preserve **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-07 final continuation checkpoint — official TRM discovery

- Final documentation HEAD before this closeout: `bc695d52959e2b3c1cc6069c0e46408565bae345`. PR #3 Open/Draft/Unmerged; 1,719 ahead / 2 behind main `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #4 remains Open/Draft/Unmerged at `6b62f195643299283d094d3685bbaa2dbac9d763` (28 ahead / 3 behind).
- At prior exact code/document HEAD `9bea72cdaaa79da30ff69c5cb10340da0745afb1`, Push run `47770823398` and PR run `47770831056` were both independently inspected and completed 9/9 success. Do not transfer those CI results to later documentation-only commits.
- Exact-head Push and PR-event lookups for `bc695d52959e2b3c1cc6069c0e46408565bae345` each returned no workflow runs. No polling.
- Official TI SPRUIW9C Rev.C PDF endpoint and ADC Chapter 16 section/page map are now recorded. The PDF index confirms §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881 and §16.13.3 p.1883. However this session's extracted PDF text exposed the table of contents, not the section bodies. Register-level timing/synchronization sign-off remains OPEN; the previous “document unavailable” wording is superseded by “document located, body extraction pending”.
- Updated experiment, PROJECT_STATE, SESSION_CLOSEOUT, ONE_BUTTON_OPERATOR_LOOP, SOURCE_REVIEW_REGISTER, CTRL-03 SOC proposal and Academy Chapter 15. All seven files were fetched again at `bc695d52959e2b3c1cc6069c0e46408565bae345` and each expected marker was confirmed.
- Next-turn action control must submit the operator-loop prompt via the chat action; a copy-only control is not an execution button. No background or GitHub Actions dispatch is implied.
- No SOC/clock/ACQPS/trigger/VBUS cadence/DMA/ISR design value selected; no native CAD, firmware, SysConfig or BOM edit. OPAx320 SBOM437G Rev.G still blocked; transient BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER**.


### 2026-12-07 — ADC Chapter 16 body retrieval attempt and datasheet cross-check

- Re-confirmed official TI SPRUIW9C Rev.C document identity and TOC locators: §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883; Figure index lists synchronous-operation examples 16-14 through 16-18.
- Attempted body extraction from TI's official PDF endpoint. The web PDF parser exposed the document front matter/TOC and stops before ADC Chapter 16. A third-party Scribd copy has a searchable TOC but did not expose a verifiable body passage for the requested sections in this session. The manual body is therefore **NOT YET REVIEWED**. Do not cite the third-party copy as primary evidence or claim TRM sign-off.
- Directly retrieved and inspected TI SPRSP61C Rev.C §6.13.3.1/Table 6-12 (printed p.126), §6.13.3.2/Table 6-18/6-19 (pp.127, 132–133), and Figure 6-45 (p.132). Confirmed per-module ADC clock, per-SOC trigger and ACQPS; differing module settings may cause asynchronous operation. Confirmed tSH/tLAT/tEOC/tINT definitions and conditional SOC0-first assumptions.
- New design constraint: a common ePWM trigger is not sufficient to claim simultaneous/matched apertures. Require identical/compatible module clock configuration, matching per-SOC trigger and acquisition-window settings, and TRM-confirmed synchronization/idle/pending behavior. No numerical settings chosen.
- IA=A0 / IB=B0 / IC=C0 remains a candidate only; VBUS=A1 remains sequential/slower candidate only. No firmware/SysConfig/CAD/BOM change. OPAx320 SBOM437G Rev.G remains blocked; full transient BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-07 final checkpoint — ADC synchronization research

- PR #3 HEAD before closeout `b9169d8a9ab580629a735e02357569d8677c9fb6`; main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged, 1,731 ahead / 2 behind. PR #4 HEAD `6b62f195643299283d094d3685bbaa2dbac9d763`, Open/Draft/Unmerged, 28 ahead / 3 behind. No merge/rebase.
- On `b9169d8...`, Push run `47775339386` was **queued** at the one-time inspection; PR-event lookup returned no run. No polling.
- Eight updated artifacts (Academy Ch.15, SOURCE_REVIEW_REGISTER, ADC SOC proposal, channel/CMPSS map, experiment log, PROJECT_STATE, SESSION_CLOSEOUT and ONE_BUTTON_OPERATOR_LOOP) were fetched at `b9169d8...`; every expected technical/status marker was present.
- TI SPRSP61C Rev.C body cross-check: Table 6-12 p.126 (per-module clock; per-SOC trigger and ACQPS; differing module settings can cause asynchronous operation), Tables 6-18/6-19 pp.132–133 (tSH/tLAT/tEOC/tINT), Figure 6-45 p.132 (conditional SOC0-first assumptions). Common ePWM trigger alone does not prove synchronous aperture.
- TI SPRUIW9C Rev.C official PDF and ADC Chapter 16 TOC map are confirmed, but TI PDF extraction in this session stops before Chapter 16 body. Requested TRM sections remain **NOT YET REVIEWED / OPEN**; no register-level synchronization or arbitration sign-off. Third-party copy was not accepted as primary evidence.
- No ADC values selected. IA=A0 / IB=B0 / IC=C0 and VBUS=A1 remain candidates only. OPAx320 SBOM437G Rev.G still blocked; full transient BLOCKED / NOT RUN. No firmware/SysConfig/CAD/BOM changes. **NO-CHARGE / NO STACK / NO POWER**.


## Final exact-head check — 2026-12-07

- After the documentation closeout commits, PR #3 points to `6866ea296b4965b6373e7db84c722c77957966de`; it remains Open/Draft/Unmerged, 1,735 ahead / 2 behind main `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #4 remains Open/Draft/Unmerged at `6b62f195643299283d094d3685bbaa2dbac9d763`, 28 ahead / 3 behind.
- Exact-head Push lookup for `6866ea296b4965b6373e7db84c722c77957966de`: **no workflow run returned**. Exact-head PR-event lookup: **no workflow run returned**. Each queried once; no polling. CI is **UNVERIFIED** for this exact final docs HEAD.
- All eight technical artifacts were fetched at this exact HEAD and the new ADC evidence markers were confirmed. The four closeout/state/operator artifacts also contain the current ADC sync evidence and prior CI caveats.
- Keep the TRM body review OPEN: official SPRUIW9C Rev.C document/TOC is located, but Chapter 16 body extraction did not succeed. The datasheet SPRSP61C Rev.C body evidence is separately verified and must not be mislabelled as TRM review.


## 2026-12-08 — official TI SPRUIW9C Rev.C ADC retrieval checkpoint

- Official source identity verified: Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, literature number **SPRUIW9C**, October 2021 / revised March 2024. Official TI PDF endpoint: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official TI PDF extraction and TI-indexed TOC expose Chapter 16, **Analog-to-Digital Converter (ADC)**, starting at printed p.1849; §16.5 ADC Conversion Priority p.1861; §16.7 EOC and Interrupt Operation p.1866; §16.12 ADC Timings p.1875; §16.13.1 Ensuring Synchronous Operation p.1878; §16.13.2 Choosing an Acquisition Window Duration p.1881; §16.13.3 ADC Timing Calculations p.1883.
- TI's figure index confirms: Figure 16-12 early-interrupt 12-bit timing p.1876; Figure 16-13 late-interrupt 12-bit timing p.1877; Figure 16-14 basic synchronous operation p.1878; Figure 16-15 multiple trigger sources p.1879; Figures 16-16 and 16-17 uneven SOC-number cases p.1880; Figure 16-18 synchronous-equivalent non-overlapping conversions p.1881. Register field tables are indexed, including Table 16-44 ADCSOCPRICTL p.1930 and Table 16-51 ADCSOC0CTL p.1951.
- **Retrieval limitation (not a design conclusion):** the official TI PDF text extraction available in this session stops at Chapter 3 / printed p.200; direct official PDF download attempts failed, and direct page retrieval for the ADC body/artwork was inaccessible. The TOC and figure/table page locators are verified metadata only. They do not reveal the Chapter 16 prose, diagram waveforms, or register-field definitions. Thus the requested body, Figures 16-12–16-18 artwork and register semantics remain **NOT RETRIEVED / NOT REVIEWED**. TRM review stays **OPEN**.
- No nonofficial copy, other MCU family, or cross-family register/timing material was used to fill the gap. No guessed ADC semantics are added.
- Preserve separately verified TI SPRSP61C Rev.C facts and Figure 6-45 preconditions: per-module ADC clock; per-SOC trigger and ACQPS; differing module settings may cause asynchronous operation; Figure 6-45's SOC0-first example is conditional on no other SOC converting/pending and the round-robin pointer selecting SOC0. A common ePWM trigger alone does not establish aligned apertures.
- Keep candidate mappings only: **IA=A0, IB=B0, IC=C0, VBUS=A1**. Do not assign SYSCLK, PRESCALE, SOC numbers, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path, or PWM deadline. OPAx320 **SBOM437G Rev.G unavailable; transient BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — second official TI SPRUIW9C Rev.C retrieval checkpoint

- Additional TI-hosted indexing evidence was retrieved from the official SPRUIW9C PDF endpoint (TI-hosted indexed pages). The official TOC identifies Figures 16-12 through 16-18 by exact titles and printed pages: 16-12 early-interrupt 12-bit timing (1876); 16-13 late-interrupt 12-bit timing (1877); 16-14 basic synchronous operation (1878); 16-15 synchronous operation with multiple trigger sources (1879); 16-16 synchronous operation with uneven SOC numbers (1880); 16-17 asynchronous operation with uneven SOC numbers — trigger overflow (1880); 16-18 synchronous-equivalent operation with non-overlapping conversions (1881).
- The TI-hosted TOC also confirms ADC register field-description table locations: Table 16-35 ADCCTL1 (1916); 16-36 ADCCTL2 (1918); 16-37 ADCBURSTCTL (1919); 16-38 ADCINTFLG (1921); 16-39 ADCINTFLGCLR (1923); 16-40 ADCINTOVF (1924); 16-41 ADCINTOVFCLR (1925); 16-42 ADCINTSEL1N2 (1926); 16-43 ADCINTSEL3N4 (1928); 16-44 ADCSOCPRICTL (1930); 16-45/46 ADCINTSOCSEL1/2 (1932/1934); 16-47 ADCSOCFLG1 (1936); 16-48 ADCSOCFRC1 (1940); 16-49/50 ADCSOCOVF1/CLR1 (1945/1948); 16-51 through 16-66 ADCSOC0CTL through ADCSOC15CTL (1951–1981, each table's page individually indexed); 16-67 ADCEVTSTAT (1983); 16-68 ADCEVTCLR (1986); 16-69 ADCEVTSEL (1988).
- These are **TI-hosted table-of-contents/index facts only**. They do not constitute retrieval of the Chapter 16 body, figure artwork/waveforms, or any register field bit/encoding/reset/semantics. Direct opening of the TI PDF at printed pages 1876, 1881, 1930 and 1951 returned an access error. Exact searches for the register field contents and timing text did not return the requested Rev.C page bodies. Therefore no ADC register field definition or timing rule is newly approved; TRM review remains **OPEN**.
- Official TI C2000 F28003x DriverLib API guide was discoverable, but it is not a substitute for SPRUIW9C register tables or figure review; it is not used to fill unresolved TRM evidence. No other MCU family or nonofficial source was used.
- Preserve the existing SPRSP61C Rev.C / Figure 6-45 preconditions and all candidate-only channel mappings. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 SBOM437G Rev.G remains unavailable; transient BLOCKED / NOT RUN.
- CI snapshot at this session's single inspection: exact HEAD d60ba924f6659195855abf76ee37b432ecea40d9 Push run 47966017055 jobs all reported completed/success; exact-head PR run 47966023193 had eight jobs completed/success and resistive-zero-event-mna-compare still in_progress. Do not poll. PR #4 exact HEAD 0d6990b0b9e3a92f5b1094215d821e745b9f943b Push run 47965447343 and PR run 47965454111 jobs were completed/success. This snapshot does not claim the overall PR #3 PR run completed.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, physical or hardware work.


## 2026-12-08 — official TI ADC evidence boundary and exact-head CI refresh

- Refreshed repository state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 remains Open/Draft/Unmerged at the branch HEAD recorded for this checkpoint; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase performed.
- PR #3 exact HEAD before this documentation-only checkpoint: `e677a81957a2c952dc433398f67476bf73478c0b`. Exact-head Push run `47966583714` and PR run `47966591240` were both still in progress at the single jobs inspection. Push jobs completed successfully: KiCad, Lian regression, RK4 crosscheck, PWR model validation, Qrr runtime probe. Push jobs still running: post-Qrr test slice, resistive-zero-event probe, scaffold, resistive-zero-event MNA comparison. PR jobs completed successfully: PWR model validation, Lian regression, Qrr runtime probe, RK4 crosscheck, KiCad. PR jobs still running: resistive-zero-event probe, scaffold, post-Qrr test slice, MNA comparison. No failed job was present in the one-time inspection. Do not poll; this is not a completed overall CI result.
- PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push run `47965447343` and PR run `47965454111` completed successfully; scaffold and KiCad jobs successful.
- Official TI source reviewed: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (SPRUIW9C Rev.C, revised March 2024). Official TI-indexed PDF content again exposes only TOC pages in the retrievable search results. It confirms figure captions/pages 16-12 through 16-18 (pp.1876–1881) and field-description table index Table 16-35 through 16-69 (pp.1916–1988). These are index locators, not actual chapter body, figure artwork or field definitions.
- Official TI PDF direct open is inaccessible in the available retrieval channel; direct PDF download from the official TI URL failed. Searches restricted to ti.com did not yield the requested Rev.C chapter body, diagram artwork or field-definition table contents. No nonofficial copies, alternate MCU families, unrelated TI SDKs, or inferred register details were used to fill the gap. Therefore **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; ADC register field definitions NOT RETRIEVED; TRM review remains OPEN**.
- Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions exactly as previously recorded. Candidate-only signal map remains IA=A0, IB=B0, IC=C0, VBUS=A1. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable; transient **BLOCKED / NOT RUN**. No model approval implied.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — alternate official TI delivery-route attempt and exact-head CI result

- Session resumed from the actual GitHub branch HEAD `a1373fa80fa8379e7c2be11e284e0b3657a713c8`; refreshed main `3d9c08d701631d4adb2892d56fb4308d08659c0b`, PR #3 and PR #4, and all listed repository branches. PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. No merge or rebase was performed.
- Exact-head PR #3 CI was rechecked once: Push run `47966850077` = completed/success; PR run `47966856601` = completed/success. Each jobs list was inspected once; all nine jobs in each run completed successfully: KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe and resistive-zero-event MNA comparison. No polling.
- TI official delivery-route attempts: canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI alternate regional PDF routes on `ti.com.cn` and `ti.com/jp`; TI short document route `https://www.ti.com/lit/pdf/SPRUIW9C`; attempted HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; and TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C`. PDF opens and alternate routes are not exposing the chapter body through the available retrieval interface; short-link, HTML and document-viewer opens are inaccessible. The regional official search-indexed results still expose TOC only.
- Official TI index confirms only locators: Figures 16-12–16-18 at printed pages 1876–1881; Table 16-35 through Table 16-69 at printed pages 1916–1988. No actual figure artwork, chapter paragraphs, register bit-field rows, field encodings, reset values or descriptions were obtained. **TOC metadata is not accepted as evidence of content.** TRM review remains **OPEN**; requested body/figures/field definitions remain **NOT RETRIEVED**.
- A search result from a nonofficial file-hosting/community source appeared during broad indexing; it was deliberately excluded. No nonofficial copy or other MCU family was used to fill gaps. TI C2000 DriverLib or other collateral is not substituted for the requested SPRUIW9C Rev.C source.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignment, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI regional PDF route verified; Chapter 16 extraction still blocked

- Refreshed actual GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `afde9455f890f0d03e945e29a0c9c8773a4221dc`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All listed branch refs were refreshed. No merge or rebase.
- Exact-head CI for PR #3 HEAD `afde9455f890f0d03e945e29a0c9c8773a4221dc`: Push run `47967823397` completed success; PR run `47967830883` completed success. Each run's jobs inspected once; all nine jobs passed in both (KiCad, scaffold, PWR model validation, Lian regression, RK4 crosscheck, Qrr runtime probe, post-Qrr test slice, resistive-zero-event probe, resistive-zero-event MNA comparison). No polling.
- **New official-route finding:** the TI Japan regional document delivery URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780` is an official TI-hosted SPRUIW9C Rev.C PDF and the PDF text service opened it successfully. The extracted PDF text is truncated at the early part of the manual (through printed page 177 / around lines 10,116); it does not expose the requested Chapter 16 pages. Attempted direct opening at page 1876 and screenshot extraction at zero-based page 1875 failed. This is a verified improvement in route discovery, not successful retrieval of Chapter 16 content.
- The official PDF extraction verifies title/revision (SPRUIW9C, October 2021–revised March 2024), and its TOC index locates Figures 16-12 through 16-18 at printed pp.1876–1881 and Tables 16-35 through 16-69 at pp.1916–1988. This remains locator metadata only. No Chapter 16 prose, actual figure artwork, register bit positions/field descriptions/reset values/access types/encodings have been retrieved. **TRM review remains OPEN; requested body/figures/field descriptions NOT RETRIEVED.**
- A broad index surfaced a Scribd-hosted copy and old/unrelated TI-family material; excluded. No unofficial document or other MCU family was used. Do not borrow their descriptions. Official TI DriverLib is not a substitute for this TRM request.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF route and page-range extraction investigation

- Refreshed GitHub refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All repository branch refs were enumerated/refreshed. No merge or rebase.
- Exact-head CI snapshot for PR #3 `44aedc633e97ed7a2fe27f302691dae1cfa5d0c7`: Push `47969630733` and PR `47969639312` were both In Progress at this turn's run lookup. Each jobs list was inspected once: Push completed-success jobs Qrr runtime, PWR model validation, RK4 crosscheck, KiCad and Lian regression; scaffold, resistive-zero-event MNA compare, post-Qrr slice and resistive-zero-event probe were still in progress. PR completed-success jobs Qrr runtime, RK4 crosscheck, PWR model validation, Lian regression and KiCad; resistive-zero-event probe, MNA compare, scaffold and post-Qrr slice were still in progress. No failures observed. No polling. PR #4 exact HEAD `0d6990b0b9e3a92f5b1094215d821e745b9f943b`: Push `47965447343` and PR `47965454111` completed successfully; scaffold and KiCad passed in both.
- Official TI delivery investigation used only TI-hosted SPRUIW9C Rev.C paths and official TI technical-document search/viewer routes: Japan regional PDF `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780`; canonical US PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; TI short literature URL `https://www.ti.com/lit/pdf/SPRUIW9C`; TI technical-doc search portal `https://www.ti.com/technical-documents/techdoc`; document-viewer URL `https://www.ti.com/document-viewer/SPRUIW9C`; and official regional China PDF path. Web-indexed official PDF opens yield extracted text only from early pages/TOC; page-fragment opens for pp.1876+ are inaccessible. Direct PDF downloads of both Japan and canonical US URLs failed in the available container downloader. TI short URL and document-viewer direct open also inaccessible. No official page-range endpoint or separately served Chapter 16 asset could be verified from these routes.
- Official TI search indexing confirms Figure captions: 16-12 early-interrupt 12-bit ADC timing (p.1876), 16-13 late-interrupt 12-bit ADC timing (p.1877), 16-14 basic synchronous operation (p.1878), 16-15 multiple trigger sources (p.1879), 16-16 uneven SOC numbers (p.1880), 16-17 asynchronous uneven SOC/trigger overflow (p.1880), 16-18 synchronous-equivalent non-overlapping conversions (p.1881). It also confirms TOC labels for Tables 16-35 through 16-69 and their page locations. These are **TOC captions/locators only**, not figure graphics or register field contents.
- Searches for the requested exact Chapter 16 body, figure captions plus context, and register field descriptions through TI-only domains returned only TOC/index fragments, not actual page bodies. A TI F28003x DriverLib API page was discoverable but deliberately not used as a substitute for the TRM. Non-TI indexed results and unrelated MCU-family manuals were excluded. **Chapter 16 body NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field definitions NOT RETRIEVED; TRM review remains OPEN.**
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official PDF extraction boundary and delivery-path checkpoint

- Refreshed refs at session start: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `1b7075481a95bd20253fd474ba277364ae202b2e`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. Enumerated all branch refs. No merge/rebase.
- Exact-head CI for PR #3 HEAD `1b7075481a95bd20253fd474ba277364ae202b2e`: Push run `47969948544`, PR run `47969958085`; both In Progress at run lookup. Jobs inspected once each, no polling. Push completed-success: kicad, rk4-crosscheck-probe, lian-regression, pwr-model-validation, qrr-runtime-probe; in progress: resistive-zero-event-probe, scaffold, resistive-zero-event-mna-compare, post-qrr-test-slice. PR completed-success: kicad, lian-regression, pwr-model-validation, rk4-crosscheck-probe, scaffold, qrr-runtime-probe, resistive-zero-event-probe; in progress: post-qrr-test-slice, resistive-zero-event-mna-compare. No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` both completed successfully; scaffold and KiCad succeeded in both.
- Official TI PDF opened through `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=35` and alternate regional official Japan route `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf`. TI PDF metadata confirms SPRUIW9C, October 2021–Revised March 2024. The web PDF extractor now exposes 13,172 lines and reaches printed page 179 in the actual body (line 12009–12017); this is still before Chapter 16, which starts at printed page 1849. Earlier extraction ending around page 177 is consistent with this cutoff; neither reaches Chapter 16.
- TI PDF extraction confirms only TOC entries for Chapter 16: section 16.1–16.12 and figure/table titles/printed page locations. Official indexed TOC page 34/35 and page 70 results confirm figure captions and Table 16-35 through 16-69 titles/locations. These are navigation metadata, not ADC prose, diagram artwork or field descriptions.
- Delivery mechanisms tested: (1) official PDF URL with #page=1876 opened as inaccessible; (2) screenshot request for zero-based page 1875 failed; (3) official TI document-viewer route `https://www.ti.com/document-viewer/SPRUIW9C` inaccessible in web retrieval; (4) TI technical-document portal `https://www.ti.com/technical-documents/techdoc` opens a search form but provides no verified Chapter 16 page-range or individual-page endpoint; (5) TI short literature URL had previously been inaccessible; (6) direct HTTP Range request `bytes=0-1023` to TI PDF could not be attempted to completion because runtime DNS resolution for www.ti.com failed. No guessed endpoint is treated as real.
- New official TI search attempts targeting ADC SOC text, Figure 16-12, ADCCTL1 field descriptions and ADCSOC0CTL returned only Chapter 16 TOC/figure-index material, not requested actual content. Non-TI sources and other MCU families were excluded.
- Status: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Do not change ADC design decisions based on TOC labels.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official viewer route check and exact-head CI completion

- Refreshed repository refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `27e132a0da6ff6cb8699578ae4eac6c43b236422`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 HEAD `27e132a0da6ff6cb8699578ae4eac6c43b236422`: Push run `47970477232` and PR run `47970483258` now both completed successfully. Each jobs list inspected once: all 9/9 jobs successful in each run (qrr-runtime-probe, resistive-zero-event-mna-compare, pwr-model-validation, post-qrr-test-slice, lian-regression, rk4-crosscheck-probe, kicad, resistive-zero-event-probe, scaffold). PR #4 exact-head Push `47965447343` and PR `47965454111` also completed successfully, 2/2 jobs each (scaffold, kicad). No polling.
- New official TI delivery-path test: TI's own search index surfaced an official HTML document-viewer URL pattern on another TI document, `https://www.ti.com/document-viewer/lit/html/SPRUIC8` (TI result `https://www.ti.com/document-viewer/lit/html/SPRUIC8E/GUID-752188AA-2D98-4F6E-8162-17738D0780F2`). Applying the same documented URL shape to the requested manual, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, returned inaccessible. This does not establish that SPRUIW9C has an HTML rendition or per-page GUID endpoints; do not invent GUIDs or assume an HTML edition exists.
- Official SPRUIW9C PDF search/index pages continue to expose TOC metadata only for Chapter 16. The official PDF opened as `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794035242648#page=10`; extractor reports 13,172 lines but extracted content ends around printed page 179, while Chapter 16 starts at printed page 1849. Search results for official TI URLs with #page=35/#page=70 expose only TOC captions and page numbers. Figure 16-12–16-18 actual artwork and Tables 16-35–16-69 field rows are still absent. No official page-range API, downloadable page image, Chapter 16 split asset or verified direct page link has been found.
- TI technical-doc search page remains a search form. The HTML viewer route pattern is now tested and rejected for SPRUIW9C; document-specific page delivery remains unverified. No non-TI source, unofficial mirror, or other MCU family used.
- Status unchanged: Chapter 16 actual prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review OPEN. TOC metadata is not evidence for register field definitions.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI official page-delivery search and prior-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `70a8a89d207efe78c1889800a624f5e21a747a12`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI recheck for PR #3 `70a8a89d207efe78c1889800a624f5e21a747a12`: Push `47971072397` and PR `47971081034` remained In Progress at one-time inspection. Jobs were inspected once: Push had 6 successful and 3 in progress (scaffold, post-qrr-test-slice, resistive-zero-event-mna-compare); PR had 6 successful and 3 in progress (scaffold, resistive-zero-event-probe, resistive-zero-event-mna-compare). No failed jobs observed. PR #4 exact-head Push `47965447343` and PR `47965454111` completed successfully, 2/2 jobs each. No polling.
- Official TI-only searches targeted SPRUIW9C Chapter 16 ADC SOC prose, Figure 16-12, ADCSOC0CTL/ACQPS and ADCCTL1/ADCCTL2 fields. Results for the exact SPRUIW9C PDF continued to return only TOC metadata. Official TI result confirms Figure 16-12–16-18 captions and Table 16-35–16-69 titles/page positions, but no field rows or diagram artwork. The TI-hosted PDF direct open for page 1876 failed as inaccessible. No Chapter 16 page-range endpoint, split-page PDF, downloadable figure asset, or verified HTML page GUID was found.
- TI official HTML viewer pattern was previously tested with SPRUIW9C and remained inaccessible. Search result for a different TI document showed a TI-hosted HTML viewer example, but this is not evidence SPRUIW9C has an HTML rendition. Do not infer or fabricate GUIDs/endpoints. TI API portal documents product/store APIs; no public technical-reference-manual page API was identified there. Do not use unrelated TI APIs as an undocumented PDF delivery mechanism.
- Official PDF extractor still reports 13,172 lines ending around printed page 179; Chapter 16 begins at printed page 1849. TOC metadata remains insufficient. Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. Non-TI sources and other MCU families excluded.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — TI Chapter 16 access retry and exact-head CI completion

- Refreshed GitHub state: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 Open/Draft/Unmerged at `9b03a393de50f53e92f395637f880e90f311fe34`; PR #4 Open/Draft/Unmerged at `0d6990b0b9e3a92f5b1094215d821e745b9f943b`. All 10 branch refs enumerated. No merge/rebase.
- Exact-head CI for PR #3 `9b03a393de50f53e92f395637f880e90f311fe34` completed: Push run `47971432464` SUCCESS, 9/9 jobs; PR run `47971444104` SUCCESS, 9/9 jobs. Every job list inspected once; no failed jobs. PR #4 exact-head Push `47965447343` SUCCESS, 2/2; PR `47965454111` SUCCESS, 2/2. No polling.
- Official TI search results again exposed SPRUIW9C Rev.C TOC only for the requested material: Figures 16-12–16-18 titles/pages 1876–1881; Tables 16-35–16-69 titles/pages 1916–1988. These are navigation metadata, not figure artwork or register-field definitions. Exact TI-only searches for early/late interrupt timing and ADCCTL/ADCSOC field descriptions returned TOC matches only.
- Opened official TI PDF at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The current web extraction reports 13,092 lines and its last visible content is printed page 200 (Chapter 3); this differs from an earlier extraction count of 13,172/approximately page 179, but both stop far before Chapter 16, which begins printed page 1849. Direct open of printed page 1876 and screenshot page index 1875 failed as inaccessible. TI technical-document portal remains a search form; no verified official page-range endpoint, PDF split asset, image route, or HTML page GUID was found. Do not invent GUIDs/endpoints or infer access routes from other TI documents.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED; TRM review remains OPEN. No technical conclusions or ADC settings derived from TOC.
- Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only. SYSCLK, PRESCALE, SOC assignments, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD.
- OPAx320 SBOM437G Rev.G remains unavailable: BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.
