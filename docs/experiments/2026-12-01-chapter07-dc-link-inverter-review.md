# Chapter 07 — DC 링크·삼상 인버터 모델 검토 기록

**기준 브랜치:** agent/ael-002-48v-modular-servo-brief  
**착수 기준 HEAD:** e2568925c36f971c7067c325ff31867cb702aff6  
**착수 기준 Push CI:** #1149 / run 46540621989 — Completed / Success  
**목적:** iX7-style 제품의 단상 220 VAC 및 삼상 380 VAC 입력 변형을 분리해 정류·DC 링크·인버터·회생 모델을 검토하고, 모든 주요 식을 한국어 평문/Unicode와 읽기 카드로 제공한다.

## 1. 시작 상태와 운영 경계

- main HEAD: 7262e002473f1cc39924d5c803ba9ee557f6b819.
- active branch HEAD: e2568925c36f971c7067c325ff31867cb702aff6.
- PR #3: Open / Draft / Unmerged. PR #4: Open / Draft / Unmerged.
- Push CI #1149 exact SHA에서 scaffold와 KiCad jobs 모두 성공했다. 같은 SHA의 PR-triggered workflow 목록은 빈 결과였으므로 PR CI는 미확인이다.
- NO STACK / NO POWER. 로컬 장치 접근·물리 조립·전원 인가·모터 구동·HIL을 수행하지 않는다.

## 2. 출처 교차검토

| 자료 | 확인 범위 | 적용 한계 |
|---|---|---|
| TI TIDUF67 Rev. Dec. 2024, §3.1.5.1 Eq.43 | 2-level three-phase VSI의 SVPWM 최대 전압벡터 | AM263x reference design의 모델 근거이며 AEL-002 전력단 검증이 아님 |
| TI TIDUAR7A Rev. May 2016, §4.1.1 pp.7–8 | 단상 230 VAC 정류·DC bus capacitor·discharge interval·214 µF 예제·리플전류 | 250 W BLDC 특정 설계; AEL-002 정격/부품값 아님 |
| TI SLVAFT0 July 2024, Eq.4/Eq.6, §§3.1–3.3 | 이상 bulk-cap estimate와 ESR 포함 실측 차이 | DRV8718-Q1 EVM 저전압 PWM 조건의 k≈3을 고전압 mains bus에 직접 적용하지 않음 |
| TI DRV8302 SLES267C Rev.C §9.1 | 커패시터 선택 영향인자와 시스템 검증 필요 | 8–60 V 저전압 gate driver로 iX7 고전압 bus 부품 후보 아님 |
| TI SLVAF66 June 2021 §7.1 | coast/regen 시 버스 상승, 외부 브레이크 경로 | 예시 회로를 AEL-002 설계로 전용하지 않음 |
| imperix TN146 | SPWM Vdc/2 phase peak와 SVPWM 2/√3 활용률 | modulation index 정규화 기준을 구분 |
| Infineon XMC7000 industrial-drive diagram | rectifier/precharge/brake/DC link/inverter 시스템 블록 | 아키텍처 예시일 뿐 부품·회로·정격 근거 아님 |

## 3. 독립 계산

### 단상 220 VAC / 50 Hz / 1 kW / 10% peak ripple

- V_max = 220√2 = 311.13 V.
- V_min = 0.9V_max = 280.02 V.
- θ_dis = π/2 + asin(V_min/V_max) = 2.6906 rad.
- t_dis = θ_dis/(2π×50) = 8.564 ms.
- V_avg ≈ (V_max+V_min)/2 = 295.57 V.
- I_DC ≈ 1000/295.57 = 3.383 A.
- C ≥ I_DC×t_dis/ΔV = 3.383×0.008564/31.11 = 931 µF.

### 삼상 380 VAC line-line / 50 Hz / 1 kW / 5% peak ripple

- V_max = 380√2 = 537.40 V.
- V_min = 0.95V_max = 510.53 V.
- V_avg ≈ 523.97 V; I_DC ≈ 1000/523.97 = 1.909 A.
- 60° 전체 무재충전 단순 hold-up 가정: Δt=1/(6×50)=3.333 ms.
- C ≥ I_DC×Δt/ΔV = 1.909×0.003333/26.87 = 237 µF.
- 한계: 실제 6-pulse rectified waveform은 구간 내내 입력전압이 변하고 capacitor recharge conduction angle이 존재한다. 이 값은 단순 보수적 hold-up upper-bound model이며 상세 time-domain rectifier model로 보완해야 한다.

### PWM voltage limits

- SPWM: V_LL,rms,max = √3/(2√2)×V_DC ≈ 0.6124V_DC.
- Linear SVPWM: V_LL,rms,max = V_DC/√2 ≈ 0.7071V_DC.
- Ratio = 2/√3 ≈ 1.1547. This is linear fundamental voltage utilization, not a universal 15.47% improvement in output power/torque/efficiency.

### Precharge/discharge/regen arithmetic

