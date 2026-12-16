# AI Electronics Lab — live refresh #20 (2026-12-09)

## Verified starting state

Repository: https://github.com/u-lec-sam/ai-electronics-lab

Starting final SHA: 6b0cdc052e79b2c95b24d874c26e27f855ef47d2. It matched the live PR #3 branch tip when refreshed.

### All 11 live branch refs

| Branch | Exact HEAD |
|---|---|
| agent/ael-002-48v-modular-servo-brief | 6b0cdc052e79b2c95b24d874c26e27f855ef47d2 |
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

### Pull requests versus main

Base: 3d9c08d701631d4adb2892d56fb4308d08659c0b.

- PR #3: Open / Draft / Unmerged; head 6b0cdc052e79b2c95b24d874c26e27f855ef47d2; 2,017 ahead / 2 behind; merge base 7262e002473f1cc39924d5c803ba9ee557f6b819.
- PR #4: Open / Draft / Unmerged; head e24134876728467a15a8d512511eb3c2ee1813e5; 150 ahead / 3 behind; merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
- No merge, rebase, retarget, or PR state change.

## Exact-head CI for starting SHA

Commit: 6b0cdc052e79b2c95b24d874c26e27f855ef47d2.

- Push run 48192688617 (run #3471): completed SUCCESS, 9/9 jobs successful.
- pull_request run 48192697912 (run #3472): completed SUCCESS, 9/9 jobs successful.
- Both jobs endpoints inspected once. Each run included: scaffold, KiCad, Lian regression, resistive-zero-event probe, resistive-zero-event MNA compare, Qrr runtime probe, post-Qrr test slice, RK4 cross-check and PWR model validation. All nine jobs succeeded in each run.
- Exact SHA check-runs: 18/18 completed SUCCESS; every check head_sha equals the exact commit.
- Combined commit status contexts: empty. This is not inconsistent with Actions success; the APIs represent separate status channels.
- KiCad job completed netlist export, hierarchical ERC, conditional DRC when boards exist, and disposable-copy C11 diagnostics/report upload. Do not infer a board release, physical validation, or exact ERC/DRC counts from job success alone.
- No polling. No parent-SHA result inheritance.

## Official TI-only SPRUIW9C Rev.C retrieval

Official sources only:
- https://www.ti.com/product/TMS320F280039C
- https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf

The TI PDF reader now exposes 13,148 extracted lines, but inspection near the end reaches printed pages 177–186 (Chapter 3), not Chapter 16 (printed p.1849). This updates the older retrieval boundary of approximately p.147; it does not provide the requested ADC content.

Verified official TOC/index locators only:
- Chapter 16 starts p.1849.
- §16.3.3 ADC Acquisition (Sample and Hold) Window p.1857.
- §16.13.1–16.13.3 synchronous operation, acquisition duration and simultaneous sampling pp.1878–1883.
- §16.15 ADC Registers p.1891.
- Figures 16-12–16-18: pp.1876–1881; captions cover early/late interrupt timing and synchronous/asynchronous trigger/conversion examples.
- Tables 16-35–16-69: pp.1916–1988; titles/index rows only.

Exact TI-only searches for ADCCTL1 field descriptions, ADCSOC0CTL/ACQPS, simultaneous sampling and acquisition-window duration returned index/TOC data only. PDF screenshots for zero-based pages 1848, 1875 and 1915 failed; direct opens at printed pages 1850, 1876 and 1916 failed. No guessed URLs/GUIDs, unofficial sources or other MCU families used.

Disposition:
- Chapter 16 prose: NOT RETRIEVED.
- Figure 16-12–16-18 artwork: NOT RETRIEVED.
- Table 16-35–16-69 actual bit/field/access/reset/description rows: NOT RETRIEVED.
- TRM OPEN / NOT SIGNED OFF.

## Korean ADC education and AEL-002 review

Updated Academy 15A with a device-independent worked timing table:
- A common trigger receipt at 0 ns is paired with illustrative apertures 40, 55 and 60 ns.
- A-to-C aperture skew is 20 ns.
- At an explicitly hypothetical current slope of 1.5 A/µs, first-order error is 30 mA.
- The example demonstrates why common trigger receipt, actual aperture and result-ready time are separate. None of its numbers are F280039C specifications or AEL-002 design settings.

AEL-002 remains:
- IA=A0, IB=B0, IC=C0 and VBUS=A1 candidate-only.
- VBUS/A1 and IA/A0 share the ADCA candidate module; simultaneous aperture is not assumed.
- All other ADC settings TBD: SOC allocation/order, trigger, priority, module clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA strategy, sample rate, PWM phase and aperture skew.
- Preserve SPRSP61C Rev.C Figure 6-45 conditions: SOC0/SOC1 same trigger, no other pending/converting SOC, round-robin pointer selects SOC0. Do not generalize beyond these conditions.
- OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- No SysConfig, firmware, schematic, PCB, BOM or component-value changes.

## Re-fetched source Blob SHAs at starting HEAD

| File | Blob SHA |
|---|---|
| memory/PROJECT_STATE.md | b8ce0936233d6eecadabb410ad57c57bfa7f0efc |
| memory/SESSION_2026-12-09_LIVE_REFRESH_19.md | 7f026902691385cddd1b97e4e4fa9324eec069f5 |
| docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md | 667f48ed8885c2c26084d3faa118607966c4bd16 |
| docs/academy/15A-adc-sampling-and-conversion-foundations.md | 1d7698cb06228cf2caabf7022a5f68d065f2090e |
| docs/academy/SOURCE_REVIEW_REGISTER.md | c493db0d87162d2b8f887766351ea77c38576ffe |
| docs/academy/LESSON_REVIEW_CHECKLIST.md | 9b7d94b94d60ad9ab383c37fb2b20dd12bddc59a |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md | a330541157f1b142dfe7009c728270a137d057c4 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FILTER_DESIGN_SPACE.md | ec747de9b2dbd8436cf652e78d1ba7d991b8ebc8 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md | fb7bb93ee999c653e838f7f06643338d50f17690 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md | 6f95d7883880cddf7761638a1dab4f1276d9740b |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md | c6e82dc8af54fecdd8a51b805deae84d3bb7dff6 |
| docs/ONE_BUTTON_OPERATOR_LOOP.md | 31d594a89cab466cc4982ee702e480080928bcb9 |
| docs/RESEARCH_NOTES.md | 73b0eae3bcf8f0d9d0f0aaa97bed7a7f3b4809b5 |
| docs/ENGINEERING_RULES.md | 211a6dfec3aed6041cf28fc5a19f13b983b29c59 |

## Safety, unfinished work and next action

- NO-CHARGE / NO STACK / NO POWER.
- No local-device access, external contact, assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.
- PR #3/#4 remain Open/Draft/Unmerged. No merge or rebase.
- Unfinished: retrieve actual TI Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows. Review claim-by-claim before any register/design promotion.
- Next action: continue only through verified TI-hosted delivery routes. If Chapter 16 remains inaccessible, keep the TRM gate open and continue device-independent ADC education and AEL-002 analytical review.
