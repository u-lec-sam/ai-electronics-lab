# Live refresh 27 — 2026-12-09

## GitHub state refresh
Starting requested HEAD `29dbfcb95f0f1ad1b955817ceedd933a89a9ad12` was re-confirmed as current PR #3 head.
Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
PR #3: Open / Draft / Unmerged, 2,025 ahead / 2 behind, 219 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
PR #4: Open / Draft / Unmerged, 150 ahead / 3 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
No merge or rebase.

## All 11 live branch heads
| Branch | HEAD |
|---|---|
| agent/ael-002-48v-modular-servo-brief | 29dbfcb95f0f1ad1b955817ceedd933a89a9ad12 |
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

## Active file Blob SHAs at requested HEAD
| Path | Blob SHA |
|---|---|
| memory/PROJECT_STATE.md | b8ce0936233d6eecadabb410ad57c57bfa7f0efc |
| memory/SESSION_2026-12-09_LIVE_REFRESH_25.md | 0ffcea7adcb92f7f5de92882a3249d8fb6596ee6 |
| memory/SESSION_2026-12-09_LIVE_REFRESH_26.md | 69b0b0fc0cf87a8dad81d04f97defe96a8395a62 |
| docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md | ebaa5d69e851b72b1635357cceb499e4e940d474 |
| docs/academy/15A-adc-sampling-and-conversion-foundations.md | 8c1be900ced19fb7f6508ff0b676b98c6250a2b1 |
| docs/academy/15B-adc-aperture-skew-budget-workbook.md | 5421a40b7ef5533e012de63e667f7fd43b3490f3 |
| docs/academy/15C-adc-source-settling-and-error-budget.md | f724f849f1fb97e9bd300384a68fe552a65a2191 |
| docs/academy/SOURCE_REVIEW_REGISTER.md | c493db0d87162d2b8f887766351ea77c38576ffe |
| docs/academy/LESSON_REVIEW_CHECKLIST.md | 9b7d94b94d60ad9ab383c37fb2b20dd12bddc59a |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md | a330541157f1b142dfe7009c728270a137d057c4 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md | c6e82dc8af54fecdd8a51b805deae84d3bb7dff6 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md | 6f95d7883880cddf7761638a1dab4f1276d9740b |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md | fb7bb93ee999c653e838f7f06643338d50f17690 |
| docs/ONE_BUTTON_OPERATOR_LOOP.md | 31d594a89cab466cc4982ee702e480080928bcb9 |
| docs/ENGINEERING_RULES.md | 211a6dfec3aed6041cf28fc5a19f13b983b29c59 |
| docs/RECURSIVE_IMPROVEMENT.md | 8be926d6942f8167ebb7ace0b6b2450de86e7c1d |
| docs/RESEARCH_NOTES.md | 73b0eae3bcf8f0d9d0f0aaa97bed7a7f3b4809b5 |
| docs/ARCHITECTURE.md | bde0eeabb97b307ecf45444a85f177b4c4ffb792 |
| docs/SESSION_CLOSEOUT.md | e771fb9d9da6892774a6e5ac9f5e2038fb16f8cc |

## Exact-head CI — refreshed once; Jobs inspected once per surfaced run
PR #3 exact SHA `29dbfcb95f0f1ad1b955817ceedd933a89a9ad12`:
- Push run `48211949821`: workflow completed success; Jobs endpoint shows 9/9 success (scaffold, lian-regression, pwr-model-validation, qrr-runtime-probe, resistive-zero-event-mna-compare, post-qrr-test-slice, resistive-zero-event-probe, rk4-crosscheck-probe, kicad).
- pull_request run `48211959162`: workflow metadata was `in_progress` at its one-time lookup. Jobs endpoint shows 8 completed success and `resistive-zero-event-mna-compare` still in_progress (9 jobs total). Do not claim this event is complete.
- Combined status contexts empty.
- No polling.

PR #4 exact SHA `e24134876728467a15a8d512511eb3c2ee1813e5`: previously verified on the exact same SHA, Push `48004195004` and pull_request `48004204452` both completed success, 2/2 jobs each (scaffold, kicad); no new CI query for PR #4 in this refresh.

## TI official source retrieval update
- Official TI product page https://www.ti.com/product/TMS320F280039C lines 289–293 explicitly lists SPRUIW9C Rev.C as PDF | HTML dated 2024-03-28.
- Page extraction still does not expose the HTML anchor href/target. No URL/GUID guessed.
- TI official PDF index is newly surfaced via official TI search results:
  - `turn698048search18` (TI-hosted canonical PDF URL with a ref_url query): contains TOC through Chapter 16 and confirms Chapter 16 starts p.1849, §16.3.3 p.1857, §16.4 p.1859, §16.5 p.1861, §16.6 p.1864, §16.7 p.1866 and §16.8 p.1868.
  - `turn698048search19` is the same TI-hosted manual from TI's Japanese regional host; used only as a cross-check of the same SPRUIW9C Rev.C document, not a different MCU family.
  - Existing official indexed PDF refs show early manual pages only; actual Chapter 16 body/artwork/table rows are not yet retrieved.
- This search result improves TOC coverage but does not provide actual Chapter 16 narrative, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 bit-field/access/reset/description rows.
- Product page's PDF/HTML listing target is still not visible. Do not synthesize TI HTML viewer GUID or route.
- TRM remains **OPEN / NOT SIGNED OFF**.

## ADC design and safety boundaries
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; A0/A1 ADCA simultaneous acquisition is not assumed.
- All SOC allocation/order, trigger and phase, arbitration/priority, ADC clock/prescale, ACQPS, reference, resolution/mode, interrupt/DMA, sample rate, PWM phase, aperture skew and result handling remain TBD.
- Preserve SPRSP61C Rev.C Figure 6-45 boundary conditions exactly; no generalized SOC0-first assumption.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- No SysConfig, firmware, schematic, PCB, BOM or component-value changes.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.

## Unfinished work / next action
1. Continue official TI-only search for the actual HTML target via exposed TI links, without guessing.
2. Search/index the TI-hosted SPRUIW9C Rev.C PDF for the exact Chapter 16 narrative and tables; retrieve actual figure artwork through official PDF pages if accessible.
3. For each retrieved register table, capture every field name, bit range, access type, reset value and description; source-register with page/table references.
4. Reconcile official Chapter 16 material with AEL-002 candidate mapping and all TBD settings.
5. Continue Korean device-independent ADC education with explicit distinction between mathematical model and device guarantee.
6. Keep PR #3/#4 Open/Draft/Unmerged and no merge/rebase.