- At an illustrative 2 A initial precharge limit: 311.1 V requires R≥155.6 Ω; 537.4 V requires R≥268.7 Ω. Initial pulse power can be about 622 W and 1.075 kW; pulse energy, thermal recovery, voltage rating and failure mode remain mandatory.
- Ideal discharge from 311.1 V to an illustrative 60 V in 60 s gives R≤39.1 kΩ for C=931 µF. From 537.4 V to 60 V gives R≤115.6 kΩ for C=237 µF. 60 V is only an arithmetic threshold, not a safety standard or AEL-002 acceptance value.
- Illustrative J=0.002 kg·m² at 3000 rpm stores 98.70 J. A 237 µF capacitor rising from 537 V to 580 V stores about 5.69 J additional energy. 580 V is an illustrative value, not a bus rating or protection threshold.

## 4. 구현·회귀 검증

- Chapter 07 rewritten to use plain-text/Unicode equations, 18 reading cards, units, assumptions, derivations, dimensional checks and application limits.
- Added evals/test_chapter07_dc_link_inverter.py with regression assertions for equation readability, 17 cards, iX7 input separation, BOOSTXL boundary, rectifier topologies, ripple examples, VSI states, SPWM/SVPWM, deadtime/loss/precharge/discharge/regen.
- Existing tests are preserved and not weakened.
- New exact-head Push CI and PR CI must be checked after commit; this experiment record is not itself evidence of CI success.

## 5. 상태와 미해결 항목

- Chapter 07: **부분 — 1차 기술/수치 교차 검토**. Independent engineering review, full Korean table/terminology audit and detailed rectifier waveform simulation remain outstanding.
- Exact iX7 SKU/model manual, phase/wiring permissions, AC tolerance, power/current ratings, PFC/AFE, DC bus window, motor voltage, capacitor, semiconductor, precharge, discharge and brake resistor values remain TBD.
- BOOSTXL 12–60 VDC EVM rating and project 24–48 VDC evaluation candidate are separate; neither is a mains product rating or power authorization.
- **NO STACK / NO POWER**. No physical assembly, energization, motor operation, HIL or certification.


## CI #1150 회귀 테스트 수정 기록

- Push CI #1150 / run 46570214182, exact SHA 1f4523bf790f860ae341a6ffb82e06b4810e40c4.
- Scaffold는 86개 테스트를 실행했고 85개 통과, 1개 실패했다. 실패는 test_vendor_examples_are_not_misrepresented_as_ael002_ratings에서 테스트가 기대한 문구와 본문 안전 경계 문구가 서로 달랐던 assertion 계약 문제다. 새 Chapter 07의 나머지 6개 테스트는 통과했고, 기존 테스트는 삭제/약화되지 않았다.
- 본문에 교육용 수치가 AEL-002 부품 선정값이 아니라는 문장을 명시적으로 추가했다. 회귀 assertion은 그대로 유지한다.
- KiCad job은 scaffold 실패와 별도로 실행 중이었으며 최종 결과를 별도 확인한다.
- 수정 커밋의 새 exact-head Push CI와 PR-triggered CI를 각각 다시 확인한다.


## 후속 수정 — 수치 표기 및 CI #1150 assertion 계약

- 회생 예제의 추가 커패시터 에너지는 5.69 J이며, 본문 반올림 표기를 약 5.7 J로 일치시켰다.
- CI #1150 scaffold: 86 tests, 85 passed, one failed. Only failure: new Chapter 07 safety-boundary test expected the exact phrase "AEL-002의 부품 선정값이 아니다"; the chapter expressed the same boundary using a longer list of values. This was a test/document wording mismatch, not a failed numerical calculation.
- Corrected the chapter sentence explicitly; regression assertion was preserved and not weakened. CI #1150 KiCad job completed SUCCESS. A new exact-head run is required for the correction.


## Exact-head CI #1152 — derivation supplement baseline
- Push CI #1152 / run 46570503215 completed SUCCESS on exact SHA 642526eac6c38182fff4f4f74507be5f6b69fda2.
- Scaffold: 86 tests, OK. KiCad job: SUCCESS.
- This confirms the prior content and wording fix before the derivation supplement. The new derivation commit requires its own exact-head Push/PR checks.
- PR-triggered CI query for SHA 642526eac6c38182fff4f4f74507be5f6b69fda2 returned no run; PR CI remains unverified.


## Exact-head CI #1153 — 2026-12-01
- Exact SHA 1f411d57f98e8f4fe7adf0af6c3eb977db96ae6a.
- Push CI #1153 / run 46570768275: Completed / Success.
- Scaffold: 86 tests, OK. KiCad: success.
- ERC: 0 errors, 0 warnings. DRC: 0 geometry violations; 37 unconnected pads remain at placement-only stage. The board is not routed or electrically complete.
- PR-triggered CI lookup returned no run for this SHA; PR CI remains unverified.
- This CI validates the Chapter 07 derivation supplement and regression suite at this exact SHA. The metadata closeout commit that records these results needs its own exact-head check.


