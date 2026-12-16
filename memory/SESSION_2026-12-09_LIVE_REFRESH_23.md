# Live refresh 23 — 2026-12-09

## Baseline and finalization plan

- Requested starting HEAD: `b7dc1ea2f778dc8f3aa134acbb1d0cc5eef22db3`.
- Main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- New device-independent ADC worksheet blob created for this session: `5421a40b7ef5533e012de63e667f7fd43b3490f3`, path `docs/academy/15B-adc-aperture-skew-budget-workbook.md`.
- This session record is being committed together with the worksheet in one tree/commit/ref update. The resulting commit SHA is the final branch HEAD reported in the chat; exact-head CI for that new SHA must be checked separately.
- No merge or rebase.

## All 11 branch refs at refresh

| Branch | HEAD |
|---|---|
| agent/ael-002-48v-modular-servo-brief | b7dc1ea2f778dc8f3aa134acbb1d0cc5eef22db3 |
| agent/ael-002-ch07-regeneration-exercise-20261202 | dc72d8c1d3f626fb28b303845f7c8e6355bc22f1 |
| agent/ael-002-ci-closeout-20261202 | 0c50c282c03764f99cd58bf3c2481e846b3f221a |
| agent/ael-002-ci-diagnostic-20261202 | 9ace4635a2d06342aae4f9f231ecd66034dc73c4 |
| agent/ael-002-ci-fixes2-20261202 | d31dccc67241b75c342a78262ec01ecf9b7d3584 |
| agent/ael-002-ci-fixes-20261202 | 0dd9c49f46c0244023503c7f8b80c5c7482904b9 |
| agent/ael-002-mna-event-heartbeat-20261202 | 72c7e217c896f919fbdaca9e10bdfae1e4e8acad |
| agent/mandatory-session-closeout | e24134876728467a15a8d512511eb3c2ee1813e5 |
| agent/one-button-operator-loop | 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d |
| agent/recursive-evaluation-bootstrap | ec2845ae7623f53ddba8d70fa2d138dda625c9e2 |
| main | 3d9c08d701631d4adb2892d56fb4308d08659c0b |

## PR comparison against main

Base: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.

- PR #3: Open / Draft / Unmerged; head `b7dc1ea2f778dc8f3aa134acbb1d0cc5eef22db3`; 2,020 ahead / 2 behind; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`; 213 changed files.
- PR #4: Open / Draft / Unmerged; head `e24134876728467a15a8d512511eb3c2ee1813e5`; 150 ahead / 3 behind; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`; 11 changed files.
- No merge/rebase was performed.

## Exact-head CI at starting SHA b7dc1ea2f778dc8f3aa134acbb1d0cc5eef22db3

