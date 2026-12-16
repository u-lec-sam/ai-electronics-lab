# 15D. Current-sense timing and error budget — symbolic AEL-002 worksheet

**문서 유형:** 한국어 우선 설계 검토 워크시트 / 파라미터 모델
**성숙도:** 구조·식 검토용. 부품 선택, 토폴로지 승인, MCU 설정 또는 보호 성능 보증 자료 아님
**안전:** NO-CHARGE / NO STACK / NO POWER

## 1. 목적과 사용 규칙

이 워크시트는 전류 센싱 경로에서 서로 다른 시간·오차·보호 조건을 하나의 숫자로 섞지 않도록 한다. 모든 입력은 제조사 데이터시트, 승인된 시스템 요구사항, 검증된 회로 모델 또는 명시적 AEL_ASSUMPTION으로 채운다. 출처가 없으면 TBD로 둔다. 임의의 모터 전류, 변조율, dead time, blanking, ADC acquisition, amplifier settling, shunt thermal limit 또는 trip latency를 만들지 않는다.

기존 가정은 계산 예시의 참조점일 뿐이다.
- PWM frequency: 16 kHz, **AEL_ASSUMPTION** → period \(T_{PWM}=1/f_{PWM}=62.5\,\mu s\).
- Shunt placeholder: 5 mΩ / 2 W, **AEL_ASSUMPTION** only.
- Provisional 13.5 / 18 Arms values remain examples, not motor or product ratings.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; ADC Ch16 OPEN / NOT SIGNED OFF.

## 2. Low-side current sample window

PWM period and low-side conduction interval are different quantities. For a given phase and PWM state, define:
- `t_{LS,on}`: 선택한 상(phase)과 PWM 상태에서 실제 하측 스위치가 도통하는 구간. 게이트·데드타임 시퀀스를 반영해야 하며 현재 TBD.
- `t_{blank}`: 스위칭 스파이크를 제외하는 에지 블랭킹 구간. 현재 TBD.
- `t_{AFE,recovery}`: 관련 스위칭 에지 뒤 증폭기·필터가 회복하거나 요구 정확도로 정착하는 추가 구간. 현재 TBD.
- `t_{guard}`: 하측 스위치 도통이 끝나기 전에 확보하는 가드 구간. 현재 TBD.

For a general interval model, define the valid set rather than blindly subtracting durations:

\[
W_{valid,LS}=W_{LS,on}\setminus(W_{blank}\cup W_{AFE,recovery}\cup W_{guard})
\]

The sample must fit inside one contiguous component of this set. Let \(t_{valid,LS,max}\) be the length of its longest contiguous component. For a simple single-window case:

\[
t_{trigger,offset}+t_{acq}+t_{margin}\leq t_{valid,LS,max}
\]

If blanking and AFE recovery are sequential and non-overlapping, their durations may be added in a scalar budget. If they overlap, subtract the duration of their union only once; if the exclusions split the valid set into multiple windows, use the longest single window rather than the sum of all valid durations. This is interval bookkeeping, not a PWM controller equation. Do not hide dead time inside an assumed duty ratio: derive \(W_{LS,on}\) from the actual modulation, compare values, polarity, dead-time insertion and switching-state sequence when those requirements are available.

Here the trigger offset is measured from the beginning of the selected contiguous valid component. Trigger offset, acquisition aperture and margin are all TBD. If the sample point is not fixed, calculate the valid interval for every relevant phase and PWM sector/state; do not assume all three phases have identical windows.

For the existing frequency assumption only:

\[
T_{PWM}=\frac{1}{16\,000}=62.5\,\mu s
\]

This 62.5-µs period is **not** the low-side ON time, usable sampling window, ADC acquisition aperture, amplifier settling time or protection response time.

## 3. In-line phase sensing: switching transient exclusion