## Final exact-head closeout — Push CI #1154
- Active branch exact HEAD: 18a29959818bf2cbdb9787e55257d45c388fbb78.
- Push CI #1154 / run 46570955514: Completed / Success; scaffold 86 tests OK; KiCad job success.
- ERC 0 errors / 0 warnings. DRC 0 geometry violations; 37 unconnected pads remain at placement-only stage. No routed/finished PCB claim.
- PR #3 Open/Draft/Unmerged with matching head; PR #4 Open/Draft/Unmerged. No PR-triggered workflow run returned for this SHA, so PR CI is unverified.
- Corrected stale TIDUF77 references in LANGUAGE_AUDIT and ONE_BUTTON_OPERATOR_LOOP to TIDUF67.
- Active next task remains Chapter 07 independent review: detailed 6-pulse rectifier waveform/charging conduction-angle model, ripple-current/ESR analysis and remaining Korean table/terminology audit. Chapter 08 is queued after the Chapter 07 review gate.


## 삼상 6펄스 정류 포락선 모델 보강
- Ideal capacitor-input rectifier envelope simulation: 380 V line-line RMS, 50 Hz, 1 kW constant-power DC load, 5% peak-to-peak ripple, 2 µs timestep, six line cycles, final 50 Hz cycle measured.
- Bisection result: C≈157.0 µF; Vmax≈537.40 V; Vmin≈510.53 V. Added an 8th Chapter 07 regression method to reproduce this model. Total suite count expected to increase from 86 to 87.
- The 237 µF no-recharge 60° hold-up estimate remains a separate conservative bound. Neither value is a product capacitor selection.
- Finite source impedance, transformer/wiring inductance, diode drops, commutation overlap, ESR/ESL, diode peak current and capacitor RMS/thermal analysis remain required for a detailed design.


## Exact-head CI #1156 — rectifier-envelope regression
- Content SHA 715253108261894af576800ae3370791b489ef84; Push CI #1156 / run 46571674626 Completed / Success.
- Scaffold: 87 tests OK; KiCad job success.
- Added numerical regression for the ideal 6-pulse capacitor-input envelope at 380 V line-line, 50 Hz, 1 kW, 5% peak-to-peak ripple. Result C≈157.0 µF, Vmax≈537.40 V, Vmin≈510.53 V with 2 µs steps and six cycles.
- Model omits finite source impedance, line inductance, diode drops/overlap, ESR/ESL, diode current stress and thermal behavior. The 237 µF hold-up estimate is a separate no-recharge upper bound. Neither is an AEL-002 part selection.
- PR-triggered CI lookup returned no run for this SHA; PR CI remains unverified.


## Academy portal consistency correction
- Updated docs/academy/README.md to match the AEL-002 product boundary: iX7-style modular servo-drive concept with separate single-phase 220 VAC and three-phase 380 VAC input variants.
- Clarified 24–48 VDC as a project low-voltage evaluation candidate and BOOSTXL-3PHGANINV 12–60 VDC as the manufacturer's EVM range; neither is the product AC input.
- Removed stale wording that described AEL-002 itself as a 24–48 VDC bench prototype and 200/400 VAC as the separate industrial power stage.
- No physical test or product rating inference. NO STACK / NO POWER.


## Exact-head CI #1158 — Academy portal consistency
- Content SHA 4bcdf6a43f798b266013ccee578b40d272d3866c.
- Push CI #1158 / run 46572092816 Completed / Success. Scaffold 87 tests OK; KiCad job success.
- Re-fetched docs/academy/README.md confirms stale 24–48 VDC bench-prototype / 200/400 VAC wording was removed. The Academy portal now distinguishes iX7-style single-phase 220 VAC and three-phase 380 VAC product variants from 24–48 VDC low-voltage evaluation and BOOSTXL 12–60 VDC EVM range.
- PR-triggered workflow lookup returned no run for this SHA; PR CI remains unverified.


## 유한 소스 임피던스 삼상 정류 모델 — 2026-12-01
- DC 측 등가 시간영역 모델: 380 V 선간 RMS, 50 Hz, 1 kW 정전력 부하, C=220 µF, 상별 R_s=0.20 Ω, L_s=0.50 mH, 다이오드 V_F=1.0 V, dt=2 µs, 8개 전원 주기.
- 등가 파라미터 R_eq=2R_s=0.40 Ω, L_eq=2L_s=1.00 mH. 6펄스 포락선과 고정 다이오드 강하 2V_F를 사용하고 마지막 20 ms를 평가.
- 독립 재계산: Vmax≈538.429 V, Vmin≈521.083 V, 정류전류 피크≈7.110 A, RMS≈3.219 A, 평균≈1.889 A, 다이오드 RMS 대칭 근사≈1.858 A, 입력 상 RMS 근사≈2.628 A, 커패시터 RMS≈2.607 A.
- ESR=20 mΩ(가정)일 때 P_ESR≈0.136 W; Rθ=5 K/W(가정)일 때 해당 저주파 ESR 손실만의 온도 상승 근사≈0.68 K. 실제 커패시터 선정·열 한계가 아니다.
- 민감도: L_s=0.10 mH에서 정류전류 피크≈11.05 A/커패시터 RMS≈3.524 A, L_s=1.00 mH에서 피크≈5.89 A/RMS≈2.241 A. R_s와 V_F 변화도 테스트했다.
- 연속 DC 전류 6펄스 평균 commutation voltage-drop 식은 별도 참고 근사로만 기록했다. capacitor-input 펄스의 실제 overlap angle이나 diode peak를 대체하지 않는다.
- 두 개 회귀 테스트를 추가, 기존 테스트를 삭제·약화하지 않았다. 22개 수식 읽기 카드. phase-resolved diode commutation/reverse-recovery, PWM ripple current, ESR frequency/thermal/lifetime model은 남은 작업. **NO STACK / NO POWER**.