- Push run `48196873890` (#3477): completed SUCCESS; Jobs endpoint inspected once; 9/9 success.
- pull_request run `48196883667` (#3478): completed SUCCESS; Jobs endpoint inspected once; 9/9 success.
- Job set: scaffold, KiCad, Lian regression, resistive-zero-event probe, resistive-zero-event MNA compare, Qrr runtime probe, post-Qrr test slice, RK4 cross-check probe, PWR model validation.
- Combined commit-status contexts: empty. No check-runs count inferred.
- No polling. These results validate only the starting SHA, not the new commit that adds this session's files.

## Active file Blob SHAs re-fetched at starting HEAD

| Path | Blob SHA |
|---|---|
| memory/PROJECT_STATE.md | b8ce0936233d6eecadabb410ad57c57bfa7f0efc |
| memory/SESSION_2026-12-09_LIVE_REFRESH_22.md | 2fb2e183430ecdb06219540cc99d446f437a9e6d |
| docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md | ebaa5d69e851b72b1635357cceb499e4e940d474 |
| docs/academy/15A-adc-sampling-and-conversion-foundations.md | 8c1be900ced19fb7f6508ff0b676b98c6250a2b1 |
| docs/academy/SOURCE_REVIEW_REGISTER.md | c493db0d87162d2b8f887766351ea77c38576ffe |
| docs/academy/LESSON_REVIEW_CHECKLIST.md | 9b7d94b94d60ad9ab383c37fb2b20dd12bddc59a |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md | a330541157f1b142dfe7009c728270a137d057c4 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md | c6e82dc8af54fecdd8a51b805deae84d3bb7dff6 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md | 6f95d7883880cddf7761638a1dab4f1276d9740b |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md | fb7bb93ee999c653e838f7f06643338d50f17690 |
| docs/ONE_BUTTON_OPERATOR_LOOP.md | 31d594a89cab466cc4982ee702e480080928bcb9 |
| docs/ENGINEERING_RULES.md | 211a6dfec3aed6041cf28fc5a19f13b983b29c59 |
| docs/RECURSIVE_IMPROVEMENT.md | 8be926d6942f8167ebb7ace0b6b2450de86e7c1d |

## Official TI-only SPRUIW9C Rev.C investigation

Official TI endpoints used:
- Product page: https://www.ti.com/product/TMS320F280039C
- Canonical TRM PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf

Verified:
- Product page identifies the Technical Reference Manual Rev. C and lists PDF | HTML formats. The accessible page extraction did not expose the actual HTML target URL; no URL was guessed.
- PDF metadata identifies SPRUIW9C, October 2021 revised March 2024.
- PDF text reader extraction reports 13,148 lines and remains truncated around printed p.200 / Chapter 3. It does not deliver the Chapter 16 body starting at printed p.1849.
- Official PDF index gives Chapter 16 section locators, including §16.3.3 ADC Acquisition (Sample and Hold) Window at p.1857.
- Official figure index gives the captions and page locators for Figures 16-12–16-18: early interrupt, late interrupt, basic synchronous operation, multiple trigger sources, uneven SOC numbers, asynchronous trigger overflow and synchronous non-overlapping conversions. The actual artwork was not obtained.
- Official table index identifies Tables 16-35–16-69 as ADC register field-description tables, including ADCCTL1, ADCCTL2, ADCBURSTCTL, interrupt/status/priority registers, ADCSOC0CTL–ADCSOC15CTL and ADCEVT registers. Actual field rows, bit ranges, access codes, reset values and descriptions were not obtained.
- Attempt to retrieve the canonical PDF into the cloud working container failed. PDF screenshot of the target ADC page also failed with the source reported inaccessible.
- Searches restricted to the official TI PDF yielded TOC/index metadata only. Historical/other-family results were excluded. No guessed GUID/URL, unofficial copy or other MCU family was used.
- Status: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

## Korean device-independent ADC education added

New file: `docs/academy/15B-adc-aperture-skew-budget-workbook.md`.
Blob SHA: `5421a40b7ef5533e012de63e667f7fd43b3490f3`.

The worksheet adds:
- First-order conversion of aperture timing error to input-voltage error: `Δv ≈ (dv/dt)Δt`.
- Reverse allocation from allowed voltage error to maximum time error.
- Translation through a generic current-to-voltage gain.
- Separation of common-mode jitter from differential channel skew.
- A hypothetical 8 mV / 0.4 V/µs example deriving 20 ns, explicitly not a device guarantee.
- A practical time-error budget template, pitfalls, exercises and solutions.
- No device-specific register semantics or settings.

## AEL-002 ADC design boundary

- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only.
- VBUS/A1 and IA/A0 share the ADCA candidate module; simultaneous aperture is not assumed.
- All other ADC settings remain TBD: SOC allocation/order, trigger source/phase, priority/arbitration, ADC clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA, sample rate, PWM phase, aperture skew and result handling.
- Preserve SPRSP61C Rev.C Figure 6-45 assumptions exactly.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- No SysConfig, firmware, schematic, PCB, BOM or component-value changes.

## Safety and prohibited actions

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

## Unfinished work and next action

1. Continue TI-hosted official routes for the actual SPRUIW9C Rev.C Chapter 16 text, figure artwork and field-description rows. Use the product-page HTML option only if its real official target can be obtained without guessing. Otherwise keep the blocker explicit.
2. Keep TRM OPEN / NOT SIGNED OFF until all requested evidence is actually retrieved and reviewed.
3. Continue device-independent ADC lessons and AEL-002 candidate review without promoting settings.
4. Inspect Push and pull_request CI for the new final commit once each; inspect every surfaced run and Jobs endpoint once; no polling.
5. Re-fetch the new session and education file Blob SHAs at the final commit and record the exact final CI state in the PR conversation.