In-line sensing does not require the lower-switch-only conduction window for phase-current observability, but it does not mean the analog signal is perfectly valid at every instant. Define:
- (t_{edge}): switching transition time.
- (t_{CM,recovery}): interval until the actual amplifier input common-mode/transient response is within its valid operating region.
- (t_{AFE,settle}): analog chain settling interval to the allocated error.
- (t_{ADC,acq}): ADC acquisition aperture.

The usable sample region must be derived from the actual phase-node waveform and device-specific operating/common-mode/transient limits. Do not substitute AMC1300B CMTI for its normal input common-mode range, and do not treat the TI SLYT762 illustrative 10-kV/µs waveform as an AEL requirement. A component CMTI rating alone does not establish system-level dv/dt, isolation coordination or analog accuracy.

## 4. Shunt conversion, loss and pulse energy

For a shunt resistance \(R_{SH}\):

\[
V_{SH}(t)=I_{SH}(t)R_{SH}(T(t))
\]

For an averaging interval \(\Delta t\), the general expression is:

\[
P_{avg}=\frac{1}{\Delta t}\int_{t_0}^{t_0+\Delta t} I_{SH}^{2}(t)R_{SH}(T(t))\,dt
\]

Only when resistance is effectively constant over that interval does this reduce to:

\[
P_{avg}=I_{RMS}^{2}R_{SH}
\]

\[
E_{pulse}=\int_{t_0}^{t_1}I_{SH}^{2}(t)R_{SH}(T(t))\,dt
\]

A first-order TCR model may be written:

\[
R_{SH}(T)=R_{REF}[1+\alpha(T-T_{REF})]
\]

where \(\alpha\) is the resistance temperature coefficient in K⁻¹ (if specified in ppm/K, convert by multiplying by 10⁻⁶ K⁻¹ per ppm/K), and reference temperature, actual shunt temperature, transient thermal impedance and valid temperature range require the exact manufacturer datasheet. This linear model does not replace a vendor pulse-load curve or thermal network.

The existing 5-mΩ / 2-W placeholder supports arithmetic only: 13.5 Arms → 0.911 W; 18 Arms → 1.62 W; 20 Arms → 2 W ideal. It does not establish continuous rating, pulse energy, overload survival, TCR, thermal impedance, mounting or derating. No shunt MPN or package drawing is present; RSH_U/V/W remain logical symbols, not BOM candidates.

## 5. AFE and ADC settling cascade

Do not equate amplifier propagation/signal delay with settling to a specified accuracy. Keep the following intervals separate:
1. switching-edge blanking and common-mode transient recovery;
2. AMC1300B analog output response and settling under the actual load;
3. OPA320 closed-loop settling, slew, output loading and filter recovery;
4. ADC input network settling and acquisition aperture;
5. trigger synchronization, aperture skew and scheduling margin.

A simplified timing budget is:

\[
t_{path,settle}=t_{AMC,settle}+t_{OPA,settle}+t_{filter,recovery}+t_{ADC,source-settle}
\]

Use this only where the intervals are sequential and non-overlapping. If effects overlap, model the complete time response rather than blindly summing. The AMC1300B 3-µs maximum signal-delay condition recorded from SBAS895D Table 9-1 is not a guaranteed settling-to-accuracy time and not total fault-to-gate-off latency. F280039C ADC ACQPS/SOC details remain unapproved because SPRUIW9C Rev.C Chapter 16 remains OPEN / NOT SIGNED OFF.

## 6. Measurement transfer and error budget

For a simplified linear chain with differential gain (G), shunt resistance (R_{SH}), and output-referred zero/offset (V_{OS,out}):

\[
\hat I=\frac{V_{OUT}-V_{ZERO}}{G R_{SH}}
\]

Input-referred offset contribution:

\[
I_{OS}=\frac{V_{OS,out}}{G R_{SH}}
\]

A first-order relative-error bookkeeping approximation is:

\[
\frac{\Delta I}{I}\approx
\frac{\Delta V_{OUT}}{V_{OUT}-V_{ZERO}}
-\frac{\Delta G}{G}
-\frac{\Delta R_{SH}}{R_{SH}}
\]