## Exact-head Push CI #1160 — 2026-12-01
- Content SHA 498ef34b7123011bbafb434fdff7012cf1fe1167, run 46573706252: Completed / Success.
- Scaffold: 89 tests OK, including two new finite-source rectifier model and sensitivity regression tests. KiCad job: success.
- ERC 0 errors / 0 warnings; DRC 0 geometry violations; 37 unconnected pads remain at placement-only stage.
- PR-triggered CI lookup returned no run for this SHA; PR CI remains unverified.
- Diff review from parent be8d3eb776180f99eeec3a3b49c04a21188d0a76 shows nine intended files changed: Chapter 07, its regression tests, source register, checklist, language audit, dashboard, project state, operator loop and experiment record. No unrelated file changes; existing test methods retained.


## Commutation overlap angle refinement
- Added a Korean-readable overlap-angle formula and formula card 23, limited to a balanced stiff sinusoidal source and continuous DC current.
- Recalculated μ≈2.693° at 0.50 mH / 1.889 A and μ≈3.808° at 1.00 mH. The 0.50 mH result is covered by an added assertion in the existing source-impedance sensitivity regression test.
- This is not an exact overlap estimate for capacitor-input pulse current; a phase-resolved diode model remains pending.


## Multi-frequency capacitor thermal review refinement
- Added manufacturer-based formulas/cards for multi-frequency ESR loss, reference-frequency ripple-current conversion and core-temperature rise approximation.
- Cross-checked Nichicon CAT.8101H §2-9-5 and Nippon Chemi-Con ripple-current/lifetime equations. ESR(f,T), frequency multipliers, core-temperature limits and lifetime models are series-specific.
- The current DC-side rectifier model still omits inverter PWM-band current; the 20 mΩ ESR and 5 K/W thermal resistance remain illustrative only. No product capacitor selected.


## Exact-head Push CI #1163 — 2026-12-01
- Content SHA 3cfee5e663b2ea50cac89f4ac14b262dbba95be2, run 46574463206: Completed / Success.
- Scaffold: 89 tests OK. KiCad job: success. ERC 0 errors/0 warnings; DRC 0 geometry violations; 37 unconnected pads remain at placement-only stage.
- PR-triggered workflow lookup returned no run for this SHA; PR CI remains unverified.
- 26 formula cards include the commutation-angle reference and multi-frequency capacitor ESR/frequency-correction/core-temperature equations. Nichicon and Nippon Chemi-Con series-specific limits are cited.
- Complete diff reviewed from parent a905e5a2ca4c7ce13dadd4b1b817b4709c8cccd0: nine intended files changed; no unrelated paths. Existing tests retained; card contract updated and additional formula assertions added.
- Remaining: phase-resolved 6-diode commutation/reverse-recovery, PWM-band capacitor current spectrum, actual capacitor series thermal/lifetime check. **NO STACK / NO POWER**.


## 2026-12-01 — 위상별 6다이오드·PWM 커패시터 스펙트럼 확장
- 최신 기준 HEAD aaaac5c702fb7ac7ad45e667ad50cab2b9f9e96d, PR #3/#4 Open/Draft/Unmerged, 직전 exact-head Push CI #1164 Success를 재확인했다. PR-triggered CI는 빈 결과로 미확인이다.
- 위상별 모델은 DC 초크가 연속 DC 전류를 유지하는 별도 6펄스 사례다. 상별 R/L, upper/lower diode state, 3-diode overlap transfer, RK4, KCL invariant를 사용한다.
- 기준 380 V/50 Hz/1.889 A/0.20 Ω/0.50 mH/Vf=1 V: overlap≈2.688° vs analytic≈2.693°, average DC voltage≈510.159 V vs analytic≈510.141 V, diode RMS≈1.087 A.
- Qrr=1 µC, trr=4 µs triangular illustration gives 0.5 A reverse-recovery peak and 2.389 A diode peak. No actual diode selected; waveform is not a physical charge-storage model.
- Ideal center-aligned min/max-injection PWM model at M=0.8, 5 A RMS, φ=30°, 6.4 kHz carrier: PWM capacitor RMS≈2.923 A vs Kolar-Round Eq.28≈2.925 A. FFT examples 6.25 kHz 0.443 A RMS, 6.55 kHz 0.444 A, 12.8 kHz 2.282 A, 25.6 kHz 0.905 A.
- Low-frequency 2.6065 A and PWM 2.9228 A combine to≈3.9175 A only for separated spectral bands. ESR(f,T), K_f, rated ripple, thermal and lifetime remain symbolic because no exact capacitor series is selected.
- Four new regression methods added; existing tests preserved. Chapter 07 now has 31 formula cards and remains partial.
- Next: capacitor-input phase-resolved diode/capacitor coupled model; exact diode and capacitor series data required for product-level claims. **NO STACK / NO POWER**.


