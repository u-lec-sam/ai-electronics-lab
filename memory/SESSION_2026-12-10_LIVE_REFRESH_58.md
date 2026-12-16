# Live GitHub refresh and TI source retry — Session 58 (2026-12-10)

## Safety and baseline
- Starting PR #3 HEAD: `125f4c414582a427df7cc87a1ce224feb384f74b`; main: `670d1aefef45288d979c5098a2c32565781b1bde`.
- All 11 branch refs were fetched directly and match the Session 57 list below.
- PR #3/#4 remain Open / Draft / Unmerged. No merge, rebase, force-push or branch deletion.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. SPRUIW9C Rev.C TRM OPEN / NOT SIGNED OFF.

## 11 branch refs
| Branch | SHA |
|---|---|
| agent/ael-002-48v-modular-servo-brief | 125f4c414582a427df7cc87a1ce224feb384f74b |
| agent/ael-002-ch07-regeneration-exercise-20261202 | dc72d8c1d3f626fb28b303845f7c8e6355bc22f1 |
| agent/ael-002-ci-closeout-20261202 | 0c50c282c03764f99cd58bf3c2481e846b3f221a |
| agent/ael-002-ci-diagnostic-20261202 | 9ace4635a2d06342aae4f9f231ecd66034dc73c4 |
| agent/ael-002-ci-fixes2-20261202 | d31dccc67241b75c342a78262ec01ecf9b7d3584 |
| agent/ael-002-ci-fixes-20261202 | 0dd9c49f46c0244023503c7f8b80c5c7482904b9 |
| agent/ael-002-mna-event-heartbeat-20261202 | 72c7e217c896f919fbdaca9e10bdfae1e4e8acad |
| agent/mandatory-session-closeout | e24134876728467a15a8d512511eb3c2ee1813e5 |
| agent/one-button-operator-loop | 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d |
| agent/recursive-evaluation-bootstrap | ec2845ae7623f53ddba8d70fa2d138dda625c9e2 |
| main | 670d1aefef45288d979c5098a2c32565781b1bde |

## PR comparisons at starting HEAD
- PR #3: Open/Draft/Unmerged; head `125f4c414582a427df7cc87a1ce224feb384f74b`; base main at `7262e002473f1cc39924d5c803ba9ee557f6b819`; 2,137 ahead / 4 behind; 245 files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`.
- PR #4: Open/Draft/Unmerged; head `e24134876728467a15a8d512511eb3c2ee1813e5`; base main at `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`; 150 ahead / 5 behind; 11 files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Session 57 PR #3 comment `7572041959` was fetched and its state/ledger confirmed.

## Active document Blob SHAs
All 19 were fetched from exact starting HEAD `125f4c414582a427df7cc87a1ce224feb384f74b`; all match the Session 57/55 ledger.
| Path | Blob SHA |
|---|---|
| README.md | 1f25ca3043e7a4bf90aa267782c71c04a3441ba0 |
| docs/ARCHITECTURE.md | bde0eeabb97b307ecf45444a85f177b4c4ffb792 |
| docs/ENGINEERING_RULES.md | 211a6dfec3aed6041cf28fc5a19f13b983b29c59 |
| docs/RECURSIVE_IMPROVEMENT.md | 8be926d6942f8167ebb7ace0b6b2450de86e7c1d |
| docs/RESEARCH_NOTES.md | 73b0eae3bcf8f0d9d0f0aaa97bed7a7f3b4809b5 |
| docs/ONE_BUTTON_OPERATOR_LOOP.md | 0babd37f0f6c4a8fd1334b0b82b53e1f456c2f37 |
| docs/SESSION_CLOSEOUT.md | e36c75f518f0afb130ec972a47589507bd28f143 |
| memory/PROJECT_STATE.md | fa7e8dea04e76fb24d08767a10ae9bf62443267b |
| docs/academy/README.md | 8f8151533733db22edbe7347912bffebf2ed49ce |
| docs/academy/SOURCE_REVIEW_REGISTER.md | be31a2e57a2230daea92ed464415548725bdb657 |
| docs/academy/15A-adc-sampling-and-conversion-foundations.md | 481903cad712039492ff15b1e9a4dc397cb6630e |
| docs/academy/15B-adc-aperture-skew-budget-workbook.md | b3d686dab292cfe534013cb8fd89f219646dfd9c |
| docs/academy/15C-adc-source-settling-and-error-budget.md | ef4fe1f88b1a767e6139bba66b34dd98bd78aabc |
| docs/academy/ADC_LESSON_02_APERTURE_ALIASING_AND_SPECTRAL_BOUNDARIES.md | a2cfe66619e74caf9ad47d8160eeff3d9f701ea0 |
| docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md | 6f0cd60d61b6cb5e3d745203b473d7ef732fcadd |
| projects/002-modular-servo-drive/design/AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md | 74f1f265c4916b257c17354b660ce871a1f0b7a9 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md | c6e82dc8af54fecdd8a51b805deae84d3bb7dff6 |
| projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_CHANNEL_AND_CMPSS_MAPPING.md | a330541157f1b142dfe7009c728270a137d057c4 |
| memory/SESSION_2026-12-10_LIVE_REFRESH_53.md | 5f40cf5bc372f430a1d205e81da1274ac7c717bd |

## Exact-head CI
Starting HEAD was unchanged from Session 57. Per instruction, did not re-query Push run `48447641579`, pull_request run `48447648872`, or either Jobs endpoint. No new CI result is asserted for the starting SHA. If this record commit advances HEAD, query Push and pull_request once each for the new SHA, inspect each surfaced Jobs endpoint once, no polling.

## Official TI-only SPRUIW9C Rev.C retry
- Official canonical PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- Official HTML viewer: https://www.ti.com/document-viewer/lit/html/SPRUIW9
- TI-hosted PDF index confirms exact SPRUIW9C / TMS320F28003x and provides only TOC locators. Figures 16-12–16-18 are indexed as ADC timing and synchronous-operation illustrations at printed pp.1876–1881; artwork not retrieved.
- TI TOC identifies Table 16-35 ADCCTL1 p.1916; 16-36 ADCCTL2 p.1918; 16-37 ADCBURSTCTL p.1919; 16-38–16-50 interrupt/priority/SOC status and overflow tables pp.1921–1948; 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL pp.1951–1981; 16-67–16-69 ADCEVTSTAT/ADCEVTCLR/ADCEVTSEL pp.1983–1988.
- TOC has no register field rows, bit positions, access codes, reset values or descriptions. Direct canonical PDF open at page anchor 1916 failed with internal access error; official HTML viewer remains navigation/TOC only. No verified chapter-specific HTML route, GUID or page asset URL found.
- Excluded results for other C2000 families and other MCU families; no unofficial source, mirror, guessed URL/GUID or inferred register semantics used.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

## Next task
Continue only official TI delivery-path investigation for exact SPRUIW9C Rev.C Chapter 16. If TI exposes only TOC metadata, preserve the blocker and continue independent source-backed documentation without promoting unresolved ADC settings. Maintain all safety and provenance gates.