This signed linearization is valid only for small perturbations away from zero signal. Near zero current, use an absolute error budget; do not divide by a near-zero denominator. Keep the following entries distinct:
- shunt initial tolerance, TCR and self-heating;
- amplifier offset, gain, noise, bandwidth, common-mode behavior and settling;
- external resistor-ratio mismatch and filter attenuation/phase;
- ADC acquisition settling, offset/gain/linearity, quantization and reference;
- sampling-time/aperture error and input slew;
- calibration residual and drift.

Combine deterministic bounded terms by a justified worst-case method. Use RSS only for terms with supported statistical definitions and covariance assumptions. Do not double-count a vendor total-error specification by adding the component terms already included in it.

## 7. Fault observability is not protection latency

Keep the measured-current path separate from an independent hardware protection path. A conceptual fault-to-switch-off budget for a single serial protection path is:

\[
t_{trip,total}=t_{sensor}+t_{filter}+t_{comparator}+t_{logic/latch}+t_{driver}+t_{switch,off}
\]

The terms and fault conditions must be defined by the eventual architecture. Sum only stages that are actually serial on the same fault path. For parallel detection paths, analyze each path independently and use the architecture's defined response/selection behavior; do not add parallel delays together. If a separate comparator path bypasses the ADC, its own propagation and filter delays replace the corresponding ADC terms; do not mix the two paths. Required evidence includes:
- comparator threshold, overdrive, propagation and blanking behavior;
- trip routing, asynchronous latch and reset policy;
- gate-driver input/output propagation and default-off behavior;
- switch short-circuit withstand time/energy under actual voltage and temperature;
- fault current rise, parasitic inductance and protection response;
- false-trip immunity and diagnostic coverage.

AMC1300B's 3-µs signal-delay datum does not fill these terms. TI's low-side/in-line fault-observability statements do not prove a complete independent protection path. No trip latency or safety claim is made.

### 7.1 ADC-mediated software protection path

ADC를 거치는 소프트웨어 보호 경로는 아날로그 비교기 하드웨어 경로와 별도로 계산한다. 한 ADC 경로에서 모든 단계가 실제로 직렬이고 서로 겹치지 않는다고 확인된 경우에만 다음 기호 예산을 사용한다.

\[
t_{fault\rightarrow off,ADC} =
t_{analog-valid}+t_{sample-wait}+t_{ADC,acq}+t_{ADC,conv}
+t_{IRQ}+t_{schedule}+t_{detect}+t_{PWM-trip}
+t_{driver}+t_{switch,off}
\]

- `t_{analog-valid}`: 고장 시작부터 센서·AFE·필터 출력이 ADC 입력에서 판정에 필요한 유효 조건을 만족할 때까지. 내부 아날로그 효과가 겹치면 단순 합산하지 않고 전체 응답으로 평가한다.
- `t_{sample-wait}`: 유효 신호가 된 뒤 실제 SOC/트리거가 샘플을 시작할 때까지의 대기. PWM 위상, 트리거 정책, 놓친 SOC 및 우선순위에 따라 달라진다.
- `t_{ADC,acq}`, `t_{ADC,conv}`: 각각 획득(aperture)과 변환 시간. F280039C Ch16 설정과 실제 소스 임피던스가 승인되기 전까지 TBD.
- `t_{IRQ}`, `t_{schedule}`: 인터럽트 진입 지연과 감지 코드가 실행될 때까지의 스케줄 대기.
- `t_{detect}`: 소프트웨어 임계값·상태 판정 실행 시간.
- `t_{PWM-trip}`: 소프트웨어 판정 이후 PWM trip/출력 비활성화가 실제 출력 핀에 반영될 때까지.
- `t_{driver}`, `t_{switch,off}`: 실제 게이트 드라이버 전파와 스위치 turn-off 시간. 정확한 부품과 전기적 조건이 필요하다.