## CI regression diagnosis — Push CI #1165
- Exact SHA a9a4cfb2677edba969d76990702bbb672e80601f: scaffold failed one newly added reverse-recovery text assertion because the chapter consistently spells the symbol Q_rr while the assertion searched for the unseparated string Qrr.
- The phase-resolved commutation test and PWM spectrum test passed; scaffold reported 93 tests with exactly one failure. KiCad job succeeded.
- Corrected the assertion to match the documented symbol Q_rr. No test was removed, relaxed or skipped; all numeric checks remain unchanged. Re-run on a new exact SHA is required.


## Exact-head Push CI #1166 — corrected regression and PWM correlation bound
- Content SHA a17214fe61411a97172f675824b0ee862c7032d7, run 46584864872: Completed / Success.
- Scaffold: 93 tests OK. KiCad: success. ERC 0 errors/0 warnings; DRC 0 geometry violations; 37 unconnected pads remain at placement-only stage.
- CI #1165's single failure was a test text mismatch Qrr vs Q_rr; corrected exact assertion, no test removed or weakened.
- PR-triggered CI query for this exact SHA returned no run.
- Added explicit Kolar-Round Eq. (26) fully correlated worst-case ripple bound: 2.6065 A + 2.9228 A≈5.5293 A. Quadrature combination≈3.9175 A applies only to non-overlapping bands.


## Exact-head Push CI #1167 and capacitor temperature notation review
- SHA e13766d08a3a4475015e3ba41fe898169058e6af, run 46585139832: Completed / Success. Scaffold 93 tests OK; KiCad success; ERC 0/0; DRC 0 geometry violations; 37 unconnected pads.
- PR CI lookup returned no run.
- Follow-up independent source review found a notation issue: manufacturer-derived ΔT_core must be added to ambient for T_core, not labeled T_can. Kolar-Round Eq. (1) separately gives can temperature from ESR loss and can-to-ambient thermal resistance. The document/test are corrected to keep T_core and T_can distinct.


## Exact-head Push CI #1168 — temperature notation correction
- SHA ec74d3eba7fb0897a5089397021ff4c57f045c50, run 46585501967: Completed / Success.
- Scaffold 93 tests OK; KiCad success; ERC 0/0; DRC 0 geometry violations; 37 unconnected pads remain.
- PR CI lookup returned no run.
- Corrected the distinction between manufacturer-derived core temperature rise and can temperature: T_core=T_amb+ΔT_core; T_can≈T_amb+P_ESR,total×R_th,can-amb (Kolar-Round Eq. 1). Added regression assertions. No exact capacitor series or numerical thermal limit claimed.



## 2026-12-01 — 커패시터 입력형 위상별 정류 모델 구현

### 개발 산출물
- `evals/three_phase_cap_input.py`: 삼상 위상전압, 상별 소스 R_s/L_s, 상단/하단 다이오드 선택, 한 그룹씩 전류가 이동하는 3-diode overlap 근사, DC 링크 커패시터 에너지 상태를 연결한 교육용 하이브리드 모델.
- `evals/test_three_phase_cap_input.py`: 정상 상태 유한성, 상전류 KCL, 3-diode 상태, Q_rr 전하/피크, 소스 인덕턴스 및 커패시턴스 민감도, 잘못된 입력 거부 회귀 테스트. 기존 Chapter 07 테스트는 수정/삭제하지 않음.
- Chapter 07, source register, checklist, language policy/audit, dashboard, project state 및 operator loop를 갱신.

### 물리 모델의 경계
- DC 커패시터 상태는 d(V_DC²)/dt=2×(V_DC×i_r−P_load)/C로 적분한다. 정류 소스 전류는 상별 R/L의 선간 루프 등가로 계산한다.
- commutation overlap는 상단 또는 하단 그룹 한 번에 하나씩, 이전/새 다이오드 전류 분배 x로 근사한다. 두 그룹 동시 전이, 상세 비선형 다이오드, 기생 상호 인덕턴스, 온도 의존성은 모델에 없다.
- Q_rr은 대칭 삼각형 스트레스 펄스 I_RRM=2×Q_rr/t_rr로만 계산하며 source/capacitor 상태에 되먹임하지 않는다. Q_rr/t_rr은 선택 부품 datasheet 시험 조건에 종속된다.
- PLECS three-phase bridge 문서와 IET Di Gerlando et al.의 phase-resolved conduction-mode 논문을 토폴로지/상태 구분 교차자료로 사용했다. onsemi AND9987/D 및 Infineon IKD04N60RC2 datasheet는 Q_rr 의존성과 시험 조건의 중요성을 확인하는 참고자료이며 AEL-002 부품 선정 근거가 아니다.