**읽기:** 고장 발생부터 아날로그 신호가 유효해지는 시간, 다음 샘플을 기다리는 시간, ADC 획득·변환, 인터럽트·스케줄링, 소프트웨어 판정, PWM 차단, 드라이버 전파, 스위치 차단을 구분한다. 모든 항은 시간 단위(예: s 또는 µs)를 동일하게 맞춘다. 샘플 누락이나 다음 PWM 주기 대기가 가능한 구조라면 그 최악 조건을 별도로 포함한다. 중첩되는 아날로그 효과나 병렬 실행 시간을 무조건 더하지 않는다.

아날로그 비교기 하드웨어 경로는 ADC 획득·변환·인터럽트·소프트웨어 판정 항을 포함하지 않는다. 그 경로의 비교기 입력 유효화, 비교기 전파, 래치/로직, 게이트 비활성화, 드라이버 전파 및 스위치 차단을 별도 경로로 계산한다. ADC 경로와 비교기 경로를 한 식에 섞거나 두 경로의 지연을 합산하지 않는다. 두 경로가 병렬로 존재할 때 시스템 응답은 실제 fault arbitration 및 안전 동작 정의에 따라 평가한다. 단순히 두 지연의 합이나 임의의 최솟값으로 대체하지 않는다.

**Disposition:** 모든 위 시간 항은 TBD이며 이 식은 분해용 기호 정의일 뿐이다. ADC 설정, 샘플링 주기, 인터럽트 우선순위, comparator, gate driver, switch 또는 보호 성능을 선택·보증하지 않는다.

## 8. Fill-in parameter register

| Parameter | Symbol | Current entry | Required evidence / condition |
|---|---|---|---|
| PWM frequency | (f_{PWM}) | 16 kHz AEL_ASSUMPTION | Product/control requirement |
| PWM period | (T_{PWM}) | 62.5 µs derived from assumption | Arithmetic only |
| Modulation / sector | (m, sector) | TBD | Control strategy and operating envelope |
| Lower-switch conduction | (t_{LS,on}) | TBD | Actual PWM sequence, duty, dead time |
| Edge blanking | (t_{blank}) | TBD | Device/measurement transient evidence |
| AFE recovery/settling | (t_{AFE}) | TBD | Exact amplifier/filter model and condition |
| ADC acquisition | (t_{acq}) | TBD | F280039C official TRM Ch16 + source network |
| Trigger offset / margin | (t_{offset},t_{margin}) | TBD | PWM/ADC timing contract |
| Shunt resistance | (R_{SH}) | 5 mΩ AEL_ASSUMPTION | Exact orderable MPN and tolerance |
| Shunt power | (P_{rated}) | 2 W AEL_ASSUMPTION | Vendor thermal/pulse derating curves |
| TCR / thermal impedance | (alpha,Z_{th}) | TBD | Exact shunt datasheet |
| AFE gain / offset | (G,V_{OS}) | TBD | Exact amplifier and resistor network |
| ADC reference / resolution | (V_{REF},N) | TBD | Official MCU/reference contract |
| Comparator / latch / driver delay | (t_{cmp},t_{latch},t_{driver}) | TBD | Exact protection components |
| Switch SCWT | (t_{SCWT}) | TBD | Exact semiconductor SOA/SCWT data |

## 9. Repository and physical-reference boundary

The strict logical netlist validator currently maps:
- RSH pins 1/2 → PHASE_*_IN/OUT_TBD;
- RSH pins 3/4 → SHUNT_*_P/N;
- AMC1300B pins 2/3 → SHUNT_*_P/N;
- AMC1300B pin 4 GND1 → GND_FIELD_AFE_TBD.

This is a logical pin-to-net contract. It does **not** prove that GND1 is physically routed to the outer shunt lead on the INN side as required by TI SBAS895D §10/Fig.10-1. No exact shunt package/terminal drawing exists, so the physical relation cannot be mapped. Do not change nets, connect GND1 to a guessed terminal, or weaken the strict validator. Revisit only when exact manufacturer terminal geometry and phase placement are source-backed; then add a separate physical-terminal contract and regression test.