### 독립 계산·검증 게이트
- 전원 기준값 재계산: V_LL,pk=√2×380=537.40 V; 연속 DC 전류 6펄스 평균 근사=1.35×380=513 V. 이는 커패시터 입력 모델의 출력 예측값과 혼동하지 않는다.
- 삼각 Q_rr 예제: Q_rr=1 µC, t_rr=4 µs이면 I_RRM=2×1 µC/4 µs=0.5 A. 이 값은 가상 파라미터일 뿐 부품값이 아니다.
- 기존 연속전류 모델의 기록된 독립 비교값: 평균 DC 출력 510.159 V vs 분석식 510.141 V, overlap 2.688° vs 2.693°. 신규 커패시터 입력 모델의 수치 결과/시간간격 수렴/독립 재계산은 CI 및 후속 해석으로 확인하기 전까지 미완료.
- Exact-head Push CI 및 PR CI는 final SHA에서 별도 확인해야 한다. Pending/누락은 성공으로 간주하지 않는다.

**제품/안전:** iX7-style 220 VAC 단상과 380 VAC 삼상 입력 변형 분리. AEL-002 24–48 VDC 평가 후보와 BOOSTXL 12–60 VDC EVM 별도. 실제 diode/capacitor series, ESR(f,T), K_f, 열/수명 파라미터는 미선정. **NO STACK / NO POWER**.



### First exact-head CI regression diagnosis and correction
- Initial model/content SHA `5bdeb7375bc6b1555222a3a280aa1f6848bed51a`, Push run 46588754438: scaffold failed 1 of 98 tests. All pre-existing tests passed; failure was the new nominal-case assertion requiring a nonzero sampled three-diode overlap. For the nominal capacitor-input case the conduction pulse did not overlap the phase transition, so that expectation was not physically guaranteed.
- Corrective change: add explicit initial DC voltage/current conditions for a deliberately current-carrying commutation transient; move the overlap assertion into a separate stress-case regression. The nominal case continues to check finite states, current RMS/peak ordering, commutation count and phase KCL. No existing test was deleted or weakened.
- Corrected code SHA `2995f4c6c3152750f4d8dc9656ee21ea67581106`; corrected test SHA `fbefe44a1047d0063911ab157702893d7dfc8b9d`. New exact-head CI and PR CI have not yet been observed at the time of this note.



## Exact-head closeout — 2026-12-01
- Final reviewed content SHA `4f3fb28556121d4d90333d774f7b85cdf798bc5e`; exact-head Push CI run [46588954064](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46588954064) **Success**.
- Scaffold: **99 tests passed**, including new nominal-state, Q_rr bound, source-inductance/capacitance sensitivity and current-carrying three-diode commutation regression. Existing tests retained.
- KiCad: **Success**; ERC 0 errors/0 warnings; DRC 0 geometry violations; 37 unconnected pads remain intentionally at placement-only checkpoint; 0 footprint errors. Artifact [15458711235](https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46588954064/artifacts/15458711235).
- Exact-SHA PR-triggered CI lookup returned no run; PR CI is unverified. PR #3 remains Open/Draft/Unmerged; PR #4 Open/Draft.
- Independent analytical checks: 380 V line-line RMS gives 537.40 V ideal peak; 1.35×380 V gives 513 V continuous-current average approximation; Q_rr=1 µC and t_rr=4 µs give triangular I_RRM=0.5 A. These do not validate the dynamic waveform solver.
- Remaining engineering gate: independently benchmark the new capacitor-input waveform and demonstrate timestep convergence. The present model uses a line-pair R-L state and sequential one-group-at-a-time overlap; it is not a full six-independent-diode nonlinear switching model. No exact diode/capacitor series selected. **NO STACK / NO POWER**.


## 2026-12-01 — six-diode capacitor-input solver experiment and review

### Hypothesis and model structure
The prior one-current, one-group-at-a-time model cannot represent simultaneous changes in upper/lower diode active sets. A three-phase source-current state model with six individually reported diode branch currents is the minimal physically constrained representation for a three-wire bridge.

### Implementation
- Added evals/three_phase_cap_input_six_diode.py with midpoint integration, floating-neutral solution, per-phase R/L, ideal constant-drop diode branches, DC-link energy integration and separate Q_rr stress-only reporting.
- Added an independently coded classical RK4 integrator as a numerical reference. It repeats the phase-current/capacitor equations but uses a separate integration method; it is not an independent circuit topology or manufacturer-device model.
- Added evals/test_three_phase_cap_input_six_diode.py for KCL, individual upper/lower branch RMS, simultaneous active-set changes, Q_rr decoupling, timestep sensitivity and comparison with existing DC-side equivalent and continuous-current DC-choke models.

### Preliminary numerical comparison
Example: 380 V line-line RMS, 50 Hz, 1 kW constant-power load, C=220 µF, R_s=0.20 Ω/phase, L_s=0.50 mH/phase, V_F=1 V, initial V_DC=520 V, three cycles with final 20 ms evaluated. All values are illustrative, not iX7 ratings.

| Metric | Midpoint 0.50 µs | Midpoint 0.25 µs | RK4 reference 0.25 µs |
|---|---:|---:|---:|
| Mean V_DC | 527.907 V | 527.754 V | 529.473 V |
| V_DC ripple p-p | 15.710 V | 16.426 V | 17.261 V |
| Rectifier peak | 6.690 A | 6.803 A | 7.080 A |
| Rectifier RMS | 3.022 A | 3.104 A | 3.150 A |
| Capacitor RMS | 2.335 A | 2.450 A | 2.523 A |

Midpoint timestep refinement changes ripple/current metrics by about 1.7–4.7%. At 0.25 µs, RK4 vs midpoint differences are about 1.5–5.2%. This is provisional numerical cross-check evidence, not a strict convergence proof or published/PLECS waveform reproduction.

Existing DC-side equivalent model at 0.50 µs/3 cycles: mean 529.397 V, ripple 17.923 V, rectifier peak 7.238 A, rectifier RMS 3.216 A, capacitor RMS 2.604 A. This is a structural comparison because that model collapses the three-phase diode network into one line-pair current state.

Existing continuous-current DC-choke model: average DC voltage 510.159 V and overlap 2.688° for its fixed 1.889 A load. It is a separate conduction/load mode and is not used to infer capacitor-input pulse peaks or RMS.

### Independent references and limitations
- PLECS three-phase diode bridge docs: zero grid-side inductance average output expression 3×V_LL,peak/π gives 513.180 V for 380 V line-line RMS. This is a limiting analytical check, not the finite-R/L waveform target.
- Lian, Perkins and Lehn, IEEE TPWRD 2008, DOI 10.1109/TPWRD.2008.917671: capacitor-filtered six-diode bridge with source R/L; time-domain CCM/DCM sampled-data model and warning about timestep/simulation length.
- Di Gerlando et al., IET Power Electronics 2013, DOI 10.1049/iet-pel.2013.0026: conduction modes and experimental validation for a three-phase diode rectifier connected to a constant DC source, with stated extension to bulk capacitors. Load assumptions differ.
- Six diode branch currents are individually exposed but constrained by three phase currents and zero-sum KCL; do not call them six unconstrained dynamic states.
- Q_rr remains stress-only and decoupled. No selected diode/capacitor series, ESR(f,T), thermal or lifetime model is asserted.

### CI / decision
Push run 46600359387 on pre-documentation SHA 86a258108d41bf71b33c51bc6fa5bc85287990ce had scaffold in progress and KiCad completed successfully when inspected. The final documentation commit requires its own exact-head Push and PR CI checks. Decision: keep the model preliminary; Chapter 07 remains partial pending external waveform validation and longer steady-state convergence.

### Safety and product boundary
iX7-style single-phase 220 VAC and three-phase 380 VAC remain separate product variants. AEL-002 24–48 VDC evaluation candidate remains distinct from BOOSTXL 12–60 VDC manufacturer EVM range. No exact parts selected. **NO STACK / NO POWER**.


### Six-diode solver waveform comparison and regression diagnosis
- Added optional aligned waveform output to midpoint and RK4 routines; tests now compare full DC-bus, rectifier-current, capacitor-current and phase-current traces, not only scalar summaries.
- The 0.25 µs midpoint/RK4 waveform RMS comparison uses limits of 1% for VDC and 12% for rectifier/capacitor/phase currents. Prototype cross-check values were approximately 0.34% VDC, 8.3% rectifier current, 10.4% capacitor current and 8.4–8.7% phase currents. These are numerical-integrator comparisons of the same equations, not independent circuit-model validation.
- Added hysteresis to upper/lower group transition counters and Qrr turn-off event counting (0.5 A on / 0.25 A off default thresholds) to suppress threshold chatter. The actual diode branch current waveforms remain continuous phase-current-derived quantities; threshold counters are diagnostic only.
- Push CI run 46600916925 on SHA 460c88631771a6320fba76862136137cde0ba7cf: KiCad job succeeded; scaffold ran 103 tests and reported 1 failure + 1 error. Failure: operator contract expected exactly one “### ael-001:” index heading, which had been removed while replacing the active task section. Error: comparison test referenced nonexistent DC-equivalent key vmean. Both were corrected without deleting/weakening tests: restore the AEL-001 index heading and compare against the midpoint of existing v_min/v_max output bounds.
- The current candidate has new exact-head Push CI queued/in progress; PR-triggered CI has not been found. Do not claim final success until current exact SHA results are inspected.