## 10. Review checklist and release status

- [ ] Exact shunt orderable MPN, package drawing, force/Kelvin numbering and thermal/pulse/TCR data available.
- [ ] AMC1300B inner INP/INN and INN-side outer GND1 physical terminals mapped from that drawing.
- [ ] Low-side minimum conduction interval derived for all required modulation/sector states, or in-line transient-valid region derived from actual waveform.
- [ ] Blanking, AFE recovery, ADC acquisition, trigger offset and guard margins fit without borrowing the whole PWM period.
- [ ] Shunt and AFE/ADC error terms have source-backed limits and compatible units/statistics.
- [ ] Independent protection path and switch SCWT budget complete.
- [ ] Exact gate-driver electrical contract and default-off/trip behavior source-backed.

**Disposition:** all unknown values remain TBD; no shunt, topology, filter, ADC setting, ground connection or protection design selected. ADC Ch16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1311B divider/reference unresolved; exact gate-driver MPN BLOCKED. NO-CHARGE / NO STACK / NO POWER.


## 11. Manufacturer candidate evidence update — not a design selection (2026-12-15)

Bourns CSS2H-2512 datasheet now provides a candidate four-terminal current-sense geometry: outer current pads I_A/I_B and two inner sense terminals. Its 5.0-mΩ K-alloy variant is listed at 2.5 W at 70°C terminal temperature; the ordering key yields candidate code CSS2H-2512K-5L00J (±5%), while the ±1% CSS2H-2512K-5L00F is footnoted as available upon request. Datasheet: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf.

The manufacturer drawing does not give numeric pad numbers or identify positive/negative sense-pad polarity. The exact constructed code's orderability/stock, repetitive pulse SOA, board-level thermal path and suitability for AEL current/fault conditions are not established. The 5-mΩ / 2-W entry above remains AEL_ASSUMPTION; do not replace it with the 2.5-W candidate rating or assign physical RSH pins. The AMC1300B INP/INN inner-lead polarity and separate GND1 trace to the INN-side outer lead remain BLOCKED pending selected orientation and a complete physical-terminal contract. No net, symbol, footprint, BOM or PCB change.


## 12. CSS2H-2512 candidate tolerance arithmetic — not a design limit (2026-12-15)

For arithmetic comparison only, use (V=IR) and (P=I^2R) with nominal 5 mΩ:
| Current example | Nominal differential drop | Nominal resistor dissipation |
|---:|---:|---:|
| 13.5 Arms | 67.5 mV | 0.91125 W |
| 18 Arms | 90 mV | 1.62 W |
| 20 Arms | 100 mV | 2.00 W |
| 50 A instantaneous | 250 mV | 12.5 W instantaneous |

At 18 Arms, the constructed ±5% CSS2H-2512K-5L00J code spans 85.5–94.5 mV and 1.539–1.701 W; the ±1% CSS2H-2512K-5L00F code spans 89.1–90.9 mV and 1.6038–1.6362 W. This isolates resistance tolerance only. It does not include TCR/self-heating, amplifier gain/offset, noise, ADC reference/acquisition, PCB copper or measurement uncertainty and must not be represented as the total current-measurement error.

The 2.5-W CSS2H-2512 datasheet rating is at 70°C terminal temperature. The 5× rated-power/5-s overload condition is a manufacturer qualification test, not a repetitive pulse SOA. Actual thermal rise, land/copper design, ambient/enclosure, derating and fault waveform are not known. The 5-mΩ/2-W AEL_ASSUMPTION remains unchanged; no current rating or shunt selection is inferred. RSH_U/V/W remain logical-only; physical Kelvin polarity and AMC1300B GND1-to-INN-side outer-lead mapping remain BLOCKED.