## 2026-12-01 — six individual diode waveforms exposed
The optional waveform return now includes all six diode branch-current traces separately (upper U/V/W and lower U/V/W), in addition to DC-bus voltage, rectifier current, capacitor current and three phase currents. The regression compares all six diode waveforms between midpoint and independently coded RK4 at identical sample times, with 12% relative-RMS limits for each branch. This validates numerical consistency of the same equations, not independent physical-model correctness.
The source-register wording for Di Gerlando et al. was corrected: the analytical formulation is for a constant DC voltage source; the paper also reports experimental validation with a parallel capacitive-resistive DC bus. It is not a constant-power bulk-capacitor model.


## 2026-12-01 — verified six-diode model/test SHA closeout
- Exact code/test SHA 855e2694ce493c2e4fcc017ea11a769541828880: Push CI run 46602458428 Completed / Success.
- Scaffold: 103 tests passed in 36.196 s. The new tests verified phase KCL, per-sample sum of upper/lower diode currents, same-phase diode complementarity, simultaneous upper/lower group active-set changes, Q_rr stress-only behavior, timestep refinement, aligned DC/rectifier/capacitor/phase waveforms and all six individual diode branch-current traces against the separately coded RK4 reference.
- KiCad job Success: 43 schematic pin-to-net assignments across 13 components; 43 schematic-to-PCB pad-net matches across 13 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations; 37 unconnected pads expected at the placement-only NO STACK / NO POWER checkpoint.
- Exact-SHA PR-triggered workflow run for this head was not found; PR CI remains unverified. Push CI success is not substituted for PR CI.
- The docs/checklist closeout commit follows this code/test SHA. Its own exact-head Push CI must be checked separately. PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged.


## 2026-12-01 — independent active-set MNA benchmark and refined convergence

### Implementation
- Added evals/three_phase_cap_input_active_set_reference.py. Each phase is enumerated as upper-conducting / off / lower-conducting. Admissible combinations must satisfy phase-current direction, off-state diode blocking voltage, and sum(di/dt)=0. The floating DC-negative node is solved algebraically from the conducting set.
- This is independent of the production solver's neutral-node bisection and independently implements the switching-state constraints. It shares the same idealized source R/L, diode-drop, DC-link energy and constant-power-load assumptions. It is not an external PLECS or measured reference.
- The previous RK4 helper is now explicitly labelled as a separate integrator of the same circuit equations, not an independent circuit-model reference.

### Regression evidence
- First trial SHA 67f5e74f177528fa1d7891a225a14ff9570a50e6, Push CI run 46605273007: scaffold failed one new timestep test. The 1.0 µs DC-link ripple differed from the 0.25 µs result by 17.6809%; the other 104 tests passed and KiCad succeeded. This step size was rejected, not accepted by widening tolerances.
- Corrected test SHA faadc7bf56a89706b4a635e0dcc28613d6c105e8, Push CI run 46606322278: Completed / Success. Scaffold 105 tests passed in 44.707 s; KiCad Success.
- Independent active-set waveform test passed: VDC waveform RMS error <1%, rectifier/capacitor/phase-current waveform RMS error <12%, scalar metrics <8%; KCL and diode complementarity checks passed at each sample.
- Refined timestep grid 0.50 / 0.25 / 0.125 µs passed: coarse-to-fine key metric deviation <10%, medium-to-fine <6%.
- KiCad result: 43 schematic pin-to-net assignments / 13 components; 43 schematic-to-PCB pad-net matches / 13 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations; 37 unrouted pads expected at placement-only NO STACK / NO POWER checkpoint.

### Interpretation and remaining limitations
- The legacy evals/three_phase_cap_input.py model has one scalar line-pair current and one transfer object; its upper/lower transfer logic is one-group-at-a-time. It is useful as a bounded educational approximation but cannot reproduce simultaneous upper/lower group commutation or full phase-current dynamics.
- The new six-diode model resolves six branch currents individually while retaining only three phase-current states constrained by KCL (two independent current degrees of freedom). It does not model six unconstrained inductors.
- Lian et al. (2008) uses a capacitor-filtered six-diode bridge and AC R/L but an equivalent resistive DC load. Direct comparison with the project's constant-power load is not valid until a matched resistive-load case is added.
- PLECS documentation supports the topology distinction and zero-grid-inductance average-voltage limit; no PLECS executable run or waveform artifact was produced.
- Longer periodic steady state, event-timing convergence, transition-counter hysteresis sensitivity against external data, and actual diode/capacitor part selection remain open. Q_rr stays symbolic, stress-only and decoupled.
- PR #3 remains Open/Draft/Unmerged; PR #4 remains Draft; no rebase/merge. iX7 220 VAC single-phase and 380 VAC three-phase remain separate variants; AEL-002 24–48 VDC candidate remains separate from BOOSTXL 12–60 VDC EVM. **NO STACK / NO POWER**.
