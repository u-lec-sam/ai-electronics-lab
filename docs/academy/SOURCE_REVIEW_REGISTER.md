## Exact-head validation checkpoint — 2026-12-04 — `ffcb42524d8d1f516e66a567938eabdf3cbdfe0f`

- Push #2234 / run `47253248546` and PR #2235 / run `47253256037`: both exact-SHA runs completed successfully; each inspected once, no polling.
- Scaffold 156/156 passed. CTRL-03 physical-sheet tests passed for four matched differential networks, Field/MCU ground separation, four-terminal Kelvin shunt contract, physical device/every-pin nets and root ADC hierarchy. CTRL-01 symbol-to-TI SPRSP61C Rev.C CSV: 100/100 package pins matched. Four physical pinmap tests passed (AMC1300B DWV8, AMC1311B DWV8, ISO7741F DW16, OPA320 DBV5). CTRL-02 three ISO7741 instances: all 16 pin nets each, enable/power domains separate and disabled.
- PWR-01/PWR-02 switched-model 40→80 samples/switching-period convergence passed. Limits: PWR-01 inductor peak 2%, RMS 0.5%, bus min/max 0.1%; PWR-02 phase RMS 1.5%, peak 1%.
- KiCad 9.0.8 strict netlist: 260 pin-to-net assignments / 59 components, U1 pins 1..100 complete. Schematic-to-PCB check: 70 assignments / 14 footprints match. No copper routing.
- Artifact reports: ERC 141 messages (10 documented errors, 131 warnings; 24 dangling external labels, 103 off-grid warnings); DRC one C11 local-override footprint mismatch warning and 40 unconnected pads; no hard geometry/clearance/silkscreen errors. C11 requires explicit library-vs-instance geometry review; do not silently suppress. Forty unrouted pads are expected at this placement-only stage.
- Run #7 hashes preserved and re-fetched: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`, board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`, pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- No failing test was demonstrated. Firmware target compilation remains blocked on exact C2000Ware 26.02.00.00.LTS headers/package approval; no target build or hardware claim. PR #3/#4 Open/Draft/Unmerged. **NO STACK / NO POWER**.



## Final checkpoint for current code tree — 2026-12-04

- Current exact branch HEAD: `eb64f9ace04972e508a3f7ca912857597ddecaee`; current branch tree `a4b2d15b4549b8665339023fc97fdf50b70313f9`. Branch was re-fetched after the repair commit.
- Code-tree consistency repair is now present in this HEAD: shunt source test asserts the U/V/W loop templates; PWR-01/PWR-02 switched models default to 80 samples/period and include 40→80 convergence tests; CTRL-01 symbol validator compares all 100 package pin names with the TI SPRSP61C Rev.C CSV; strict KiCad netlist validator requires U1 pins 1..100 in the hierarchy; dedicated CTRL-01 pin-map regression added.
- Exact-head CI for `eb64f9ace04972e508a3f7ca912857597ddecaee`: Push #2232 / run `47253127969` pending; PR #2233 / run `47253134249` pending. Each queried once. No polling. No test or KiCad pass claimed for this SHA until jobs finish and logs/artifacts are inspected.
- Prior exact SHA `7ba85f4...`: KiCad 9.0.8 hierarchical netlist and strict validators succeeded, ERC/DRC policy accepted; scaffold had 154 tests with one source-contract failure. Four physical-symbol pin tests and three original switching tests passed. The test fix and convergence regression on current code still await exact-head CI.
- Loss/thermal/precharge/discharge sensitivities and Chapter 07 worked examples are recorded in PWR-01/PWR-02, Chapter 07, and SOURCE_REVIEW_REGISTER. They remain AEL_ASSUMPTION/MODEL_DERIVED, not part selections or sign-off.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**. No local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.

## Latest continuation — CTRL-01 package-pin audit and exact-head CI — 2026-12-04

- Branch re-fetched after each commit. Latest code commit `9b8dea3eb89418056e7d1d47cb3081b143e0e34f`; previous code commit `307361b59631534fb13a5c4e2d70e37cced789be`; power/thermal docs commit `caf499dc4848c205d2d7e87642abf708c8877b61`; test/model correction commit `103c2b2cd6f646e3e709c520576145773684e19e`.
- Exact-head CI observations (each SHA/event queried once; no polling): `103c2b2...` Push/PR returned no runs; `caf499d...` Push #2224 / run `47252466381` pending and PR run list empty; `307361b...` Push #2226 / `47252718862` and PR #2227 / `47252725096` in progress; `9b8dea3...` Push #2228 / `47252784731` pending and PR run list empty. Do not claim these new code changes passed until their own exact-SHA evidence is inspected; no polling.
- The initial `7ba85f4...` CI pair #2220/#2221 both failed only one scaffold test (154 tests, one source-contract mismatch) while the KiCad 9.0.8 job succeeded. All four CTRL-02/03 physical-symbol pin tests and all three initial switched-model tests passed. The four-terminal shunt netlist pin contracts themselves were confirmed correct in the exported netlist.
- Added CTRL-01 audit: all 100 pin names in `TMS320F280039C_PZ.kicad_sym` were independently compared against the 100-row SPRSP61C Rev.C package CSV and matched; a CI validator now enforces all 100 unique physical symbol pins match the CSV. The strict KiCad netlist validator now also requires U1 package pins 1..100 to all appear in the hierarchical netlist, including explicit unconnected pins.
- Switched PWR-01/PWR-02 models default to 80 samples per switching period; 40→80 timestep refinement regression added. Component loss/thermal, DC-link precharge/discharge and independent protection sensitivity calculations are in PWR-01/02 and Chapter 07, all explicitly provisional.
- PR #3/#4 remain Open/Draft/Unmerged. Run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- **NO STACK / NO POWER**; no local-device access, external contact, physical assembly, energization, motor drive, flashing or HIL.
## 2026-12-04 — AEL-002 1P220 boost PFC / 3P380 AFE current and switching-model review

| Claim group | Primary source | Cross-check | AEL applicability / limitation |
|---|---|---|---|
| Single-phase CCM boost-PFC topology, inductor ripple, peak current and hold-up capacitor sizing | TI SLUA896, *Power Factor Correction Design for On-Board Chargers in Electric Vehicles*, June 2018, §§4–5, https://www.ti.com/lit/an/slua896/slua896.pdf | TI TIDUBK8B, *1-kW, Compact, 97.5% Efficiency, Digital PFC for AC/DC PSUs With eMeter Reference Design*, §§4.2.5–4.2.7, https://www.ti.com/lit/ug/tidubk8b/tidubk8b.pdf; TI TIDUET4A, 1-kW PFC design guide, https://www.ti.com/lit/ug/tiduet4a/tiduet4a.pdf | These provide equations and examples for CCM boost PFC, but their line range, power, topology, parts and thermal environment differ. AEL values are MODEL_DERIVED from AEL_ASSUMPTION inputs, not selected ratings. |
| PFC DC-link twice-line ripple and capacitor RMS current | TI SSZTB75, *Predicting Output-capacitor Ripple in a CCM Boost PFC Circuit*, June 2016, https://www.ti.com/document-viewer/lit/html/SSZTB75 | TI SLUA896 §4; TIDUBK8B §4.2.4 | Low-frequency 2f ripple and switching-frequency ripple both contribute to capacitor RMS current; the simple 2f expression alone is not a complete capacitor rating. |
| Three-phase bidirectional AFE topology and dq control | TI TIDA-01606 product/reference design, https://www.ti.com/tool/TIDA-01606 | TI C2000 motor-control reference material and the PWR-02 averaged dq plant equations | TIDA-01606 is an 11-kW three-level T-type SiC design with its own 800-V DC conditions and 90-kHz switching. It supports AFE/dq architecture only; it is not a direct 5-kW 2-level 650-V design template. |
| 2-level AFE current ripple, device stress and thermal estimates | First-principles phase-leg switching equations; compare TI TIDA-01606 topology/control material | PWR-02 averaged dq equations and newly added AEL switched carrier model | The 2.54-App envelope is deliberately a conservative first-pass ripple estimate, not a guaranteed worst-case bound for every SVPWM sector. Device losses need exact datasheet Eon/Eoff/Erec, RDS(on)/VCE(sat), thermal impedance and switching-node parasitics. |
| Input current reconciliation | AEL2-PB-001 Rev.A baseline factors and PWR-01/02 study assumptions | Independent algebraic recomputation using single- and three-phase power equations | MODEL_DERIVED only; PF/η assumptions must remain visible and are not measured product performance. |

**Review constraints:** no source above establishes AEL-002 component selection, compliance, fuse/cable ratings, short-circuit withstand, thermal design, creepage/clearance or product certification. Do not transfer reference-design part numbers or measured performance to AEL-002. Access date 2026-12-04; reviewer: project engineering agent; source revision recorded by this commit.


# 엔지니어링 아카데미 — 출처 교차검증 기록부

## 목적

이 기록부의 설명과 검토 결론은 한국어를 기본으로 작성한다. 표준·제조사 문서의 공식 제목과 조항명은 원문을 유지하고, 해당 출처가 실제로 뒷받침하는 범위와 AEL 적용 한계는 한국어로 설명한다.
핵심 기술 주장이 단일 링크나 단일 공급자 설명에 종속되지 않도록 규격·제조사 1차 문서·전문기관·학술 자료를 claim-by-claim으로 대조한다. 같은 원문을 복제한 페이지 여러 개는 독립 출처 여러 개로 세지 않는다.

## 출처 등급
- **N — Normative:** 적용 가능한 IEC/ISO/IEEE/TIA/CiA 규격 원문과 amendment/errata.
- **M — Manufacturer primary:** exact part datasheet, reference manual, errata, official SDK/release notes.
- **P — Professional:** CiA technical report, 제조사 application report, 전문 학회·기관 기술문서.
- **A — Academic:** 대학 교재, peer-reviewed 논문, 공식 강의 자료.
- **S — Secondary:** blog/forum/video. 발견과 보조 설명에만 사용하며 안전/정격/핀맵의 단독 근거로 사용하지 않는다.

## 교차검증 규칙
1. 각 핵심 claim을 하나의 검증 가능한 문장으로 쪼갠다.
2. 규격이 있는 claim은 적용 edition의 normative source를 먼저 확인한다.
3. 부품/MCU claim은 exact order code, package, silicon revision, datasheet, reference manual, errata, SDK release를 함께 확인한다.
4. 표준/제조사 문서와 독립적인 전문 자료 또는 구현 문서를 대조한다. 서로 인용하는 자료인지 확인한다.
5. 수식은 단위·차원·경계조건을 확인하고 독립적으로 다시 계산한다.
6. 상충하는 값은 평균하지 않는다. 문서 edition, operating condition, topology, tolerance 차이를 기록한다.
7. 전문을 열람하지 못한 유료 규격은 공개 scope/abstract 범위까지만 설명하고 clause-level compliance를 주장하지 않는다.
8. generic truth, candidate-part support, exact-target integration, measured result를 구분한다.
9. critical safety/rating/pinout claim은 단일 출처로 확정하지 않는다.
10. 모든 기록에 access date, reviewer, commit SHA를 남긴다.

## Claim review template
| Field | Entry |
|---|---|
| Claim ID / sentence | |
| Domain | |
| Source role (N/M/P/A/S) | |
| Issuer / exact title | |
| Document number / revision / edition / date | |
| Clause / page / table / figure / register / API | |
| URL / access date | |
| Claim supported / conditions | |
| Independent cross-check | |
| Conflict / limitation | |
| Applicability (generic/candidate/exact target/measured) | |
| Confidence (confirmed/conditional/TBD/contradicted) | |
| Reviewer / date / commit SHA | |

## 2026-11-28 — Chapter 13 source review
| Claim group | Primary source | Cross-check | Scope / limitation |
|---|---|---|---|
| Requirements traceability and V&V matrix | NASA Systems Engineering Handbook, Appendix D/E and V&V chapters | IEEE 1012-2024 public scope/abstract | NASA handbook is guidance; IEEE full normative text not accessed |
| System/software/hardware V&V lifecycle | IEEE 1012-2024 | NASA Systems Engineering Handbook | Public catalogue scope confirmed; no compliance claim |
| Safety-related software lifecycle | IEC 61508-3:2010 catalogue | IEC 61508-3:2026 FDIS/pre-release status page | 2026 FDIS is not final published edition; 2010 published edition retained |
| Drive functional safety scope | IEC 61800-5-2:2016+AMD1:2026 | IEC publication catalogue description | Scope only; no AEL certification/STO claim |
| PWM/ADC timing integration | TI SPRACN0F Rev. F | TI SPRAD12A Rev. A and MC SDK guide | C2000 examples; exact AEL target route remains TBD |
| CAN-FD bit timing and system design | CiA 601 series technical documents | ISO 11898-1:2024 scope plus Microchip controller reference manual | CiA technical report/guidance; controller manual implementation-specific |
| RS-485 termination/bias | TI SLLA272D Rev. D | TI SSZT656 and ISO15/ISO35 datasheet | Generic design guidance plus part-family example; no AEL transceiver selected |

## 2026-11-28 — Chapter 12 source correction
- Corrected the malformed CAN FD link in Chapter 12 to the CiA CAN-FD basic idea page.
- Added CiA 601 series, Microchip MCP25xxFD controller reference manual, and TI ISO15/ISO35 transceiver datasheet as complementary professional/implementation sources.
- Chapter 12 examples remain generic and educational. Exact AEL-002 transceiver/controller/bit timing/topology are TBD.
- Future review must check the exact ISO 11898-1 edition text and selected controller reference manual/errata before any implementation claim.

## Source URLs checked on 2026-11-28
- NASA handbook appendix: https://www.nasa.gov/reference/system-engineering-handbook-appendix/
- IEEE 1012-2024 catalogue: https://standards.ieee.org/ieee/1012/7324/
- IEC 61508-3:2010: https://webstore.iec.ch/en/publication/5517
- IEC 61508-3:2026 pre-release/FDIS status: https://webstore.iec.ch/en/publication/117298
- IEC 61800-5-2:2016+AMD1:2026: https://webstore.iec.ch/en/publication/117563
- TI SPRACN0F Rev. F: https://www.ti.com/lit/an/spracn0f/spracn0f.pdf
- TI SPRAD12A Rev. A: https://www.ti.com/lit/an/sprad12a/sprad12a.pdf
- TI MotorControl SDK guide: https://software-dl.ti.com/C2000/docs/software_guide/mcsdk.html


## 2026-11-28 — Chapter 14 source review

| Claim group | Primary source | Cross-check | Scope / limitation |
|---|---|---|---|
| Silicon MOSFET gate charge/Miller behavior | Infineon AN_2203_PL18_2204_004502 V1.0 (2022-04-20) | Infineon gate-driver parameter guide; onsemi AND9987/D | Infineon note explicitly covers silicon MOSFETs, not IGBT/WBG |
| GaN gate drive/layout | TI SLUAAM3 (2022-08); EPC AN003 | Infineon CoolGaN layout note; EPC eGaN drive paper | Device-family and topology specific; no AEL device chosen |
| Deadtime/Miller clamp | TI SLYA091 (2024-12) | Infineon gate-driver feature guide; onsemi AND9987/D | Application guidance; exact switch timing must use selected part data |
| DESAT/OCP/soft turn-off | ST STGAP4S DS13833 Rev.6 (2024-12) | onsemi AND9987/D; Infineon driver feature guide | STGAP4S is an example device, not an AEL selection |
| Bootstrap sizing | Infineon AN-1123 Rev.1.01 (2024-11-20) | ST AN5789 Rev.1 (2022-03); Infineon AN-978 | Device/controller specific sizing equations and refresh limits |
| Drive electrical/thermal/energy safety | IEC 61800-5-1:2022 corrected 2025-12 catalogue | IEC 61800-5-2:2016+AMD1:2026 catalogue | Public scope/catalogue checked; no full clause-level review or compliance claim |

Links checked on 2026-11-28:
- Infineon MOSFET gate-drive AN: https://www.infineon.com/assets/row/public/documents/24/42/infineon-gate-drive-for-power-mosfets-in-switchtin-applications-applicationnotes-en.pdf
- Infineon driver requirements: https://www.infineon.com/product-information/gate-driver-requirements-mosfet-igbt-sic-gan
- TI GaN layout SLUAAM3: https://www.ti.com/document-viewer/lit/html/SLUAAM3
- TI Miller clamp SLYA091: https://www.ti.com/document-viewer/lit/html/SLYA091
- ST STGAP4S DS13833: https://www.st.com/resource/en/datasheet/stgap4s.pdf
- Infineon bootstrap AN-1123: https://www.infineon.com/dgdl/Infineon-Bootstrap_Network_Analysis-ApplicationNotes-v01_00-EN.pdf
- ST bootstrap AN5789: https://www.st.com/resource/en/application_note/an5789-considerations-on-bootstrap-circuitry-for-gate-drivers-stmicroelectronics.pdf
- IEC 61800-5-1:2022: https://webstore.iec.ch/en/publication/62103
- IEC 61800-5-2:2016+AMD1:2026: https://webstore.iec.ch/en/publication/117563


## 2026-11-28 — Chapter 15 current sensing and analog front-end source review

| Claim group | Primary source (role / exact revision / location) | Independent cross-check | Conditions / limitations |
|---|---|---|---|
| Low-side, inline and DC-link sensing location; PWM-window dependence | Analog Devices, “Measurement Techniques for Industrial Motion Control” (technical article; motor-current measurement locations and topology section): https://www.analog.com/en/resources/technical-articles/measurement-techniques-for-industrial-motion-control.html | TI BOOSTXL-3PhGaNInv User Guide SLUUBP1A Rev. A (2018-04), pp. 2–3, Fig. 1–2 | ADI article is professional guidance, not a normative standard. TI guide is one EVM topology; no universal superiority claim. |
| Inline shunt PWM common-mode and amplifier response | TI INA240 datasheet, *INA240 –4-V to 80-V, Bidirectional, Ultra-Precise Current Sense Amplifier With Enhanced PWM Rejection*, SBOS662C Rev. C (2016-07, revised 2021-12), §§1, 7.5, 8.3.1; −4 V to 80 V common-mode range, 120 dB minimum/132 dB typical DC CMRR, 93 dB at 50 kHz, 20/50/100/200 V/V gains, ±25 µV maximum input offset, 0.20% maximum gain error, 400 kHz −3 dB bandwidth and output settling conditions: https://www.ti.com/lit/ds/symlink/ina240.pdf | TI BOOSTXL-3PhGaNInv User Guide SLUUBP1A Rev. A, pp. 2–3; ADI industrial motion-control article | INA240 claims are device-specific and test-condition dependent. PWM rejection does not mean zero recovery time. EVM guide reports about 2 µs settling in its own implementation; do not generalize. |
| Isolated shunt amplifier | TI AMC1302 datasheet SBAS812D Rev. D (2018-06, revised 2021-06), §§1, 6.9 and device description: https://www.ti.com/lit/ds/symlink/amc1302.pdf | TI “An Engineer’s Guide to Isolated Signal Chain Solutions” (2024-12), current-sensing/isolation sections: https://www.ti.com/lit/eb/slyy234/slyy234.pdf | AMC1302 is an example device: ±50 mV input, fixed gain 41, reinforced isolation and CMTI per stated conditions. Not an AEL selection; system creepage/clearance and certification remain separate. |
| Hall current sensing | TI TMCS1100 datasheet SBOS820C Rev. C (2019-09, revised 2025-06), §§1, 6.9; 1.8 mΩ conductor, 80 kHz bandwidth, offset/sensitivity and basic-isolation ratings: https://www.ti.com/lit/ds/symlink/tmcs1100.pdf | TI isolated signal-chain guide (2024-12), magnetic sensing comparison | Product-specific Hall performance only. 600 V lifetime working voltage and 3 kVrms basic isolation are not interchangeable terms; installation and applicable safety system rules still apply. |
| Shunt TCR, tolerance, inductance and power conditions | Bourns CSS2H-2512 series datasheet, Electrical Characteristics table (resistance/power, TCR, tolerance, inductance): https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf | TI “An Engineer’s Guide to Isolated Signal Chain Solutions” (2024-12), shunt/Kelvin discussion; TI SDAA115 (2025-11), low-ohmic shunt parallel layout: https://www.ti.com/lit/an/sdaa115/sdaa115.pdf | Bourns table distinguishes resistive-alloy TCR from TCR including copper terminals; power rating is stated at terminal temperature 70 °C. Pulse overload table is not a substitute for application pulse derating. PDF front matter did not expose a clear revision code in the parsed source; recorded as exact series document and access date. |
| Kelvin / force-sense layout | TI “An Engineer’s Guide to Isolated Signal Chain Solutions” (2024-12), shunt selection and Kelvin connection discussion, pp. 16–17: https://www.ti.com/lit/eb/slyy234/slyy234.pdf | TI SDAA115 (2025-11), layout practices for parallel low-ohmic shunts; Bourns CSS2H series datasheet | Generic layout guidance. Kelvin topology does not remove shunt element TCR, thermal gradient, or incorrect sense-node placement. |
| ADC S+H settling and source impedance | TI SPRACT6A Rev. A (2020-10, revised 2023-03), §§1–3, ADC input model and design steps; explicitly covers F28003x: https://www.ti.com/lit/an/spract6a/spract6a.pdf | TI, *Understanding and Using SAR ADC SPICE Micromodel*, SBAA531 (2021-11), §2.1 SAR sample-and-hold model: https://www.ti.com/lit/ab/sbaa531/sbaa531.pdf | SPRACT6A is an engineering method and example, not a substitute for exact target ADC model, data-sheet minimum acquisition time, or board measurement. |
| F28003x ADC trigger, acquisition, result timing | TI TMS320F28003x TRM SPRUIW9C (2021-10, revised 2024-03), §§16.3.1–16.3.5, pp. 1856–1858; SOC trigger, S+H, input model, channel selection: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI TMS320F28003x datasheet SPRSP61C Rev. C (2021-10, revised 2023-12), §6.13, Tables 6-18/6-19, p. 133: https://www.ti.com/lit/ds/symlink/tms320f280034.pdf | F280039C is only a candidate platform. Verify exact device, silicon revision, SYSCLK/ADCCLK, SOC arbitration and current datasheet before implementation. |
| C2000 CMPSS comparator and trip path | TI TMS320F28003x TRM SPRUIW9C, Chapter 18 §§18.2–18.6, pp. 2045–2053; comparator, reference DAC, filter, latch and delay: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI F28003x Driverlib CMPSS API guide: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/cmpss.html | Describes candidate MCU facilities, not a verified AEL signal route or safe trip response. Asynchronous path/filter/latch configuration and gate disable must be measured/reviewed. |
| F28003x ADC/CMPSS silicon advisories | TI TMS320F28003x Silicon Errata SPRZ496E Rev. E (2021-10, revised 2026-08), Table 1-2 p. 2; ADC DMA stale result pp. 12–13; CMPSS latch clear pp. 17–18; CMPSS/ADC/AGPIO interaction pp. 18–19: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf | TI F28003x datasheet SPRSP61C Rev. C and TRM SPRUIW9C Rev. C | Advisories shown for silicon revision 0. Confirm exact silicon revision and applicable workaround. In particular, DMA may read stale ADCRESULT under the documented conjunction of late interrupt, divider/timing, DMA trigger and immediate read; CMPSS latch clear can reassert while filter output remains active; shared ADC/CMPSS/AGPIO use can create a comparator glitch. |
| Drive safety scope | IEC 61800-5-1:2022 Edition 3.0, corrected version 2025-12, official catalogue scope: https://webstore.iec.ch/en/publication/62103 | IEC 61800-5-2:2016+AMD1:2026 CSV Edition 2.1, official catalogue scope: https://webstore.iec.ch/en/publication/117563 | Public catalogue/scope only; full normative text was not accessed clause-by-clause. No compliance, STO or certification claim. |

### Chapter 15 review notes
- Source roles: IEC catalogue = normative publication scope/status only; manufacturer datasheets/TRM/errata = primary device-specific evidence; ADI article and TI application notes/e-book = professional informative guidance.
- Claim groups above are cross-checked by source role rather than counting multiple pages that repeat the same source.
- The TI BOOSTXL-3PhGaNInv EVM guide and schematic are a useful concrete reference only: SLUUBP1A Rev. A pp. 2–4 describes three inline 5 mΩ shunts, INA240 gain 20 V/V, 1.65 V midpoint/3.3 V reference, and TLV3201 OCP at 12 A with 1 A hysteresis. The schematic SLURAY0A Rev. A shows phase-A R55=5 mΩ, C52=1.5 nF and INA240A1PW. These are EVM facts, not AEL-002 design selections.
- EVM guide's approximately 2 µs recovery statement is a stated EVM implementation observation, not a universal INA240 guaranteed settling time. INA240 datasheet SBOS662C §7.5 separately lists 9.6 µs (INA240A1) and 9.8 µs (INA240A4) output settling to 0.5% of final value. The EVM transient statement and datasheet step-settling metric have different stated test definitions; do not average or substitute them. The exact EVM transient waveform, output settling criterion and system sample aperture must be assessed separately.
- Actual AEL-002 shunt, amplifier, Hall/isolated sensor, ADC route, gain, bandwidth, current limits, calibration, threshold and board revision remain TBD.
- Chapter 15 Korean-first first revision: headings, learning objectives, topology table, fault matrix, AEL-002 status, test-record fields and references were localized. Added burden-voltage and insertion-loss explanation, current polarity convention, common-mode CMRR conversion caveat, shunt/ADC uncertainty approximation, low-side/1-shunt/DC-link observability constraints, ADC aperture timing and explicit fast-trip common-cause sensor caveat.
- INA240 datasheet values were checked against SBOS662C Rev. C §§1/7.5/8.3.1: −4 V to 80 V common-mode, DC CMRR 120 dB min/132 dB typical, 93 dB at 50 kHz, 20/50/100/200 V/V gain options, ±25 µV max offset, 0.20% max gain error, 2.5 ppm/°C max gain drift, 250 nV/°C max offset drift, 400 kHz −3 dB bandwidth, and 9.6/9.8 µs output settling to 0.5% final value for A1/A4. EVM guide's ~2 µs transient recovery statement is kept distinct; differing metrics are not averaged.
- ADC settling examples and formula were checked against TI SPRACT6A and the exact SBAA531 title *Understanding and Using SAR ADC SPICE Micromodel*. Neither informative source replaces the exact target ADC model/TRM/datasheet.
- Calculation examples in Chapter 15 were independently recomputed for dimensions and arithmetic. No target build, SPICE simulation, bench measurement, HIL, CMTI test or OCP response-time test was performed.
- Review date: 2026-11-29. Chapter 15 content revision commit: `51bb949f62a9ebf8aa6b9228db0ae1a478b83c33` (Push CI #644 / run `46239491128` and PR CI #645 / run `46239494593` succeeded on that exact SHA; 40 Python contract tests passed). Subsequent audit/queue/project-state metadata commits are validated separately against their own final SHA.


## 2026-11-28 — Chapter 16 PMSM FOC current-loop design and tuning source review

| Claim group | Primary source (role / exact revision / location) | Independent cross-check | Conditions / limitations |
|---|---|---|---|
| PMSM rotor d/q voltage/flux equations and decoupling signs | imperix TN111, *Field oriented control of permanent magnet synchronous machine (PMSM)*, posted 2021-03-23; online equations (1)–(5), “General principles”, “Plant model”, “Field oriented control implementation”: https://imperix.com/doc/implementation/field-oriented-control-of-pmsm | imperix TN106, *Vector current control*, updated 2023-01-19, equations (1)–(5), d/q coupling and decoupling implementation: https://imperix.com/doc/implementation/vector-current-control | TN111's displayed model begins with isotropic PMSM framing, while this lesson retains salient (L_d,L_q) terms from the general d/q flux equations. Both are informative technical notes, not normative requirements. Sign convention must match Chapter 08. |
| Decoupled RL plant and magnitude-optimum initial PI gains | imperix TN111, equations (4)–(7), “Plant model” and “Field oriented control implementation”; TN106 equations (4)–(5) / “Tuning and performance evaluation” | MathWorks Simscape Electrical R2026b, *PMSM Current Controller*, equations in “Equations” section: https://www.mathworks.com/help/simscape-electrical/ref/pmsmcurrentcontroller.html | Magnitude-optimum / pole-zero cancellation relies on a first-order plant approximation and explicit delay model. The lesson's (K_p=L/(2T_d)), (K_i=R/(2T_d)) is a parallel-PI form; gain values are not interchangeable with a PI represented as (K_p(1+K_i/s)). Real loop margins need full discrete plant and measured delay. |
| Forward Euler, Backward Euler and Tustin PI discretization | imperix TN105, *Discrete PI controller implementation*, posted 2023-05-04, updated 2025-06-15; equations (1)–(6), “Digital implementation”: https://imperix.com/doc/implementation/pi-controller | MathWorks R2026b PMSM Current Controller, backward-Euler equation and stated discretization rationale | Imperix TN105 summarizes all three methods and derives forward Euler; MathWorks describes one block's backward-Euler implementation. Stability depends on plant, sample time, delay, controller realization and saturation; no discretization is universally best. |
| PI magnitude-optimum derivation and anti-windup | imperix TN105, equations (7)–(12), “PI controller tuning strategies” and “Integrator wind-up and anti-windup methods” | MathWorks R2026b, “Voltage Saturation” and “Integral Anti-Windup”, lines/equations in online reference | Imperix approximates exponential delay by first-order (1/(1+sT_d)) in its MO derivation. Lesson separately gives a pure-delay phase calculation and labels it idealized. MathWorks implementation includes voltage vector saturation, axis priority and back-calculation. Exact signal and anti-windup state conventions must be matched. |
| d/q cross-coupling compensation and implementation signs | imperix TN106, equations (1)–(5) and C/C++ implementation example, where d-axis includes (-omega L i_q) and q-axis includes (+omega L i_d): https://imperix.com/doc/implementation/vector-current-control | imperix TN111 equations (1)–(5); MathWorks R2026b PMSM Current Controller feed-forward inputs | TN106 is grid-tied RL inverter example, so its coupling structure is analogous but not a PMSM PM back-EMF model. TN111 supplies the PM flux term. This lesson re-derives the signs from PMSM equations rather than copying code. |
| Voltage vector limit and d/q axis priority | MathWorks Simscape Electrical R2026b, *PMSM Current Controller*, “Voltage Saturation”, equations/definitions for (V_{ph,max}), vector magnitude and axis-priority limiter: https://www.mathworks.com/help/simscape-electrical/ref/pmsmcurrentcontroller.html | imperix TN111, current controller implementation, DC-bus-dependent saturation; imperix RFOC note's “Dynamic saturation” section gives (V_{dc}/sqrt3) circle in its own convention | (V_{dc}/sqrt3) is ideal linear SVPWM phase-neutral peak limit under the stated amplitude-invariant convention. Actual AEL modulation, scaling, deadtime, minimum pulse, device drop and reserve are unverified. RFOC example is an induction-machine control note; only the inverter voltage geometry is reused. |
| End-to-end sample-to-actuation delay and PWM update | imperix PN142, *Discrete control delay identification*, posted 2021-03-29, updated 2026-05-01; “Definitions of the various delays”, “Control delay”, “Modulator delay”, single-/double-rate examples: https://imperix.com/doc/help/discrete-control-delay | Lan, Yang & Shang, Energies 2025, 18(16), 4306, §3.1, Eq. (6), and §3.2, Eqs. (7)–(12): https://www.mdpi.com/1996-1073/18/16/4306 | PN142 is controller-architecture-specific but provides reusable delay decomposition. MDPI article uses a different PI gain parameterization and a ZOH half-period approximation; its experimental motor/controller values are not AEL settings. Avoid double-counting overlapped timing stages. |
| Parameter identification uncertainty and frequency-response verification | Lan, Yang & Shang, “Design of a High-Performance Current Controller for PMSM via Multi-Frequency Sweep Adjustment”, Energies 2025, 18(16), 4306, DOI 10.3390/en18164306; §§1, 2.3, 3.1–3.2, Eqs. (4), (6)–(12) | imperix TN111/TN105 delay-aware tuning and parameter assumptions | Peer-reviewed open-access paper reports its own experimental system and proposed sweep method. It supports checking Rs/Ld/Lq and delay mismatch, not a universal identification procedure or AEL-002 parameter values. |
| C2000 implementation scope and fast current loop | TI, *C2000 Motor Control Software Guide*, online v1.5; “Sensored FOC solutions” and Table 3: https://software-dl.ti.com/C2000/docs/software_guide/mcsdk.html | TI C2000Ware MotorControl SDK product/release page, SDK 6.00.00.00 released 2026-03-31: https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK | SDK guide documents examples including low-side/in-line sensing, sigma-delta and FCL. It does not verify a specific AEL-002 F280039C board route, SDK installation, build or runtime. |
| Drive electrical/thermal/energy safety scope | IEC 61800-5-1:2022 Edition 3.0, corrected version 2025-12, official catalogue scope: https://webstore.iec.ch/en/publication/62103 | AEL-002 Chapter 00/13 safety and V&V process; applicable device datasheets and system hazard analysis | Public catalogue describes scope only. It does not define current-loop PI tuning equations and this lesson makes no clause-level compliance claim. |
| Drive functional safety scope | IEC 61800-5-2:2016+AMD1:2026 CSV Edition 2.1, published 2026-10-30, official catalogue scope: https://webstore.iec.ch/en/publication/117563 | Chapter 13 evidence boundary and Chapter 14 independent inhibit architecture | Public catalogue scope only; no full normative clause review, STO implementation, SIL/PL claim or certification. |

### Chapter 16 review notes
- Source roles are deliberately separated: IEC = normative publication scope; TI/MathWorks = vendor primary software documentation; imperix = professional technical/application notes; Energies article = peer-reviewed research. Repeated pages from one source are not counted as independent corroboration.
- The lesson's PMSM equations use the Chapter 08 d/q sign convention and preserve (L_d
e L_q). Decoupling terms were algebraically substituted back into the plant equations to verify signs.
- Parallel PI convention is (C(s)=K_p+K_i/s). The MDPI article writes its controller as (K_p(1+K_i/s)); its (K_i) is a ratio/time parameter and cannot be numerically copied into the lesson's parallel-PI (K_i).
- Imperix TN105 uses a first-order approximation for delay in its MO derivation; PN142 details actual sample/compute/PWM timing by update mode. The lesson's 61.35° idealized estimate assumes a pure-delay approximation and exact pole-zero cancellation; it is not a measured or guaranteed phase margin.
- MathWorks R2026b documents backward Euler, d/q feed-forward, vector saturation, axis priority and back-calculation; these are reference block semantics, not an AEL-002 implementation decision.
- Ideal SVPWM circle (V_{dc}/\sqrt3) is stated for amplitude-invariant d/q phase-neutral peak convention. The actual modulation, bus sensing, reserve and hardware voltage loss are not established.
- The 2025 Energies paper uses an experimental PMSM system and its own parameter-identification/sweep approach; only the general need to characterize parameter and delay mismatch is transferred.
- IEC public catalogues were inspected for scope/status only; no paid normative full text or clause-level compliance audit was performed.
- Independent arithmetic checks on the lesson examples: (K_{p,d}=5.3333), (K_{p,q}=6.6667), (K_i=2333.33), (f_c=1061.03\,Hz), idealized delay-only PM (61.35°), Tustin d-axis (b_0=5.3917,b_1=-5.2750), vector limit (24.942\,V), scaled vector ((16.686,18.540)\,V), back-calculation residual increments ((-0.0329,-0.0365)\,V), flux error residual (2.10\,V).
- No target build, control-loop simulation, Bode measurement, motor identification, SIL/HIL, hardware timing capture or physical motor test was performed.
- Actual AEL-002 motor, (R_s,L_d,L_q,\psi_f), current limits, DC bus range, modulation, (T_s,T_d), ADC/PWM route, PI gains, bandwidth, phase margin target and MCU/SDK remain TBD.
- Review date: 2026-11-28. Final commit SHA and CI run IDs to be appended after final verification.


## 2026-11-29 — Chapter 17 speed/position outer loops and motion-reference architecture source review

| Claim group | Primary source (role / exact revision / location) | Independent cross-check | Conditions / limitations |
|---|---|---|---|
| Rotational mechanical plant, inertia, viscous friction and disturbance torque | MIT OpenCourseWare, 2.003 *Modeling Dynamics and Control I*, David Trumper, problem archive last updated 2005-04-19, Problem 16.19 “Servo Position Control”, p.174: https://ocw.mit.edu/courses/2-003-modeling-dynamics-and-control-i-spring-2005/12904eb02b9e301f891c12c7b26226be_archive.pdf | Tarczewski et al., “PMSM Servo-Drive Fed by SiC MOSFETs Based VSI”, *Power Electronics and Drives* 3(38), No.1 (2018), DOI 10.2478/pead-2018-0001, §1 and cascade-control study: https://www.ped.pwr.edu.pl/pdf-84812-31796?filename=PMSM-Servo-Drive-Fed-by-S.pdf | MIT source is an educational problem model, not a complete friction/gear model. Tarczewski paper studies its own experimental PMSM drive. AEL model must add reflected load inertia, nonlinear friction, compliance, backlash and application disturbances from measured/identified data. |
| Cascaded position–speed–current signal path and mode bypass | ABB Motion Control, AN00250 Rev A (EN), *Tuning drives for servo motors using Mint Workbench*, §2.3, pp.16–17: https://library.e.abb.com/public/602766e4554145b787c520cc42158f63/AN00250-Tuning_drives_for_servo_motors_using_Mint_Workbench_Rev_A_EN.pdf | TI TIDM-02007 Design Guide TIDUEW0 (November 2019), §2.4.1 “FOC and Position Loop in Servo Drives”, pp.5–6: https://www.ti.com/lit/ug/tiduew0/tiduew0.pdf | ABB describes MicroFlex e190/MotiFlex e180 configuration; TI reference design targets F2837x/F28004x. Both are architecture examples, not AEL-002 implementation or MCU evidence. |
| Inner/outer bandwidth separation and loop sampling | TI TIDM-02007 TIDUEW0 (November 2019), §2.4.1, pp.5–6, states current-loop bandwidth is typically more than three times the outer loops; ABB AN00250 Rev A, §2.3, pp.16–17 and §3.5, pp.25–27, describes separate loop rates and load/encoder/compliance-dependent tuning: https://www.ti.com/lit/ug/tiduew0/tiduew0.pdf ; https://library.e.abb.com/public/602766e4554145b787c520cc42158f63/AN00250-Tuning_drives_for_servo_motors_using_Mint_Workbench_Rev_A_EN.pdf | Tarczewski et al. (2018), §1, DOI 10.2478/pead-2018-0001 | Bandwidth ratios and sample rates are product/control-architecture-specific. The lesson's 3–5× is only an initial analysis heuristic; measured discrete loop response, phase margin, sensor filtering, delay, resonance and task WCET determine actual limits. ABB's published 4/4/16 kHz sample rates are ABB defaults only and must not be copied to AEL. |
| Speed PI mechanical plant and controller architecture | MIT OCW Problem 16.19 (p.174) gives the inertia/friction/disturbance plant; TI TIDM-02007 §2.4.1 provides the outer speed PI to Iq reference path and inner current control: https://ocw.mit.edu/courses/2-003-modeling-dynamics-and-control-i-spring-2005/12904eb02b9e301f891c12c7b26226be_archive.pdf ; https://www.ti.com/lit/ug/tiduew0/tiduew0.pdf | ABB AN00250 Rev A §2.3 and §3.5; Tarczewski et al. (2018), §1 | The lesson's PI gain formulas are derived by coefficient matching for an ideal torque actuator and linear J/B plant. They are not a vendor tuning recipe, measured AEL gains or stability guarantee. Torque-constant current convention must match Chapter 08 Park scaling and motor datasheet. |
| Cascade PI, parameter uncertainty and anti-windup relevance | Tarczewski et al., *PMSM Servo-Drive Fed by SiC MOSFETs Based VSI*, *Power Electronics and Drives* 3(38), No.1 (2018), DOI 10.2478/pead-2018-0001, §1 and experimental cascade/state-feedback comparison: https://www.ped.pwr.edu.pl/pdf-84812-31796?filename=PMSM-Servo-Drive-Fed-by-S.pdf | ABB AN00250 Rev A §3.5 (inner-to-outer tuning sequence and load-dependent bandwidth); TI TIDM-02007 §2.4.1 | Article supports cascade PI as a common structure and notes inertia/nonlinear-friction/load-disturbance robustness issues; it does not establish the exact back-calculation law in this lesson. Anti-windup equations are explicitly derived in the lesson and must be tested with the full feed-forward-inclusive limiter residual. |
| Jerk-limited S-curve generation and real-time interpolation | Chuang, Yeh & Yeh, “Develop Real-Time Robot Control Architecture Using Robot Operating System and EtherCAT”, *Actuators* 2021, 10(7), 141, published 2021-06-24, §2, Eqs. (1)–(2), Fig.1: https://www.mdpi.com/2076-0825/10/7/141 | van der Kruk, “Should We Forget the Jerk in Trajectory Generation?”, *Vibration* 2026, 9(1), 1, published online 2025-12-20, DOI 10.3390/vibration9010001, §§2–5: https://www.mdpi.com/2571-631x/9/1/1 | Chuang et al. present a seven-segment S-curve and integer-cycle interpolation for their robot/ROS/EtherCAT architecture. van der Kruk questions whether jerk must always be limited in the trajectory, showing controller bandwidth shaping can be an alternative in a modeled application. Thus jerk limiting is a design trade-off, not a universal requirement or guaranteed vibration cure. |
| Regenerative energy, bus capacitor rise and braking resistor | Kollmorgen, *KC1 User Guide*, Part No. 903-400006-00, Edition January 2013, Revision B, Firmware 1.8, §12.11.1 “Drive Regeneration”, p.108: https://www.kollmorgen.com/sites/default/files/public_downloads/KC1%20User%20Guide%20EN%20%28REV%20B%29.pdf | AEL Academy Chapter 07 DC-link energy model; AEL-002 project requirements intake and Chapter 06 kinetic-energy model | Kollmorgen text is specific to KC1 variants and its own regeneration circuit. It corroborates the physical bus-energy path only; it does not provide AEL bus thresholds, capacitor sizing, resistor value, supply sink capability or stop category. |
| Motion command state and mode-transition semantics | PLCopen state-machine implementation reference, Kollmorgen KAS 4.02 documentation, “PLCopen State Machine”: https://webhelp.kollmorgen.com/kas4.02/content/3.UnderstandKAS/PLCopen%20state%20machine.htm | Intel Open Edge Platform RTmotion documentation, MC_SetControllerMode and motion FB behavior: https://docs.openedgeplatform.intel.com/2025.2/edge-ai-libraries/plcopen-motion-control/rt-motion/rt-motion.html ; ABB AN00250 Rev A §2.3 | These are implementation/documentation examples of axis state, command sequencing, stop/error states and mode switching. They are not a substitute for the licensed PLCopen normative specification, AEL system safety analysis, or the AEL firmware state contract. |

### Chapter 17 review notes
- Source roles are separated: MIT OCW = educational mechanical/control model; TI/ABB/Kollmorgen = manufacturer primary implementation guides for their own products; Tarczewski et al. and Chuang et al. = peer-reviewed research; van der Kruk = recent peer-reviewed review/comparison; PLCopen-related manuals = implementation examples, not automatically AEL normative requirements.
- The lesson derives \(J\dot\omega=T_e-T_L-B\omega-T_c\operatorname{sgn}(\omega)\), speed/position transfer functions, and the speed PI characteristic polynomial independently. \(K_p=(2\zeta\omega_nJ-B)/K_t\), \(K_i=J\omega_n^2/K_t\) assumes an ideal inner torque actuator, linear J/B plant, no delay, no saturation and known Kt. It is a starting model only.
- PMSM \(K_t\) depends on Park/current normalization and phase/peak/RMS current definition. Chapter 08 convention and exact motor data-sheet convention must match. SPMSM \(i_d\approx0\) simplification does not cover all IPMSM/MTPA/field-weakening operating points.
- Position P plus speed PI is used as the baseline to avoid unnecessary nested integrators. If position I/D is later required, anti-windup, noise, filter delay and state transfer must be separately designed.
- TI's “more than 3×” bandwidth guidance and ABB's sample rates/bandwidth examples are product-specific references. The lesson's 3–5× neighboring-loop separation is a heuristic for initial analysis only, not a universal stability criterion. Actual current/speed/position periods, WCET, jitter and bandwidth remain TBD.
- The discrete \(q,v,a,j\) integrator is pedagogical, not a complete time-optimal S-curve planner. A production planner must solve terminal position/velocity, initial state, reversal, short moves, blending and all simultaneous constraints. Chuang et al. show a seven-segment approach; van der Kruk (2026) notes controller bandwidth shaping can sometimes be preferable to explicit trajectory jerk limiting.
- Anti-windup residual must use the complete feed-forward-inclusive torque request and the final applied torque after the relevant limiter. If multiple limiters exist, limiter ordering and residual tap point must be specified. No AEL limiter implementation exists yet.
- Regeneration calculation compares \(\frac12J(\omega_1^2-\omega_2^2)\) with capacitor headroom \(\frac12C(V_1^2-V_0^2)\). Real energy path also depends on losses, source sink capability, other axes, brake chopper/resistor, duty and thermal limits. KC1 values and behavior are not AEL selections.
- Independent arithmetic spot-checks: Example A required torque 1.15 N·m, current 14.375 A, 10-A-limited acceleration 60 rad/s²; Example B \(K_p=4.97655\) N·m/(rad/s), \(K_i=394.784\) N·m/rad, current-output gains 82.9425 A/(rad/s) and 6579.736 A/rad; Example C position gain 18.8496 s⁻¹, bandwidth ratio 6.6667, initial speed request 3.7699 rad/s; Example D \(t_j=0.1\) s, \(\Delta\omega=30\) rad/s, acceleration-segment displacement 6 rad; Example E kinetic energy 98.696 J, capacitor headroom 0.6732 J, ratio 0.682%; Example F back-calculation rate -20 N·m/s and 1-ms state change -0.020 N·m.
- No target firmware build, numerical simulation, Bode/SFRA measurement, parameter identification, host executable tests, SIL, HIL, timing capture or physical motor test was performed in this chapter task. The formulas and example arithmetic were independently recomputed; that is not simulation or hardware evidence.
- Actual AEL-002 \(J_m,J_L,N,B,T_c,T_L,K_t\), motor/drive current and torque envelopes, speed/position/encoder limits, \(T_i,T_v,T_p\), WCET/jitter, loop bandwidths, thermal duty, bus limits, supply sink capability, regen path and motion profile remain TBD.
- Review date: 2026-11-29. Final commit SHA and exact push/PR CI run IDs are recorded in PR #3 after verification.


## Chapter 18 — motor/load parameter identification and commissioning (reviewed 2026-11-29)

| Claim | Primary/technical source 1 | Independent cross-check | Scope and limitation |
|---|---|---|---|
| PMSM offline/online parameter identification, parameter drift and rank deficiency | Wang et al., “Overview of Online Parameter Identification of Permanent Magnet Synchronous Machines Under Sensorless Control,” *IEEE Access*, vol.14, pp.11582–11606, published 2026-01-19, DOI 10.1109/ACCESS.2026.3655929: https://ieeexplore.ieee.org/document/11358914 | Wang et al., “Recent Development of Online Parameter Estimation of PMSMs,” *Energies* 19(14), 3368, 2026-07-16, DOI 10.3390/en19143368: https://www.mdpi.com/1996-1073/19/14/3368 ; impedance method, *IEEE Transactions on Power Electronics* 36(1), 727–738 (2021), DOI 10.1109/TPEL.2020.3000896: https://ieeexplore.ieee.org/document/9112331 | Reviews and research experiments describe different estimators and assumptions. Rank deficiency/parameter dependence is corroborated; no single method is universally best and no AEL parameter is inferred. |
| Mechanical inertia/friction identification | IEEE Access review above discusses J and viscous/Coulomb friction estimation and its dependence on torque/speed measurement | ABB AN00300 Rev A, “Tuning an E530 Servo Drive via Servo Composer Software,” §3.1: https://library.e.abb.com/public/6445750cd9c642d59fb02b73a547b4ea/AN00300-Tuning_a_E530_Servo_Drive_via_the_Servo_Composer_Software_Rev_A_EN.pdf ; Mitsubishi Electric, AC Servo School Text, real-time auto-tuning section: https://dl.mitsubishielectric.com/dl/fa/document/manual/school_text/sh030146/sh030146a.pdf | Vendor methods are tied to their own drive, load profile and limits. They corroborate acceleration/current/speed-based estimation, not AEL tuning parameters or safe motion limits. |
| Quadrature encoder scaling | NI, “Hardware Encoder Measurements: How-To Guide,” X1/X2/X4 decoding sections: https://knowledge.ni.com/KnowledgeArticleDetails?id=kA03q000000x1riCAA | US Digital, “Resolution, Accuracy, and Precision of Encoders”: https://www.usdigital.com/support/resources/reference/technical-docs/white-papers/resolution-accuracy-and-precision-of-encoders/ | Both distinguish waveform cycles from multiplied counts. Manufacturer naming still varies; confirm the exact encoder datasheet and counter configuration. |
| Measurement uncertainty and propagation | NIST TN 1297, Appendix A, Law of Propagation of Uncertainty: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; §5 Combined Standard Uncertainty: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty | ISO/IEC Guide 98-3:2008 (GUM), confirmed current in 2023: https://www.iso.org/standard/50461.html ; NIST Measurement Uncertainty overview: https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty | RSS propagation requires justified independence; covariance and systematic effects must be retained. This is metrology guidance, not a substitute for a sample-specific uncertainty budget. |
| CRC, flash persistence and power-failure recovery | ST AN4894 Rev 12, July 2026, “How to use EEPROM emulation on STM32 MCUs”: https://www.st.com/content/st_com/en/technical-documents/an4894-how-to-use-eeprom-emulation-on-stm32-mcus-stmicroelectronics.html | RFC 3385, “iSCSI CRC/Checksum Considerations,” CRC error-detection properties and undetected-error limitations: https://www.rfc-editor.org/rfc/rfc3385 | ST implementation applies only to supported STM32 families/configurations; RFC describes code properties, not a firmware storage protocol. CRC detects accidental corruption but does not authenticate parameter origin. |

### Chapter 18 claim review notes
- The two 2026 PMSM reviews and the 2021 impedance-identification paper independently support offline/online methods, operating-condition dependence and identifiability challenges. The lesson therefore uses staged identification, excitation diversity, residual/conditioning checks and uncertainty rather than asserting simultaneous estimation is always observable.
- IEEE/academic review findings are not manufacturer approval. ABB/Mitsubishi auto-tuning guides are implementation examples for their named products only; no vendor torque, speed, acceleration, inertia ratio or gain value is transferred to AEL-002.
- NI and US Digital agree on quadrature edge multiplication, but the native PPR/CPR nomenclature is manufacturer-dependent. Store native cycles and decoder multiplier separately.
- NIST TN 1297 and ISO GUM agree on uncertainty propagation and combined standard uncertainty; covariance terms matter. The worked \(K_t\) example assumes independent standard uncertainties explicitly.
- ST AN4894 documents CRC, multi-page EEPROM emulation, wear leveling and recovery for supported MCU families. RFC 3385 explains CRC's error-detection scope; CRC is not authentication and does not prove engineering correctness.
- All numerical examples in Chapter 18 are synthetic. No physical parameter identification, target firmware test, SIL execution, HIL, timing measurement or hardware commissioning is claimed. The host test file is submitted to the existing CI; its result is pending until the exact candidate SHA run completes.


## 2026-11-29 — Chapter 19 parameter-store source review

| Claim group | Primary source | Cross-check | Scope / limitation |
|---|---|---|---|
| Power-fail-safe flash EEPROM emulation uses multiple pages, page management and wear levelling | ST AN4894 Rev. 12 (2026-07), official application note | Device-family page/program tables and power-failure/reset sections | STM32 family-specific algorithm; not copied as an AEL C2000 implementation |
| F28003x flash ECC, cache/prefetch and bank/pump controls | TI F28003x Driverlib FLASH API guide | TI C2000Ware Flash software guide and Flash API description | API-level evidence only; exact order code, TRM, errata and SDK release remain TBD |
| C2000 flash erase/program/verify and ECC support | TI C2000Ware Flash guide | TI SPRADE8B Rev. B (2025-08) EEPROM ping-pong example | Reference architecture only; no exact target flash map selected |
| CRC-32C check vector | RFC 3385 | Independent implementation known-answer test in host C suite | CRC is accidental-error detection, not authentication |

Accessed 2026-11-29:
- ST AN4894 Rev. 12: https://www.st.com/content/st_com/en/technical-documents/an4894-how-to-use-eeprom-emulation-on-stm32-mcus-stmicroelectronics.html
- TI F28003x FLASH API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/flash.html
- TI C2000Ware Flash guide: https://software-dl.ti.com/C2000/docs/software_guide/c2000ware/flash.html
- TI SPRADE8B Rev. B: https://www.ti.com/lit/an/sprade8b/sprade8b.pdf
- RFC 3385: https://www.rfc-editor.org/rfc/rfc3385

Design disposition: use a target-independent two-slot snapshot core and require a target adapter to honor native program alignment, ECC phrase rules, erase units, bank stalls and watchdog constraints. Do not transfer STM32 page geometry to C2000 or vice versa. Source review is family-level, not exact-target sign-off.

## 2026-11-29 — Chapter 19 payload codec and provenance review

| Claim | Primary source | Cross-check | Applicability / boundary |
|---|---|---|---|
| Canonical byte serialization defines width, byte order and signed representation independently of compiler ABI | AEL-002 payload v1 schema and explicit C encoder/decoder | CI byte-level golden assertions and signed INT32_MIN/INT32_MAX round-trip | Project wire-format contract. No C struct is serialized. |
| F28003x Flash requires device-aware handling of ECC, banks, wait states, cache/prefetch and pump | TI F28003x Driverlib FLASH API guide, live online reference accessed 2026-11-29 | TI C2000Ware Flash Software Guide describes device-specific Flash API erase/program/verify and ECC | Family-level only. Exact order code, TRM, errata, API revision and memory map remain required. |
| STM32 EEPROM emulation depends on family-specific Flash page/program geometry and power-failure handling | ST AN4894 Rev. 12, July 2026 | AN4894 embedded-application aspects discuss reset interruption and PVD/hold-up behavior | Covers STM32G0/G4 among other series; no STM32 geometry is transferred to C2000. |
| CRC-32C is an error-detection digest, not authenticity | IETF RFC 3720 §12.1 and Appendix B: CRC32C polynomial and vectors | RFC 3385 analyzes CRC selection and error-detection properties | RFCs describe iSCSI digests, not this AEL storage envelope. CI now checks RFC 3720's 32 zero-byte vector. |
| Provenance categories require distinct evidence | AEL-002 release policy and Python provenance validator | Negative tests reject grade substitution and exact-value/hash mismatch | Project evidence policy; no actual AEL-002 parameter is populated. |

Official references accessed 2026-11-29:
- ST AN4894 Rev. 12 (July 2026): https://www.st.com/content/st_com/en/technical-documents/an4894-how-to-use-eeprom-emulation-on-stm32-mcus-stmicroelectronics.html
- TI F28003x FLASH API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/flash.html
- TI C2000Ware Flash guide: https://software-dl.ti.com/C2000/docs/software_guide/c2000ware/flash.html
- RFC 3720: https://www.rfc-editor.org/rfc/rfc3720
- RFC 3385: https://www.rfc-editor.org/rfc/rfc3385

SHA-256 in the provenance manifest binds the sidecar to exact payload bytes and prevents accidental mix-up; it is not a signature. Authentication, signer identity, key storage/rotation, service authorization and anti-rollback policy remain a separate security design gate.

## 2026-11-29 — Chapter 11 embedded C source-scope review

| Claim group | Chapter reference | Evidence role | Applicability / limitation |
|---|---|---|---|
| Signed integer overflow, conversion and unsigned wrap | SEI CERT C INT32-C, INT02-C, INT30-C, INT31-C | Secure-coding guidance for C integer semantics | Supports general coding rules; does not replace the selected compiler's C standard conformance documentation or target-specific tests. |
| C atomic memory-order concepts | cppreference C atomic memory order: https://en.cppreference.com/w/c/atomic/memory_order | Secondary language-reference explanation | Conceptual reference only. It does not prove that a particular MCU/compiler atomic type is lock-free or safe in an ISR. |
| C2000 compiler, assembler and linker toolchain | Texas Instruments C2000 Code Generation Tools: https://www.ti.com/tool/C2000-CGT | Manufacturer toolchain landing page | Tool-family discovery only. No AEL-002 compiler release, ABI, startup, linker command file or SDK has been selected or approved. |
| Safety-related C coding guidance | MISRA official site: https://www.misra.org.uk/ | Coding-guideline publisher | No MISRA edition, compliance claim, checker, deviation process or project adoption is asserted. |

Chapter 11 keeps C language semantics separate from MCU implementation behavior. In particular, C11 atomics do not establish DMA cache coherency or bus ordering; volatile does not provide atomicity; and a host compiler pass does not establish target ABI, ISR timing or peripheral behavior. Exact MCU, compiler, ABI, SDK, startup, linker map, memory regions and lock-free atomic support remain **TBD**. The cited chapter sources are conceptual guidance, not target sign-off.


## 2026-11-29 — Chapter 14 technical and language follow-up

| Claim group | Source checked | Evidence role | Scope / limitation |
|---|---|---|---|
| MOSFET/IGBT gate-charge intervals, Miller plateau and gate-drive loss | Texas Instruments, *Fundamentals of MOSFET and IGBT Gate Driver Circuits (Replaces SLUP169)*, SLUA618A Rev. A, March 2017, revised October 2018: https://www.ti.com/lit/ml/slua618a/slua618a.pdf | Manufacturer application report; primary design explanation for the covered circuits | Report scope and test assumptions govern. Do not extrapolate its silicon MOSFET/IGBT examples into GaN device ratings or AEL-002 values. |
| Device-dependent gate-driver selection | Infineon, *Gate Driver Requirements for MOSFETs, IGBTs, SiC MOSFETs and GaN HEMTs*: https://www.infineon.com/product-information/gate-driver-requirements-mosfet-igbt-sic-gan | Manufacturer product-family guidance | Useful checklist for gate bias, threshold, charge, source/sink, timing, CMTI and protection; not a substitute for exact switch and driver datasheets. |
| DESAT, OCP, Miller clamp, TLTO and soft shutdown | Infineon, *Gate Driver Features: DESAT, Miller Clamp, UVLO*: https://www.infineon.com/product-information/gate-driver-features-explained | Manufacturer feature explanation | Feature availability and threshold behavior are family/part-specific. No such part is selected for AEL-002. |
| Gate-driver timing and parameter groups | Infineon, *Gate Driver Parameters Explained*: https://www.infineon.com/product-information/gate-driver-parameters-explained | Manufacturer selection guidance | Use exact datasheet conditions and tolerance; does not establish actual AEL-002 timing. |

Chapter 14's first Korean-first technical pass translated explanatory prose, comparison/requirement/verification tables, exercise framing, protection sequence and source applicability notes. Equations, units, numeric examples, variable names, GD-01…GD-15 test identifiers, standard identifiers, official document titles and URLs were retained. A second technical pass clarified: (1) Miller current uses an effective voltage-dependent capacitance rather than treating a single small-signal C RSS value as constant; (2) the simple Miller-current resistance expression is a turn-on approximation and turn-off sink calculation is separate; (3) deadtime skew must not double-count delays already included in path timing; (4) bootstrap charge includes an explicit additional-charge term; (5) IGBT average current is defined over its conduction interval and MOSFET RMS current likewise states its interval; (6) the example device-loss sum excludes diode/reverse-conduction, Coss, recovery, gate-drive and interconnect losses; and (7) the gate-drive power shortcut assumes unipolar 0-V off bias unless both rails are separately accounted for.

The Chapter 14 GD verification matrix distinguishes document/model work from any future instrumented test. Double-pulse, gate waveform capture, power-stage fault injection and temperature correlation remain unauthorized under NO STACK / NO POWER. All AEL-002 switch/driver order codes, gate voltages, Qg, Rg, deadtime, OCP/DESAT/UVLO settings, thermal path and measured values remain TBD / NOT MEASURED. No part-selection, standards compliance or physical-test claim is made.


## 2026-11-29 — Chapter 12 communications and diagnostics technical/source review

**검토 범위:** UART 8-N-1 전송 시간, RS-485 2-wire half-duplex/DE·TC·종단·fail-safe bias, Classical CAN/CAN FD arbitration·bit timing·termination·CRC·error confinement, application framing/serialization/freshness, command authorization/state policy 및 COM-01~COM-26 시험 계약.

| 주장 | 교차 확인 근거 | 적용 범위와 제한 |
|---|---|---|
| RS-485 버스 종단·유휴 바이어스 | TI, *The RS-485 Design Guide* (SLLA272D Rev. D): https://www.ti.com/lit/an/slla272d/slla272d.pdf | 케이블 임피던스, driver/receiver load, failsafe noise margin과 stub를 네트워크 단위로 계산한다. 120 Ω 예제와 특정 bias 저항은 AEL-002 부품 선정값이 아니다. |
| RS-485 fail-safe threshold 및 noise margin | TI, *What Is Fail-safe Biasing, and How Do You Design for It?*: https://www.ti.com/document-viewer/lit/html/SSZT656 | open/short/idle 상태와 receiver threshold를 설명한다. 장의 680 Ω 교육 예제는 약 211 mV 명목값으로, ±200 mV 판정 경계 대비 약 11 mV 여유뿐이므로 설계 승인값이 될 수 없다. |
| CAN high-speed physical layer와 종단 | ISO, *ISO 11898-2:2026 — Road vehicles — Controller area network (CAN) — Part 2: High-speed physical medium attachment (PMA) sublayer*: https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/09/06/90697.html; TI, *Top Design Questions About Isolated CAN Bus Design* (SLLA486C Rev. C): https://www.ti.com/lit/an/slla486c/slla486c.pdf | 버스 물리적 양 끝의 종단, stub/반사 및 분할 종단을 검토한다. 120 Ω은 대표적인 120 Ω 꼬임쌍선 예시이며 실제 케이블·토폴로지·부품에 종속된다. ISO 11898-2:2024는 철회된 판본이고 2026 판본을 현재 근거로 기록한다. |
| CAN/CAN FD data link layer 판본 | ISO, *ISO 11898-1:2024 — Road vehicles — Controller area network (CAN) — Part 1: Data link layer and physical coding sublayer*: https://www.iso.org/standard/86384.html | 2024 판본은 CAN XL도 포함한다. Chapter 12 교육 범위는 Classical CAN/CAN FD로 제한하며 CAN XL의 2048-byte data field를 CAN FD 기능처럼 취급하지 않는다. |
| CAN FD timing·clock tolerance | CiA, *CiA 601 series: CAN FD guidelines and recommendations*: https://www.can-cia.org/can-knowledge/cia-601-series-can-fd-guidelines-and-recommendations | physical interface, controller interface, system bit timing 및 clock tolerance를 함께 평가한다. 기술 보고서·초안·정식 표준의 지위를 혼동하지 않는다. |
| CAN FD controller bit timing·TDC 구현 예 | TI, *AM64x MCU+ SDK 11.00.00.15 — CANFD (HLD)*: https://software-dl.ti.com/mcu-plus-sdk/esd/AM64X/11_00_00_15/exports/docs/api_guide_am64x/DRIVERS_CANFD_HLD_PAGE.html | bit-rate/sample-point 계산, termination, TDC/SSP와 register field의 N+1 해석을 보여주는 SDK 예시다. AM64x 전용 구현 문서이며 AEL-002 target/SDK 설정 근거가 아니다. |
| CAN FD controller error confinement 예시 | Microchip, *MCP25xxFD Family Reference Manual*: https://ww1.microchip.com/downloads/en/DeviceDoc/MCP251XXFD-CAN-FD-Controller-Module-Family-Reference-Manual-20005678B.pdf | TEC/REC 및 error-active/error-passive/bus-off의 구현 예시다. 해당 controller family의 동작 참고이며 AEL-002 MCU/controller 선택이나 recovery timing의 근거가 아니다. |
| CAN transceiver 종단 설명 예시 | TI, *TCAN1043xx-Q1 Automotive Low-Power Fault Protected CAN Transceiver with CAN FD and Wake datasheet* (SLLSEV0G Rev. G): https://www.ti.com/lit/ds/symlink/tcan1043-q1.pdf | 120 Ω 케이블·양 끝 종단·stub 설명의 제조사 예시다. AEL-002 BOM에 TCAN1043-Q1이 선정되었다는 의미가 아니다. |

**기술 검토 결과와 정정 사항**
- 기존 평균 CAN bus-load 계산의 산술 오류를 발견했다. 130 bit/frame × (2×1,000 + 4×100) frame/s = 312,000 bit/s이며 500 kbit/s 대비 62.4%다. 기존 260,000 bit/s / 52% 표기는 잘못된 값으로 교정했다. 이 평균값은 arbitration·burst·worst-case stuffing·retry·error frame을 포함한 deadline 증명이 아니다.
- CAN 물리계층 종단을 RS-485 종단/유휴 bias와 구분해 추가했다. 일반 120 Ω 케이블의 물리적 양 끝 종단과 60 Ω 병렬 등가 예시는 네트워크 전체 구성 설명이며 실제 측정값이 아니다.
- CAN FD CRC 길이는 payload 0~16 byte의 17 bit, 20~64 byte의 21 bit로 구체화했다. Classical CAN 8 byte, CAN FD 64 byte 및 CAN XL의 범위 차이를 분리했다.
- 교육용 RS-485 bias 계산의 명목 차동전압 0.211 V가 ±0.200 V 수신기 경계 대비 약 0.011 V만 남긴다는 한계를 명시했다. 공차·잡음·receiver loading을 포함한 최악 조건 계산 전에는 실제 설계값으로 사용할 수 없다.
- CRC 범위, escape 처리 순서, payload length의 의미, 16-bit sequence wrap의 C 정수 승격 주의사항을 명시했다. CRC와 sequence는 송신자 인증을 제공하지 않는다.
- COM-01~COM-26의 기존 fault injection ID를 유지하고, 호스트/SIL parser·서비스·state policy 실행 절차를 추가했다. 이 절차는 물리 버스·실물 전원·모터 시험을 수행하거나 승인하지 않는다.
- ISO 11898-1:2024와 ISO 11898-2:2026의 현재 판본을 구분해 기록했다. ISO 11898-2:2024는 철회 상태이므로 최신 근거로 인용하지 않는다.

**AEL-002 적용 한계:** MCU, CAN/UART instance, transceiver, connector/pinout, nominal/data bit rate, CAN ID map, cable/topology, termination/bias, isolation/grounding, timeout/stop profile, SDK/driver 및 인증 방식은 TBD다. 모든 수치 예제는 교육용 가정 또는 계산이며 MEASURED가 아니다. 물리 버스 시험·EMC·절연·HIL·모터 구동은 수행하지 않았다. **NO STACK / NO POWER** 유지.


## 2026-11-29 — Chapter 10 MCU timing, scheduling and sensor-time alignment source review

| Claim group | Primary source (official title / revision / location) | Cross-check | Applicability / limitation |
|---|---|---|---|
| F28003x clock tree, CPU timers, watchdog and interrupt architecture | TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev. C (revised 2024-03), §§3.5, 3.7–3.9: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI, *TMS320F28003x Real-Time Microcontrollers* datasheet, SPRSP61C Rev. C (revised 2023-12): https://www.ti.com/lit/ds/symlink/tms320f280034.pdf | C28x/ePIE, clock domains, timers and watchdog are target-family specifics. Exact order code, silicon revision, package, clock source and peripheral clock route remain unselected for AEL-002. |
| C2000 peripheral availability and feature family | TI, *C2000 Real-Time Control Peripheral Reference Guide*, SPRU566V Rev. V (revised 2026-07): https://www.ti.com/lit/ug/spru566v/spru566v.pdf | F28003x datasheet SPRSP61C Rev. C | The peripheral-selection table is device-specific; family-level feature lists do not prove a particular package pin, instance, or board route. |
| ePWM time-base, compare, dead-band, trip and SOC event timing | TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev. C, Ch. 20 (especially §§20.4–20.11): https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI, *C2000 ePWM Developer's Guide*, SPRAD12A Rev. A (2022-07, revised 2023-02): https://www.ti.com/lit/an/sprad12a/sprad12a.pdf | Developer's Guide example uses TMS320F28388D and Type-4 ePWM. It is explanatory collateral, not an F28003x register/pin/SDK configuration. |
| eCAP capture timestamp and eQEP quadrature/index | TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev. C, Ch. 21 eCAP and Ch. 23 eQEP: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI F28003x DriverLib API Guide — eCAP/eQEP | Input polarity, qualification, index reset, unit timer and capture semantics are target-specific. No actual encoder or pin routing is selected. |
| DMA ownership, arbitration, pipeline and overrun | TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev. C, Ch. 12 §§12.2–12.7: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI F28003x datasheet SPRSP61C Rev. C | Six-channel DMA is a family datasheet feature; channel request routing, priority, bus contention, memory region and cache/coherency are exact-target matters. |
| ADC SOC, arbitration, acquisition and result timing | TI, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev. C, Ch. 16 §§16.2–16.7: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | TI F28003x datasheet SPRSP61C Rev. C, §6.13 and Tables 6-18/6-19 | SOC trigger, S+H aperture, result latch and late interrupt timing must be distinguished; exact ADCCLK, ADC mode and source impedance remain TBD. |
| Silicon errata: ADC interrupt/DMA, C28 arithmetic, PIE nesting, ePWM trip and eQEP index | TI, *TMS320F28003x Real-Time MCUs Silicon Errata*, SPRZ496E Rev. E (revised 2026-08), silicon revision 0 advisory matrix and advisories: https://www.ti.com/lit/er/sprz496e/sprz496e.pdf | TI F28003x TRM SPRUIW9C Rev. C | Relevant examples include INTxCONT interrupt stop, fractional ADCCLK performance, stale ADCRESULT DMA read under a specific late-interrupt/idle-DMA condition, PIEACK nested-interrupt sequence, FID/DIVF64 result, ePWM blanking/trip, and eQEP index-direction reset. Apply only after exact silicon revision check; do not invent a workaround. |
| ISR latency, WCET and real-time performance analysis | TI, *Optimizing Real Time Control Applications* (AM263Px MCU+ SDK 09.02.00.56): https://software-dl.ti.com/mcu-plus-sdk/esd/AM263PX/09_02_00_56/exports/docs/api_guide_am263px/OPTIMIZING_REAL_TIME_CONTROL_APPLICATIONS.html | F28003x TRM interrupt architecture and ERAD chapter | AM263Px ARM R5F cycles/semantics are not transferable to C28x or STM32. Chapter 10 uses the page only for general timing-analysis method. |

- Chapter 10 formulas were checked for dimensions and endpoint assumptions: PLL ratio, timer tick/period, up-down counter period, modular counter delta, QEP M/T speed, ADC 0.5-LSB settling, PWM center-aligned frequency, angle prediction, CPU utilization and fixed-priority response-time recurrence. Counter endpoint, divider encoding, peripheral arbitration and timestamp domains remain target-specific.
- F28003x Rev. E errata Table 1-2 marks silicon revision 0. The Chapter 10 advisory table preserves conditions: ADC stale DMA result requires late interrupt mode, ADCCLK PRESCALE > 2, ADCINT DMA trigger, immediate first ADCRESULT read and idle DMA; ePWM blanking-window behavior includes the first-three-cycle and trip-transition timing; eQEP PCRM=0 index/direction interaction can shift up to ±4 counts.
- The C2000 ePWM Developer's Guide is a TMS320F28388D example, not an AEL-002 configuration. The C2000 Peripheral Reference Guide is a family availability reference, not proof of exact pin mux or peripheral instance.
- No target build, logic-analyzer measurement, timer/interrupt/WCET measurement, DMA stress test, ADC aperture measurement, HIL, board inspection, power-up or motor test was performed. Chapter 10 remains a design and verification plan; all AEL-002 target settings remain TBD.
- Review date: 2026-11-29. Chapter 10 content revision commit: 4da7b1e624ecacda44b845b64e965e279b9bc4a2. Exact validation checkpoint SHA 511536bed617610eb07f9d3dc2b280aa3c393959 passed Push CI #706 (run 46240415103) and PR CI #707 (run 46240419086); 42 Python contract tests passed. Later source/state metadata commits are rechecked on their own final SHA.


## 2026-11-29 — BOOSTXL-3PHGANINV / SENS007 enable and power-link documentary review

| Claim group | Primary source (official title / revision / location) | Cross-check | Applicability / limitation |
|---|---|---|---|
| F280039C + BOOSTXL-3PHGANINV documented MotorControl SDK pairing | TI, *Motor Control SDK Universal Project and Lab*, SPRUJ26A Rev. A (2024-04), §3.2.12, Table 3-1, Figure 3-14: https://www.ti.com/lit/ug/spruj26a/spruj26a.pdf | TI, *C2000Ware MotorControl SDK Release Notes*, 5.02.00.00: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware_sdk/motorcontrolsdk/5_02_00_00/release_notes.html | Explicit evidence for the documented 5.02/2024 setup, not automatic proof for later SDK versions. |
| Current MotorControl SDK release support statement | TI, *MotorControl SDK for C2000 MCUs* product/release page, version 6.00.00.00 released 2026-03-31: https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK | 5.02 release notes above | The 6.00 page's Universal Motor Control SysConfig Lab feature list names F280013x/F280015x/F28P55x/F28P65x/F28E12x but does not name F280039C in that statement. This absence does not prove removal or total incompatibility; exact F280039C + BOOSTXL project support in 6.00 remains unconfirmed. Installer export approval is required and it was not inspected. |
| SENS007 external enable request and internal buffer enable | TI, *BOOSTXL-3PhGaNInv Schematic*, SENS007 Rev. A, sheet 5: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf | TI, *LAUNCHXL-F280039C Schematic*, SPRR444A Rev. A, sheets 2 and 6: https://www.ti.com/lit/df/sprr444a/sprr444a.pdf | EVM J2/J4-11 nEn_uC maps to LaunchPad Site-1 J4/J2-11 = GPIO23; GPIO22 is adjacent pin 12. nEnable is internal U12 output to U4 OE, not a separate header pin. Actual board revision/pin-1 and firmware ownership remain unverified. |
| U16 comparator combination logic | TI, *SN74LVC1G332 Single 3-Input Positive-OR Gate*, SCES489F Rev. F (revised 2026-11): https://www.ti.com/lit/ds/symlink/sn74lvc1g332.pdf | SENS007 Rev. A sheet 4 | U16 is a 3-input OR gate for ICompA/B/C. It is not a 4-input gate. |
| U12 enable/OCP combination logic | TI, *SN74LVC1G32 Single 2-Input Positive-OR Gate*, SCES219W Rev. W (revised 2026-08): https://www.ti.com/lit/ds/symlink/sn74lvc1g32.pdf | SENS007 Rev. A sheet 5 | U12 combines nEn_uC and IComp to produce internal nEnable. |
| U4 PWM buffer direction and output enable | TI, *SN74AVC8T245 8-Bit Dual-Supply Bus Transceiver* datasheet, SCES517K Rev. K (revised 2023-11): https://www.ti.com/lit/ds/symlink/sn74avc8t245.pdf | SENS007 Rev. A sheet 5 | OE low enables outputs; DIR selects A→B/B→A. Exact EVM logic remains schematic-derived; no dynamic test performed. |
| TMP302 device on SENS007 BOM/schematic | TI, *TMP302-Q1 Automotive Grade, Easy-to-Use, Low-Power, Temperature Switch in MicroPackage*, SLOS889C Rev. C (revised 2018-09): https://www.ti.com/lit/ds/symlink/tmp302-q1.pdf | SENS007 Rev. A sheet 2, U6 TMP302BQDRLRQ1 and resistor network | Exact Q1 variant source. OUT is open-drain active-low; HYSTSET selects 5°C/10°C. Actual TRIPSET/HYSTSET resistor population and sample threshold remain unverified. |
| EVM phase OCP comparator and power/thermal ratings | TI, *BOOSTXL-3PhGaNInv Evaluation Module User Guide*, SLUUBP1A Rev. A (2018-04): https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf | SENS007 Rev. A sheets 2/4/5; TLV3201 SBOS561C: https://www.ti.com/lit/ds/symlink/tlv3201.pdf | Guide's 12-A trip/1-A hysteresis, 3.5-A SDK table and product-page 7-A RMS rating are distinct source statements. None is an AEL-002 current limit or continuous rating. J5 schematic designator and guide's J6 label are revision/source-specific; as-built jumper population is unknown. |

- Corrected the prior GPIO22/GPIO23 ambiguity: SENS007 J2/J4-11 mates to LaunchPad Site-1 J4/J2-11 = GPIO23; GPIO22 is pin 12. Internal nEnable and U4 package OE pin are not connector pins.
- Corrected U16 logic description to a three-input positive OR gate (SN74LVC1G332); U12 is a two-input positive OR gate (SN74LVC1G32); U4 is SN74AVC8T245. Corrected TMP302 reference to exact automotive Q1 variant datasheet SLOS889C rather than the generic TMP302 datasheet.
- MotorControl SDK 5.02/2024 SPRUJ26A documents the F280039C + BOOSTXL pairing. SDK 6.00.00.00 (2026-03-31) is the latest advertised version, but its named Universal Motor Control SysConfig Lab support list does not include F280039C. Do not claim 6.00 support or removal without exact project/release evidence.
- Documentary interface facts do not establish actual sample revision, pin-1 orientation, jumper population, USB/XDS110/MCU ground isolation, firmware GPIO ownership, OCP dynamic timing, thermal trip setting or fault recovery. No physical sample inspection, continuity test, board mating, firmware build, power-up, motor operation or protection test was performed. NO STACK / NO POWER remains active.
- Review date: 2026-11-29. BOOSTXL document revision commit: d1b58d9e669c2294379a30e29e80b344706e17f2; SENS007 document revision commit: 9844c8523b9c6b517e948e8c82045b49cf4a7cc0; documentary contract regression commit: d6c880ca8884a1c26d47af71943e3fe7df6425f6. Validation checkpoint SHA 511536bed617610eb07f9d3dc2b280aa3c393959 passed Push CI #706 / run 46240415103 and PR CI #707 / run 46240419086 with 42 Python contract tests; subsequent metadata changes are rechecked separately.


## 2026-11-29 — Chapter 16 PMSM FOC current-loop cross-review (Chapter 10/15/BOOSTXL/SENS007)

| Claim group | Primary source (official title / revision / location) | Cross-check | Applicability / limitation |
|---|---|---|---|
| PMSM d/q plant, decoupling, PI and anti-windup | imperix, *Field oriented control (FOC) of permanent magnet synchronous machine (PMSM)* TN111; *Vector current control* TN106; *Discrete PI controller implementation* TN105; *Discrete control delay identification* PN142: https://imperix.com/doc/implementation/field-oriented-control-of-pmsm ; https://imperix.com/doc/implementation/vector-current-control ; https://imperix.com/doc/implementation/pi-controller ; https://imperix.com/doc/help/discrete-control-delay | MathWorks, *PMSM Current Controller*, R2026b: https://www.mathworks.com/help/simscape-electrical/ref/pmsmcurrentcontroller.html | Equations and implementation patterns are cross-checked under the chapter's amplitude-invariant d/q sign convention. PI parameterization and block semantics are not transplanted without reconciling parallel-PI vs normalized-PI definitions. |
| Single DC-link current reconstruction and PWM observability | TI, *Sensorless-FOC for PMSM With Single DC-Link Shunt*, SPRACT7 (2020-08), §§2–4: https://www.ti.com/lit/an/spract7/spract7.pdf | TI, *Current Sensing With <1-µs Settling for 1-, 2- & 3-Shunt FOC in 3-Phase Inverter Reference Design*, TIDA-00778: https://www.ti.com/tool/TIDA-00778 | Two distinguishable active-vector samples and minimum valid vector duration apply to single-shunt reconstruction. They are not requirements for three inline shunts; each topology has its own observability and aperture constraints. Reference-design settling figures are not AEL performance claims. |
| BOOSTXL current-sense and PWM interface | TI, *BOOSTXL-3PhGaNInv Evaluation Module User Guide*, SLUUBP1A Rev. A (2018-04): https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf | TI, *BOOSTXL-3PhGaNInv Schematic*, SENS007 Rev. A sheets 4–5: https://www.ti.com/lit/df/sluray0a/sluray0a.pdf | Three inline shunts/INA240 and interface signals are documented. Actual simultaneous ADC sampling, SOC trigger, DMA route, sample aperture and firmware current polarity remain target-specific and unverified. |
| EVM comparator/OCP/enable path | TI, SENS007 Rev. A sheets 4–5; TI, *SN74LVC1G332 Single 3-Input Positive-OR Gate* SCES489F; *SN74LVC1G32 Single 2-Input Positive-OR Gate* SCES219W; *SN74AVC8T245 8-Bit Dual-Supply Bus Transceiver* SCES517K | BOOSTXL guide SLUUBP1A; SENS007 documentary audit §10 | Comparator → U16 → IComp → U12 + nEn_uC → nEnable → U4 active-low OE is a combinational PWM-buffer inhibit, not a proven MCU-visible latch, direct gate-driver shutdown, ePWM TZ route or STO. Comparator deassertion can permit re-enable if host enable remains asserted. R79 remains fitted. |
| MCU trip mechanisms | TI, *ePWM Developer's Guide*, SPRAD12A Rev. A: https://www.ti.com/lit/an/sprad12a/sprad12a.pdf | F28003x TRM SPRUIW9C and silicon errata SPRZ496E Rev. E in Chapter 10 source record | CBC/OST are generic mechanisms. Exact F280039C application trip input, output action, polarity, ISR, latch-clear and re-arm configuration are not available in the inspected public project sources. |

### Chapter 16 cross-review findings

- Re-substituted the d/q decoupling voltages into the Chapter 08 sign convention. For positive q-axis current and positive electrical speed, d-axis feed-forward is negative; for zero d-axis current and positive PM flux, q-axis PM back-EMF feed-forward is positive. The relation \(\omega_e=p\omega_m\) remains explicit.
- Kept parallel PI \(K_p+K_i/s\) distinct from normalized PI forms in external papers. Forward Euler, Backward Euler and Tustin state updates remain separate. The 61.35° magnitude-optimum phase-margin estimate is idealized under pure-delay and exact cancellation assumptions, not a guaranteed target margin.
- Added explicit ZOH frequency response and warned against counting the hold's half-period phase delay twice when it is already included in equivalent \(T_d\). Bandwidth separation is a design hierarchy; the 5–10× outer/inner-loop ratio is only an initial heuristic.
- Added bounded current-reference vector/phase peak-vs-RMS/slew/thermal/voltage feasibility checks. No AEL current rating or current slew is assigned.
- Added topology-specific observability: three inline channels, two-shunt Kirchhoff reconstruction under a three-wire assumption, and two distinguishable active-vector samples for single DC-link shunt reconstruction. Invalid aperture, insufficient settling, stale data, ADC overrun, DMA ownership and rank-deficient windows reject the sample rather than substituting stale/zero current.
- Added deadtime/device-drop/minimum-pulse voltage compensation as a bounded feed-forward correction. Formula gives error magnitude only; sign must be derived from actual current and PWM polarity. Duplicate compensation is prohibited. No AEL deadtime or voltage correction is assigned.
- Cross-checked BOOSTXL's documented three INA240 inline channels against SENS007 OCP logic. OCP chain is a combinational buffer inhibit; it is not a documented latched MCU status. Comparator deassertion may permit automatic re-enable if host enable remains asserted. R79 must remain fitted; supervised host disable and explicit re-arm are required by the controller design.
- Separated hardware comparator/inhibit, MCU ePWM CBC/OST, software FAULT_LATCH, thermal GPIO48 and supervised re-arm. Exact application routing and downstream gate-driver safe state remain unverified.
- No target build, Bode analysis, discrete-time simulation, Host/SIL execution, ADC timing capture, current reconstruction measurement, OCP/OT injection, board inspection, stack, power-up or motor test was performed. **NO STACK / NO POWER** remains active.


- Final validation checkpoint for Chapter 16 cross-review: SHA `c5fa23a19a87472d7239937506455563f6818533`; Push CI #716 / run 46241802960 and PR CI #717 / run 46241806730 both succeeded. Eight README files and 117 Markdown links were checked; zero broken local links. KiCad ERC/DRC were skipped because native design files are absent. Chapter 16 remains partial pending independent review and residual language audit.


## 2026-11-29 — Chapter 16 지연 모델·대역폭 교차 검토 보강

- PI 크기 최적법 식의 Td를 ADC aperture 중심부터 실제 전압 적용까지의 등가 sample-to-actuation delay로 한정했다. 이벤트 타임라인에서 겹치는 DMA/CPU 구간을 중복 합산하지 않도록 명시했다.
- AFE/센서 필터의 주파수 의존 위상은 가능하면 전달함수로 모델링하고, 순수 지연 근사가 필요할 때는 교차 주파수의 군지연을 사용하도록 정리했다. 필터 대역폭 역수나 정착 시간을 순수 지연으로 오인하지 않는다.
- PWM shadow-load 이벤트 대기와 ZOH hold 응답을 별도 요소로 구분했다. 이산시간 모델에서 ZOH를 직접 포함하는 경우 Ts/2 등가 지연을 다시 더하지 않는다.
- 기존 근거 범위 유지: imperix TN105/PN142/TN111/TN106, MathWorks *PMSM Current Controller* R2026b, TI Chapter 10/15 및 BOOSTXL/SENS007 문서. 이 검토는 문서·수식·정적 계약 검토이며 target Bode/timing capture나 물리 시험이 아니다.


## 2026-11-29 — Chapter 16 sample-to-actuation 지연 경계 정밀화

- 이벤트 지연은 ADC aperture 중심 이후의 변환 완료·전송·계산·PWM shadow-load 대기·전력단 적용 경로로 정의하고, 센서/AFE 필터의 주파수 의존 위상은 별도 전달함수 또는 교차 주파수 군지연으로 처리한다.
- 센서/AFE 전달함수를 개루프 모델에 직접 포함하면 그 군지연을 등가 순수 지연에 다시 더하지 않는다. DMA/CPU 중첩 구간, ADC acquisition/aperture, PWM ZOH와 shadow-load 대기를 중복 계산하지 않는다.
- imperix TN105/PN142, MathWorks *PMSM Current Controller* R2026b, Chapter 10/15 및 BOOSTXL/SENS007의 기존 공식 근거와 적용 범위는 유지한다. 정확한 AEL-002 타이밍은 TBD / NOT MEASURED다.


## AEL-002 산업용 AC 입력 요구사항 — 2026-11-29

| 요구사항 | 1차 요구 | 설계/검증 경계 |
|---|---|---|
| AEL2-IN-3P380 | 3상 380 VAC 입력 | 정류/PFC, DC-link ripple, 결상/불평형, surge, precharge, regen, input current/EMC/thermal은 topology와 rating 확정 전 TBD |
| AEL2-IN-1P220 | 단상 220 VAC 입력 | 입력 RMS current, 2×line-frequency ripple, output derating, rectifier/PFC thermal, inrush/precharge는 TBD |
| 입력 통합 전략 | 두 입력 모두 제품 요구 | 단일 SKU dual-input인지 입력별 power module/SKU인지 분석 후 결정; 자동감지/접촉기 인터록 가정 금지 |

이 요구는 사용자가 지정한 제품 요구사항이며 제조사 인증/측정 결과가 아니다. 220√2≈311 VDC와 380√2≈537 V는 이상 피크 참고 계산일 뿐 실제 DC-link 범위/부품 정격 근거가 아니다. BOOSTXL 24–48 VDC는 별도 저전압 제어 평가 보드다. AC 전력단의 정류/PFC/프리차지/방전/회생/절연/PE/EMC/열/보호 설계는 독립 검토가 필요하며 **NO STACK / NO POWER** 유지.


## 2026-11-29 — AEL-002 실제 제품 설계 PDR 근거

| Claim / block | 제조사 1차 근거 | 확인된 사실 | AEL 적용 한계 |
|---|---|---|---|
| C2000 MCU 후보 | TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C (2023-12), https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | F280039C는 120-MHz C28x/CLA, 16 ePWM, 3×12-bit 4-MSPS ADC, 2 eQEP, 4 CMPSS, DCAN+MCAN/CAN FD 등을 제공. PZ는 100-pin LQFP, nominal 16×16 mm package/body 14×14 mm. §6.12.1.2.4 internal VREG는 VDDIO에서 1.2 V VDD를 생성; §6.12.1.5 VDDIO pin당 0.1 μF, VDDA pin당 2.2 μF, internal VREG VDD total 10 μF minimum. | 후보 근거이지 최종 MCU 승인 아님. exact orderable suffix, pinmux, package land pattern, silicon errata, SDK config, power budget은 추가 확인 필요. |
| Industrial inverter subsystem | TI TIDA-010025, design guide TIDUEG8A Rev. A, https://www.ti.com/tool/TIDA-010025 | 200–480 VAC drive용 3상 인버터 subsystem, 최대 14 Arms reference; isolated IGBT gate drivers, shunt current sensing, AMC1300B/AMC1311 sensing, C2000 control | reference subsystem이지 AC input PFC/DC-link 전체 제품이 아님. 14 Arms를 AEL rating으로 가져오지 않는다. |
| Isolated gate driver candidate | TI UCC21520/UCC21520A datasheet SLUSCJ9F Rev. F (2024-11), https://www.ti.com/lit/ds/symlink/ucc21520.pdf | 4-A source / 6-A sink peak, 5.7 kVrms isolation, >125 V/ns CMTI, UVLO/disable/dead-time features | gate charge, switch technology, switching frequency, isolation working voltage, creepage, fault response가 정해지기 전 BOM 확정 불가. |
| AC input calculations | Model-derived from user input requirements | 220 Vrms × √2 ≈ 311 V peak; 380 Vrms line-line × √2 ≈ 537 V peak; ideal 6-pulse average ≈ 1.35×380 = 513 V | 이상 계산이며 DC-link maximum/rating 아님. input tolerance, ripple, commutation, surge, regen, PFC, thermal 검토 필요. |

**2026-11-29 적용성 제한:** AEL-002는 3상 380 VAC 및 단상 220 VAC 입력을 모두 제품 요구로 유지한다. 입력별 power module + 공통 DC link/inverter/control platform은 Proposed 아키텍처다. native KiCad schematic/PCB, ERC/DRC, electrical simulation, thermal/EMC/isolation analysis, physical test는 아직 수행하지 않았다. **NO STACK / NO POWER**.


### F280039C PZ pin map — 2026-11-29

TI SPRSP61C Rev. C §5.1 Figure 5-1 provides the 100-pin PZ package pin diagram; §5.2 Table 5-1 provides peripheral mux assignments. AEL pin-map CSV records all 100 physical pin numbers and the package-visible signal names. Candidate assignments are ePWM1A/B GPIO0/1 on pins 79/78, ePWM2A/B GPIO2/3 on 77/76, ePWM3A/B GPIO4/5 on 75/89; ADCINA0/ADCINB0/ADCINC0 on pins 23/41/20; ADCINA1/ADCINA2 on pins 22/17; eQEP1 A/B/index on GPIO20/21/23 pins 48/49/81; MCAN TX/RX on GPIO50/51 pins 9/10; JTAG TCK/TMS/TDI/TDO on pins 60/62/63/61. See `design/TMS320F280039C_PZ_100PIN_PINMAP.csv` and `design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md`.

**Limit:** These are datasheet-derived candidate pin selections. SDK SysConfig/HAL ownership, boot/debug interactions, ADC simultaneous sampling/acquisition windows, silicon errata, package land pattern, schematic/PCB ERC/DRC and firmware integration remain pending. Do not claim a finished controller PCB.


## 2026-11-29 — F280039C PZ KiCad source review

| Claim | Primary source | Cross-check / limitation | Disposition |
|---|---|---|---|
| PZ is 100-pin LQFP, nominal 16 × 16 mm envelope and 14 × 14 mm body | TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §5.1 / package table, https://www.ti.com/lit/ds/sprsp61c/sprsp61c.pdf | Figure 5-1 is top-view pin map; package table provides nominal dimensions. | Confirmed as package outline only |
| PZ lead pitch and lead geometry | TI mechanical drawing PZ (S-PQFP-G100), 4040149/B 11/96, https://www.ti.com/lit/ml/mtqf013/mtqf013.pdf | 0.50 mm pitch, 0.17–0.27 mm lead width, 0.45–0.75 mm lead length, 13.80–14.20 mm body, 15.80–16.20 mm lead span. Generic PZ drawing is package outline, not recommended land pattern. | Conditional; verify exact current package data |
| Candidate ePWM/ADC/eQEP/MCAN mux | SPRSP61C Rev. C Tables 5-1/5-3 | Must reconcile exact C2000Ware/SysConfig, silicon revision/errata and board-level conflicts. | Candidate, not frozen |
| 1.50 × 0.30 mm pads in provisional footprint | AEL CAD calculation placeholder | Not specified as TI-recommended PCB pad dimensions; requires IPC-7351 goal, assembly capability and supplier review. | Provisional only; not for fabrication |

Access date: 2026-11-29. CAD checkpoint SHA: f35cb42aa33ba3ca2d2126250d2f91cda0c6b52e. No physical measurement or assembly performed.


## 2026-11-29 — F280039C PZ package / KiCad verification update

| Claim | Primary source | Limitation | Disposition |
|---|---|---|---|
| 100-pin PZ top-view pin numbering and nominal package dimensions | TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §5.1 Figure 5-1 and package table, https://www.ti.com/lit/ds/sprsp61c/sprsp61c.pdf | Exact F280039C pin map and nominal 16 × 16 mm envelope / 14 × 14 mm body. | Verified for symbol numbering |
| 0.50 mm lead pitch and lead geometry | TI official package drawing PZ (S-PQFP-G100), 4040149/B, included in TI MSPM0G1519 datasheet, https://www.ti.com/lit/ds/symlink/mspm0g1519.pdf | Generic TI PZ package drawing cross-reference, not an F280039C-specific recommended land-pattern file. | Package outline cross-check only |
| Provisional 1.50 × 0.30 mm pad dimensions | AEL preliminary CAD geometry | Not specified by the TI package outline as a recommended PCB land pattern; IPC-7351 toe/heel/side goals, assembly capability and exact current supplier data remain to be reviewed. | Provisional; not fabrication-approved |
| KiCad ERC/DRC baseline | GitHub Actions Push #838 and PR #839, exact SHA 28bc565f45d69e7be2af149170f0a874a03244c4 | ERC-neutral passive pin placeholders and U1-only board; no wired circuits, nets or routing. | 0 ERC findings; 0 DRC violations, limited scope |

The custom symbol/footprint pin numbers are generated from the 100-row repository CSV and match the TI SPRSP61C Figure 5-1 top-view sequence. Candidate mux functions remain subject to C2000Ware/SysConfig, silicon errata and resource-conflict review. No physical assembly or measurement performed.


## 2026-11-30 — F280039C electrical/mux/errata source review

| Topic | Primary TI source | Design impact |
|---|---|---|
| GPIO50/51 MCAN/eQEP multiplexing | SPRSP61C Rev. C Table 5-1, https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | GPIO50/51 support MCAN_TX/RX mux5 and eQEP1_A/B mux1; cannot allocate both simultaneously. Selected MCAN GPIO60/61 PZ44/91 mux3; selected eQEP GPIO6/7/9 PZ97/84/90 mux5. |
| Power pins/decoupling | SPRSP61C Rev. C Tables 5-4/5-5; §6.12.1 | VDDIO 3.3V, VDDA 3.3V, VDD 1.2V; internal VREG when VREGENZ low; 0.1 µF typical per VDDIO pin, 2.2 µF typical per VDDA pin, VDD total 10 µF typical / 26.8 µF max. |
| Reset | SPRSP61C Rev. C §5.3.4/§6.12.2 | XRSn open-drain I/O; pull-up 2.2–10 kΩ; optional capacitor ≤100 nF; external reset source open-drain. |
| JTAG/cJTAG | SPRSP61C Rev. C §6.12.6 | Four-wire JTAG and two-wire cJTAG supported; cJTAG uses TMS/TCK and can free TDI/TDO GPIOs. |
| Boot/security | SPRUIW9C Rev. C §4.4–4.5; SPRZ496E Rev. E §3.1.4 | Boot pins configurable; zero-pin Flash boot/JTAGLOCK are production security choices. |
| Silicon errata | SPRZ496E Rev. E, revised 2026-08 | Revision 0 advisories include BOR/XRSn, CMPSS/AGPIO/ADC, ePWM blanking/trip, eQEP index/direction, MCAN Tx order and ADC behavior. Verify REVID. |
| Software mux | C2000Ware DriverLib/SysConfig, https://www.ti.com/tool/C2000WARE and https://www.ti.com/tool/SYSCONFIG | Compare generated SysConfig output, GPIO_setPinConfig() and device pin-map headers before freezing mux. No generated SysConfig output or target build yet. |



## 2026-11-30 — current C2000Ware/SysConfig release baseline

TI lists C2000Ware **26.02.00.00.LTS**, released 2026-09-30. Release notes list F28003x device support and DriverLib at 26.02.00.00, with CCS 21.0.1 / C2000 compiler 25.11.1.LTS as validated minimum. Official SysConfig guide confirms generated device initialization, package-specific PinMux and configuration validation; GPIO DriverLib guide confirms GPIO_setPinConfig() and device pin_map.h mapping constants. Before pinout freeze, select exact TMS320F280039C / F28003x_100PZ in SysConfig, generate output, and compare against SPRSP61C Table 5-1. This repository has not installed the export-controlled package, generated .syscfg output or run target build.

Sources: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html ; https://software-dl.ti.com/C2000/docs/software_guide/c2000_sysconfig.html ; https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/gpio.html


## 2026-11-30 — F280039C PZ electrical pin types and analog mux review

**Primary source:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, Table 5-1 (Pin Attributes), Figure 5-1 (100-pin PZ top view), and §6.13 / Table 6-10 (Analog Pins and Internal Connections). Official PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf

- Figure 5-1 confirms the 100-pin PZ pin-number/signal placement used by the repository CSV.
- Table 5-1 identifies analog-only pins 35–42 as input pins and identifies the alternate JTAG directions for TDI/TDO; the generic GPIO pin is bidirectional.
- §6.13 and Table 6-10 show pins 22/23 carrying ADC input and buffered DAC output mux alternatives; the generic KiCad pin type is therefore bidirectional. Pin 16 B3/VDAC is an analog input/reference input, not an output.
- The repository symbol and audit CSV were aligned: pin 16 and pins 35–42 are input; pins 22/23 are bidirectional; pins 61/63 remain bidirectional in the generic GPIO symbol while the selected JTAG TDO/TDI functions are output/input.
- Automated validator: `scripts/validate_ael002_symbol_pin_types.py` compares all 100 symbol pins against `F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv`. Exact-HEAD CI for the new validator is pending until the updated PR head runs.

**Limit:** this is symbol electrical-type consistency, not proof of all alternate mux settings, analog front-end suitability, or final external circuit design. C2000Ware/SysConfig generation and target build remain unperformed.


## 2026-11-30 — F280039C external interface electrical boundaries

**Primary source:** TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, §6.4, §6.6 and §6.13.3.2.3; Tables 6-13 and 6-14. Official PDF: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf

- §6.6: digital VIH minimum 2.0 V, VIL maximum 0.8 V; VOH/VOL conditions include −4 mA source / 4 mA sink. These characterize MCU logic-level behavior; they do not establish a gate-driver or cable load contract.
- §6.4: digital and analog input limits are rail-relative; recommended digital input boundary is VSS−0.3 to VDDIO+0.3 and analog input boundary is VSSA−0.3 to VDDA+0.3. Absolute maximum is not a recommended operating point. Do not assume 5-V tolerance.
- §6.13.3.2.3 / Table 6-13: ADC sampling switch resistance and sampling capacitance vary with reference mode; source impedance and acquisition-window duration must be considered together.
- Table 6-14: 100-PZ analog pin capacitance is channel-dependent; B3/VDAC is not electrically interchangeable with ordinary ADC channels.
- TI's ADC overvoltage note warns of shared CMPSS mux disturbance above VDDA+0.3 V. Protection must therefore consider both the exposed channel and cross-channel effects.
- These are MCU-side boundaries only. External gate-driver, encoder, sensor, fault, CAN bus, cable, isolation and connector specifications remain TBD pending selected equipment/parts.

**Review decision:** use these limits to constrain candidate interface blocks, but do not select component values or claim compatibility without the external source/sink and fault requirements.


## 2026-11-30 — AEL-002 external interface IC candidates

**Official TI sources reviewed:**

- **TCAN1044A-Q1 / TCAN1044AV-Q1**, SLLSFJ3D Rev. D: https://www.ti.com/lit/ds/symlink/tcan1044a-q1.pdf. Table 4-1 and Table 5-1 distinguish pin 5: the plain A variant has NC, while AV has VIO. VIO range is 1.7–5.5 V; VCC is 4.5–5.5 V; CAN-FD 2/5 Mbps optimized, up to 8 Mbps in simpler networks; ±58-V bus fault and ±12-V receiver common-mode. The VIO pin is logic-level translation, not isolation.
- **ISO1042**, SLLSF09F Rev. F: https://www.ti.com/lit/ds/symlink/iso1042.pdf. CAN-FD up to 5 Mbps, VCC1 1.71–5.5 V, VCC2 4.5–5.5 V, ±70-V bus fault, ±30-V common-mode, 5000-VRMS withstand and 1060-VRMS working-voltage rating; isolated bus-side supply required. System isolation suitability cannot be inferred from withstand rating alone.
- **AM26LV32E**, SLLS849E Rev. E: https://www.ti.com/lit/ds/symlink/am26lv32e.pdf. Four TIA/EIA-422-B / V.11 differential receivers, 3.3-V supply, up to 32 MHz, ±7-V common-mode, ±200-mV sensitivity, open-circuit fail-safe, 3-state outputs and Ioff. It is not isolated; device temperature range and cable/ESD requirements need comparison with the product.
- **SN74LVC244A**, SCAS414AG: https://www.ti.com/lit/ds/symlink/sn74lvc244a.pdf. Eight-channel 3-state buffer, 1.65–3.6-V supply, inputs to 5.5 V, maximum propagation delay 5.9 ns at 3.3 V. It is not a gate driver, isolator or safety interlock.
- **INA240**, SBOS662C: https://www.ti.com/lit/ds/symlink/ina240.pdf. 2.7–5.5-V supply, −4 to +80-V common-mode, 400-kHz bandwidth, gains 20/50/100/200 and enhanced PWM rejection. Candidate only for shunt topologies within its common-mode range; not a generic high-side amplifier for a high-voltage DC bus.

**Review decision:** all devices remain conditional candidates. No exact orderable package, footprint, connector or component value is selected. Power rails, external signal standards, data rate, sensor range, cable, ambient temperature and isolation requirement remain TBD.


## 2026-11-30 — F280039C internal VREG and power-domain interpretation

**Primary source:** TI SPRSP61C Rev. C, §6.12.1.2.4–6.12.1.2.5 and §6.12.1.3.1: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf

- Internal VREG is supplied from VDDIO and generates the 1.2-V VDD core rail.
- VREGENZ low enables internal VREG; VREGENZ high disables it for external VDD supply mode.
- The current PZ schematic connects U1 pin 73 (VREGENZ) to GND, therefore the intended configuration is internal VREG. The +1V2_CORE net is the MCU core rail and its decoupling, not a general-purpose external 1.2-V output.
- Decoupling remains required on VDD for VREG stability/transients.
- Current schematic includes +3V3_MCU and +1V2_CORE nets but no implemented 3.3-V regulator/source. External interface 5-V and isolated 5-V rails are also not implemented.
- External supervisor with internal VREG is not supported per the datasheet note; any reset/supply monitoring strategy must respect the selected internal/external VREG mode.

**Review decision:** do not assume a board power source or use +1V2_CORE to power external circuits. The power source, 5-V rail, isolated supply, AGND/GND tie and sequencing remain TBD.


## 2026-12-01 — Engineering Academy Chapter 03 RC/RL transient-response source cross-check

**Primary educational sources reviewed:**

- OpenStax, *University Physics Volume 2*, §10.5 “RC Circuits”: https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits
- OpenStax, *University Physics Volume 2*, §14.4 “RL Circuits”: https://openstax.org/books/university-physics-volume-2/pages/14-4-rl-circuits
- OpenStax, *Calculus Volume 2*, §4.5 “First-Order Linear Equations”: https://openstax.org/books/calculus-volume-2/pages/4-5-first-order-linear-equations

**Cross-check scope:** RC charge/discharge loop equations, exponential charge/current/voltage responses, τ_RC = R × C, RL current rise/decay, τ_RL = L/R, inductor stored energy and the first-order differential-equation solution structure.

**Review result:** the chapter's derived equations and initial/final-value behavior agree with the cited RC/RL treatments. The chapter adds explicit sign-convention discussion, unit checks, component non-idealities, AEL-002 context and safety boundaries. The source pages are general educational references, not AEL-002 component specifications or product validation.

**Limit:** this is a first-pass source and equation consistency review. It is not independent expert approval, manufacturer component qualification, simulation, target firmware validation or hardware testing. NO STACK / NO POWER remains active.


## 2026-12-01 — Engineering Academy Chapter 04 AC/삼상 이론 및 AEL-002 제품 경계 1차 검토

**교육용 AC/삼상 출처**

- OpenStax, *University Physics Volume 2*, §15.2 “Simple AC Circuits”: https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits — 정현파, 페이저, R/L/C 리액턴스, 위상 및 RMS 설명의 기초 대조.
- OpenStax, *University Physics Volume 2*, §15.3 “RLC Series Circuits with AC”: https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac — 직렬 RLC 임피던스·위상·공진 관계 대조.
- OpenStax, *University Physics Volume 2*, §15.4 “Power in an AC Circuit”: https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit — 순간전력, 평균전력, RMS와 변위각의 관계 대조.
- U.S. Department of Energy, DOE-HDBK-1011/3-92, *Electrical Science, Volume 3*, ES-09 “Three-Phase Circuits”, Rev. 0, pp. 17–20: https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1011-92_VOL3.pdf — 평형 3상 120° 위상, Y/Δ 선간·상 관계, 평형 3상 P/Q/S 관계 대조.

**AEL-002 제품 참조에 관한 제조사 1차 자료**

- LS메카피온 공식 드라이브 제품 목록: https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive — iX700M: AC 380–480 V; iX7M: AC 200–240 V; iX7NH: AC 100–120 V 및 AC 200–240 V로 제품군별 입력 전압 범위를 구분해 기재.
- LS메카피온 공식 매뉴얼 목록: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo — iX700M DRIVE 400 V Ver1.4, iX7M DRIVE Ver1.3, iX7NH DRIVE 200 V Ver1.7 등 모델별 문서를 별도로 제공.

**검토 결과 및 적용 제한**

- Chapter 04의 사인파 RMS 정의, R/L/C 임피던스와 위상, 직렬 RLC, 평형 Y/Δ 선간·상 관계, 평형 삼상 P/Q/S 공식은 OpenStax 및 DOE 자료와 1차 대조했다.
- 제조사 공개 목록은 iX7 계열이 단일 입력 정격이 아니라 모델별 전압 범위를 갖는다는 점을 뒷받침한다. 제품 목록만으로 특정 모델의 단상/삼상 결선 가능 여부를 추론하지 않는다.
- AEL-002의 단상 220 VAC 및 삼상 380 VAC는 사용자 요구사항으로 별도 변형 추적한다. 정확한 모델/SKU별 입력 상수, 결선, 주파수, 정격전류, 제어전원은 해당 모델의 공식 매뉴얼과 표·페이지를 확인하기 전까지 TBD다.
- BOOSTXL-3PHGANINV의 저전압 DC 평가 범위는 iX7 제품 입력 사양으로 전용하지 않는다.
- 이 기록은 교육용 공식 자료와 제조사 제품 목록에 대한 1차 검토다. 모든 수식의 전면 변환, SKU별 매뉴얼 검증, 외부 전문가 승인, 시뮬레이션 또는 하드웨어 검증을 의미하지 않는다. **NO STACK / NO POWER** 유지.


## 2026-12-01 — Chapter 04 full AC/RLC/three-phase equation review and iX7 manual access audit

### Educational primary references

1. **OpenStax, University Physics Volume 2, §15.2 “Simple AC Circuits”** — https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits  
   Supports the sinusoidal AC source model, resistor/capacitor/inductor phase relationships, reactance, RMS conventions and phasor treatment. The chapter's R/L/C ideal-model equations were checked against this section. OpenStax uses its own phase convention in places; AEL Chapter 04 explicitly defines φ = θ_v − θ_i and labels lagging/leading signs to avoid silently importing a different convention.

2. **OpenStax, University Physics Volume 2, §15.3 “RLC Series Circuits with AC”** — https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac  
   Supports series RLC impedance, reactance cancellation, phasor phase angle and current/voltage relationships. The Chapter 04 series RLC expressions and resonance condition were cross-checked under the stated ideal series-circuit assumptions.

3. **OpenStax, University Physics Volume 2, §15.4 “Power in an AC Circuit”** — https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit  
   Supports p(t)=v(t)i(t), RMS-based average real power and the relation between phase angle and power factor. Chapter 04 separates the sinusoidal displacement power factor from true PF under current distortion.

4. **U.S. Department of Energy, DOE-HDBK-1011/3-92, Electrical Science, Volume 3, ES-09 “Three-Phase Circuits”, Rev. 0** — https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1011-92_VOL3.pdf  
   - ES-09 pp.17–20: balanced three-phase systems, 120° phase separation, Y/Δ line/phase voltage and current relations, and balanced-load total P/Q/S.
   - ES-09 pp.23–26: unbalanced three-phase load context and why balanced shortcuts must not be generalized.
   - This is an archived DOE training handbook, not a product standard or iX7 design approval.

### LS Mecapion official product and manual primary sources

5. **LS Mecapion official drive product list** — https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive  
   The public table lists:
   - iX700M: AC 380–480 V.
   - iX7M: AC 200–240 V.
   - iX7NH: AC 100–120 V and AC 200–240 V.
   The listing provides product-series voltage ranges and ratings. It does **not** establish each exact order code's allowed single-/three-phase wiring or prove one SKU supports both of the AEL-002 target input variants.

6. **LS Mecapion official iX700M manual post** — https://lsmecapion.com/bbs/board.php?bo_table=manual&wr_id=12652  
   Lists “iX700M DRIVE 400[V] 매뉴얼 Ver1.4”; attachment shown as `[LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf`.

7. **LS Mecapion official iX7M manual post** — https://lsmecapion.com/bbs/board.php?bo_table=manual&page=1&wr_id=12633  
   Lists “iX7M DRIVE 매뉴얼 Ver1.3”; attachment shown as `iX7M_KOR_Ver1.3_260605.pdf`.

8. **LS Mecapion official iX7NH manual post** — https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12433  
   Lists “iX7NH DRIVE 200[V] 매뉴얼 Ver1.7”; attachment shown as `iX7NH_KOR_Ver1.7_260605.pdf`.

### Exact access limitation and review disposition

- The official manual index/post metadata for all three models was retrievable.
- The iX700M attachment link was followed, but the manufacturer's download endpoint returned an error page stating “잘못된 접근입니다” (“invalid access”). Search indexing exposed the iX7M/iX7NH attachment names and revisions but not their PDF body text.
- Consequently, **no claim is made that the contents of these three manuals were fully reviewed**. Input phase, terminal wiring, frequency range, input-current rating, control supply, protection, DC-link and regeneration specifications remain unverified at model/SKU level.
- AEL-002 user requirements remain distinct: **single-phase 220 VAC input variant** and **three-phase 380 VAC input variant**. Do not infer one common SKU supports both. Exact iX7 model/order code mapping remains TBD until the relevant PDF body and exact order-code table can be inspected.
- BOOSTXL-3PHGANINV low-voltage evaluation platform remains a separate control/sensing/gate-drive evaluation path; it is not the iX7 AC-input product baseline.

### Equation and numerical review

- Chapter 04 display equations: 81 blocks converted to plain-text/Unicode; 107 inline math expressions converted; GitHub re-fetch confirms zero backslash/LaTeX markup.
- Added 21 core-equation reading cards, each with Korean verbal reading, symbol/unit definitions, applicability assumptions, semantic/dimensional check, learning rationale and AEL-002 application.
- Rechecked: 50 Hz period/angular frequency; 24 V RMS peak/peak-to-peak conversion; series RL impedance/phase/current; balanced Y and Δ examples; single-phase P/Q/S; balanced three-phase P/Q/S; current THD; true PF approximation.
- Corrected balanced three-phase example rounding to S≈3.603 kVA, P≈2.882 kW, Q≈2.162 kvar.
- Added four Chapter 04 regression tests: no LaTeX, 81 display equation labels, 21 complete equation-reading cards, official manual uncertainty/product boundary, and three-phase numeric recomputation.
- This is a source-backed educational consistency review, not an independent external expert sign-off, product safety review, simulation or hardware test. **NO STACK / NO POWER** remains active.


## 2026-12-01 — Chapter 04 exact-head CI result

- Exact SHA `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`, Push CI #1129 (`46532072433`): completed SUCCESS, scaffold + KiCad jobs success.
- 75 unittest tests passed. All Chapter 04-specific checks passed, including 81 readable display equations/no LaTeX, 21 complete equation-reading cards, iX7 manual-access uncertainty and safety boundary, three-phase numerical recomputation, and the iX7 input-boundary test.
- KiCad: 43/43 schematic pin-to-net assignments matched PCB pad nets across 13 footprints; ERC 0 errors / 0 warnings; DRC 0 geometry violations / 37 unconnected pads expected at placement-only NO STACK / NO POWER checkpoint / 0 footprint errors. Artifact: https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46532072433/artifacts/15432032747.
- No PR-triggered CI was observed for the exact SHA. Push CI is confirmed; PR CI is not.
- This is automated documentation/code/CAD validation, not external expert sign-off or hardware validation.


## 2026-12-01 — Engineering Academy Chapter 05 자기장·전자기 유도·모터 기초 교차 검토

### 물리 법칙과 자기회로
- OpenStax, *University Physics Volume 2*, §11.4 “Magnetic Force on a Current-Carrying Conductor”: https://openstax.org/books/university-physics-volume-2/pages/11-4-magnetic-force-on-a-current-carrying-conductor — 도체 힘의 벡터 방향과 크기 관계.
- OpenStax, §11.5 “Force and Torque on a Current Loop”: https://openstax.org/books/university-physics-volume-2/pages/11-5-force-and-torque-on-a-current-loop — 자기 쌍극자 모멘트와 코일 토크.
- OpenStax, §12.5 “Ampère’s Law”: https://openstax.org/books/university-physics-volume-2/pages/12-5-amperes-law — 정자기/준정적 앙페르 적분과 긴 직선 도선.
- OpenStax, §12.6 “Solenoids and Toroids”: https://openstax.org/books/university-physics-volume-2/pages/12-6-solenoids-and-toroids — 긴 솔레노이드 중앙부의 균일장 근사.
- OpenStax, §12.7 “Magnetism in Matter”: https://openstax.org/books/university-physics-volume-2/pages/12-7-magnetism-in-matter — 자성체, 자구, 포화 및 히스테리시스.
- OpenStax, §§13.1–13.3 “Faraday’s Law”, “Lenz’s Law”, “Motional Emf”: https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law ; https://openstax.org/books/university-physics-volume-2/pages/13-2-lenzs-law ; https://openstax.org/books/university-physics-volume-2/pages/13-3-motional-emf — 자속쇄교수, 유도 방향, 운동 기전력 및 에너지 보존.
- OpenStax, §13.6 “Electric Generators and Back Emf”: https://openstax.org/books/university-physics-volume-2/pages/13-6-electric-generators-and-back-emf — 역기전력과 발전 동작.

### 물리 상수 및 PMSM 토크
- NIST/CODATA 2022, *Recommended values of the fundamental physical constants*: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf — μ₀ = 1.256 637 061 27(20) × 10^(-6) N/A², 상대 표준 불확도 1.6 × 10^(-10). 4π × 10^(-7) N/A²는 매우 가까운 공학 근사이며 SI 정의상 정확한 값으로 취급하지 않는다.
- imperix, TN111, *Field oriented control (FOC) of permanent magnet synchronous machine (PMSM)*: https://imperix.com/doc/implementation/field-oriented-control-of-pmsm — ψ_d = L_d i_d + ψ_PM, ψ_q = L_q i_q 및 T_em = (3/2)p(ψ_d i_q − ψ_q i_d)를 대조했다. 이를 전개하면 Chapter 05의 T_e = (3/2)p[λ_m i_q + (L_d−L_q)i_d i_q]와 일치한다. 전류·변환 정규화와 d/q 부호 관례를 일치시켜야 한다.
- TI, *C2000Ware MotorControl SDK*, version 6.00.00.00, release 2026-03-31: https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK — C2000 모터 제어 도구 문서의 범위를 확인했다. 이 제품 페이지는 F280039C의 SDK 6.00 Universal Motor Control SysConfig Lab 지원을 증명하지 않으며 AEL-002 하드웨어 동작 근거가 아니다.

### AEL-002 제품 경계 및 검토 한계
- 제품 참조는 LS메카피온 iX7 series이며 단상 220 VAC와 삼상 380 VAC는 별도 입력 변형으로 추적한다. 한 SKU가 양쪽을 모두 지원한다고 가정하지 않는다.
- BOOSTXL-3PHGANINV 24~48 VDC는 별도 저전압 FOC·센싱·PWM 평가 경로이며 제품 AC 입력 정격이나 고전압 전력단 검증이 아니다.
- 모터 모델·극쌍수·상 저항·Ld/Lq·Ke/Kt·엔코더·부하·냉각·정격은 근거 확보 전까지 TBD다.
- 47개 표시 수식과 38개 인라인 수식을 변환하고, 20개 핵심 수식 카드에 읽기·기호/단위·조건·검산·학습 이유·AEL-002 적용을 기록했다.
- 자기력 성분 F=q(v×B)와 전체 로렌츠 힘 F=q(E+v×B)를 구분하고, 앙페르 적분식은 정자기/준정적 조건으로 한정했다. μ₀ CODATA 2022 권고값과 4π×10^(-7) 근사를 분리했다.
- 독립 전문가 승인, 모터 SKU 확인, 시뮬레이션·물리 측정·하드웨어 검증은 수행하지 않았다. **NO STACK / NO POWER**.


### 유도전동기 슬립 주파수 보충 — Chapter 05
- MIT OpenCourseWare, 6.685 *Electric Machines*, Class Notes 10 “Induction Machine Control and Simulation”: https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10.pdf — 회전자 상대 전기 각속도 ω_s = ω − pΩ_m와 동기 회전자계 기준의 slip 모델을 대조했다.
- Thomson/Wiley, *Motor Current Signature Analysis for Condition Monitoring of Cage Induction Motors*, Chapter 1 excerpt: https://catalogimages.wiley.com/images/db/pdf/9781119029595.excerpt.pdf — f₂ = (n_s−n_r)p/60 = s f_s 관계를 직접 확인했다. Chapter 05는 동기 회전자 위치의 전기 주파수 p·n/60과 유도전동기 회전자 전류 주파수 s·f_s를 구분한다.


### BOOSTXL 저전압 범위의 제품 요구와 EVM 정격 구분 — Chapter 05
- AEL-002 project README의 24–48 VDC는 프로젝트가 정한 저전압 제어 평가 후보 범위이며 제품 입력 정격이나 안전 승인으로 간주하지 않는다.
- TI, *BOOSTXL-3PhGaNInv Evaluation Module User Guide*, SLUUBP1A Rev. A (June 2017, revised April 2018), §1.3.1, p.4: https://www.ti.com/lit/ug/sluubp1a/sluubp1a.pdf — EVM DC input 12–60 V, nominal 48 V. The guide's 12–60 V is the EVM hardware input range; the project-defined 24–48 V candidate window is a separate design/evaluation choice.
- TI product page also lists 12–60 V input and 7 A RMS/phase, while the EVM guide's SDK table reports a different 3.5 A figure and the OCP circuit trip is 12 A with hysteresis. These are distinct source statements, not a single continuous-current rating. AEL-002 does not inherit an EVM current/thermal rating.


## 2026-12-01 — Chapter 06 모터 전기·기계·열 모델 교차 검토

| 검토 주장 | 1차 근거 | 교차 근거 | 적용 조건·한계 |
|---|---|---|---|
| PMSM d/q 전압식·토크식·전압/전류 제한 | TI, *Universal Motor Control Reference Design for AM263x Arm® Based MCU Devices*, TIDUF67, §3.1.5.1, Eqs. 37–44 and 45–50: https://www.ti.com/lit/ug/tiduf67/tiduf67.pdf | imperix TN111, *Field oriented control (FOC) of PMSM*, Eqs. (1)–(5): https://imperix.com/doc/implementation/field-oriented-control-of-pmsm | TI 자료의 IPMSM 모델은 d/q saliency와 SVPWM 전압 제한을 포함한다. imperix TN111의 isotropic 모델은 Ld=Lq 가정 구간과 일반 d/q 식을 구분해 사용한다. 부호·변환 정규화는 구현과 일치해야 한다. |
| Ke/Kt의 계수 정의·상 첨두 기준 | MathWorks, *PMSM (DQ0)*, Alternative Flux Linkage Parameterization: https://www.mathworks.com/help/simscape-electrical/ref/pmsmdq0.html | MathWorks, *PMSM — Permanent magnet synchronous motor with sinusoidal flux distribution*: https://www.mathworks.com/help/simscape-electrical/ref/pmsm.html | DQ0 모델은 Ke/Kt 상수 정의와 3/2 전체 토크 계수 위치를 명시한다. 해당 블록은 original, non-orthogonal Park transform을 사용하므로 본 장의 amplitude-invariant 좌표 변환과 변환 정규화/파라미터를 무비판적으로 혼용하지 않는다. 본 장의 Kt,q,pk=전체토크/iq 첨두전류 정의와 상별 Kt=pλm 표기를 혼동하지 않는다. 해당 DQ0 블록은 original, non-orthogonal Park transform을 사용하므로 진폭 불변 변환과 변환 정규화/파라미터를 직접 혼용하지 않는다. 제조사 표기만으로 환산하지 않는다. |
| 연속/피크 토크, 열저항, 열 시정수 및 전류 기준 | Kollmorgen, *Technical Data Terminology*: https://webhelp.kollmorgen.com/essentials/English.Build_665/Content/Resources/_MOTORS-Common/EN-English/MOTORS-Technical-Data-Terminology.htm | NASA, *Lumped Mass Thermal Model*, AIAA Aviation 2023: https://ntrs.nasa.gov/api/citations/20230007989/downloads/suh_aviation_2023_June_12.pdf | 제조사 정격은 장착·방열판·냉각·주변온도·전류 RMS/피크 조건에 의존한다. NASA 자료는 권선·코어·회전자·냉각재 다중 노드 모델의 예시이지 AEL-002 열 파라미터가 아니다. |
| PMSM 파라미터 측정·dq 인덕턴스 추출 | Yokogawa, *Calculating PMSM dq-axis parameters with a Precision Power Analyzer and Waveform Measuring Instrument*: https://tmi.yokogawa.com/library/resources/white-papers/calculating-pmsm-dq-axis-parameters-with-precision-power-analyzer-and-waveform-measuring-instrument/ | TI TIDUF67; MathWorks PMSM model | 정상상태 dq 식으로 Ld/Lq를 추출하는 예시이며 측정 주파수·전류·온도·전압 기준을 기록해야 한다. 이 자료만으로 미선정 모터의 값을 정하지 않는다. |

### 수식·수치·제품 경계 검토 결과
- Chapter 06의 86개 표시 수식과 147개 인라인 수식을 평문/Unicode로 전환했다. 핵심 수식 읽기 카드 17개를 추가했다.
- PMSM 토크 예제 1.9344 N·m, 기어 반사 관성 0.0008 kg·m², 볼스크루 관성 5.066×10⁻⁵ kg·m², 듀티 RMS 6.3249 A, 3상 동손 30.0 W, 열 시정수 180 s, 1τ 온도 상승 17.06 K를 재계산했다.
- AEL-002 제품 참조는 LS메카피온 iX7 series이며 단상 220 VAC 및 삼상 380 VAC는 별도 입력 변형이다. 단일 SKU 지원을 가정하지 않는다.
- BOOSTXL EVM의 제조사 12–60 VDC 입력과 프로젝트 정의 24–48 VDC 평가 후보 범위는 구분한다. 어느 값도 전원 인가 승인이나 제품 AC 입력 정격이 아니다.
- 모터 SKU, Rs/Ld/Lq/λm/Ke/Kt, 전류·토크·속도 정격, 부하 관성, 냉각 및 반복 듀티는 TBD다. **NO STACK / NO POWER**.


## 2026-12-01 — Engineering Academy Chapter 07 DC 링크·삼상 인버터 교차 검토

| 검토 주장 | 제조사/전문 1차 근거 | 교차 근거 | 적용 조건·한계 |
|---|---|---|---|
| 단상 AC/DC 정류, 벌크 커패시터·돌입전류 제한, DC 버스 리플 | TI, TIDUAR7A, Rev. May 2016, §4.1.1, pp.7–8, Eqs. 1–5: https://www.ti.com/lit/ug/tiduar7a/tiduar7a.pdf | TI SSZTBM0, Torque Ripple Due to DC-bus Voltage Ripple in Mains-operated Motor Drives: https://www.ti.com/document-viewer/lit/html/SSZTBM0 | TIDUAR7A는 단상 230 VAC ±15%, 250 W BLDC reference design이다. 214 µF 이상 산정과 150 µF/소프트웨어 리플 보상은 그 설계의 결과이지 AEL-002 커패시터 값이 아니다. |
| 벌크 커패시터의 이상 추정과 ESR 실측 차이 | TI SLVAFT0, July 2024, §§2.1–2.4, 3.1–3.3, Eq. 4 and Eq. 6: https://www.ti.com/lit/an/slvaft0/slvaft0.pdf | TI DRV8302 datasheet §9.1: https://www.ti.com/lit/ds/symlink/drv8302.pdf | SLVAFT0의 k≈3 실험 보정은 DRV8718-Q1 EVM의 특정 저전압 PWM 부하·전해 커패시터·측정 조건이다. 고전압 mains DC link에 보편 상수로 적용하지 않는다. |
| 2레벨 VSI의 SVPWM 최대 전압벡터 | TI TIDUF67, Rev. Dec. 2024, §3.1.5.1, Eq. 43: https://www.ti.com/lit/ug/tiduf67/tiduf67.pdf | imperix TN146, SVPWM vs SPWM modulation techniques: https://imperix.com/doc/implementation/svpwm-vs-spwm-modulation-techniques | TI Eq.43의 전압벡터 한계는 V_DC/√3이다. imperix TN146은 SPWM 상전압 첨두 V_DC/2와 SVPWM의 2/√3 상대 이용률을 설명한다. 변조지수 정규화 정의를 구분한다. |
| DC 링크 커패시터 선택 요인 | TI DRV8302 SLES267C Rev.C, §9.1: https://www.ti.com/lit/ds/symlink/drv8302.pdf | TI SLVAFT0 §§2–3 | 전류, 전원 source/sink 능력, 기생 인덕턴스, 허용 리플, 모터/제동 방식과 시스템 검증을 함께 고려한다. DRV8302 자체는 8–60 V 부품으로 고전압 iX7 AC 버스의 게이트드라이버 후보가 아니다. |
| 회전 모터 coast/회생과 외부 브레이크 경로 | TI SLVAF66, June 2021, §7.1, pp.20–21: https://www.ti.com/lit/an/slvaf66/slvaf66.pdf | TI DRV8302 §9.1, TI TIDUAR7A §4.1.1 | 회생 에너지가 다이오드 브리지/비회생 전원으로 자동 반환되지 않는다. 커패시터의 일시 저장과 저항의 소모를 구분한다. |
| 산업용 드라이브 입력·프리차지·브레이크 초퍼·DC 링크 경계 | Infineon XMC7000 Industrial Drives application block diagram: https://www.infineon.com/assets/row/public/documents/30/156/infineon-xmc7000-introduction-productpresentation-en.pdf | TI TIDUAR7A의 RT1 inrush limiter 및 discharge network | 기능 블록 간 관계를 보여주는 아키텍처 참고다. AEL-002 회로도·부품 선택·검증 근거가 아니다. |

### 수치 재계산 및 제품 경계
- 단상 220 VAC, 50 Hz 예제: V_peak=311.13 V, 10% peak ripple V_min=280.02 V, θ_dis=2.6906 rad, t_dis=8.564 ms, V_avg=295.57 V, I_DC=3.383 A, C≈931 µF.
- 삼상 380 VAC 선간, 50 Hz 예제: V_peak=537.40 V, 5% ripple V_min=510.53 V, V_avg=523.97 V, I_DC=1.909 A. 60° 구간 전체 무재충전 가정의 단순 hold-up 상한 근사로 C≈237 µF. 실제 6-pulse 충전 도통각·라인 임피던스·초크·파형 해석이 추가로 필요하다.
- SPWM 선간 기본파 RMS 최대는 약 0.6124×V_DC, 선형 SVPWM은 약 0.7071×V_DC. 비율 2/√3≈1.1547은 선형 전압 이용률 차이다.
- 220 VAC 단상과 380 VAC 삼상 입력은 별도 제품 입력 변형으로 추적한다. 한 SKU가 양쪽을 지원한다고 가정하지 않는다. BOOSTXL-3PHGANINV 12–60 VDC 제조사 범위와 프로젝트 24–48 VDC 저전압 평가 후보 범위는 별도다.
- 프리차지·방전·브레이크 예제는 가상값이다. 실제 저항·접촉기·임계값·커패시터·전력 반도체는 TBD다.
- Chapter 07은 문서/수식 1차 검토이며 독립 전문가 리뷰·정류기 파형 시뮬레이션·실물 전력 시험은 수행하지 않았다. **NO STACK / NO POWER**.


### 3상 6펄스 정류 평균전압의 교과서 교차 근거 — Chapter 07
- Mohan, Undeland and Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd ed., §5-6 “Three-Phase, Full-Bridge Rectifiers”, Eqs. 5-66–5-68. Six line-to-line voltage segments occur per line cycle; averaging one 60° segment under the stated ideal commutation/continuous-current assumptions gives V_DC,avg = (3√2/π) × V_LL ≈ 1.35 × V_LL. The derivation uses V_LL as the line-to-line RMS voltage.
- Chapter 07 applies 1.35×V_LL only to the continuous DC current / sufficiently inductive DC-side approximation. It separately identifies the capacitor-input bus as approaching the line-to-line peak √2×V_LL; the two values are not interchangeable.


### Chapter 07 유도 보강 — 2026-12-01
- Added a full derivation note for the six-pulse rectifier average output: average one 60° line-to-line segment v_d(θ)=√2×V_LL×cosθ over −π/6..+π/6, yielding (3√2/π)×V_LL≈1.3505×V_LL. This is explicitly scoped to ideal continuous DC current and negligible commutation overlap.
- Added derivation steps for capacitor charge/current/energy, energy-based capacitance, SPWM/SVPWM voltage limits, SVPWM dwell-time vector averaging, deadtime volt-seconds, ESR loss, RC precharge/discharge and rotational/brake-resistor energy.
- Distinguishes continuous-current rectifier average 1.35×V_LL from capacitor-input peak √2×V_LL.


### 삼상 커패시터 입력 6펄스 정류 파형 수치 모델 — Chapter 07
- Rectified envelope basis: Mohan, Undeland and Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd ed., §5-6, Eqs. 5-66–5-68. One 60° line-to-line segment is v_d(θ)=√2×V_LL×cosθ under ideal commutation and continuous DC current.
- Chapter 07's additional capacitor-input model numerically integrates an ideal zero-source-impedance 6-pulse envelope with a constant-power DC load. Each 2 µs step applies V_next=√(V_now²−2PΔt/C), then clamps to the rectified envelope if it is higher. Six line cycles are simulated; the last 50 Hz cycle is used to measure ripple; bisection selects C for 5% peak-to-peak ripple.
- At 380 V line-line RMS, 50 Hz, 1 kW, 5% V_peak ripple: C≈157.0 µF, V_max≈537.40 V, V_min≈510.53 V, ΔV≈26.87 V. This is a model-derived value, not a vendor recommendation or AEL-002 component selection.
- The earlier 237 µF estimate assumes no recharge over a full 60° interval and remains a conservative hold-up upper-bound comparison. It is not contradictory to the 157 µF envelope model because the input recharge behavior differs.
- Both models omit finite source impedance, wiring/transformer inductance, diode drops, commutation overlap, capacitor ESR/ESL and actual RMS/peak diode current. A real design requires a finite-impedance time-domain model and capacitor/rectifier thermal current analysis.


### Chapter 07 — 유한 소스 임피던스 정류기 시간영역 등가 모델·커패시터 RMS 검토

| 검토 항목 | 1차 근거 | 교차 근거 | 적용 한계 |
|---|---|---|---|
| 3상 다이오드 브리지의 AC측 직렬 R-L, 다이오드 순방향 강하, 동작 모드와 RMS 전류 | Di Gerlando et al., “Comprehensive steady-state analytical model of a three-phase diode rectifier connected to a constant DC voltage source,” IET Power Electronics 6(9), 2013, DOI: 10.1049/iet-pel.2013.0026: https://doi.org/10.1049/iet-pel.2013.0026 | Watanabe et al., IEEJ Trans. Industry Applications 127(3), 2007, DOI: 10.1541/ieejias.127.226: https://doi.org/10.1541/ieejias.127.226 | IET 논문은 상별 AC 전원 R/L과 다이오드 모델, 2/0·2/3/2/0·2/3·3/3 도통 모드를 분석하고 실험과 비교한다. Chapter 07의 DC측 단일 R-L 등가 모델은 이보다 단순하며 상별 commutation overlap을 직접 계산하지 않는다. |
| DC 링크 커패시터 전류·ESR와 입력 배선 인덕턴스 | TI SLVAFT0, July 2024, §§2.1–2.4, 3.1–3.3: https://www.ti.com/lit/an/slvaft0/slvaft0.pdf | TI SSZTAL7, Input and Output Capacitor Considerations: https://www.ti.com/document-viewer/lit/html/ssztal7 | TI SLVAFT0는 공급원 능력·배선 인덕턴스·부하 PWM·허용 리플이 용량에 영향을 주고, ESR이 실제 리플 파형을 바꾼다고 설명한다. k≈3은 DRV8718-Q1 EVM의 특정 저전압 부하 실험에 한정되므로 mains DC link에 일반화하지 않는다. |
| 단상 정류기의 입력 전류 피크, DC 링크 커패시터 방전창·리플전류 | TI TIDUAR7A, §4.1.1, pp.7–8: https://www.ti.com/lit/ug/tiduar7a/tiduar7a.pdf | TI SLVAFT0 §§2–3 | TIDUAR7A는 단상 230 VAC, 250 W BLDC reference design이다. 문서의 브리지 peak current up to 6 A at 265 VAC/250 W와 150 µF capacitor/ripple capacity are case-specific, not iX7/AEL-002 ratings. |
| 3상 정류기의 소스 임피던스·다이오드 강하·DC측 부하 모드 | Di Gerlando et al., IET Power Electronics, 2013, DOI: 10.1049/iet-pel.2013.0026 | J-STAGE IEEJ 2000, “Characteristic Analysis of Three-Phase Diode-Bridge Rectifier with a DC Side Capacitor,” DOI: 10.1541/IEEJIAS.120.359: https://doi.org/10.1541/IEEJIAS.120.359 | 실제 동작 모드는 DC 부하/커패시터 및 소스 R/L에 따라 달라진다. DC 측 등가 모델 결과는 위상별 diode peak current 인증이나 EMI/고조파 예측이 아니다. |
| 회생 중 DC 버스 상승과 외부 브레이크 경로 | TI SLVAF66, §7.1, pp.20–21: https://www.ti.com/lit/an/slvaf66/slvaf66.pdf | Omron servo braking resistor knowledge base: https://automation-knowledge-base.omron.eu/support/solutions/articles/103000420674-servo-using-braking-resistors | 커패시터의 저장 여유, 브레이크 초퍼의 순간 전류, 저항 펄스 에너지·평균 열부하와 전원 회생 능력은 별도로 검토한다. |

### 모델 수치·가정의 출처/재현 기록
- DC측 등가 모델 입력: V_LL=380 V RMS, 50 Hz, P=1 kW, C=220 µF, 상별 설명용 R_s=0.20 Ω, L_s=0.50 mH, diode V_F=1.0 V, dt=2 µs, 8 line cycles; final 20 ms measured.
- Rectified source envelope v_rect=√2×V_LL×cosδ; R_eq=2R_s, L_eq=2L_s, series diode drop=2V_F.
- Model outputs: Vmax 538.429 V, Vmin 521.083 V, rectifier current peak 7.110 A/RMS 3.219 A, diode RMS approximation 1.858 A, line phase RMS approximation 2.628 A, capacitor RMS 2.607 A, assumed 20 mΩ ESR loss 0.136 W.
- Sensitivity: L_s=0.10 mH gives rectifier peak 11.046 A and capacitor RMS 3.524 A; L_s=1.00 mH gives peak 5.888 A and capacitor RMS 2.241 A. These are model sensitivities, not measured grid/source impedances.
- The 6-pulse continuous-current commutation voltage-drop reference ΔV_comm≈3ωL_sI_DC/π is only an average-voltage estimate under continuous DC current. It is not used to claim exact capacitor-input overlap or peak current.
- The DC-side model carries one lumped rectifier current and does not resolve six diode states, 3-diode overlap, reverse recovery, transformer leakage, phase imbalance or harmonics. Diode RMS uses balanced six-pulse symmetry; diode peak is not a validated device stress value.
- ESR=20 mΩ and thermal resistance=5 K/W are illustrative assumptions only. PWM-frequency capacitor current, frequency-dependent ESR, capacitor hot spot/lifetime and parallel-bank sharing remain unmodelled.
- This model is a first-order time-domain engineering model and a regression target, not component selection or physical validation. **NO STACK / NO POWER**.


### Chapter 07 commutation overlap angle cross-check
- Daniel W. Hart, *Power Electronics*, 2010, Chapter 4, “Three-Phase Rectifier”, Eqs. (4-62)–(4-66): phase source inductance causes current transfer between outgoing/incoming diodes over a finite overlap interval. For a balanced sinusoidal stiff source and continuous DC current, cos(μ)=1−2ωL_sI_d/V_m,LL and the average DC voltage drop is ΔV_d=(3/π)ωL_sI_d. A publicly accessible textbook copy was consulted for the derivation; the chapter states its continuous-current assumptions.
- With V_LL=380 V RMS, f=50 Hz, I_d=1.889 A and L_s=0.50 mH, μ≈2.693° and ΔV_d≈0.283 V. At L_s=1.00 mH, μ≈3.808° and ΔV_d≈0.567 V.
- This is an analytical reference for a continuous-current 6-pulse bridge, not a prediction of capacitor-input pulsed-current overlap. The DC-side equivalent time-domain model does not resolve individual diode current transfer.


### Chapter 07 — Aluminum electrolytic capacitor frequency/ripple thermal review
- Nichicon, *Application Guidelines for Aluminum Electrolytic Capacitors*, CAT.8101H, §2-9-5, Eqs. 2-7 and 2-14–2-19: https://www.nichicon.co.jp/english/products/pdf/aluminum.pdf . Ripple current generates internal heat; ESR is frequency-dependent; frequency-compensated ripple current, internal temperature rise and lifetime depend on the product series, ambient temperature and installation.
- Nippon Chemi-Con, *Lifetime of Aluminum Electrolytic Capacitors*, “Ripple Current Effect on Lifetime”, Eqs. 9–19: https://www.chemi-con.co.jp/en/faq/detail.php?id=alLifetime . Shows ESR loss, core temperature rise, frequency-dependent ESR and separate frequency components, ripple-current correction, and series-specific lifetime formulas/limits.
- For a multi-frequency ripple spectrum, use P_ESR≈Σ(I_k,rms²×ESR(f_k,T_core)) rather than a single arbitrary ESR. Manufacturer frequency correction factors are product-series-specific; do not transfer K_f tables between manufacturers or series.
- The temperature-rise relation ΔT≈(I_actual/I_rated)²×ΔT_rated is a manufacturer approximation under the stated product-series, frequency-correction and installation conditions. It is not a universal thermal limit. Actual capacitor core temperature and life require exact series datasheet data and thermal conditions.
- The Chapter 07 numerical rectifier model includes only low-frequency current components; it does not yet include inverter PWM-band ripple or a frequency-resolved capacitor-bank thermal model. No part selection or physical temperature measurement is claimed.


### Chapter 07 — 위상별 6다이오드 commutation·역회복 및 PWM 커패시터 스펙트럼 검토
- PLECS, *Three-Phase Diode Bridge Rectifier — PLECS Demo Models*: https://docs.plexim.com/plecs-demos/basic-topologies/three-phase-diode-bridge-rectifier/ . Source inductance makes diode current commutate over a finite interval and lowers average DC output voltage; the demo distinguishes capacitive and inductive DC loads.
- Daniel W. Hart, *Power Electronics*, Chapter 4 “Three-Phase Rectifier”, Eqs. (4-62)–(4-66): source inductance drives current transfer from outgoing to incoming diodes under continuous DC current. Used as an analytical cross-check only; capacitor-input pulse overlap is not inferred from this model.
- Di Gerlando et al., “Comprehensive steady-state analytical model of a three-phase diode rectifier connected to a constant DC voltage source,” IET Power Electronics 6(9), 2013, DOI 10.1049/iet-pel.2013.0026. The phase-resolved model and conduction-mode analysis provide an independent reference for the need to distinguish 2-diode and 3-diode conduction states.
- Kolar, J. W., and S. D. Round, “Analytical calculation of the RMS current stress on the DC-link capacitor of voltage-PWM converter systems,” IEE Proceedings — Electric Power Applications, Vol. 153, No. 4, July 2006, pp. 535–543, DOI 10.1049/ip-epa:20050458: https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/round_JournalIEE_2006.pdf . Eqs. (1), (5), (8), (14), (18)–(28): can-temperature rise from ESR loss and thermal resistance; modulation index M definition/range; inverter DC input current; capacitor current split; PWM capacitor RMS current; separated-band Eq. (25) and correlated worst-case Eq. (26). The paper assumes sinusoidal output phase currents, constant DC-link voltage and neglects deadtime/reverse recovery in its PWM derivation.
- Renesas, *Power MOSFET Application Note*, §3.6.2 “Body Diode Reverse Recovery Characteristics”: https://www.renesas.com/en/document/apn/power-mosfet-application-note . Defines trr, Irr and Qrr and notes dependence on forward current and di/dt. Chapter's triangular Qrr pulse is an illustrative stress approximation, not a junction charge-control model.
- Nichicon, *Application Guidelines for Aluminum Electrolytic Capacitors*, CAT.8101H, §2-9-5, Eqs. 2-15–2-19: https://www.nichicon.co.jp/english/products/pdf/aluminum.pdf . Frequency-compensated ripple RMS and ripple-induced temperature-rise/lifetime guidance are product-series-specific.
- Nippon Chemi-Con, *Lifetime of Aluminum Electrolytic Capacitors*, “Ripple Current Effect on Lifetime”, Eqs. (9)–(19): https://www.chemi-con.co.jp/en/faq/detail.php?id=alLifetime . Multi-frequency ESR loss, frequency correction, core temperature and package-specific lifetime equations.
- Continuous-current model: 380 V line-line RMS, 50 Hz, I_DC=1.889 A, R_s=0.20 Ω/phase, L_s=0.50 mH/phase, V_F=1.0 V/diode, RK4 dt=2 µs, four cycles with final cycle evaluated. Average DC voltage≈510.159 V; analytical estimate≈510.141 V; simulated overlap≈2.688° vs analytical≈2.693°; per-diode RMS≈1.087 A; phase KCL numerical error <10⁻⁹ A.
- Sensitivity: overlap≈1.896° at L_s=0.25 mH, 2.688° at 0.50 mH, and 3.804° at 1.00 mH. R/L values are illustrative, not measured iX7 source impedance.
- Reverse recovery example Q_rr=1 µC and t_rr=4 µs gives triangular-pulse I_RRM=0.5 A and raises illustrative diode peak from 1.889 A to 2.389 A. These are hypothetical inputs, not a selected diode's datasheet values.
- PWM model: M=0.8 using Kolar's M=Û_U/(0.5×U_DC), I_phase=5 A RMS, φ=30°, f_sw=6.4 kHz, f_out=50 Hz, 128 samples/carrier, ideal center-aligned min/max-injection PWM. Time-domain PWM capacitor RMS≈2.923 A; Kolar Eq. (28)≈2.925 A. Selected FFT RMS bins: 6.25 kHz≈0.443 A, 6.55 kHz≈0.444 A, 12.8 kHz≈2.282 A, 25.6 kHz≈0.905 A.
- Combining the earlier capacitor-input low-frequency 2.6065 A RMS with PWM 2.9228 A RMS gives≈3.9175 A only under non-overlapping frequency bands and negligible cross-correlation, consistent with Kolar Eqs. (23)–(25). AFE harmonic overlap requires explicit phase-aware spectral summation.
- No exact capacitor series or diode part is selected. ESR(f,T), manufacturer K_f, I_rated, ΔT_rated and lifetime parameters remain symbolic. The constant 20 mΩ ESR illustration gives 0.307 W only if assumed frequency-independent and is not a thermal design value. **NO STACK / NO POWER**.


### Kolar-Round correlated-harmonic boundary — Chapter 07
- Kolar and Round, IEE Proc. EPA 153(4), 2006, Eqs. (23)–(26), pp.538–539: Eq. (25) gives quadrature addition when input-rectifier and inverter PWM ripple spectra do not occupy the same frequency range; Eq. (26) gives the fully correlated worst-case sum I_C,rms,max=I_ac,rms+I_L,ac,rms.
- For the illustrative 2.6065 A low-frequency and 2.9228 A PWM components, the separated-band value is≈3.9175 A; the fully correlated bound is≈5.5293 A. Do not use quadrature when harmonics of the same order overlap.
- Correct public PDF URL: https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/round_JournalIEE_2006.pdf



### Chapter 07 — capacitor-input phase-resolved rectifier model sources (2026-12-01)
- PLECS, *Three-Phase Diode Bridge Rectifier*: https://docs.plexim.com/plecs-demos/basic-topologies/three-phase-diode-bridge-rectifier/ . Distinguishes capacitive and inductive DC loads; finite grid inductance causes finite diode-current commutation and reduces average DC voltage. Used as topology/model-scope cross-check, not as validation of the new custom solver.
- PLECS, *Diode Rectifier (3ph)* component documentation: https://docs.plexim.com/plecs/latest/components-by-category/dioderectifier/ . Documents individual six-diode voltage/current/conductivity probes and natural commutation order; used to check that individual diode-state observability is a relevant validation target.
- Di Gerlando et al., “Comprehensive steady-state analytical model of a three-phase diode rectifier connected to a constant DC voltage source,” IET Power Electronics 6(9), 2013, DOI 10.1049/iet-pel.2013.0026. Phase-resolved conduction-mode analysis; its constant-DC-voltage / parallel RC extension is not identical to a dynamic capacitor-input load.
- onsemi, *AND9987/D*, “Diode Switching Characteristics”, §14: https://www.onsemi.com/pub/collateral/and9987-d.pdf . Defines reverse recovery current and Q_rr as the integral of reverse current after zero crossing; stresses dependence on forward current and di/dt. Supports the bounded stress-only triangular approximation and its limitations.
- Infineon, *IKD04N60RC2* datasheet, Fig. 21–22: https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikd04n60rc2-datasheet-en.pdf . Q_rr and I_rr curves are stated against di_F/dt, with separate junction-temperature curves; reinforces that generic Q_rr values cannot be treated as a universal diode constant. This is an example source, not a selected AEL-002 part.
- New code model `evals/three_phase_cap_input.py`: hybrid educational model with phase-voltage max/min selection, per-phase R_s/L_s represented by a line-pair loop, one-at-a-time 3-diode current transfer, ideal capacitor energy state and decoupled triangular Q_rr stress pulse. It is not a full nonlinear switching/charge-control model.
- Regression suite `evals/test_three_phase_cap_input.py`: finite state, phase KCL, commutation-state presence, Q_rr charge/peak bound and parameter sensitivity tests. Exact-head CI status must be appended after run completion.
- No actual diode or capacitor series selected. Q_rr, t_rr, ESR(f,T), frequency factors, rated ripple current, thermal resistance and lifetime remain symbolic or explicitly illustrative. **NO STACK / NO POWER**.


## 2026-12-01 — capacitor-input six-diode phase-current model: independent source review

- K. L. Lian, B. K. Perkins and P. W. Lehn, “Harmonic Analysis of a Three-Phase Diode Bridge Rectifier Based on Sampled-Data Model,” IEEE Transactions on Power Delivery, Vol. 23, No. 2, April 2008, pp. 1088–1098, DOI 10.1109/TPWRD.2008.917671. Fig. 1 shows three phase sources, series R/L, six-diode bridge and capacitive DC smoothing. It develops time-domain CCM/DCM models and notes timestep/simulation-length dependence. Its equivalent-resistor load is not a direct validation of this constant-power-load waveform.
- PLECS, “Three-Phase Diode Bridge Rectifier — PLECS Demo Models”: https://docs.plexim.com/plecs-demos/basic-topologies/three-phase-diode-bridge-rectifier/ . Capacitive/inductive loads are distinct. With zero grid inductance V_DC,avg=3×V_LL,peak/π; finite grid inductance creates finite commutation intervals and reduces average output. At 380 V line-line RMS, the zero-L limit is 513.180 V, not the finite-R/L loaded waveform target.
- PLECS 5.0, “Diode Rectifier (3ph)”: https://docs.plexim.com/plecs/latest/components-by-category/dioderectifier/ . Six individual diode probe vectors (voltage, current, conductivity, conduction loss and switching loss) support individual branch-current observation, not six unconstrained dynamic states.
- A. Di Gerlando et al., “Comprehensive steady-state analytical model of a three-phase diode rectifier connected to a constant DC voltage source,” IET Power Electronics 6(9), 2013, pp. 1927–1938, DOI 10.1049/iet-pel.2013.0026. Reports 2/0, 2/3/2/0, 2/3 and 3/3 conduction patterns for its constant-DC-source system and experimental validation with a parallel capacitive-resistive DC bus. The analytical formulation is for a constant DC voltage source, not this project's constant-power load.
- Correct state count: three phase currents constrained by i_a+i_b+i_c=0 have two independent electrical degrees of freedom; six diode branch currents are resolved individually under diode direction/complementarity.
- Optional waveform output exposes all six individual diode branch-current traces in addition to bus, rectifier, capacitor and phase currents; the regression compares each branch trace against the RK4 reference.
- New model uses midpoint integration and a separately coded RK4 reference. Preliminary dt=0.50→0.25 µs current/ripple metrics vary about 1.7–4.7%; RK4 vs midpoint at 0.25 µs differs about 1.5–5.2%. This is numerical-method cross-check, not external waveform validation.
- Legacy three_phase_cap_input.py remains a line-pair, one-group-at-a-time hybrid and is not relabelled as the full branch-current model.


### Chapter 07 independent active-set numerical benchmark — 2026-12-01
- Internal reference implementation: evals/three_phase_cap_input_active_set_reference.py. It independently enumerates upper/off/lower diode states per phase and solves the floating DC-negative node by KCL. It does not reuse the production neutral-node bisection. This is an independent code formulation for the same idealized topology and constant-power load, not an external publication, PLECS run or measured dataset.
- Regression compares aligned bus, rectifier, capacitor and phase-current waveforms. Limits: VDC waveform RMS error <1%; current waveform RMS error <12%; scalar metrics <8%; per-sample KCL and diode complementarity. CI run 46606322278 passed all 105 tests.
- Timestep convergence is checked at 0.50 / 0.25 / 0.125 µs, with coarse-to-fine key metric deviation <10% and medium-to-fine <6%. A 1.0 µs trial failed DC-link ripple comparison by 17.68% against 0.25 µs and is explicitly rejected for this case.
- Lian, Perkins and Lehn (2008), DOI 10.1109/TPWRD.2008.917671, pp. 1088–1098: sampled-data time-domain steady-state model for six-pulse capacitor-filtered rectifier with AC R/L, diode forward-bias turn-on and current-zero turn-off constraints; it solves switching instants for DCM/CCM. Its DC load is an equivalent resistor, unlike the present constant-power load. Use it as a method/topology reference and create a matched resistive-load case before any direct numerical comparison.
- PLECS demo model, “Three-Phase Diode Bridge Rectifier”: https://docs.plexim.com/plecs-demos/basic-topologies/three-phase-diode-bridge-rectifier/ . It explicitly separates capacitive and inductive load modes, identifies finite grid inductance as a finite commutation interval, and gives the zero-grid-inductance average-voltage limit. No PLECS executable result was generated for this project.
- External PLECS waveform validation, matched analytical waveform reproduction, longer periodic steady state and current-zero event timing/hysteresis sensitivity remain OPEN. Do not promote numerical code-to-code agreement to external validation.

### Lian, Perkins and Lehn (2008) — matched equivalent-resistive-load DCM benchmark

K. L. Lian, B. K. Perkins, and P. W. Lehn, “Harmonic Analysis of a Three-Phase Diode Bridge Rectifier Based on Sampled-Data Model,” *IEEE Transactions on Power Delivery*, vol. 23, no. 2, Apr. 2008, pp. 1088–1096, DOI: 10.1109/TPWRD.2008.917671. Public author-hosted PDF: https://www.ele.utoronto.ca/wp/wp-content/uploads/2014/11/K_L_Lian-J27.pdf

- Circuit description, pp. 1088–1089: balanced three-phase six-pulse diode bridge, capacitor DC filter, per-phase AC choke R/L, equivalent resistive DC load R_L.
- DCM formulation, pp. 1089–1091: conduction interval with two diodes, nonconduction interval with capacitor discharge through R_L; turn-on forward-bias constraint and turn-off current-zero constraint; one-sixth-period steady-state symmetry.
- DCM example, p. 1094, Table I: R=0.001 Ω, L=0.1 mH, C=1000 µF, R_L=25 Ω; phase sources 120√2 sin(377t) and ±120° shifts. Sampled-data results: γ=7.2553×10⁻⁴ s, η=1.6030×10⁻³ s, v_dc(γ)=284.7951 V. PSCAD/EMTDC comparison: γ=7.3927×10⁻⁴ s, η=1.6355×10⁻³ s, v_dc(γ)=284.7908 V.
- Scope limitation: the paper's DCM/CCM sampled-data solution and its PSCAD comparison are the external reference. The repository's pure-Python periodic segment-map/RK4 implementation is a separately coded reproduction of the DCM switching constraints and Table I targets, not the paper's exact Newton/Jacobian implementation, not an executed PSCAD/PLECS run, and not measured hardware data.
- Load-model distinction: the paper uses R_L; the earlier repository six-diode example uses constant power. Direct numerical waveform equivalence is invalid until load laws and all source/diode/initial conditions are matched.
- Evidence status: regression implementation added; exact-head CI and re-fetch review pending.

### Follow-up — full six-diode resistive-load implementation boundary

The repository now has two separate but complementary artifacts:
1. `evals/lian_2008_resistive_load_reference.py`: reduced one-sixth-period two-diode DCM periodic map that targets Lian et al. Table I.
2. `evals/three_phase_cap_input_six_diode.py` plus `evals/three_phase_cap_input_active_set_reference.py`: full three-phase current-state/six-diode branch-current numerical models with a selectable `equivalent_resistive` load law. Their mutual comparison is independent active-set MNA cross-validation, not direct reproduction of the paper's reduced sampled-data state-space formulation.

For the full model, (P_{load}=V_{dc}^2/R_L) and (i_{load}=V_{dc}/R_L). The existing constant-power default remains (P_{load}=P_0), (i_{load}=P_0/V_{dc}). The two load laws must never be conflated. Full-model resistive-load CI evidence is pending.

### Figure digitization supplement — DCM harmonic comparison

- Figure 10, printed p.1093: Sampled-Data Model complex current space-vector harmonics, x-axis orders −17, −11, −5, 1, 7, 13, 19; linear amplitude axis 0–14 A. Approximate raster reads (A): 0.95, 5.10, 11.10, 13.30, 9.30, 3.20, 0.90.
- Figure 11, printed p.1094: Sampled-Data Model DC-link voltage harmonics, x-axis orders 0, 6, 12, 18; logarithmic amplitude axis 0.01–400 V. Approximate raster reads (V): 285, 7.8, 1.55, 0.22.
- These are manually digitized plot estimates, not tabulated paper data. Regression tolerances explicitly include raster/bar/axis reading uncertainty: current max(0.25 A, 6%); voltage 10 V / 1.0 V / 0.25 V / 0.05 V respectively.
- Repository harmonic reconstruction repeats the reduced 60° DCM segment over six sectors, maps the conducting phase pair into a Clarke complex space vector, and calculates complex Fourier coefficients. It is a model-to-figure digitization check, not a direct author-data comparison.

### Numerical waveform measurement and event-time supplement

- Reduced DCM waveform samples are event-grid samples, not uniformly spaced at every interval. Mean and RMS statistics must use actual timestamp spacing.
- For a piecewise-linear segment with endpoint values a,b and duration Δt: integral(y dt)=Δt(a+b)/2; integral(y² dt)=Δt(a²+ab+b²)/3. These exact segment formulas support the documented time-weighted mean/RMS metrics.
- Full six-diode current-zero timestamps are linearly interpolated across each sign crossing. Exact zero at the right endpoint is included; a zero-valued left endpoint moving away from zero is not counted twice.
- The 0.50/0.25/0.125 µs event convergence regression and diagnostic hysteresis no-feedback test use the matched 120 V phase-RMS, 60 Hz, 1 mΩ, 0.1 mH, 1000 µF, 25 Ω resistive-load condition. They are numerical model tests, not physical switching measurements.

### Primary paper locator and figure-read correction

K. L. Lian, B. K. Perkins, and P. W. Lehn, “Harmonic Analysis of a Three-Phase Diode Bridge Rectifier Based on Sampled-Data Model,” IEEE Transactions on Power Delivery, vol. 23, no. 2, pp. 1088–1096, April 2008, DOI: 10.1109/TPWRD.2008.917671. Author-hosted PDF: https://www.ele.utoronto.ca/wp/wp-content/uploads/2014/11/K_L_Lian-J27.pdf. DCM parameter set and Table I are on printed p.1093; Fig. 10 is on p.1093; Fig. 11 is on p.1094. The zero-order Fig. 11 DC component is approximately 290 V from the plotted bar (the y-axis major grid reaches 300 V); 290 V replaces the earlier 285 V rough read. Harmonic bar estimates remain plot-digitization approximations, not tabulated values.


### Matched reduced-DCM / full six-diode MNA waveform and harmonic cross-check

- The Lian reduced reference is a one-sixth-cycle DCM map with two conducting diodes, source loop 2R_s/2L_s, and resistive DC load. It is kept distinct from the full three-phase six-diode model.
- For a phase-aligned comparison, the full production and independent active-set solvers accept phase_angle_rad; default 0 preserves the original phase origin, while −π/6 aligns the Lian line-to-line time reference. The full model starts at the reduced model's periodic DC bus boundary.
- The full model's VDC, rectifier-current and capacitor-current traces are compared with the repeated 60° DCM segment. All three phase currents and six polarity-resolved diode branch currents are compared between the production midpoint solver and independently formulated active-set RK4 MNA.
- Harmonics are computed from the Clarke complex space vector at h=−17,−11,−5,1,7,13,19 and the DC-link voltage at h=0,6,12,18. A synthetic balanced fundamental / sixth-order DC ripple test validates amplitude normalization. The earlier candidate used 12,000 samples per 60-Hz cycle; the verified Lian-matched regression now uses 30,000 samples per 60-Hz cycle.
- This is an analytical/code-to-code benchmark under ideal diode and matched resistive-load assumptions, not a PLECS/PSCAD execution or measurement. The reduced DCM model's two-diode mode does not establish equivalence to full MNA when three-diode overlap, CCM, reverse recovery or parasitic effects occur.


### 2026-12-02 — Lian 30k exact-head regression and KiCad evidence

**Source/model basis:** K. L. Lian, B. K. Perkins, and P. W. Lehn, “Harmonic Analysis of a Three-Phase Diode Bridge Rectifier Based on Sampled-Data Model,” IEEE Transactions on Power Delivery, vol. 23, no. 2, pp. 1088–1096, April 2008, DOI 10.1109/TPWRD.2008.917671. Table I switching instants and turn-on bus voltage are tested by the separate reduced two-diode DCM reference; the 30k matched regression compares the full six-diode model against the reduced DCM waveform at the matched DCM operating point. This is not a PLECS/PSCAD run or hardware measurement.

**Exact evidence:** Push run #1294 / 46777546941 on SHA 71e8be158f4ac432f2b0efda4b17956512bc795c logged the isolated Lian test as success (1 test / 7.401 s). Relative RMS errors were VDC 0.0009337089, rectifier current 0.0361232701 and capacitor current 0.0474434970, each below its unchanged 0.01 / 0.12 / 0.12 limit. The earlier 12,000-sample capacitor-current error 0.1252814657 remains a historical failure; it is not replaced or averaged away.

**KiCad evidence on the same SHA:** 43 schematic pin-to-net assignments across 13 components and matching 43 PCB pad-net assignments across 13 footprints. ERC: 0 violations (0 errors / 0 warnings). DRC: 0 geometry violations, 37 unconnected pads and 0 footprint errors. The 37 unconnected pads are explicitly expected at the placement-only NO STACK / NO POWER checkpoint; no copper routing is claimed. Artifact ID 15557500511 contains the exported netlist and ERC/DRC reports.

**CI limitation:** overall Push run Completed / Cancelled because scaffold did not complete within its 30-minute bound. The repository contract test itself failed because it expected the previous 15-minute timeout; the workflow now intentionally uses 30 minutes. Correct the stale assertion to 30 without removing it. Full-suite completion and PR-triggered CI remain unverified. Preserve the reduced two-diode DCM / full six-diode MNA boundary, six branch-current complementarity, three-wire KCL and Q_rr stress-only/no-feedback.


## 2026-12-02 — source review evidence: Push run #46788590952

- Candidate SHA `4b248f6d550101f12405e1ed2648cddb82e7fc32`; Push run #46788590952 completed `cancelled` at the scaffold 30-minute limit. Lian regression and KiCad jobs succeeded; scaffold contract unittest did not complete.
- Lian matched-waveform regression: 30,000 samples / 60-Hz line cycle; relative RMS errors VDC 0.0009337089330984141, rectifier current 0.0361232700602991, capacitor current 0.04744349699772158. Existing acceptance thresholds unchanged.
- KiCad CI evidence: 43 schematic pin-to-net assignments and 43 corresponding PCB pad-net assignments across 13 components/footprints; ERC 0 errors/0 warnings; DRC 0 geometry violations, 37 expected unconnected pads at placement-only checkpoint, 0 footprint errors. No copper routing.
- Scaffold log evidence: repository structure/table checks and 100-pin F280039C symbol electrical-type audit passed. The Qrr stress-only/no-feedback unittest completed 'ok' before job cancellation at 02:06:56 UTC. The next name-sorted resistive-load current-zero timing test is the first isolated candidate, but buffered progress output prevents confirming the active test. No final unittest summary. C syntax, schema/provenance, parameter-store and payload-codec stages were skipped.
- This run supplies software regression/CI evidence only. PR-triggered CI for this exact SHA was not found. Do not promote a skipped/unverified check to a pass.

**Next evidence action:** profile the Q_rr waveform-invariance test in isolation and preserve its no-feedback assertion. The repeated long runtime is a diagnosis lead, not a proven cause. Keep six-diode KCL/branch complementarity, reduced two-diode DCM vs full six-diode MNA, and **NO STACK / NO POWER**.


## 2026-12-02 — correction: Qrr test passed; next candidate is resistive event timing

Full scaffold logs for both cancelled runs #46788590952 (SHA 4b248f6d...) and #46792811794 (SHA 92552170...) show 'test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok'. Qrr completed; it was not the test left running. The earlier diagnosis naming Qrr as the stall was incorrect and is superseded by this note.

The earlier claim that the resistive current-zero test was the next method is superseded. unittest sorts test method names lexicographically; after Qrr, the next method is `test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence`, which performs three 3-cycle simulations including a fine-step RK4 reference. It is the primary stall-isolation target, not a confirmed root cause. The resistive current-zero timing test appears later and remains a separate known convergence failure.

Corrective CI instrumentation: the full suite now runs as 'python -u -m unittest ...' to expose test starts immediately; a separate 5-minute 'resistive-zero-event-probe' repeats the exact three calls and event-time convergence assertions with per-run wall-time output. The separate 5-minute Qrr probe remains a no-feedback invariant check, not a stall diagnosis. No solver equations, test coverage, timesteps, tolerances or thresholds were weakened. Full-suite summary is still absent; later C syntax/schema/host-test stages remain unverified on the cancelled runs.


### Chapter 07 — regenerative DC-link energy exercise (2026-12-02)

| Claim | Primary support | Cross-check / derivation | Scope and limitation |
|---|---|---|---|
| Capacitor stores E = 1/2 C V²; a returned energy ΔE raises the bus according to V₂ = √(V₁² + 2ΔE/C) | First-principles work integral dE = v dq with q = C v; derivation is shown in Chapter 07 | Independent arithmetic recomputation: 470 µF at 500 V stores 58.75 J; +20 J gives 78.75 J and V₂ = 578.8837 V | Mathematical identity for an ideal capacitor; no ESR, ESL, leakage, bus load, switching loss or control dynamics included |
| Energy margin to a voltage ceiling | Same energy identity, ΔE_allow = 1/2 C (V_limit² − V_initial²) | For the hypothetical 550 V ceiling, margin is 12.3375 J and the 20 J example leaves 7.6625 J for another path | 550 V and 20 J are teaching assumptions only, not AEL-002 ratings or a brake-chopper threshold |
| Motor-generated energy can raise the DC bus and needs an intentional energy path | TI SLVAF66, *System Design Considerations for High-Power Motor Driver Applications*, June 2021, §7.1.2–7.1.3, pp.20–21: https://www.ti.com/lit/an/slvaf66/slvaf66.pdf | Omron servo braking resistor knowledge base: https://automation-knowledge-base.omron.eu/support/solutions/articles/103000420674-servo-using-braking-resistors | TI note illustrates a low-voltage DRV8x motor-driver application and external active brake; qualitative principle only, not a high-voltage servo-drive design. Omron source is general servo guidance, not an iX7 model manual. |
| Capacitor storage, brake resistor dissipation and regenerative supply return are different system paths | TI SLVAF66 §7.1 and Chapter 07 energy balance | Energy conservation; AFE reverse power requires a bidirectional active front end and grid interface, not a diode bridge | The exercise lists possible paths but selects no topology, resistor, chopper, AFE or protection settings |
| Net energy delivered to the DC-link capacitor is regenerative bus energy minus concurrent load, losses and other sinks | First-law energy balance and ideal capacitor identity, derived in Chapter 07 | Recompute V₂ from V₁² + 2×ΔE_C/C; the example's +20 J assumes all other terms are zero | Mechanical kinetic-energy reduction is not automatically equal to energy delivered to the capacitor; conversion efficiency and parallel energy paths must be accounted for |

Numeric check: E₁=58.75 J; E₂=78.75 J; V₂=578.8837387 V; ΔE_allow(500→550 V)=12.3375 J; E_excess=7.6625 J. All example values are hypothetical and not product specifications. Chapter 07 source review remains open for independent publication-level cross-check and full chapter claim audit.


### 2026-12-02 — full-suite cancellation candidate corrected by unittest method order

The complete log for run #46796443921 (SHA `3dd6008fa3837f11bccd2cd0c345c0cc202aa7e5`) ends after `test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok` at 02:39:49 UTC and is cancelled at 03:09:22 UTC without a unittest summary. Method-name inspection of `SixDiodeCapacitorInputTests` confirms the next lexicographic method is `test_same_equations_rk4_integrator_crosscheck_and_timestep_convergence`, not the resistive current-zero test. This RK4 test performs three 3-cycle simulations (midpoint 0.50 µs, midpoint 0.25 µs with waveform capture, RK4 0.25 µs with waveform capture) and many RMS comparisons. Its isolated run completed in 32.854 s (5.217 s / 10.532 s / 17.105 s per stage), so it is ruled out as the 30-minute stall cause. The next sorted method is test_independent_active_set_mna_reference_matches_dynamic_waveforms, followed by test_three_level_timestep_refinement; the corrected full-suite heartbeat must localize any later delay. The resistive current-zero assertion remains a separate failure. Qrr passed; the Qrr probe import failure belongs only to the older SHA where the import path was not yet fixed.


### AEL-002 — F280039C ADC reference mode and VREF capacitor review (2026-12-02)

| Claim | Exact primary source | Cross-check | Scope / status |
|---|---|---|---|
| PZ100 VREFHI pins 24/25 and VREFLO pins 26/27; at least 2.2 µF directly between VREFHI and VREFLO close to MCU in either reference mode | TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, Table 5-1 and §6.13.3.2.1: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | TI F2800x Hardware Design Guide SPRACZ9A Rev. A, §3.3.3: https://www.ti.com/lit/an/spracz9a/spracz9a.pdf | Exact target datasheet controls pin numbering and limits. C11 now captured in schematic/placement PCB; exact PR CI #46808670972 verified 47/47 schematic/PCB nets, ERC 0/0, DRC 0 geometry and 40 expected unrouted pad islands. Provisional TDK C2012X7R1A475K125AC candidate (4.7 µF, 10 V, X7R, 0805) selected; approval-sheet worst-case effective C and final MPN release remain open. |
| Internal ADC reference ranges | TI SPRSP61C Rev. C, §6.13.3.2.1: internal 2.5-V range and internal 3.3-V range; internal VREFHI pin voltages differ from ADC full-scale range | TI SPRACZ9A Rev. A, §3.3.3 | 3.3-V conversion range uses about 1.65 V at VREFHI; 2.5-V conversion range uses about 2.5 V at VREFHI. Do not confuse ADC full-scale range with VREFHI voltage. |
| DriverLib reference selection and common reference configuration | TI C2000 DriverLib F28003x ADC API, `ADC_setVREF`, `ADC_ReferenceMode`, `ADC_ReferenceVoltage`: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html | TI SPRACZ9A §3.3.3 | Firmware must select one common reference configuration for all ADC instances; actual selection awaits sensor range, accuracy, analog source impedance and calibration decisions. |

Design boundary: no external reference IC or sensor scaling is selected. C11 now uses a provisional 0805 land pattern for TDK C2012X7R1A475K125AC. TDK's typical reference curve shows about -8% at 3.2 V, but approval-sheet confirmation of at least 2.2 µF effective capacitance across bias/temperature/tolerance is still required before release. AGND–GND tie remains unresolved. **NO STACK / NO POWER**.


| C11 provisional VREF bypass capacitor: TDK C2012X7R1A475K125AC | TDK official product page: https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C2012X7R1A475K125AC | TDK characterization sheet: https://product.tdk.com/en/system/files/dam/doc/product/capacitor/ceramic/mlcc/charasheet/c2012x7r1a475k125ac.pdf | Product page lists 4.7 µF ±10%, 10 V, X7R, 0805 (2.00×1.25×1.25 mm), Production. Reference curve shows about -8% at 3.2 V; curve is typical/reference only. Candidate, not final approval; verify guaranteed effective C ≥2.2 µF with manufacturer approval sheet. The thinner K085AC is NRND and its alternate interchangeability is not guaranteed: https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C2012X7R1A475K085AC |

### C11 footprint geometry / qualification caveat

TDK product data for C2012X7R1A475K125AC classifies it as Commercial Grade, AEC-Q200 = NO, with reflow land-pattern ranges PA 0.90–1.20 mm, PB 0.70–0.90 mm, PC 0.90–1.20 mm. The current AEL_Passives 0805 footprint uses the midpoint of the TDK reflow PA/PB/PC ranges: pad gap 1.05 mm, pad width 0.80 mm, pad length 1.05 mm (pads 0.80×1.05 mm, centers ±0.925 mm). Exact KiCad DRC and assembly review remain required. Do not use this candidate if automotive qualification is required.


TDK land-pattern diagram cross-check: TDK C Series Open Mode Design catalog B11, “Recommended Soldering Land Pattern” (C2012 / EIA 0805), diagram maps A to the gap between the two lands, B to land width, and C to land length: https://media.digikey.com/pdf/Data%20Sheets/TDK%20PDFs/C_Series_OpenMode_B11.pdf#page=14. The candidate-specific product page provides PA/PB/PC reflow ranges. The footprint uses their midpoints (A/PA 1.05 mm, B/PB 0.80 mm, C/PC 1.05 mm).

## 2026-12-02 — iX700M DC24V control-power architecture (official presentation; manual access blocked)

| Claim | Primary source / exact location | Supported scope | Not established |
|---|---|---|---|
| iX700M control-power interface is shown as DC24V/DC24G | LS Mecapion, *서보 드라이브 신제품 소개(iX7M, iX700M)*, 2024-04-01 presentation, “iX700M Series_Modular Servo Drive” connection-view slide | Official presentation identifies separate DC24V/DC24G control-power input terminals | Input tolerance, current/power, polarity protection, startup/hold-up/brownout, isolation and exact order-code applicability |
| iX700M Converter Unit uses 3-phase AC380–480V main input, produces DC535–675V bus, and passes separate DC24V control power through bus-bar | Same official presentation, Converter (Power) Unit and Drive Unit descriptions | Architecture-level description of the shown iX700M modular family | Exact Ver.1.4 manual details, power sequencing, insulation boundary, safety classification, EMC/transient and ambient limits |
| iX700M Ver.1.4 manual is published/listed but not inspectable via official attachment endpoint in this pass | LS Mecapion official detail page https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12652; attachment `[LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf`, uploaded 2026-09-16 | Confirms official title/revision and attachment metadata | PDF body; C1/C2 specification; whether any C1/C2 terminals are present; voltage tolerance, startup and isolation |

**Review disposition:** the 2024 official presentation is an alternative inspectable LS source and supports nominal DC24V/DC24G control power for the iX700M architecture shown. It does not support a C1/C2 rating and must not be silently rewritten as one. The Ver.1.4 manual download link returned an error page stating “잘못된 접근입니다”. Keep all missing details TBD. Do not transfer the iX700M DC24V fact to iX7NH/iX7M or AEL-002. AEL-002 upstream source contract remains TBD pending its own product requirement.

Source URL: https://sol.ls-electric.com/uploads/document/17120093352290/%5BLS%2BELECTRIC%2B%EC%98%A4%ED%94%88%EC%84%B8%EB%AF%B8%EB%82%98%5D%2B%EC%84%9C%EB%B3%B4%2B%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C%2B%EC%8B%A0%EC%A0%9C%ED%92%88%2B%EC%86%8C%EA%B0%9C%2BiX7M_iX700M_LS%EB%A9%94%EC%B9%B4%ED%94%BC%EC%98%A8.pdf



### iX700M Ver.1.4 attachment access reproduction — 2026-12-02

- Official LS Mecapion Servo index identifies “iX700M DRIVE 400[V] 매뉴얼 Ver1.4” (list item 18). Its detail page is `https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12652`, posted 2026-05-26 17:15. The attachment metadata names `[LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf`, DATE 2026-09-16 11:07:12 (note the post date and attachment date differ).
- Followed the official attachment link. The resolved download endpoint is `https://lsmecapion.com/bbs/download.php?bo_table=manual&no=0&sca=Servo&wr_id=12652`; the returned official error page states “잘못된 접근입니다.” The PDF bytes/body were not obtained or reviewed.
- The separate inspectable 2024-04-01 LS Mecapion iX7M/iX700M presentation remains the only usable official iX700M auxiliary evidence in this review: DC24V/DC24G terminals; separate from 3-phase AC380–480V main input and DC535–675V DC link. It does not provide input tolerance, current/power, startup/hold-up/brownout, transients/EMI, ambient or isolation, and does not call the interface C1/C2.
- Review disposition: Ver.1.4 source-access blocker persists. Do not infer missing data from the presentation, iX7NH/iX7M, or AEL-002 requirements. Keep all missing electrical/interface details TBD.



### Additional official iX700M catalogue access check — 2026-12-02

- LS Mecapion official Servo catalogue post identifies **iX700M Catalogue KR/EN (2025 July)**: `https://lsmecapion.com/bbs/board.php?bo_table=catalog&sca=Servo&wr_id=12110`. The post metadata lists Korean and English attachments `iX700M 브로셔 최종KR_251205.pdf` and `iX700M 브로셔 최종EN_251205.pdf`, both 10.7 MB and dated 2025-12-05.
- Followed both official attachment links. The Korean download endpoint `https://lsmecapion.com/bbs/download.php?bo_table=catalog&no=0&sca=Servo&wr_id=12110` and English endpoint `https://lsmecapion.com/bbs/download.php?bo_table=catalog&no=1&sca=Servo&wr_id=12110` both returned the official error page “잘못된 접근입니다.” The catalog PDFs were not inspected.
- This adds a second official attachment-access blocker; it does not add new electrical specifications. Continue using only the inspectable 2024 presentation's bounded DC24V/DC24G comparator fact. All missing input tolerance/current/power/startup/hold-up/brownout/transient/EMI/ambient/isolation data and C1/C2 mapping remain TBD.


## 2026-12-02 — AEL-002 iX7 benchmark and provisional product baseline

| Claim group | Primary source | Cross-check | Scope / limitation |
|---|---|---|---|
| iX700M 380–480-V, 4.5–75-kW product family; iX7M 200–240-V, 0.2–1-kW family; iX7NH 100–120/200–240-V, 0.1–15-kW family | LS Mecapion official drive product table: https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive | LS official manual index and model-specific manual posts: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo | Product family table is not an exact SKU rating sheet. Do not merge model-specific input/output claims. Accessed 2026-12-02. |
| iX7NH internal functional blocks: rectifier/DC link/regeneration/inverter/current sensing/control supply/encoder/EtherCAT/STO | LS ELECTRIC-hosted iX7NH Korean manual Ver1.1, §3.3 block diagram, PDF p.67: https://sol.ls-electric.com/uploads/document/16401412453260/_LSMecapion_%20iX7NH_KOR_Ver1.1_210830.pdf#page=67 | iX7NH English manual block diagram and terminal description: https://cdn.automationdirect.com/static/manuals/lselectric/ix7nhusermanual.pdf | Ver1.1 is not the latest Ver1.7 manual. Functional architecture reference only; do not copy terminal map or infer iX700M/iX7M specifications. |
| iX7M manual existence and revision | LS Mecapion official iX7M DRIVE manual Ver1.3 post and attached PDF listing: https://lsmecapion.com/bbs/board.php?bo_table=manual&page=1&sca=Servo&spt=-12645&wr_id=12633 | LS official product table | Attachment download endpoint was inaccessible to this review tool; detailed iX7M manual values are not claimed as read. |
| iX700M 400-V family and product type direction | LS Mecapion official iX700M product page and official manual index | LS official product table and iX700M catalogue listing | Product family-level facts only. Exact iX700M manual body was not independently extracted in this review. |
| Single-phase iX7M/iX7NH input wiring example | LS ELECTRIC-hosted Technical Data for iX7 Series with 230-V single phase, 2025-03-11, wiring page 5: https://sol.ls-electric.com/uploads/document/17416883819620/Technical%2BData%2Bfor%2BiX7%2BSeries%2Bwith%2B230VAC%2Bsingle%2BPhase%2B2025.03.11.pdf#page=5 | LS iX7NH manual block diagram | Applies to the 230-V single-phase example shown; not transferable to 380-V iX700M. |
| AEL 1P220 1-kW / 380-V bus and 3P380 5-kW / 650-V bus, 24-V auxiliary input, 16-kHz PWM, 5-mΩ shunt, 150%/3-s overload target | AEL2-PB-001 Rev.A project assumptions and explicit calculations | Cross-checked against the above LS product-family envelope and TI TIDA-010025 / selected device data sheets as candidates | These are AEL_ASSUMPTION / MODEL_DERIVED design-start values, not LS ratings, not measured, not certified and not a released BOM. Replace after motor/load/thermal/EMC/safety design review. Accessed/created 2026-12-02. |

**Review note:** LS official manual attachment download for iX7M/iX7NH model-specific current manual revisions was not consistently accessible through the review interface. The review therefore uses the official product-family table, accessible LS-hosted technical block diagram and single-phase application note, and records exact limits not extracted from the current model manual as unresolved. AEL-002 design work proceeds using explicitly labeled AEL_ASSUMPTION values rather than silently treating them as LS specifications.

## 2026-12-02 — LS iX7 manual index re-check (metadata only)

| Model | Official index entry | Attachment metadata visible | Evidence boundary |
|---|---|---|---|
| iX700M | DRIVE 400[V] Ver1.4; listed 2026-05-26 | PDF body not inspected | Listing/title/date only; no terminal/input/current/power/sequence/isolation claims |
| iX7M | DRIVE Ver1.3; entry 2023-10-24 | iX7M_KOR_Ver1.3_260605.pdf; attachment 2026-06-05 | Metadata only; no PDF body claim |
| iX7NH | DRIVE 200[V] Ver1.7; entry 2021-05-14 | iX7NH_KOR_Ver1.7_260605.pdf; attachment 2026-06-05 | Metadata only; never transfer values to other families |

Official LS sources: https://www.lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo ; https://lsmecapion.com/bbs/board.php?bo_table=manual&page=1&sca=%EC%84%9C%EB%B3%B4%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C&spt=-12630&wr_id=12633 ; https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=%EC%84%9C%EB%B3%B4%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C&wr_id=12433 ; https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive

Index metadata confirms model families and attachment names/dates only. Detailed electrical specifications remain unresolved until each exact PDF body is read.
## 2026-12-02 — LS servo family source review (PDF body access limited)

### Official product table — family-specific, not interchangeable

LS Mecapion's official Drive product table lists:
- iX700M: AC 380–480 V, 4.5–75 kW, rated current 16.1–168 A.
- iX7M: AC 200–240 V, 0.2–1 kW, rated current 1.7–6.75 A.
- iX7NH: AC 100–120 V and AC 200–240 V, 0.1–15 kW, rated current 1.4–76.0 A.
Source: https://www.lsmecapion.com/bbs/board.php?bo_table=pd_drive

### Manuals identified independently

| Family | Manual | Official attachment metadata | PDF body status |
|---|---|---|---|
| iX700M | DRIVE 400[V] Ver1.4 | Page 2026-05-26; attachment [LSMecapion] iX700M_KOR_Ver1.4_260915.pdf.pdf, 12.3 MB, 2026-09-16 11:07:12 | Download endpoint returned "잘못된 접근입니다"; body not inspected |
| iX7M | DRIVE Ver1.3 | Page 2023-10-24; iX7M_KOR_Ver1.3_260605.pdf, 12.4 MB, 2026-06-05 11:48:11 | Download endpoint returned "잘못된 접근입니다"; body not inspected |
| iX7NH | DRIVE 200[V] Ver1.7 | Page 2021-05-14; iX7NH_KOR_Ver1.7_260605.pdf, 19.5 MB, 2026-06-05 11:47:26 | Download endpoint returned "잘못된 접근입니다"; body not inspected |

Official pages:
- Index: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo
- iX700M: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12652
- iX7M: https://lsmecapion.com/bbs/board.php?bo_table=manual&sca=Servo&wr_id=12633
- iX7NH: https://lsmecapion.com/bbs/board.php?bo_table=manual&page=1&sca=%EC%84%9C%EB%B3%B4%EB%93%9C%EB%9D%BC%EC%9D%B4%EB%B8%8C&spt=-12629&wr_id=12433

### Evidence boundary

The official family table differentiates iX700M 400-V, iX7M 200-V and iX7NH 100/200-V variants. This is family-level product evidence only. Do not infer detailed input current, control supply, terminal assignment, protection threshold, EMC, regeneration or derating from the manual title/table. Never transfer ratings between model families. Obtain exact PDFs through an accessible official channel before model-specific claims are approved.

## 2026-12-02 — PWR model tranche, DRC root-cause inspection and CTRL-02 interface correction

- PWR-01 1P220 bridge+boost PFC calculation study and ideal analytical script added. PWR-02 3P380 AFE averaged dq/RK4 model and host tests added. AFE nominal current recalculated to 7.91 Arms (not 8.08 A); d-axis peak target 11.08 A and ωLi_d 8.35 V for stated assumptions. PWR-02 study corrected accordingly.
- Ran independent numerical checks in the analysis runtime: PWR-01 nominal current 4.833 A, 50 Hz DC bus ripple 17.823 Vpp, ideal boost ripple estimate 0.974 A; PWR-02 averaged loop converged to id error 0.00061 A and iq≈0 A in the ideal model. These are software/model checks, not CI or physical evidence.
- Added dedicated pwr-model-validation job to CI so the two study scripts and four host tests run independently of the long full unittest suite.
- Inspected exact old KiCad DRC artifact 15585033065 from Push #1629. It identifies the single lib_footprint_mismatch: C11 footprint C_0805_2012Metric at (90.5,107.0) mm. Library C_0805_2012Metric.kicad_mod contains the Capacitor_SMD 3D model reference, while the embedded PCB C11 copy lacked that model entry. Updated the C11 embedded footprint to include the matching model declaration. This is a targeted candidate fix; exact-head KiCad DRC must confirm.
- The same DRC report contains 40 unconnected pads, including U1/C11 ADC_VREFHI_TBD pad connections and multiple decoupling pads. These are existing placement-stage unrouted nets and are not being waived or treated as completed routing.
- Raw event probe log: raw sign-change counts 9,952 / 19,881 / 39,980 for dt 0.5 / 0.25 / 0.125 µs; ordered keys diverge at index 6 then index 0. The event detector records every sign change of each phase current between adjacent integration steps; repeated near-zero polarity crossings are likely contaminating the raw event stream, but the physical cause is not yet proven. Preserve assertions. Next inspect current magnitude around each crossing and compare with independent MNA conduction-set transitions; do not replace the raw test with a weaker one.
- CTRL-02 design contract corrected: two ISO7741F-class devices provide only six forward plus two reverse channels, insufficient for six PWM + separate GATE_EN + latch clear. Updated candidate count to three 3-forward/1-reverse isolators (9F/3R), using 8 forward channels and leaving one provisional spare. Exact parts/ratings remain TBD.
- LS official product family table and three manual attachment pages checked separately. PDF body download endpoints failed with "잘못된 접근입니다"; body-level specs remain unverified.
- Native hierarchical CTRL-02/03 KiCad sheet capture remains NOT COMPLETE. Chat runtime has no kicad-cli; CI runner does. No sheet files were added without native validation.
- NO STACK / NO POWER. PR #3/#4 Open/Draft/Unmerged.


## 2026-12-04 — CTRL-02/03 physical package and analog-chain source traceability

| Source | Exact locator | Claim used | Limitation |
|---|---|---|---|
| TI ISO774x, SLLSEP4K Rev. K, https://www.ti.com/lit/ds/symlink/iso7741.pdf | §4 Figure 4-2 and Table 4-1 | DW-16 pin map, EN1 pin 7 / EN2 pin 10, output-side enable behavior | High-Z does not prove downstream gate-driver OFF; external bias, driver MPN/truth table and hardware default-OFF remain open. |
| TI AMC1300, SBAS895D Rev. D, https://www.ti.com/lit/ds/symlink/amc1300.pdf | §6 Figure 6-1 and Table 6-1 | DWV-8 pin map, differential input/output, isolation domains, nominal gain 8.2 and ±250 mV input range | 5 mΩ and 2 W shunt are assumptions, not TI ratings or a validated current rating. |
| TI OPA320, SBOS513F Rev. F, https://www.ti.com/lit/ds/symlink/opa320.pdf | §5 | DBV-5 pin map and amplifier electrical specifications | Does not validate the selected resistor network, CMRR, output swing under actual load, stability or ADC settling. |
| TI AMC1311x, SBAS786C Rev. C, https://www.ti.com/lit/ds/symlink/amc1311.pdf | §6 | DWV-8 pin map, differential output, 2 V input range and active-HIGH SHTDN pin 3 | Divider and bus envelope remain TBD; SHTDN LOW to GND1 is normal measurement enable, not fault shutdown. |

### Derived example and provenance

Matched ratios 6.98k/10k=0.698 give ideal VOUT=VREF+0.698×(OUTP−OUTN). With assumed VREF=1.65 V and differential input ±0.50 V, outputs are 1.999 V and 1.301 V. With AMC1300B nominal gain 8.2 at ±250 mV, the differential output magnitude is nominally 2.05 V; combined with the assumed 0.698 stage and 1.65 V bias, the ideal example is approximately 0.219–3.081 V. These are MODEL_DERIVED examples, not MEASURED values or a verified 3.3 V ADC interface. Do not infer CMRR without resistor tolerance/TCR data. Footprints remain blocked pending manufacturer land-pattern and system isolation geometry review. **NO STACK / NO POWER**.


| Unused digital-isolator inputs | TI technical article SSZT546, “Top 9 Design Question”, https://www.ti.com/lit/ta/sszt546/sszt546.pdf | Section “Can You Leave Unused Channel Pins on a Digital Isolator Floating?” says unused inputs should not float in applications and should be tied to the channel's default logic state; its F-suffix example ties an unused input to GND. Applied to U203 spare ISO7741F candidate inputs: INC pin 5 → GND_MCU; IND pin 11 → GND_GATE_ISO_TBD. | Article's explicit worked example is ISO7721FDWR, not ISO7741F. This is family-level design guidance; exact ISO7741F datasheet and final EMC review remain controlling. Does not establish gate-driver safe-off. |

### Exact-head KiCad failure triage — 2026-12-04

- PR run `47243032836` at SHA `7e136ecbdff949d5fbf4f58440f5a82bd5935c1e` completed with overall failure. Scaffold job `144738257559` succeeded; both `test_ael002_physical_symbol_pinmaps.py` and `test_ael002_ctrl02_ctrl03_physical_sheets.py` passed in that job. KiCad job `144738257397` failed.
- Netlist validator output showed 12 unexpected connected pins: four each on RSH_U/RSH_V/RSH_W. The child-sheet custom `SHUNT_4T` symbol has four pins (phase in, phase out, Kelvin P, Kelvin N); the validator already expected the three RSH component references but had omitted their pin contracts. Corrected the validator to expect all 12 mappings.
- Hierarchical ERC reported 18 errors and 151 warnings. Six `wire_dangling` errors were six disconnected CTRL-02 wire fragments; two duplicate UUID values were confirmed in CTRL-02 (one orphan wire UUID and one orphan global-label UUID). Removed the six disconnected fragments and one orphan global label, eliminating those demonstrated source defects. Exact-head KiCad rerun must confirm.
- Remaining six `pin_not_driven` errors were U1.17, U201.11, U202.11, U203.5, U203.11 and U3VBUS.2. U203.5/11 were unused isolator inputs; tied each to its own domain ground per TI SSZT546 family guidance. U1.17, U201/202.11 and U3VBUS.2 remain documented external/TBD inputs.
- Six `power_pin_not_driven` representatives were U201.2/.9/.16 and U3U.1/.4/.5; corrected the staged ERC allowlist and open-item register to these exact observed power-entry pins rather than stale pin numbers.
- Remaining warnings were 109 off-grid endpoints, 26 dangling external global labels and four same-local/global-label warnings. They remain tracked warnings; no warning suppression or clean-ERC claim was added.
- Commits: engineering correction `8b47bf97eba72c563d55f2aeccb472150fbe9e6a`; regression-test regex correction `0bdf6f11585713db1ce70e735141fa67535058dd`. The UUID uniqueness test's regex was corrected after source inspection; next CI must run it.


## 2026-12-04 — exact-head CI diagnosis and Kelvin-shunt contract correction

- Starting exact HEAD `e21fc134c38cbb37eef664ae1aa003e8546b13ff` was confirmed live on `agent/ael-002-48v-modular-servo-brief`. Push run #2208 / `47247735789` and PR run #2209 / `47247746277` were each inspected once; both failed only in the `scaffold` job. PR #3 and #4 remain Open/Draft/Unmerged; neither was merged.
- Both scaffold logs report 151 tests with exactly one failure: `test_four_terminal_shunt_pin_contract_is_in_strict_netlist_validator`. The validator implemented correct U/V/W four-terminal mapping through an f-string loop, while the source-contract test searched for twelve literal calls. This was an implementation/test representation mismatch, not a measured netlist pin-map defect.
- Corrected the validator to express all 12 RSH_U/V/W pin-to-net contracts explicitly, preserving strict mapping semantics. Fix commit: `1950a64ac59d63d1dbcfe8a48a14258850513342`. Branch HEAD was re-fetched and confirmed at this SHA after the commit.
- On starting SHA `e21fc134...`, both exact-head KiCad jobs succeeded: hierarchical netlist export, strict netlist validation, ERC policy and placement-stage DRC policy. DRC reports 40 expected unrouted pads, one documented C11 local library override, and zero hard geometry/clearance/silkscreen errors. ERC policy remains 13 documented errors / 178 warnings; these are not zero-error electrical sign-off. Scaffold did not pass, so the overall workflows failed.
- The independent Qrr runtime probe, RK4 cross-check, post-Qrr test slice, LIAN regression, resistive zero-event probe, MNA comparison and power-model validation jobs all succeeded on both exact starting-SHA runs.
- New commit requires its own exact-head Push and PR CI evidence; no result from `e21fc134...` transfers to `1950a64...`. Inspect each once, do not poll.
- Preserve run #7 immutable blobs: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`.
- CTRL-02 EN1/EN2 remain LOW in their respective domains; this is not gate-driver safety proof. U201/U202 fault polarity and gate-driver MPN remain unresolved. CTRL-03 10k/6.98k, ADC_BIAS_1V65_TBD, shunts, 100R/1nF RC and divider values remain provisional. No footprints until package land-pattern and isolation geometry are verified.
- TI C2000Ware 26.02.00.00.LTS headers remain export-approval gated; no 26.00 STS substitution or target adapter. Bypass generated Board_init/MCAN_SYSCFG_init; FD/BRS/loopback OFF; bounded waits; remain SW_INIT pending bus contract. No TZA/TZB or TZ routing without exact gate-driver MPN, truth table and hardware default-OFF proof.
- Safety boundary remains **NO STACK / NO POWER**: no physical assembly, energization, motor drive, flashing, HIL or external contact. Continue documentary power design, KiCad capture, firmware, simulations and education.


## 2026-12-04 — CTRL-01 100-PZ symbol/package/netlist cross-check

The complete 100-entry TI SPRSP61C Rev.C package CSV was compared against the 100 physical pin names in the KiCad `TMS320F280039C_PZ_1_1` symbol block; all 100 names and package pin numbers matched in this review. `scripts/validate_f280039c_100pz_pinmap.py` now enforces this comparison, and `scripts/validate_ael002_netlist.py` requires every U1 package pin 1..100 to be represented in the exported hierarchical netlist before checking allocated pin-to-net contracts. CI for the validator additions remains pending/queued on their exact SHAs; do not claim execution until confirmed.


## 2026-12-04 — AEL-002 device-loss model and protection evidence boundary

| Claim | Source / method | Limitation |
|---|---|---|
| MOSFET gate charge, Miller plateau and gate-drive loss | TI SLUA618A Rev. A (2017-03, revised 2018-10), Fundamentals of MOSFET and IGBT Gate Driver Circuits | General design method; exact Qg and operating point require selected MPN datasheet |
| Gate-driver protection | Infineon Gate Driver Requirements for MOSFETs, IGBTs, SiC MOSFETs and GaN HEMTs | Vendor family guidance; not selected AEL driver or gate truth table |
| MOSFET/IGBT conduction and switching energy | Exact selected device datasheet RDS(on)(Tj), VCE(sat)(I,Tj), Eon/Eoff, Qrr/Erec, Qg and SOA | No exact AEL switch MPN selected; no numeric loss or thermal sign-off |
| Single-device thermal path | Datasheet RthetaJC/Ztheta(t), interface RthetaCS and heatsink/ambient boundary | Shared heatsink requires coupled thermal model; steady state does not qualify transient overload |
| AEL loss calculator | scripts/ael002_device_loss_thermal.py; synthetic MOSFET/IGBT and thermal unit tests | Arithmetic regression only; synthetic values are not device characteristics |

Existing Chapter 14 source rows remain applicable; no vendor component selection is inferred from these generic references.


## 2026-12-04 — current trace and coupled thermal model evidence boundary

| Claim | Source / method | Limitation |
|---|---|---|
| PWR-01 boost switch/diode current RMS and edge current | scripts/ael002_switching_event_thermal.py; sampled inductor current plus gate trace | Ideal complementary partition; bridge diodes, reverse recovery, Coss and parasitic commutation excluded |
| PWR-02 six transistor/six antiparallel-diode current separation | Same script; phase-current sign plus upper/lower gate state | Positive current convention is converter pole to AC terminal; reverse-channel and real deadtime behavior remain device-specific |
| Per-device switching loss | Exact selected MPN datasheet Eon/Eoff/Qrr at matching V, I, Tj, gate resistance and test circuit | No AEL-002 semiconductor MPN selected; trace event current is not switching energy |
| Shared heatsink transient | N×N Rtheta(i,j)/tau(i,j) reduced-order thermal matrix | One pole per transfer path only; datasheet multi-pole Ztheta, interface and heatsink airflow still required |
| C11 footprint update-from-library experiment | KiCad 9.0.8 artifact contains netlist/ERC/DRC only; no board/library pair or interactive PCB editor session | Update-from-library action not yet reproduced on a disposable board copy; retain the visible warning |

No vendor device data or thermal constants are fabricated. Generic gate-driver and switching-loss source rows remain method guidance only.


## 2026-12-04 — exact MPN datasheet source review

| MPN / source | Manufacturer evidence | Used data and conditions | Evidence class / limits |
|---|---|---|---|
| Wolfspeed C3M0025065D, Rev.04 (2024-09) | [Official datasheet](https://assets.wolfspeed.com/uploads/2024/01/Wolfspeed_C3M0025065D_data_sheet.pdf), pp.2–3 Tables; p.7 Fig.21; p.8 Fig.25; p.9 Fig.27 test circuit | 650 V, RDS(on) typ 25 mΩ @25°C and 33 mΩ @175°C, ID=33.5 A/VGS=15 V; Eon/Eoff=392/238 µJ @400 V/33.5 A/175°C/Rg=2.5 Ω/VGS=-4/+15 V/FWD=C3D16065A; Qg=108 nC; RθJC=0.46 K/W | Tabulated typical values plus 25°C graph-digitized Eon/Eoff estimate ±10%; reference only |
| Wolfspeed C3D16065A, Rev.3 (2024-10) | [Official datasheet](https://assets.wolfspeed.com/uploads/2023/05/Wolfspeed_C3D16065A_data_sheet.pdf), p.2 Table, p.5 Fig.9 and diode model | VF=1.5 V typ @16 A/25°C, 2.0 V @16 A/175°C; RθJC=1.0 K/W; VT=0.94−0.001·Tj, RT=0.027+0.00028·Tj, 25–175°C; majority-carrier/no Qrr | Exact MPN model; current and Tj limits retained |
| Wolfspeed C3M0032120K1, Rev.2 (2024-10) | [Official datasheet](https://assets.wolfspeed.com/uploads/2024/06/Wolfspeed_C3M0032120K1_data_sheet.pdf), pp.2–3 Tables; p.7 Fig.21; p.8 Fig.26 | 1200 V, RDS(on) typ 32 mΩ @25°C and 55 mΩ @175°C, ID=38.9 A/VGS=15 V; Eon/Eoff=387/91 µJ @800 V/38.9 A/175°C/Rg=2.5 Ω/VGS=-4/+15 V/FWD=C4D40120D; Qg=113 nC; RθJC=0.44 K/W | Tabulated typical values plus 25°C graph-digitized Eon/Eoff estimate ±10%; reference only |
| Wolfspeed C4D40120D, Rev.9 (2024-09) | [Official datasheet](https://assets.wolfspeed.com/uploads/2023/12/Wolfspeed_C4D40120D_data_sheet.pdf), p.2 Table; p.5 Fig.9 | VF=1.5 V typ @20 A/25°C, 2.2 V @20 A/175°C; RθJC=0.29 K/W per device, 0.57 K/W per leg; zero reverse recovery current | Exact MPN table values; VF current interpolation not provided in current code |
| Four candidate MPN thermal curves | C3M0025065D Fig.21; C3D16065A Fig.9; C3M0032120K1 Fig.21; C4D40120D Fig.9 | Manufacturer ZθJC curve graphics, not tabulated Foster coefficients | Multi-pole simulator added; digitization/fitting and shared-heatsink mutual transfer coefficients remain open. No thermal pass claim. |

`scripts/ael002_datasheet_reference.py` uses bounded linear interpolation and refuses unsupported current extrapolation. Chart-read 25°C switching points are explicitly approximate; tabulated values marked typical are not guaranteed maxima.


## 2026-12-04 — PWR-01 bridge trace evidence boundary

The four-diode current classifier uses explicit line-voltage and line-current polarity, returns per-diode RMS/average/peak/conduction fraction and caller-binned current histograms, and rejects non-passive sign combinations. This is an ideal topology-level partition only. It does not establish the rectifier MPN, input surge margin, commutation overlap or thermal adequacy. C3D16065A's datasheet diode model is specific to that exact boost-reference MPN; it must not be transferred to an unselected bridge diode.



## 2026-12-04 — manufacturer ZθJC source audit

| Exact MPN | Manufacturer datasheet | ZθJC curve | Status |
|---|---|---|---|
| C3M0025065D | Wolfspeed Rev.04 (2024-09), https://assets.wolfspeed.com/uploads/2024/01/Wolfspeed_C3M0025065D_data_sheet.pdf | Figure 21, printed p.7 | Source verified; single-pulse curve digitization/Foster fit open |
| C3D16065A | Wolfspeed Rev.3 (2024-10), https://assets.wolfspeed.com/uploads/2023/05/Wolfspeed_C3D16065A_data_sheet.pdf | Figure 9, printed p.5 | Source verified; single-pulse curve digitization/Foster fit open |
| C3M0032120K1 | Wolfspeed Rev.2 (2024-10), https://assets.wolfspeed.com/uploads/2024/06/Wolfspeed_C3M0032120K1_data_sheet.pdf | Figure 21, printed p.7 | Exact MPN/revision confirmed; single-pulse curve digitization/Foster fit open |
| C4D40120D | Wolfspeed Rev.10 (2026-08), https://assets.wolfspeed.com/uploads/2023/12/Wolfspeed_C4D40120D_data_sheet.pdf | Figure 9, printed p.5 | Latest manufacturer revision verified; single-pulse curve digitization/Foster fit open |

No Foster coefficients or residuals are published until traceable numeric curve points have been extracted from the log-log graphics. Long-time RθJC is not a multi-pole fit. Shared-heatsink mutual transfer paths remain TBD until separately sourced or measured.



## Follow-up closeout — 2026-12-04

- Documentation closeout commit after the implementation commit: `4bac5476bfcdd8075b07124cfab2fae4646ca7bc`.
- One-time exact-head workflow lookup for `4bac5476bfcdd8075b07124cfab2fae4646ca7bc`: Push run `47273173486` was pending; no exact-head PR workflow run was returned. No polling was performed. This is not a pass/fail result.
- The preceding implementation commit is `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`; its newly added tests are awaiting an exact-head completed run. Parent SHA `c5b03ce4dcddd82522d0c054d053e4c88640c9a8` passed Push #2276 / 47270220372 and PR workflow / 47270226258, 179/179 scaffold tests; do not transfer that result to later commits.



## KiCad artifact inspection correction — 2026-12-04

The downloaded Push and PR KiCad report ZIPs were inspected directly:
- Push artifact 15811445762, 10,993 bytes, SHA-256 `d4d193988446bc8c186524c298d7718a37b2e09ad47211e7c0266d9a8e079175`.
- PR artifact 15810808328, 10,993 bytes, SHA-256 `35a53d356c3fa325766c0f6009bc8e8947aba163e55cf8e267718aa7b9718e61`.
- Each ZIP contains the exported `ael002-control-board.net`, ERC report and DRC report. Netlist identifies Eeschema 9.0.8, 3 sheets, 59 components and 143 nets. Both netlists have the same design structure.
- Both ERC reports: 141 messages = 10 errors + 131 warnings.
- Both DRC reports: 1 warning-level `lib_footprint_mismatch` for C11 footprint `C_0805_2012Metric` versus `AEL_Passives` (Local override; warning); 40 unconnected pads at placement-only checkpoint; 0 footprint errors. This is not a clean DRC pass. The prior shorthand “0 hard geometry/footprint errors” must not hide this one warning.
- No Update Footprint from Library action was performed. Do not modify the original board; reproduce only on disposable copies with KiCad CLI/GUI if available.

Current branch before this documentation correction was `4bab0a1417db2ca7ad18aceadcfc966a93a93a53`. The preceding code commit remains `a4cd6dee7013ef979845d9a1d9c1b7717c715dbd`. No exact-head workflow runs were returned for `4bab0a1417db2ca7ad18aceadcfc966a93a93a53`; the prior closeout Push run `47273173486` on parent `4bac5476bfcdd8075b07124cfab2fae4646ca7bc` was pending at its one-time inspection. No polling.


## 2026-12-04 — TI source review for the eight remaining CTRL-01/02/03 ERC contracts

| Source / revision | Exact manufacturer evidence | Applied finding | Limit / open contract |
|---|---|---|---|
| TI TMS320F28003x SPRSP61C Rev. C, Table 6-10 and §6.13.4 | PZ pin 17 is external A2/B6/C9 ADC input; internal MCU junction-temperature sensor is a separate internal C12 path | TEMP_SENSE_ADC_MCU is external ADC sensor input, not the internal die sensor | External board/power-stage sensor and conditioning MPN not selected |
| TI ISO774x SLLSEP4K Rev. K, Figure 4-2/Table 4-1 | ISO7741F pin 11 IND is reverse-channel input; pin 6 OUTD is reverse-channel output; pin 16 VCC2 and pins 9/15 GND2 define opposite supply domain | U201/U202 IND require an external gate-driver fault output; isolator is not the fault source | Gate-driver MPN, fault output type/polarity, pull-up domain and latch behavior TBD |
| TI AMC1300 SBAS895D Rev. D, Table 6-1 and §9.2.2 | VDD1/GND1 are high-side supply/return; 3.3-V or 5-V high-side supply supported; TI example derives VDD1 from floating gate-driver supply | +3V3_FIELD_AFE_TBD is a voltage candidate, not a supplied rail; GND1 remains separate from GND2 | Phase-shunt floating source, Kelvin reference and phase topology TBD |
| TI AMC1311x SBAS786C Rev. C, Table 6-1 and §9.2.1 | Pin 2 is a 2-V high-impedance analog input intended for a resistive divider | VBUS_DIVIDER_HV_P_TBD requires a designed divider, not direct DC-link connection | Bus operating/fault envelope, resistor string voltage/pulse/power ratings and protection TBD |

All source links are manufacturer primary datasheets. No datasheet alone selects the missing board-level topology or justifies a PWR_FLAG. See the CTRL-02/03 circuit design document for the pin-by-pin source-contract table.


| KiCad source | Exact locator | Claim used | Limitation |
|---|---|---|---|
| KiCad official Doxygen, `pcbnew/pad.cpp`, https://docs.kicad.org/doxygen/pad_8cpp_source.html | `PAD::SetOrientation` lines 1645–1654; `SetFPRelativeOrientation` lines 1657–1667; `GetFPRelativeOrientation` lines 1682–1684 | Absolute pad orientation is converted to footprint-relative orientation by subtracting parent footprint rotation; setting relative orientation adds parent rotation to padstack orientation | Current Doxygen source is a source-code explanation; exact deployed KiCad 9.0.8 behavior is separately exercised by AEL-002 CI |
| KiCad official Doxygen, `pcbnew/drc/drc_test_provider_library_parity.cpp`, https://docs.kicad.org/doxygen/drc__test__provider__library__parity_8cpp_source.html | `padOrientationDiffers` lines 710–804 and `padNeedsUpdate` lines 810 onward; the former compares `GetFPRelativeOrientation()` and the latter calls the orientation comparison as part of pad parity | Library parity compares normalized footprint-relative pad angles, not merely the pad's board-world angle | Full parity also checks other pad/footprint properties; angle agreement alone is insufficient |
| KiCad official Doxygen, `qa/tests/pcbnew/test_fp_digest.cpp`, https://docs.kicad.org/doxygen/test__fp__digest_8cpp_source.html | `PlacedCopyDigestsAsItsLibraryFootprint` lines 72–108 | KiCad's own test places a library footprint, rotates it 90°, flips it, changes reference/value/net/overrides, and expects parity/digest equality; a pad-size mutation must change the digest | Unit-test fixture demonstrates intended invariant, not proof that any specific AEL board instance is correct |


## 2026-12-07 — exact KiCad 9.0.8 native hierarchical netlist and ERC/DRC artifact

- Candidate SHA: `0868e6c6925c75f64c3e145b5d6628b937a6c92a`; Push run `47636661584` KiCad job succeeded; PR run `47636667514` KiCad job succeeded. The overall workflows failed only because the scaffold had one malformed synthetic S-expression fixture; see the C11 experiment record.
- Exported native netlist identifies three hierarchical sheets (root, CTRL-02_PWM_TRIP, CTRL-03_CURRENT_VOLTAGE_AFE), 59 components and 141 nets. This is evidence that CTRL-02/03 sheets are actually linked into the root project.
- ERC: 8 errors / 130 warnings. Exact error pins: U1-17 (external ADC input), U201-16 VCC2, U201-11 IND, U201-9 GND2, U202-11 IND, U3U-1 VDD1, U3U-4 GND1, U3VBUS-2 IN. Warning classes: 103 endpoint_off_grid, 24 global_label_dangling, 3 same_local_global_label.
- DRC baseline before tracked C11 angle correction: 1 `lib_footprint_mismatch` at C11, 40 unconnected pads, 0 footprint errors. The same run's disposable orientation experiment reported candidate mismatch 0, pcbnew `FootprintNeedsUpdate=false`, local pad geometry and all 11 graphics equal, 40 unconnected pads unchanged, original PCB/library hashes unchanged. This artifact is not post-change tracked-board DRC evidence.
- The exact tracked-board +90° correction changed only C11 pad 1 and 2 angle tokens. Final-head Push/PR validation is pending on SHA `4bb88b77ce20d6644479e66b5dfab90f7cb657c6`; do not call the final board DRC clean until that artifact is inspected.



## 2026-12-07 — exact KiCad artifact evidence and C11 regression diagnosis

- **Evidence source:** GitHub Actions KiCad 9.0.8 artifact `16017515627`, from Push run `47719914837` on exact candidate SHA `5990230b6925f4bf32b029b8278b3170f4d97453`; ZIP SHA-256 `11080b780bbbf6c58ebf24e0601f2fcea0f2c63086d575ef8258e8609cd74647`.
- **Native netlist evidence:** 3 hierarchical sheets (root CTRL-01 plus CTRL-02_PWM_TRIP and CTRL-03_CURRENT_VOLTAGE_AFE), 59 components, 141 nets. This proves hierarchy capture only; it does not approve exact BOM/footprints or external interface contracts.
- **ERC:** 8 errors / 130 warnings. Exact unresolved pins and warning classes are tracked in `AEL-002_ERC_OPEN_ITEMS.md`; staged ERC is not clean sign-off.
- **DRC:** 0 violations / 40 unconnected pads / 0 footprint errors. C11 library mismatch 0; pcbnew `FootprintNeedsUpdate=false`. The 40 unconnected pads remain expected for placement-only checkpoint.
- **C11 parity:** disposable baseline and candidate both clean after the tracked +90° pad-angle correction. Pad-local geometry and all 11 footprint graphics match; original PCB/library SHA-256 values unchanged. A disposable library refresh worsened mismatch from 0 to 1, so no tracked refresh is appropriate.
- **Workflow result:** exact Push `47719914837` and PR `47719919303` both failed due two regression-test defects and a stale baseline precondition, not due the KiCad DRC result. The helper/test fixes are committed at `e014efc8ea2da4670df6eb835cf34ab20c1ebfb0`; its exact-head CI was pending when queried. Do not claim the correction passes until the final exact-head artifacts are inspected.
- **Safety/application limit:** no physical board, no copper, no powered measurement, no HIL, no hardware validation. **NO STACK / NO POWER**.



## 2026-12-07 — native physical pin-map capture cross-check

The native child-sheet review supersedes the 2026-12-02 logical-symbol pin-count warning for the *current symbol capture only*. CTRL-02 uses three ISO7741F DW-16 mapped instances (48/48 pins documented); CTRL-03 uses three AMC1300B DWV-8 + four OPA320 DBV-5 + one AMC1311B DWV-8 mapped instances (52/52 pins documented). Source pin maps and orderable candidates are documented in `AEL-002_CTRL-02_CTRL-03_EXACT_PART_REVIEW.md`; native files are `CTRL-02_PWM_TRIP.kicad_sch` and `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch`. This does not approve footprints, BOM, working-voltage/creepage/clearance, supply architecture or functional safety.

Reconciled exact KiCad artifact `16017515627` (SHA-256 `11080b780bbbf6c58ebf24e0601f2fcea0f2c63086d575ef8258e8609cd74647`): 3 sheets / 59 components / 141 nets; DRC 0 violations / 40 unconnected pads / 0 footprint errors; C11 mismatch 0 / `FootprintNeedsUpdate=false`; ERC 8 errors / 130 warnings. Current eight ERC pins: U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4, U3VBUS.2. Warnings: 103 endpoint_off_grid, 24 global_label_dangling, 3 same_local_global_label. Earlier ten-error/131-warning and 18-error/151-warning entries remain historical, not current.


## 2026-12-07 — exact-head KiCad artifact reconfirmation at 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7

| Evidence | Exact locator | Result | Limitation |
|---|---|---|---|
| Native hierarchical netlist | Push run 47722301587 artifact 16017608773; PR run 47722306531 artifact 16018172364; KiCad 9.0.8 | 3 sheets / 59 unique components / 141 nets | Capture and hierarchy only; not electrical sign-off |
| ERC | Both exact-head artifacts, root AEL-002_CONTROL_BOARD-erc.rpt | 8 errors / 130 warnings; eight pins U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4, U3VBUS.2 | Open source/supply/return contracts; ERC is not clean |
| ERC warning classes | Same reports | 103 endpoint_off_grid / 24 global_label_dangling / 3 same_local_global_label | Warnings remain visible; no blanket suppression |
| PCB DRC | Both exact-head artifacts, AEL-002_CONTROL_BOARD-drc.rpt | 0 violations / 40 unconnected pads / 0 footprint errors | 40 unrouted pads; placement-only checkpoint |
| C11 normalization | C11_PAD_ORIENTATION_NORMALIZATION.md in both artifacts | mismatch 0 before/after; FootprintNeedsUpdate=false; pad-local geometry and 11 graphics equal; original hashes unchanged | Disposable-copy evidence only; tracked board unchanged |

Push artifact ZIP SHA-256: 08ec97ea20a77723b710e7f03cdc1932d471c820c9a88b822b17e1b992e2a693. PR artifact ZIP SHA-256: 0ca917f87ff62bba2fe1b5bf52441bfb6fcf0f3fd625eb66a1e92a55bdaf41d0. Full record: docs/experiments/2026-12-07-ael002-exact-head-kicad-3b79f9d.md. This exact-head result supersedes earlier artifact-specific “pending” statements only for candidate 3b79f9d3314b307212e4cf0cd33c2d6cfa28a1f7; it does not apply to later documentation commits.

## 2026-12-07 — CTRL-03 analog-to-ADC chain cross-check

| Claim / interface | Primary source and exact locator | Verified statement | Design boundary |
|---|---|---|---|
| AMC1300B grade / input / gain | TI SBAS895D Rev.D, Table 5 p.3; §7.9 p.9 | AMC1300B VDD1 3.0–5.5 V; ±250 mV differential input; nominal gain 8.2; input offset max ±0.2 mV; gain error max ±0.3%; output common-mode 1.39–1.49 V; min bandwidth 250 kHz | Do not silently substitute non-B grade; actual field supply and return TBD |
| OPA320 operating envelope | TI SBOS513F Rev.F, §1 and electrical characteristics | 1.8–5.5 V supply; 20 MHz typical GBW; 10 V/µs typical slew; 150 µV maximum offset; rail-to-rail input/output under specified conditions | Actual supply, load, output swing, stability and noise must be checked in full circuit |
| F28003x ADC interface | TI SPRSP61C Rev.C, §6.13.3.1–6.13.3.2.3, pp.126–130 | 12-bit single-ended ADC; 0–3.3 V range in internal 3.3-V mode; 75 ns sample-window floor only for source impedance ≤50 Ω; 3.3-V mode input model R_ON=860 Ω, C_H=7.5 pF, nominal R_S=50 Ω | The native 100 Ω series resistor violates the 50 Ω condition; do not use 75 ns as selected ACQPS |
| F280039C PZ input capacitance | TI SPRSP61C Rev.C, Table 6-14 p.129 and continued p.130 | C_P is ADC-pin dependent and comparator-mux dependent; for example A2/B6/C9 = 4.1 pF with comparator disabled / 6.6 pF enabled | Exact current/VBUS ADC pin and CMPSS mux state must be mapped before settling model |
| S+H settling method | TI SPRACT6A Rev.A, §1.1 p.3 and §2 pp.6–12 | S+H capacitor should generally settle within 0.5 LSB during acquisition; both external driver/filter and internal switch/capacitor dynamics matter | Full transient simulation with channel steps and actual acquisition window required |
| Current candidate RC arithmetic | Native CTRL-03 schematic at candidate HEAD a8bd4da5; R301–R304=100 Ω, C301–C304=1 nF | Ideal 1/(2πRC)=1.592 MHz, not the separately stated 100–200 kHz initial anti-alias assumption | Demonstrated spec/placeholder inconsistency; no component value changed |
| Difference-amplifier ratio | Native CTRL-03 design note / schematic, 10 kΩ and 6.98 kΩ pairs | Ideal matched-ratio differential gain k=0.698; mismatch creates common-mode conversion A_CM=(b-a)/(1+b) | Values/tolerance/ratio tracking/bias source remain unapproved |

Full calculation and assumptions: projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_FRONT_END_BUDGET.md. All source links and limitations are recorded there.


## 2026-12-07 — CTRL-03 ADC settling / resistor ratio and CTRL-02 fail-safe sources

| Claim / interface | Primary source and exact locator | Verified statement | Design boundary |
|---|---|---|---|
| F28003x ADC pin capacitance | TI SPRSP61C Rev.C, Table 6-14 p.129 | PZ ADC pin CP varies by channel and CMPSS comparator mux state; examples range 3.3–11.6 pF | Exact IA/IB/IC/VBUS pins and mux state remain TBD |
| ADC source/sample model | TI SPRSP61C Rev.C, Table 6-13 p.129 | 3.3-V internal-reference mode RON=860 Ω, CH=7.5 pF, nominal RS=50 Ω | The 75-ns minimum sample window is conditional on RS≤50 Ω; actual ACQPS not selected |
| Charge sharing / settling method | TI SPRACT6A Rev.A §1.1 p.3 and §2 pp.6–12 | Driver/filter and ADC S+H capacitor dynamics both affect settling; typically target 0.5 LSB | Current 1-nF/100-Ω calculation is a simplified model, not proof of acquisition |
| OPA320 capacitive load | TI SBOS513F Rev.F §7.3.8 p.19 | Capacitive load with output impedance can reduce phase margin; stability depends on noise gain, configuration and load | Actual OPA output network and stability remain unverified |
| ISO7741F enable/default behavior | TI SLLSEP4K Rev.K Table 4-1 pp.4–5 and Table 7-2 p.29 | F suffix default LOW applies when receiver is enabled; EN LOW forces Hi-Z; VCCO unpowered gives undetermined output | Current EN1/EN2 LOW means outputs Hi-Z; external gate-driver safe-off not proven |
| ISO7741F default and enable timing | TI SLLSEP4K Rev.K §5.16 p.20 | tDO 0.1–0.3 µs from VCC<1.7 V; F suffix Hi-Z→HIGH 3.2–8.5 µs and Hi-Z→LOW 17–30 ns at 3.3-V supply | Component timing only; complete gate-off latency requires gate-driver, supply and trip-path budget |

Detailed calculations and open contracts:
- projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md
- projects/002-modular-servo-drive/design/AEL-002_CTRL02_FAILSAFE_CONTRACT.md


## 2026-12-07 — F28003x PZ mapping, source discrepancy, and complete OPA/ADC model requirements

| Claim / interface | Primary source and exact locator | Verified statement | Design boundary |
|---|---|---|---|
| F280039C 100-PZ ADC/CMPSS package mapping | TI SPRSP61C Rev.C, Table 5-1 pp.16–19 and Figure 6-37 p.116 | Package pins 14–42 carry the listed ADC A/B/C aliases and CMPSS input alternatives; the full pin cross-reference is in AEL-002_CTRL03_ADC_SETTLING_AND_RATIO_CORNERS.md | Pin cross-reference only; IA/IB/IC/VBUS assignments and HPMXSEL/LPMXSEL register values remain TBD |
| Pin-20 channel alias conflict | TI SPRSP61C Rev.C, Table 5-1 pp.17–18 vs Table 6-14 p.130 | Table 5-1 says A11/B10/C0; Table 6-14 prints A11/B11/C0; Table 5-1 separately lists B11 at pin 30 | Do not transfer 4.0/6.5-pF C_P to B10/pin 20; keep pin-20 C_P unresolved pending authoritative clarification |
| 100-PZ ADC input capacitance | TI SPRSP61C Rev.C, Table 6-14 pp.129–130 | C_P is pin-dependent and comparator-state-dependent; B3/VDAC is 75/77.5 pF, much higher than the other listed channels | Do not treat 3.3–11.6 pF as the complete PZ range; actual selected pin and comparator state are TBD |
| ACQPS semantics | TI SPRSP61C Rev.C, Table 6-18 p.133 | t_SH=(ACQPS+1)×SYSCLK period; sample capacitor capture is about 5 ns before end of S+H window | ACQPS is per SOC; no value selected |
| OPA320 transient model | TI SBOS513F Rev.F, Table 6.7 p.8, §7.3.8 p.19, §8.1.4 p.24 | 20-MHz GBW, 10-V/µs SR, specified step settling; capacitive-load stability depends on gain/configuration/layout/load; ADC-drive application discusses up to 1 MSPS | No OPAx320 PSpice model was retrieved; full switched-capacitor transient is not yet simulated |
| ADC channel memory | TI SPRACT6A Rev.A §§1.1, 2; TI SPRACV0A Rev.A §A.2.3–A.2.4 p.37 | Multiplexed S+H capacitor can retain prior-channel voltage; sequence and prior conversion affect charge sharing | Model both step polarities and actual SOC order; simplified two-cap estimate is not complete proof |
| Difference-amplifier ratio tracking | Ideal difference-amplifier relation, cross-checked against current 10-kΩ / 6.98-kΩ nominal pair values | A_CM=(b−a)/(1+b); ratio-to-ratio tracking, not individual tolerance alone, sets common-mode conversion | Symbolic budget only; MPN, ratio tolerance and TCR tracking remain TBD |
| ISO7741F default / enable | TI SLLSEP4K Rev.K, Table 7-2 p.29 | F suffix default LOW applies for enabled outputs; EN LOW forces Z; VCCO unpowered output is undetermined | Not a complete gate-off proof; gate-driver default and independent disable remain TBD |



| Claim / interface | Primary source and exact locator | Verified statement | Design boundary |
|---|---|---|---|
| 100-PZ B10/B11 package pin assignment | TI SPRSP61C Rev.C, Table 5-2 p.37; TI SPRR444A, LAUNCHXL-F280039C schematic p.4 | B10 is pin 20; B11 is pin 30; LaunchPad routes ADCINA11/B10/C0 via R22 and ADCINB11 via R85 | Physical mapping corroborated; Table 6-14 C_P alias remains unresolved |
| Pin-20 parasitic-capacitance alias | TI SPRSP61C Rev.C, Table 6-14 p.130 versus Table 5-2 p.37 / Figure 6-37 p.116 | Table 6-14 prints A11/B11/C0 at 4.0/6.5 pF, but package map identifies A11/B10/C0 at pin 20 and B11 at pin 30; separate B11 row is 3.0/5.5 pF | B10/pin-20 C_P TBD; do not assign 4.0/6.5 pF without corrected source |
| ADC/CMPSS AGPIO interaction | TI SPRZ496E Rev.E, §3.2, pp.18–19, Table 3-2 and Figure 3-1 | AGPIO shared ADC/CMPSS node can be disturbed by ADC S+H prior voltage through 53-Ω switch and produce false CMPSS event up to 50 ns | Exact pin type/simultaneous use TBD; AIO, ≥50-ns filter or polarity-aware preconditioning are options, not selected |
| CMPSS latch clear/latency | TI SPRZ496E Rev.E, §3.2, pp.17–18 | LATENCY = 1 + FILTER_PRESCALE + FILTER_THRESH×FILTER_PRESCALE module clocks; filter output still high can relatch after clear | Filter parameters/clock/clear synchronization TBD |
| ADC clock-divider erratum | TI SPRZ496E Rev.E, §3.2, p.12, Table 3-1 | Fractional ADCCLK dividers (e.g. SYSCLK/1.5 or /2.5) degrade ADC performance; even divider encodings are integer ratios | No ADC clock or PRESCALE selected |
| ePWM trip/blanking errata | TI SPRZ496E Rev.E, §3.2, pp.22–23 | Trip near blanking-window expiry can glitch; first 3 blanking cycles are not blanked; asynchronous forced one-shot/CBC path has a caveat | Hardware trip latency and blanking configuration unverified |
| Official OPAx320 model availability | TI OPA320 product page, Design & Development > Simulation model | OPAx320 PSpice Model Rev.G SBOM437G.ZIP (30 KB) is listed and linked from TI | Official listing verified; file inaccessible via current route; no import/transient claimed |
| OPAx320 model retrieval | TI product page link https://www.ti.com/lit/zip/SBOM437 | Download endpoint returned access error in current retrieval environment | No third-party substitute; full OPA+ADC transient blocked until official file acquired |


## 2026-12-07 exact-head evidence refresh

| Review item | Exact evidence | Result / boundary |
|---|---|---|
| Latest KiCad artifact | Push 47728950627, artifact 16019714710, ZIP SHA-256 7d5663c551da6f1ae5ce102c78f1188e60374c9d8ab2f0812e2179135a975df6 | KiCad 9.0.8; 3 sheets / 59 components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 geometry violations / 40 unconnected pads / 0 footprint errors |
| ISO7741F EN pins | Exact-head netlist for U201–U203, pins 7 and 10 | EN1=GND; EN2=GND_GATE_ISO_TBD; EN LOW=Hi-Z, not a gate-safe proof |
| OPAx320 PSpice model | TI OPA320 product listing and official SBOM437 URL re-attempted 2026-12-07 | Rev.G SBOM437G.ZIP remains listed; official download inaccessible in current environment; no import or transient claimed |
| ADC/CMPSS errata | TI SPRZ496E Rev.E §3.2 pp.12, 17–19, 22–23 | Existing AGPIO false-event, latch-clear/latency, ADC divider/DMA and ePWM trip/blanking constraints remain open design gates |
| ADC physical mapping | TI SPRSP61C Rev.C Table 5-2 p.37 and TI SPRR444A p.4 | B10 pin 20 / B11 pin 30 corroborated; pin-20 C_P remains TBD due Table 6-14 alias |


| ISO7741 enable-bank direction | TI SLLSEP4K Rev.K Figure 4-2 / Table 4-1 pp.4–5; §7.4/Table 7-2 p.29 | EN1 controls side-1 reverse OUTD; EN2 controls side-2 forward OUTA/B/C; EN LOW -> Hi-Z | Exact-head U201–U203 have both EN pins LOW, disabling both banks when supplies are valid; reverse fault return is also disabled. VCCO unpowered -> undetermined; no system safe-off claim |


## 2026-12-07 — exact-head ADC channel / C_P / errata review correction

| Review item | Exact evidence | Result / boundary |
|---|---|---|
| Exact-head CI and KiCad artifact | Push 47751004753 and PR 47751012277, both 9/9 success; artifact 16029929007, ZIP SHA-256 3968301ddedabf726548ce0df10d3837b8e3755c363d5b72907e02a5816bdd97 | KiCad 9.0.8: 260 pin-to-net / 59 components; 70 pad-net / 14 footprints; ERC 8 errors / 130 warnings; DRC 0 violations / 40 unconnected pads |
| IA / pin 23 | SPRSP61C Rev.C Table 6-10: A0/B15/C15, CMPSS3 HP/LP MUXSEL=2, AIO231; Table 6-14: C_P 9.1/11.6 pF | Candidate ADC-A0 |
| IB / pin 41 | SPRSP61C Rev.C Table 6-10: B0/C11, CMPSS2 HP/LP MUXSEL=4, AIO253; Table 6-14: C_P 4.1/6.6 pF | Candidate ADC-B0 |
| IC / pin 20 | Table 6-10: A11/B10/C0, CMPSS1 MUXSEL=1, AIO237; Table 6-14: A11/B11/C0, C_P 4.0/6.5 pF; B11 separately pin 30 | ADC-B10 C_P remains unresolved; candidate ADC-C0 or ADC-A11 uses documented C_P; candidate selects ADC-C0 |
| VBUS / pin 22 | SPRSP61C Rev.C Table 6-10: A1/B7/DACB_OUT, CMPSS1 HP/LP MUXSEL=4, AIO232; Table 6-14: C_P 7.4/9.9 pF | Candidate ADC-A1 |
| AIO vs AGPIO | SPRZ496E Rev.E, revised Aug 2026, Table 3-2 and AGPIO advisory | AIO + ADC + CMPSS combination does not require AGPIO-specific workaround; conditional on keeping selected pins AIO |
| OPAx320 model | TI OPA320 product page lists SBOM437G.ZIP Rev.G; official /lit/zip/SBOM437 download route and direct retrieval attempts fail | No archive bytes/import; full OPA320/ADC transient remains BLOCKED / NOT RUN |
| C11 parity | Exact-head artifact: DRC-mode FootprintNeedsUpdate=false; normalized pad/11-graphic comparison passes; candidate DRC mismatch0; original hashes unchanged | Limited parity PASS; naive replacement 0→1 result invalid because library-local geometry was copied without board transform; reporter unavailable |

**Channel allocation remains a candidate:** IA→ADC-A0, IB→ADC-B0, IC→ADC-C0, VBUS→ADC-A1. SOC order/priority, trigger alignment, ACQPS, clock, reference mode and CMPSS thresholds remain TBD. No native CAD or SysConfig changes.


## 2026-12-07 — F28003x ADC scheduling cross-check

| Claim / topic | Primary source and exact locator | Result / limitation |
|---|---|---|
| ADC module S+H and multi-module simultaneous sampling | TI SPRSP61C Rev.C §6.13.3, ADC module architecture; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | One S+H per ADC module; duplicated ADC modules permit simultaneous sampling or independent operation. Does not alone prove zero aperture skew for a specific trigger/clock configuration. |
| Same-trigger SOC0/SOC1 ordering | TI SPRSP61C Rev.C Figure 6-45, §6.13.3.2.4; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | SOC0-first example assumes no other active/pending SOC and a round-robin pointer state selecting SOC0. Not unconditional. |
| SOC setup, priority and acquisition-window units | TI F28003x Driverlib ADC API Guide; https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html | ADC_setupSOC sampleWindow is SYSCLK cycles (1–512), at least one ADCCLK cycle; priority modes include round-robin and SOC high-priority ranges; ADC_setPrescaler enumerators map DIV1..DIV8 to even register encodings 0..14. |
| ADC sample aperture and result latch | TI SPRSP61C Rev.C Table 6-18 and Table 6-19; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | t_SH=(ACQPS+1) SYSCLK cycles; early read before t_LAT returns previous result. Numerical cycle budget requires actual clock selection. |
| Fractional ADCCLK divider | TI SPRZ496E Rev.E, silicon revision 0 advisory “ADC: Degraded ADC Performance With ADCCLK Fractional Divider”, Table 3-1; https://www.ti.com/lit/er/sprz496e/sprz496e.pdf | Use even ADCCTL2.PRESCALE register encodings. “Even” refers to encoding, not numerical divide ratio. |
| DMA stale result | TI SPRZ496E Rev.E, silicon revision 0 advisory “ADC: DMA Read of Stale Result”, p.12; https://www.ti.com/lit/er/sprz496e/sprz496e.pdf | Conditional on late interrupt, PRESCALE>2, ADCINT-triggered DMA, immediate result read and idle DMA. Two-channel dummy-then-real workaround. CPU ISR/CLA/poll paths are stated unaffected by this specific advisory. |
| F28003x TRM availability | TI product page documentation listing, TMS320F28003x Real-Time Microcontrollers Technical Reference Manual Rev.C (SPRUIW9); https://www.ti.com/product/TMS320F280039C | Official document is listed; direct PDF retrieval in this session failed. Do not claim register-level TRM review complete. |

**Evidence classification:** datasheet/API/errata facts are source-documented. The proposed A/B/C common-trigger allocation and VBUS sequential/lower-rate option remain AEL_ASSUMPTION. No clock, SOC, ACQPS, PWM event, VBUS cadence or DMA architecture is released.


## 2026-12-07 — official F28003x TRM retrieval update

| Claim / topic | Primary source and exact locator | Result / limitation |
|---|---|---|
| Official TRM identity and ADC review map | TI SPRUIW9C Rev.C, TMS320F28003x Technical Reference Manual; https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | Official PDF endpoint and indexed document are now confirmed. ADC Chapter 16 begins p.1849; §16.5 conversion priority p.1861; §16.7 EOC/interrupt p.1866; §16.12 timing diagrams p.1875; §16.13.1 synchronous operation p.1878; §16.13.2 acquisition-window duration p.1881; §16.13.3 simultaneous sampling p.1883. |
| Register-level synchronization / arbitration sign-off | Same TRM §§16.5, 16.7, 16.12, 16.13.1–16.13.3 | PDF is indexed and section/page map confirmed, but the extracted source in this session returned TOC text rather than the ADC section bodies. Do not yet claim body-level TRM sign-off. Continue retrieving/extracting these sections and record exact rules before changing design decisions. |

The prior “TRM PDF could not be retrieved / document discovery blocked” status is superseded by this discovery. The remaining gate is section-body extraction and technical review.


## 2026-12-07 — F28003x ADC synchronization: datasheet body cross-check

| Claim | Exact primary locator | Verified content | Boundary |
|---|---|---|---|
| Per-module vs per-SOC configurability | TI SPRSP61C Rev.C §6.13.3.1, Table 6-12, printed p.126; https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf | Clock, EOC location and burst mode are per ADC module; trigger source, converted channel and acquisition-window duration are per SOC; reference source is selected for all modules. TI warns that writing the marked settings differently across ADC modules could cause asynchronous operation. | Datasheet cross-check; detailed TRM procedure remains pending. |
| S+H and result-latch semantics | TI SPRSP61C Rev.C §6.13.3.2.4, Tables 6-18/6-19, printed pp.132–133; same URL | tSH=(ACQPS+1) SYSCLK cycles; tLAT is after S+H close; early ADCRESULT read returns previous conversion; tEOC can permit next sample before result latch; tINT depends on INTPULSEPOS and ADCINTCYCLE.OFFSET. | Do not convert table cycles to project wall-clock time before clocks are fixed. |
| SOC0/SOC1 ordering assumptions | TI SPRSP61C Rev.C §6.13.3.2.4, Figure 6-45, printed p.132; same URL | SOC0-first timing example assumes same trigger, no other converting/pending SOC, round-robin pointer selects SOC0, and ADCINTSEL flag is configured on SOC0 EOC. | Not a universal priority guarantee; TRM §16.5 arbitration body still required. |
| ADC input acquisition constraints | TI SPRSP61C Rev.C §6.13.3.2, printed p.127; same URL | ADCCLK range 5–60 MHz; sample window also at least one ADCCLK cycle; 75 ns minimum is conditioned on Rs ≤ 50 Ω. | Do not apply 75 ns to unresolved amplifier output impedance plus 100 Ω placeholder. |
| TRM section map | TI SPRUIW9C Rev.C, Chapter 16; https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf | §16.5 p.1861; §16.7 p.1866; §16.12 p.1875; §16.13.1 p.1878; §16.13.2 p.1881; §16.13.3 p.1883. Figure index identifies Figures 16-14…16-18 as synchronous/asynchronous timing examples. | TI PDF extraction available in this session stops before Chapter 16 body. TRM body-level sign-off remains OPEN. |


## 2026-12-07 — TI SPRUIW9C Rev.C Chapter 16 retrieval audit

**Official source:** Texas Instruments, TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev. C, revised March 2024. Official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.

**Newly verified from TI-hosted PDF search-indexed text:** Chapter 16 ADC begins at printed p.1849. Section map: §16.5 ADC Conversion Priority p.1861; §16.7 EOC and Interrupt Operation p.1866; §16.12 ADC Timings p.1875; §16.13.1 Ensuring Synchronous Operation p.1878; §16.13.2 Choosing an Acquisition Window Duration p.1881; §16.13.3 Achieving Simultaneous Sampling p.1883; §16.15 ADC Registers begins p.1891. The TI PDF search result exposes the table of contents/page map, not the requested section body.

**Retrieval attempts:** (1) open the official ti.com PDF through the web document reader; the reader returned an internal error/unavailable response; (2) open the same official PDF at the Chapter 16 printed page anchor; same failure; (3) search TI-hosted PDF text for the requested section titles and timing terms; the index returned the TOC but not §16.5/§16.7/§16.12/§16.13 body content or Figures 16-12–16-18. A direct PDF download attempt through the available container download path also failed. No non-TI mirror or other C2000 family document was substituted.

**Review decision:** TRM Chapter 16 body-level review remains **OPEN / NOT VERIFIED**. Figure 16-12 through Figure 16-18 actual graphics and the corresponding register definitions were not retrieved. Do not infer their content from page titles, other family TRMs, or the device datasheet. The previously verified SPRSP61C Rev.C per-module ADC clock, per-SOC trigger/ACQPS, tSH/tLAT/tEOC/tINT and Figure 6-45 SOC0 ordering conditions remain separate verified evidence and are not promoted to SPRUIW9C body verification.

**Source-search evidence:** TI-hosted search-indexed TOC results: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (section map; Chapter 16 pages above). Official TI Driverlib API guide: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html (API reference only; not a substitute for the requested TRM prose/figures).



## 2026-12-07 follow-up — official TI PDF parser reach and CI recheck

### Official-source retrieval result (SPRUIW9C Rev.C only)

The official TI PDF is accessible at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The PDF reader identifies the document as **TMS320F28003x Real-Time Microcontrollers Technical Reference Manual**, literature number **SPRUIW9C**, revised March 2024. This confirms document identity and revision.

A new full-document open through TI's own PDF URL returned a parsed document of 13,268 lines, but the extracted body stops around printed page 182. The ADC Chapter 16 body (printed pages 1849 onward) is therefore not present in the retrieved text. Searches within the opened PDF locate only table-of-contents entries, not the ADC body. Direct page-anchor opens for printed pages 1876, 1878 and 1930 still return an internal error.

The official TI PDF's indexed table of contents confirms:
- Figures 16-12 and 16-13: 12-bit ADC timing in early/late interrupt modes, printed pages 1876–1877.
- Figures 16-14 through 16-18: synchronous/asynchronous operation examples, printed pages 1878–1881.
- Table 16-44: ADCSOCPRICTL register field descriptions, printed page 1930.
- Tables 16-51 onward: ADCSOCxCTL register field descriptions, beginning printed page 1951.
- Chapter 16 register section starts at printed page 1891.

These are page/title indexes only. No waveform detail, synchronization condition, arbitration behavior, timing field semantics, register bit positions, reset values or field descriptions were extracted from those entries. Do not treat a figure title or table index as its contents.

**Disposition remains OPEN / NOT SIGNED OFF.** The retrieval limitation is the TI PDF text-delivery/parser boundary, not evidence that the manual is unavailable. No nonofficial copy, other MCU family, or API-only substitute was used to fill the gap. Next allowed attempts: official TI document endpoint variants/localized TI-hosted URL and TI official HTML document landing page/download links; if those fail, retain the explicit blocker and do not infer.

### Exact-head CI recheck (before this follow-up commit)

- PR #3 branch was identical to `67e5f95e8e0d899f55b0def11a036dbc27de6777`; exact-SHA Push run `47778793673` and PR run `47778800196` both completed **success**. Jobs scaffold, QRR runtime probe, PWR model validation, RK4 crosscheck, resistive zero-event probe, KiCad, MNA compare, Lian regression and post-QRR slice all succeeded in both runs.
- PR #4 branch was identical to `ff37669bdbb2d6b71997b4d6a8e940b89a6b1931`; exact-SHA Push run `47778812024` and PR run `47778823326` both completed **success**. Scaffold and KiCad jobs succeeded.
- The PR #4 repository contract regression `test_response_delivery_contract_documents_both_controls_and_limit` is present and checks the dual controls, shared canonical prompt, response-rendering limitation, and closeout incident.
- These CI results validate the named pre-follow-up SHAs only. They do not validate the new documentation commit created by this follow-up.

### Preserved project constraints

Keep IA=A0, IB=B0, IC=C0 and VBUS=A1 as candidates only. Do not select SYSCLK, PRESCALE, SOC number, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR route or PWM deadline. Preserve the separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains unavailable; transient status is **BLOCKED / NOT RUN**.

**Safety:** NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3 and PR #4 remain unmerged; do not merge or rebase.



## 2026-12-07 official TI retrieval follow-up — indexed PDF parse and page rendering

Official-source evidence obtained from TI's own PDF delivery URL:
- Canonical TI PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- TI PDF search/index result opened as a document: literature number SPRUIW9C, revised March 2024; extracted document contains 13,454 lines.
- The parser does not expose the ADC body. Its extracted content reaches printed page 188 (System Control and Interrupts / §3.16.3), while Chapter 16 starts at printed page 1849. Searches for ACQPS, ADCSOCxCTL, and the Chapter 16 body return no body matches; hits for ADC timing, priority, synchronization and register names are TOC/index entries only.
- The PDF's TOC directly confirms Figure 16-12 (p.1876), 16-13 (p.1877), 16-14 (p.1878), 16-15 (p.1879), 16-16 and 16-17 (p.1880), 16-18 (p.1881); §16.5 p.1861, §16.7 p.1866, §16.12 p.1875, §16.13.1 p.1878, §16.13.2 p.1881, §16.13.3 p.1883 and §16.15 p.1891.
- The TOC indexes Table 16-44 ADCSOCPRICTL fields at p.1930 and Table 16-51 ADCSOC0CTL fields at p.1951, with subsequent per-SOC tables. This does not reveal field widths, values, access types or semantics.
- TI's official localized Japanese PDF URL (https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf) also resolves in search to TOC excerpts only; direct open fails. https://www.ti.com/lit/pdf/spruiw9c and the TI HTML document-viewer route are not accessible through the current retrieval interface. Direct PDF page-anchor opens and PDF page screenshots at the Chapter 16 page range return internal errors.
- No actual ADC prose, Figure 16-12–18 artwork, or register field descriptions have been retrieved. The review remains **OPEN / NOT SIGNED OFF**. This is a retrieval/parser limitation; it is not evidence that TI's document itself is unavailable.

Do not infer any technical behavior from TOC titles. Preserve SPRSP61C Rev.C verified facts separately. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only; SYSCLK, PRESCALE, SOC, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR and PWM deadline remain unresolved. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.



## Exact-head CI snapshot after official TI retrieval audit — 2026-12-07

- PR #3 branch HEAD at snapshot: 91685b8b19c6ab70045f6cddfc3c01a699dfada6.
- Exact-head Push run 47782645254: **pending** at one inspection.
- Exact-head PR run 47782650456: **in progress** at one inspection.
- These statuses apply to that SHA only; no polling was performed and no completion/pass is claimed.
- PR #3 remains Open/Draft/Unmerged. Do not merge or rebase.


## 2026-12-07 exact-HEAD CI and official TI retrieval follow-up

- Refreshed the actual branch ref and PR metadata: PR #3 HEAD `23b6917b543d3adceca647e64186179f2eb4164a`, main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR remains Open/Draft/Unmerged. Compare: 1,752 ahead / 2 behind. No merge or rebase.
- Exact-HEAD Push run 47782751524 and PR run 47782762626 both completed **success**. A single jobs-list inspection showed all returned jobs successful, including scaffold, KiCad, PWR-01/PWR-02 model validation, resistive-zero-event probe, independent MNA comparison, Qrr, RK4, Lian regression and post-Qrr test slice. KiCad steps included schematic netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics/orientation checks. No physical/hardware validation is implied.
- Opened the official TI SPRUIW9C Rev.C PDF route at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; the parser exposed 13,148 indexed lines but only TOC/early content, not the Chapter 16 body. Searches/finds for ACQPS and actual Table 16-44 / Table 16-51 field descriptions returned TOC index hits only or no body match. Official PDF page-anchor opens and screenshots at the Chapter 16 range still fail. The official Japanese TI PDF route also returns TOC excerpts only. No actual Figure 16-12–18 artwork or register field definitions were retrieved.
- This adds no new ADC behavior evidence. Keep the TRM review **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C verified facts and Figure 6-45 preconditions independently. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline.
- OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-07 follow-up: refreshed final HEAD CI and TI official-PDF parser boundary

- Refreshed GitHub repository, PR metadata, and actual branch refs. main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 remains Open/Draft/Unmerged at `ac05ac739d47e6f6ef2b4bc973da6b9d6d450a6d` (1,756 ahead / 2 behind); PR #4 remains Open/Draft/Unmerged at `217a04296101f5f8fdaaca6c9e701ba6e47d977f` (48 ahead / 3 behind). No merge or rebase.
- Exact final-HEAD CI inspected once per event: PR #3 Push run 47792311243 and PR run 47792325928 both completed success; all nine returned jobs passed in each run (scaffold, KiCad, PWR model validation, resistive-zero-event probe, independent MNA compare, QRR runtime, post-QRR test slice, RK4 crosscheck, Lian regression). PR #4 Push run 47792339215 and PR run 47792354209 both completed success; scaffold and KiCad jobs passed. PR #4 KiCad install/ERC/DRC substeps were skipped because no KiCad files changed. No polling.
- Further official-TI-only acquisition attempt: the TI product page for TMS320F280039 lists the SPRUIW9C Rev.C TRM as both PDF and HTML documentation (TI product page: https://www.ti.com/product/TMS320F280039). The direct official PDF URL was indexed/opened through two TI-delivered PDF variants: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf and the TI Japan path https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf. The 13,451-line extraction exposes the TOC and body only through printed page 177; the alternate 10,116-line extraction reaches printed page 200. Both stop far before ADC Chapter 16 (begins at printed page 1849). The TOC index does list §16.12 and Figures 16-12 through 16-18, and Table 16-44 / Table 16-51 page locations, but this is index evidence only.
- Official TI HTML document-viewer URL https://www.ti.com/document-viewer/lit/html/SPRUIW9C remains inaccessible; official PDF page screenshots at document pages 1875, 1876 and 1890 return internal errors; direct TI PDF download attempt also failed. Searching exact table/field names on TI's own PDF indexed route returns TOC only; ACQPS has no match in the extracted body. No Chapter 16 prose, timing figure artwork, register bitfield diagrams, or Table 16-44 / 16-51 field descriptions have been retrieved. No other MCU family, E2E copy, or nonofficial copy was used as evidence.
- No new ADC technical conclusion is authorized. TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate mappings only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary unchanged: **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and official TI retrieval attempt

### GitHub verification

- Refreshed main and both PRs from GitHub. Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`. PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `16a06c79dbf172913a7f8179abfeceaa22a5bd0c`, Open/Draft/Unmerged, 1,760 ahead / 2 behind. PR #4 branch `agent/mandatory-session-closeout`: HEAD `1b09084973306629b78894ed73e7c77f9a1c71a3`, Open/Draft/Unmerged, 51 ahead / 3 behind. Branch refs match PR metadata. No merge or rebase.
- Exact-head CI (each workflow run and its job list inspected once; no polling): PR #3 Push run `47793947356` and PR run `47793955611` both completed success; all nine jobs passed in each. PR #4 Push run `47793970377` and PR run `47793983077` both completed success; scaffold and KiCad jobs passed in each. These results apply only to the SHAs above, before this documentation update.

### Official TI SPRUIW9C Rev.C retrieval

- TI-hosted PDF indexed result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` returned its Table of Contents only. It confirms the index titles/pages for Figures 16-12 through 16-18 (printed pp.1876–1881), Table 16-44 ADCSOCPRICTL (p.1930), and Table 16-57 ADCSOC0CTL (p.1951). This is navigation/index evidence, not the figure artwork or register-field content.
- Retried the official TI HTML document viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and direct TI PDF page access around printed p.1876. The viewer and PDF page route remain inaccessible through the available reader. No Chapter 16 body, requested figure artwork, or ADC register field definitions were retrieved. No nonofficial copy or other MCU family was used as a substitute.
- Therefore TRM review remains **OPEN / NOT SIGNED OFF**. Preserve separately verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC scheduling or hardware design decision is authorized by this retrieval attempt.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 follow-up — second exact-head CI inspection and TI PDF route

- Refreshed repository refs and PR metadata again. Main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. Before this note was committed, PR #3 HEAD was `6d4fac344d60eb7cc27e681cd60e1646893ee55c` (Open/Draft/Unmerged; 1,764 ahead / 2 behind); PR #4 HEAD was `587516f0756896bab01383ca9da9f76f2993d695` (Open/Draft/Unmerged; 54 ahead / 3 behind). No merge/rebase.
- Exact-head CI was inspected once, with each job list inspected once and no polling. PR #3 Push `47946563441` and PR `47946567951`: eight of nine jobs completed successfully; `resistive-zero-event-mna-compare` remained in progress in both. PR #4 PR run `47946602618` completed successfully (scaffold and KiCad). PR #4 Push run `47946589685` was pending and exposed no jobs at inspection. These are the observed pre-update states only.
- Official TI PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` exposed the TOC entries: Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14 through 16-18 (synchronous/asynchronous examples), Table 16-50 ADCSOCPRICTL and Table 16-57 ADCSOC0CTL page locations. This remains TOC/index metadata, not actual figure artwork or register field descriptions. A direct open at the Figure 16-12 printed page anchor (1876) returned an internal error. No ADC Chapter 16 body, figure image or field definition was obtained.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- Safety boundary: **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


### TOC figure/table numbering correction (2026-12-08)

The official TI TOC distinguishes register diagrams from field-description tables: **Figure 16-50** is the `ADCSOCPRICTL` register diagram (p.1930), and **Table 16-44** is its field-description table. **Figure 16-57** is the `ADCSOC0CTL` register diagram (p.1951), and **Table 16-51** is its field-description table. Earlier notes that described Table 16-50 or Table 16-57 as the field-description tables conflated Figure and Table numbering and are superseded by this correction. This remains TOC/index metadata only; the actual register field definitions and bitfield semantics have not yet been retrieved. The TRM remains **OPEN / NOT SIGNED OFF**.


## 2026-12-08 — exact-head refresh and TI SPRUIW9C index/body-extraction correction

### GitHub state before this documentation-only update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`, HEAD `2d35241c436aa3cbcdc7121ee32f3f1ba31db675`, Open/Draft/Unmerged, 1,772 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`, HEAD `e0cc53b000863f47a847dc1a57b7200ca3f57f98`, Open/Draft/Unmerged, 60 ahead / 3 behind.
- PR metadata head SHAs matched the corresponding branch refs. No merge or rebase.
- Exact-head Push and PR runs were each inspected once, and each run's job list was inspected once; no polling. PR #3 Push `47947191763` and PR `47947203006` completed success with all nine jobs successful in each, including KiCad, scaffold, PWR model, Lian, RK4, Qrr, resistive zero-event and MNA comparison jobs. PR #4 Push `47947216787` and PR `47947226393` completed success; scaffold passed in both, while KiCad install/ERC/DRC steps were skipped because this PR has no KiCad changes. PR #4 success is not a KiCad validation claim.

### Official TI SPRUIW9C Rev.C evidence and correction

- The official TI PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` is now openable as a PDF text extraction. However, the extracted body ends around printed page 194 (parser total 13,451 lines); Chapter 16 starts at printed page 1849. Thus this route exposes early document body plus the Table of Contents, but not the requested ADC Chapter 16 body, Figures 16-12 through 16-18 artwork, or register field tables. Direct access to printed page 1876 still returns an internal error. No unofficial source or other MCU family was substituted.
- **Corrected Figure/Table numbering from the official TI TOC:** Figure 16-50 is the `ADCSOCPRICTL` register diagram (p.1930), while Table 16-44 is its register-field description. Figure 16-57 is the `ADCSOC0CTL` register diagram (p.1951), while Table 16-51 is its register-field description. Prior notes that called Table 16-50 or Table 16-57 the field-description tables incorrectly conflated figure numbers with table numbers. This correction is TOC/index metadata only; no bit positions, access types, reset values or field semantics have been read from the actual Chapter 16 tables.
- The TOC confirms Figures 16-12/13 (12-bit early/late interrupt timing), Figures 16-14–18 (synchronous/asynchronous trigger and conversion examples), printed pp.1876–1881. Figure artwork remains unavailable.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, and `VBUS=A1` remain candidates only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- No new ADC schedule, register setting or hardware design decision is authorized by the TOC-only findings.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation gate

These are documentation-only updates. They create new branch HEADs; the pre-update CI results above do not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once, without polling. Record pending or missing runs honestly.


## 2026-12-08 — subsequent exact-head CI refresh and official TI PDF extraction

### Current repository state (before this documentation update)

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `2365e4896aad7e8d78e4cf19c2627d974cfc33bc`, Open/Draft/Unmerged, 1,776 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `7fa44774a0ded10d1174f0240983ee6321a07350`, Open/Draft/Unmerged, 63 ahead / 3 behind.
- PR metadata HEADs matched branch refs. No merge or rebase.
- Exact-head CI inspected once per event and each job list inspected once; no polling. PR #3 Push run `47949533331`: 8/9 jobs success; `resistive-zero-event-mna-compare` still in progress. PR #3 PR run `47949536885`: 9/9 jobs success. PR #4 Push run `47949554147`: scaffold success; KiCad job completed with install/ERC/DRC steps skipped (no KiCad changes). PR #4 PR run `47949563646`: scaffold success; KiCad install/ERC/DRC steps skipped. Do not interpret skipped KiCad steps as KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route findings

- Official source remains `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`. The TI-hosted PDF now opens through text extraction with 13,287 lines; however extraction ends around printed page 191 (lines around 12,600), far before ADC Chapter 16 begins at printed page 1849. Direct opens anchored at printed pp.1876 and 1930 return Internal Error. Thus actual ADC Chapter 16 narrative, Figures 16-12–16-18 artwork and field-description tables remain unretrieved.
- Official TI TOC confirms Figures 16-12 and 16-13 are early/late interrupt timing diagrams (pp.1876–1877), and Figures 16-14 through 16-18 are synchronous/asynchronous conversion/trigger examples (pp.1878–1881). This is index metadata only, not diagram content.
- Official TI TOC separately distinguishes register figures from field tables: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = ADCSOCPRICTL field descriptions. Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = ADCSOC0CTL field descriptions. Table 16-57 instead describes ADCSOC6CTL (p.1963). Do not conflate figure numbers and table numbers. These TOC labels do not reveal bitfield definitions, field encodings, reset values or operational semantics.
- TRM review remains **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.
- No ADC schedule or register configuration is approved by TOC-only evidence. No nonofficial copy or other MCU family was used as a substitute.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Post-update validation

This is a documentation-only update. Previous exact-head CI does not validate the new commits. Refresh both PR heads and inspect each new exact-head Push/PR run and its jobs once without polling; report pending runs honestly.


## 2026-12-08 — latest GitHub/CI refresh and official TI route recheck (09:05 KST)

### Repository state before this documentation update

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b` (confirmed as latest main commit in repository commit listing).
- PR #3 branch `agent/ael-002-48v-modular-servo-brief`: HEAD `e015756272b36b4392e1027ed504ac437b73670d`, Open/Draft/Unmerged; compare to main: 1,780 ahead / 2 behind.
- PR #4 branch `agent/mandatory-session-closeout`: HEAD `51c2138bbf22a34025b52e81fa409c6f3a02de3d`, Open/Draft/Unmerged; compare to main: 66 ahead / 3 behind.
- PR metadata and branch names were refreshed; PR metadata reports the exact HEAD SHAs above. No merge or rebase.

### Exact-head CI (one run lookup and one job-list lookup per run; no polling)

- PR #3 Push run `47950159492`: eight of nine jobs succeeded; `resistive-zero-event-mna-compare` remained in progress. KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparison/diagnostics, scaffold, PWR model, Lian, Qrr, RK4, resistive event probe and post-Qrr slice jobs reported success except the still-running MNA comparison.
- PR #3 PR run `47950168987`: PWR model, Lian, KiCad (including netlist/ERC/DRC and C11 disposable-copy checks), post-Qrr, RK4 and Qrr jobs succeeded; scaffold, resistive-zero-event probe and MNA comparison were still in progress. Do not claim final workflow success.
- PR #4 Push run `47950182786`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR run `47950187650`: workflow success; scaffold succeeded. KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. These skips are not KiCad validation.

### Official TI SPRUIW9C Rev.C delivery-route recheck

- Official TI product page for TMS320F280039C lists SPRUIW9C Rev.C as a Technical Reference Manual and advertises both PDF and HTML format options (document date 2024-03-28): https://www.ti.com/product/TMS320F280039C
- Official TI PDF TOC search route confirms Figures 16-12 and 16-13 are 12-bit early/late interrupt timing diagrams (printed pp.1876–1877), and Figures 16-14 through 16-18 are basic synchronous, multiple-trigger synchronous, uneven-SOC synchronous, asynchronous trigger-overflow, and non-overlapping synchronous-equivalent examples (pp.1878–1881): https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf
- The same official TOC confirms the correct diagram/table distinction: Figure 16-50 is the ADCSOCPRICTL register diagram; Table 16-44 is its field-description table (p.1930). Figure 16-57 is the ADCSOC0CTL register diagram; Table 16-51 is its field-description table (p.1951). Table 16-57 instead describes ADCSOC6CTL (p.1963). This is index metadata only.
- Tried the official product-page HTML option, `https://www.ti.com/document-viewer/lit/html/SPRUIW9C`, and the direct TI HTML path `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`; both remain inaccessible through the available reader. The official PDF parser exposes TOC/early pages only and direct Chapter 16 page access fails. **No actual Chapter 16 narrative, Figures 16-12–16-18 artwork, or register field definitions/bit semantics were retrieved.** No nonofficial copy or other MCU family was used.
- The official SPRSP61C Rev.C datasheet remains a separate source for already verified device-specific facts and Figure 6-45 preconditions; its timing diagram is not substituted for the requested TRM material. Preserve its preconditions and independently verified facts.
- TRM review remains **OPEN / NOT SIGNED OFF**. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. Do not infer SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**. No ADC schedule/register decision is authorized by TOC metadata.

### Safety and validation gate

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. These documentation updates create new HEADs; the CI runs above validate only the pre-update SHAs. Inspect new exact-head Push/PR runs once each and their job lists once; do not poll.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh (current session)

### GitHub state at session start

- Main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fba8676651ee12919225b30c1c8b5de470a38de6`, Open/Draft/Unmerged, 1,784 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `902751266363c0775ab5d2a1893f3cb21613e073`, Open/Draft/Unmerged, 69 ahead / 3 behind.
- PR metadata and compare endpoint confirmed both branch refs and ahead/behind counts. No merge/rebase.

### Exact-head CI at session start (each run and its job list inspected once; no polling)

- PR #3 Push `47950707515`: completed success; all nine jobs succeeded, including KiCad.
- PR #3 PR `47950715854`: completed success; all nine jobs succeeded, including KiCad.
- PR #4 Push `47950732944`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed.
- PR #4 PR `47950740855`: completed success; scaffold passed; KiCad job succeeded with Install KiCad CLI, ERC and DRC steps skipped because no KiCad files changed. Do not represent these skips as KiCad validation.

### New official TI SPRUIW9C Rev.C extraction finding

- Opened the official TI PDF through its indexed result URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf . The accessible extraction contains 13,148 lines and exposes the full TOC through Chapter 16, but the extracted body stops at printed page 197 (Chapter 3), far before ADC Chapter 16 printed pages 1849–2024. This is a materially more precise parser boundary than earlier estimates of approximately p.191.
- Official extracted TOC confirms Chapter 16 starts p.1849; subsections include clock configuration p.1853, SOC principle/trigger/acquisition/channel selection pp.1856–1858, SOC examples pp.1859–1861, conversion priority p.1861, burst mode pp.1864–1865, EOC/interrupt pp.1866–1867, and ADC timings pp.1875–1877. This is TOC metadata only, not chapter-body evidence.
- Figures 16-12 through 16-18 are listed at pp.1876–1881: early/late 12-bit interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and synchronous-equivalent non-overlapping conversions.
- Official TOC register distinction is confirmed: Figure 16-50 = ADCSOCPRICTL register diagram; Table 16-44 = its field descriptions (p.1930). Figure 16-57 = ADCSOC0CTL register diagram; Table 16-51 = its field descriptions (p.1951). Table 16-57 describes ADCSOC6CTL (p.1963), not ADCSOC0CTL.
- Tried direct official PDF page 1876 and official TI HTML document viewer again; both returned an internal/access error. The PDF text extraction still stops at page 197. Therefore **no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions/bit semantics have been retrieved**. No unofficial sources or other MCU families were substituted.
- Keep TRM review **OPEN / NOT SIGNED OFF**. Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate-only mapping remains IA=A0, IB=B0, IC=C0, VBUS=A1. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety

**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing. Any commits made for this note require new exact-head Push/PR CI inspection once each, with job lists once and no polling.


## 2026-12-08 — exact-head refresh, TI regional-PDF route and ADC evidence boundary (current session)

### GitHub state at session start
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `agent/ael-002-48v-modular-servo-brief`: `fa1a60d2dde4bfa481264e39adb34a3d5826d642`, Open/Draft/Unmerged, 1,788 ahead / 2 behind.
- PR #4 `agent/mandatory-session-closeout`: `8f699cd83ed73d601fb0ae3fbcb50f27559a1957`, Open/Draft/Unmerged, 72 ahead / 3 behind.
- PR metadata and compare counts were refreshed. No merge or rebase.

### Exact-head CI at session start
Each run and its job list were inspected once; no polling.
- PR #3 Push `47953054444`: completed success; all nine jobs passed, including KiCad netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy comparisons/diagnostics, scaffold, PWR models, Lian, Qrr, RK4, resistive-zero-event and MNA comparison.
- PR #3 PR `47953063284`: completed success; all nine jobs passed, including KiCad and the same regression/model families.
- PR #4 Push `47953085006`: completed success; scaffold passed. KiCad job succeeded but Install KiCad CLI, ERC and DRC were skipped because no KiCad files changed.
- PR #4 PR `47953092367`: completed success; scaffold passed. KiCad install/ERC/DRC were skipped because no KiCad files changed. These PR #4 results are not KiCad validation claims.
- Combined commit-status contexts were empty for both heads; workflow-run conclusions above are the exact-head CI evidence.

### Official TI SPRUIW9C Rev.C regional delivery-route recheck
- In addition to the standard official PDF URL `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, the official TI Japan regional URL `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf` was indexed and opened. It identifies the same TI document: TMS320F28003x Real-Time Microcontrollers TRM, SPRUIW9C, revised March 2024.
- This regional route exposes a 12,865-line PDF extraction and full table of contents. It does not expose the requested ADC chapter body: the readable document body reaches only printed page 188 (System Control and Interrupts, Chapter 3), while ADC Chapter 16 begins at printed page 1849. Searches within this extracted document for `SOC0` and `ACQPS` returned no matching text. The extracted TOC remains navigational metadata only.
- Official TOC evidence confirms Figures 16-12/13 (12-bit early/late interrupt timing) at pp.1876–1877 and Figures 16-14–18 (basic synchronous, multiple trigger sources, uneven SOC numbering, asynchronous trigger overflow, and non-overlapping synchronous-equivalent operation) at pp.1878–1881.
- The TOC separately identifies Figure 16-50 as the `ADCSOCPRICTL` register diagram and Table 16-44 as its field-description table (p.1930); Figure 16-57 as the `ADCSOC0CTL` diagram and Table 16-51 as its field-description table (p.1951). Table 16-57 describes `ADCSOC6CTL` (p.1963). No field semantics, bit positions, access types or reset values were retrieved.
- Direct standard and regional PDF page opens at printed p.1876, official PDF short route `https://www.ti.com/lit/pdf/SPRUIW9C`, and official TI HTML viewer route remain inaccessible through the available reader. The container's direct official-PDF download attempt also failed. No unofficial copy or other MCU family was used.
- **No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or ADC register field definitions have been retrieved.** TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. Do not invent SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path or PWM deadline. OPAx320 SBOM437G Rev.G remains unavailable and transient **BLOCKED / NOT RUN**. No ADC schedule or register-setting decision is authorized by TOC-only evidence.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — refreshed GitHub CI and official TI product-folder route attempt

### Live repository and CI refresh
- `main`: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `agent/ael-002-48v-modular-servo-brief`, HEAD `68087309c6fcb6946e287314e9114750a0aecbee`, Open/Draft/Unmerged, 1,792 ahead / 2 behind.
- PR #4: `agent/mandatory-session-closeout`, HEAD `64fa69e63240418999a22b836902fcb251751a68`, Open/Draft/Unmerged, 77 ahead / 3 behind.
- No merge or rebase.
- PR #3 Push `47955543050` and PR `47955553612`: each queried once; 8/9 jobs succeeded and `resistive-zero-event-mna-compare` remained in progress. No failure was reported at inspection.
- PR #4 Push `47955665560`: pending with no jobs yet returned. PR #4 PR `47955671076`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad files changed. This is not an ERC/DRC validation pass.
- No polling.

### Additional official TI route investigation
- Opened the TI TMS320F280037 product folder. Its official documentation index explicitly lists the TMS320F28003x Technical Reference Manual (Rev.C), PDF and HTML, dated March 28, 2024.
- TI product-folder route: `https://www.ti.com/product/TMS320F280037`. The indexed page provides the document listing, but the available link extraction did not yield a usable HTML chapter target.
- Re-opened the official TI PDF with a cache timestamp query. The extraction has 13,148 lines and exposes a substantial TOC, including Chapter 16 and table/figure indices. However, the readable technical body remains limited to early chapters (the latest inspected body section was still Chapter 3, printed p.190); the Chapter 16 body itself is not exposed by this route.
- Official TI HTML document-viewer paths at `/document-viewer/lit/html/SPRUIW9C` and the Japan regional equivalent returned internal errors. Direct page opens for pp.1876 and the official short PDF route also returned internal errors.
- Therefore this attempt still did not retrieve ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or actual register field definitions. TOC titles and page numbers are not treated as technical evidence. TRM review remains **OPEN / NOT SIGNED OFF**.
- No unofficial copy or other MCU family used. Maintain all previous ADC candidate-only and TBD constraints; OPAx320 `SBOM437G Rev.G` remains unavailable and transient **BLOCKED / NOT RUN**.

### Safety
**NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — latest exact-head CI after documentation writes; precise TI PDF extraction boundary

- After the seven-file documentation update, exact current PR #3 HEAD was `2e7ec56e4665c1399804d582da7eb0b6d62ff78e` (1,796 ahead / 2 behind main). Push run `47956125112` was queued and PR run `47956127739` in progress when inspected once each. Their job lists were also inspected once: Push had only PWR model validation completed successfully and eight jobs in progress; PR run had PWR model validation successful and eight jobs in progress. No failure reported; no polling.
- Exact current PR #4 HEAD was `5e4bb87f37ea332cd2ff376fb6715155f402f213` (80 ahead / 3 behind main). Push run `47956146512` was pending with no jobs returned; PR run `47956156033` was queued with KiCad and scaffold jobs in progress. No failure reported; no polling.
- A fresh open of the official TI PDF extraction at `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794210538823#page=70` confirms the extraction contains 13,148 lines, but the final readable technical content ends at printed page 200, still within Chapter 3. The PDF TOC points to ADC Chapter 16 beginning at printed page 1849. Thus the extraction is incomplete by roughly 1,649 printed pages relative to the requested chapter; the chapter's actual text, figures, and field tables are absent from the extracted body.
- The TI product-folder index confirms that the Rev.C TRM has PDF and HTML formats, but the available reader did not expose a usable HTML chapter URL. This is an access/extraction limitation, not evidence that TI does not publish the HTML version.
- TRM review remains **OPEN / NOT SIGNED OFF**. No actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field semantics have been reviewed. Candidate channel mappings and all unresolved configuration constraints remain unchanged.



## 2026-12-08 — official TI ADC TOC re-check and exact-head CI

- Re-opened the official TI Japan PDF route for **SPRUIW9C Rev.C**: `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ts=1781643365273`. The accessible extraction has 13,456 lines and its readable technical body ends at printed page 200 (Chapter 3); ADC Chapter 16 starts at printed page 1849. Direct opening at the ADC pages fails in the current reader, and direct PDF download from the official TI URL failed in the current execution environment.
- The official PDF TOC confirms Figures 16-12/16-13 at pp.1876/1877; Figures 16-14 through 16-18 at pp.1878–1881; Figure 16-50 / Table 16-44 (`ADCSOCPRICTL`) at p.1930; Figure 16-57 / Table 16-51 (`ADCSOC0CTL`) at p.1951. This is TOC metadata only, not the figures or field semantics.
- No ADC Chapter 16 prose, requested figure artwork, or register field descriptions were retrieved. **TRM review remains OPEN / NOT SIGNED OFF**. No field meanings or ADC settings are inferred from the TOC.
- Exact previously recorded PR #3 head `3258fe44d0a44ad8bacd5f7e7bfaa085aa22b98c`: Push run `47956250574` and PR run `47956258141`; each was inspected once. Eight of nine jobs succeeded in each; `resistive-zero-event-mna-compare` remained in progress. No polling.
- Exact previously recorded PR #4 head `4a6cb69fab1f0b8acf8030795042a8f65a9af8aa`: Push `47956274367` and PR `47956284746` both succeeded. KiCad install/ERC/DRC steps were skipped because no KiCad files changed; this is not an AEL-002 ERC/DRC validation.
- The GitHub connector refreshed PR metadata and ahead/behind counts but did not expose current branch head SHA directly. The above CI results are therefore attributed only to the recorded SHAs, not asserted as newly verified current branch heads.
- Preserve candidate-only mappings `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`; keep SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline TBD. OPAx320 SBOM437G Rev.G remains unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware test.



## 2026-12-08 — latest branch-head CI completion and TI delivery re-check

- Refreshed PR #3 metadata and branch compare. Exact current branch HEAD: `da2f1730901c05f82a359281d8f0e16ad21243db`; Open / Draft / Unmerged; 1,804 ahead / 2 behind `main` (`3d9c08d701631d4adb2892d56fb4308d08659c0b`). No merge or rebase.
- Exact-head Push run `47956929278` and PR run `47956936112` are now both **completed / success**. Each run's job list was inspected once: all nine jobs succeeded, including MNA comparison, resistive zero-event probe, Qrr runtime, post-Qrr slice, RK4 cross-check, scaffold, Lian regression and KiCad. No polling.
- Re-opened official TI SPRUIW9C Rev.C PDF routes. TI's official PDF index extraction exposes the full TOC but only the early technical body through Chapter 3 / printed p.200; ADC Chapter 16 starts p.1849. TI product page lists both PDF and HTML formats (Rev.C dated 2024-03-28), but the official HTML/document-viewer routes return internal errors here. Direct open at ADC page 1876 and screenshot of PDF page index 1875 also fail. Direct official PDF download from this execution environment fails DNS/network resolution.
- TOC-only facts: Figures 16-12/13 pp.1876/1877; Figures 16-14–18 pp.1878–1881; Figure 16-50 / Table 16-44 (`ADCSOCPRICTL`) p.1930; Figure 16-57 / Table 16-51 (`ADCSOC0CTL`) p.1951. This is location metadata, not figure artwork or field semantics.
- Actual ADC Chapter 16 body, Figures 16-12–16-18 artwork, and register field descriptions remain **not retrieved**. **TRM review remains OPEN / NOT SIGNED OFF**. No other MCU family or nonofficial copy used.
- Preserve `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` as candidate mappings only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 SBOM437G Rev.G unavailable, transient **BLOCKED / NOT RUN**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI refresh and TI-only ADC retrieval retry

- Live GitHub refs before this note: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `3c08b7e15b1b448fcdb69f0729c9e4fc135d5d00` (Open/Draft/Unmerged, 1,808 ahead / 2 behind); PR #4 HEAD `ff75cface95fa8d1851eef65b00a266346f2208f` (Open/Draft/Unmerged, 89 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 PR run `47960574824`: completed success; all 9 jobs passed. The KiCad job explicitly completed Verify KiCad CLI, custom symbol/footprint library checks, schematic netlist export, hierarchical ERC, DRC-if-board, C11 disposable-copy library refresh, FootprintNeedsUpdate diagnosis, pad-orientation normalization, and report upload. The separate regression, PWR model, Lian, Qrr, RK4, resistive zero-event and MNA jobs also passed.
- Exact-head PR #3 Push run `47960563669`: still pending at its single inspection; all 9 jobs were queued. Do not claim Push CI success.
- Official TI route retry: the official TMS320F280039 product page explicitly lists the Rev.C Technical Reference Manual with PDF and HTML formats, dated 2024-03-28: `https://www.ti.com/product/TMS320F280039`. Direct official PDF open, `/lit/ug/spruiw9c/spruiw9c.html`, and `/document-viewer/lit/html/SPRUIW9C` returned access/internal errors. TI-hosted search-indexed PDF results exposed only Chapter 16 TOC entries, not the Chapter 16 body. The TOC confirms figure/table page locators only: Figures 16-12–18 pp.1876–1881; Figure 16-50 / Table 16-44 (`ADCSOCPRICTL`) p.1930; Figure 16-57 / Table 16-51 (`ADCSOC0CTL`) p.1951. No requested figure artwork or field semantics were obtained.
- Search results pointing to other MCU families or unofficial TI-community mirrors were deliberately excluded. No substitute source was used. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve independently verified SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate mappings only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- No ADC schedule or register-setting decision is authorized by TOC metadata. **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly/routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — exact-head CI completion and renewed TI official-route inspection

- Refreshed live refs: `main` `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `24d733aa16aa970daf23c131fbc4840c0a124d33`, Open/Draft/Unmerged, 1,812 ahead / 2 behind; PR #4 HEAD `0fc70d232a320e55b3155b92e7a4bcfbe6d1933f`, Open/Draft/Unmerged, 92 ahead / 3 behind. Branch names verified. No merge/rebase.
- Exact-head PR #3 Push run `47961547234` and PR run `47961554503`: both now completed success, 9/9 jobs each. Both KiCad jobs explicitly passed KiCad CLI verification, AEL-002 schematic netlist export, hierarchical ERC, DRC-if-board, controlled C11 disposable-copy library refresh, pcbnew `FootprintNeedsUpdate` diagnosis, pad-orientation normalization and report upload. Scaffold, PWR model, Lian, Qrr, post-Qrr, RK4, resistive zero-event and independent MNA jobs also passed.
- Exact-head PR #4 Push `47961572305` and PR `47961581129`: both completed success. Scaffold passed; KiCad install/ERC/DRC steps were skipped because this PR contained no KiCad file changes. Do not treat PR #4 as AEL-002 CAD validation.
- Renewed TI official route: opened the official product page and the TI-hosted SPRUIW9C PDF endpoint. The PDF extraction reports 13,287 lines but its technical body still ends at printed p.200 / Chapter 3. ADC Chapter 16 appears in the TOC only (starts p.1849; §16.2–16.7 topics and figure/table page locators). Figures 16-12–16-18 artwork and actual Chapter 16 body/field semantics are not exposed by this delivery response. Direct TI HTML viewer, direct `.html` path, and TI China PDF route all returned access/internal errors. Official product page lists Rev.C PDF and HTML dated 2024-03-28.
- TI evidence URLs: product page `https://www.ti.com/product/TMS320F280039`; official PDF `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; attempted HTML `https://www.ti.com/document-viewer/lit/html/SPRUIW9C` and `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.html`. Search-indexed TI PDF entries only expose the TOC. No unofficial document or different MCU family used.
- Therefore ADC technical evidence is still insufficient: no actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork, or register field definitions retrieved. TRM review remains **OPEN / NOT SIGNED OFF**. TOC is not technical evidence for register semantics or timing.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidates only. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` remains unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official TI PDF extraction retry and exact-head CI refresh

- Live refs unchanged at inspection: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `01be20a0a40899c00a79b6c1743a1444f6a73cc6` (Open/Draft/Unmerged, 1,816 ahead / 2 behind); PR #4 HEAD `ee7929d074fa84fa2d453c02fe6ed47fd4fe8a0c` (Open/Draft/Unmerged, 95 ahead / 3 behind). No merge/rebase.
- Exact-head PR #3 Push `47964189789`: pending at one inspection; jobs endpoint empty. PR run `47964198547`: in progress; Qrr, RK4, Lian, KiCad and PWR-model jobs passed; scaffold, post-Qrr, resistive-zero-event and MNA jobs in progress. KiCad steps passed CLI verification, AEL-002 netlist export, hierarchical ERC, DRC-if-board and disposable-copy C11 diagnostics. No failure observed. No polling.
- Exact-head PR #4 Push `47964214922`: pending; jobs endpoint empty. PR run `47964219166`: completed success; scaffold passed; KiCad CLI install/ERC/DRC were skipped because no KiCad file changes. Not AEL-002 CAD validation.
- New official TI retrieval result: TI-hosted PDF endpoint `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` opens as an indexed PDF result (`SPRUIW9C`, Rev.C, revised March 2024), but the accessible extracted document has 10,116 lines and only reaches printed page 173 / Chapter 3. A direct page-open attempt for PDF page 1876 returned an internal/access error. TI search-indexed results expose the ADC Chapter 16 TOC only: Figure 16-12 p.1876; 16-13 p.1877; 16-14 p.1878; 16-15 p.1879; 16-16/17 p.1880; 16-18 p.1881; Table 16-44 p.1930; Table 16-51 p.1951. This is location metadata, not the artwork or field descriptions.
- Official TI-only targeted queries for `ADCSOC0CTL`/field terms did not surface Rev.C field descriptions. Search hits from other C2000 families, old documents, TI community mirrors and other MCU families were excluded. Do not transfer their register fields or ADC timing to F280039C.
- Therefore actual ADC Chapter 16 prose, Figures 16-12–16-18 artwork and ADC register field semantics remain unavailable. TRM review **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 preconditions. Candidate mappings only: `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`. SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline remain TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — correction to PDF extraction endpoint pagination note

- Correction: the preceding session note says the accessible PDF extraction ends at printed p.173. That page number was incorrect. Reopening the tail of the same official TI PDF extraction shows its last parsed content is Chapter 3, Section 3.16.3.11 / Table 3-53, with printed page footer **p.200** (TI PDF extraction lines 10110–10114). The document is still truncated before Chapter 4 and far before ADC Chapter 16 (p.1849). This correction changes no ADC evidence status: no Chapter 16 body, Figures 16-12–16-18 artwork or ADC register field descriptions are available. TRM remains OPEN / NOT SIGNED OFF.
- Source is the official TI SPRUIW9C Rev.C PDF endpoint only. Do not infer any ADC semantics from the TOC. No nonofficial or other-MCU source used.


## 2026-12-08 — exact-head CI completion check and TI official-route retry

- At session refresh, main remained `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD `8d571de99281f1c81c96338a68bdd2efe1b25ce8` (Open/Draft/Unmerged, 1,824 ahead / 2 behind); PR #4 HEAD at refresh `c92264d7cc4c81c3e9918e7b217ff975907406ec` (Open/Draft/Unmerged, 101 ahead / 3 behind). No merge/rebase.
- PR #3 exact-head PR run `47964716803` completed success; all listed jobs passed, including Qrr, PWR model, Lian, RK4, post-Qrr, resistive zero-event, MNA and KiCad. KiCad CLI, custom symbol/footprint library configuration, AEL-002 netlist export, hierarchical ERC, DRC-if-board and C11 disposable-copy diagnostics all passed. Exact-head Push run `47964713645` was still in progress at one inspection; all listed jobs passed except MNA compare remained in progress. No polling.
- TI-only retrieval retried via official document-viewer URL, direct HTML URL, direct PDF page 1876 and a PDF query-string URL; all four page opens returned access/internal errors. Targeted TI-domain searches for SPRUIW9C, Figures 16-12–16-18, ADCSOC0CTL and ADCSOCPRICTL did not return target Chapter 16 body, artwork or register-field descriptions. Search hits for F2837xD, F280013x, F28035 or E2E/community mirrors were explicitly excluded; no cross-family substitution.
- Official TI PDF extraction endpoint remains truncated at Chapter 3 / printed p.200. TOC page locators alone do not establish ADC semantics. TRM review remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C / Figure 6-45 preconditions; candidate-only `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1`; SYSCLK, PRESCALE, SOC numbering, priority, ACQPS, PWM phase, VBUS cadence, DMA/ISR path and PWM deadline TBD. OPAx320 `SBOM437G Rev.G` unavailable, transient **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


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


## 2026-12-08 — SPRUIW9C Rev.C official TI delivery retry (TOC verified; Chapter 16 body still blocked)

### Official-source route evidence
- TI's official TMS320F280039C product page lists the exact TMS320F28003x Technical Reference Manual (Rev. C), dated Mar 28, 2024, with both PDF and HTML format options: https://www.ti.com/product/TMS320F280039C (retrieved page lines 285–293).
- The canonical official PDF is https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. The TI-hosted localized delivery route was also opened: https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fja-jp%252FTMS320F280039C&ts=1777074874780. Its extraction exposes the front matter/TOC and early Chapter 3 body, but the retrieved text ends at printed page 198 (10,116 extracted lines); it does not include the Chapter 16 body at printed page 1849 onward.
- TI product page establishes that an HTML rendition is offered, but the attempted exact TI viewer path https://www.ti.com/document-viewer/lit/html/SPRUIW9C returned an internal access error. No usable chapter-page URL or per-page HTML route was exposed. This is a failed access attempt, not proof that no TI HTML file exists.
- Direct PDF opens at printed pages 1876 and 1930 and screenshot at zero-based page index 1875 returned internal access errors. Do not infer or fabricate document GUIDs, split-PDF paths, asset IDs or other endpoints.

### Verified TOC metadata only (not engineering content)
- Chapter 16 ADC starts at printed p.1849. TOC sections list SOC principle, configuration, trigger operation, acquisition window, ADC input models, channel selection, conversion priority, burst mode, EOC/interrupt operation, timing, synchronous operation, acquisition duration and simultaneous sampling (TOC lines 500–568).
- Figures 16-12–16-18 captions/page locators are listed at printed pp.1876–1881: early interrupt timing, late interrupt timing, basic synchronous operation, multiple trigger sources, uneven SOC numbers, asynchronous trigger overflow and synchronous equivalent non-overlapping conversions (TOC lines 2173–2179). Artwork itself was not retrieved.
- Tables 16-35–16-69 titles/page locators are listed at printed pp.1916–1988 (TOC lines 4574–4608). This does not expose any register field bit, access type, reset value or description. The requested field descriptions remain NOT RETRIEVED.
- TI source: TMS320F28003x Real-Time Microcontrollers Technical Reference Manual, SPRUIW9C Rev. C, revised March 2024. Treat the TOC as navigation metadata only; do not derive ADC settings from it.

### Engineering disposition
- TRM remains **OPEN / NOT SIGNED OFF**. Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field descriptions NOT RETRIEVED.
- Preserve SPRSP61C Rev.C facts and Figure 6-45 assumptions/preconditions. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only. All other ADC settings remain TBD; no SOC, priority, ADC clock/prescale, ACQPS, interrupt mode, trigger phase or DMA/ISR choice is promoted.
- OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- No unofficial copies, mirrors, non-TI sources or other MCU families were used. No endpoint/GUID invented.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.

### Next action
Continue only through verifiable TI-hosted delivery routes. Obtain actual Chapter 16 text, figures and register-field tables; review all requested material against the Rev.C source before updating the ADC proposal or approving any configuration. If access remains unavailable, retain this blocker and keep all settings TBD.


## 2026-12-08 — post-update exact-head CI snapshot (single inspection; no polling)

- ADC documentation update HEAD: `5553465a479895798a9612b6076cd543ea663d51`; PR #3 remains Open / Draft / Unmerged.
- Push run `47976389710`: run pending; job list returned empty at the one-time inspection. No job result can be inferred.
- PR run `47976400790`: run in progress. Job inspection: pwr-model-validation success; qrr-runtime-probe success; post-qrr-test-slice, resistive-zero-event-probe, KiCad, scaffold, Lian, resistive-zero-event-MNA compare and RK4 jobs in progress. No failures observed at this snapshot; do not call the run successful.
- Combined status contexts empty. No polling. This status applies only to this exact SHA.


## 2026-12-08 — refreshed branch-wide CI and official TI Chapter 16 access audit

- Live refs at session start: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `089b5cecf777a001058428d4c6bc4b617dc12090` (Open/Draft/Unmerged); PR #4 `b97aa5a2ff3a3c5241dcc20d60777e8a06fe9437` (Open/Draft/Unmerged). All 10 repository branches enumerated. No merge/rebase.
- PR #3 exact-head Push run `47976521294`: pending, jobs list empty/unavailable at one-time inspection. PR run `47976524414`: in progress; scaffold, KiCad, rk4, resistive-zero-event-probe, qrr, lian, pwr-model-validation and post-qrr-test-slice jobs completed success; resistive-zero-event-mna-compare was still in progress. No polling; do not call PR #3 CI complete.
- PR #4 exact-head Push `47976543867` and PR `47976552747`: both completed success, 2/2 jobs. Scaffold passed. KiCad job passed but Install KiCad CLI, ERC and DRC steps were skipped because no KiCad files changed; not CAD validation.
- Main exact-head Push `47047728894`: success, 2/2 jobs; KiCad install/ERC/DRC steps skipped because no KiCad files changed.
- Auxiliary branch exact-head Push/PR runs were inspected once each. Failures/cancellations remain historical and are not active PR heads: ch07 run `46806347239` failed (resistive-zero-event-probe); ci-closeout `46806234061` and `46806176324` failed (same probe), `46806185439` cancelled/no jobs; ci-diagnostic `46806146515`, `46806067031`, `46806047218` failed (same probe); ci-fixes2 `46811550556` failed (resistive-zero-event-probe and KiCad DRC), `46811874874` and PR `46811881708` cancelled/no jobs; ci-fixes `46808740059` failed (scaffold and probe), `46808619024` failed (probe; KiCad cancelled), `46808664345` cancelled/no jobs, PR `46808670972` failed (scaffold and probe); mna-event-heartbeat `46807779810` failed (scaffold, KiCad netlist export and probe), `46807833101` cancelled/no jobs. One-button and recursive-bootstrap branch Push/PR pairs succeeded; their KiCad CLI/ERC/DRC steps were skipped because no KiCad files changed.
- TI official product page re-opened: SPRUIW9C Rev.C appears as the F280039C Technical Reference Manual with PDF and HTML formats (TI product page, retrieved lines 285–293). Official PDF indexed content exposes TOC only for Chapter 16. Chapter 16 starts p.1849; Figures 16-12–16-18 are located pp.1876–1881; Tables 16-35–16-69 are located pp.1916–1988. These are locator metadata only.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows/bit positions/access types/reset values/descriptions NOT RETRIEVED. Direct official PDF opens at pp.1876 and 1916 returned internal access errors; the attempted TI HTML viewer route also returned an internal error. No verified chapter/page endpoint or GUID found; none invented. Non-TI copies, mirrors and other MCU families excluded.
- TRM remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C and Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets the ADCINT flag on SOC0 EOC (CPU propagation still depends on PIE configuration).
- `IA=A0`, `IB=B0`, `IC=C0`, `VBUS=A1` remain candidate-only. All other ADC settings remain TBD, including SOC numbering, priority, SYSCLK, PRESCALE, ACQPS, trigger phase, interrupt mode, DMA/ISR path and PWM deadline. OPAx320 `SBOM437G Rev.G` remains **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This snapshot is pre-documentation-write CI evidence only. The new documentation commits require their own exact-head Push/PR lookup and one-time job inspection; do not inherit the above runs as validation for later SHAs.


## 2026-12-08 — latest exact-head CI and TI PDF index retry

### Repository and one-shot CI
- Live refs refreshed: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `e9a444befa60a400a893b2a8eb479b8c70d6d6db`; PR #4 `fa1b14895af60f9eb7db62fdd91e0bb40847989b`. Both PRs Open/Draft/Unmerged. Ten branches enumerated; no merge/rebase.
- PR #3 Push `47977214127` was listed In Progress. Its one-time job listing: scaffold, KiCad, QRR, Lian, PWR model, RK4, post-QRR and resistive-zero-event-probe completed success; resistive-zero-event-MNA-compare remained In Progress. PR run `47977217665` was listed In Progress; one-time job listing showed eight successful jobs and scaffold In Progress. Do not call PR #3 CI complete.
- PR #4 Push `47977236486` and PR `47977245247` were listed In Progress at run-list lookup; their one-time job listings subsequently showed both jobs completed success (2/2 each). KiCad CLI install, ERC and DRC steps were skipped on both; this is not CAD validation. The run-level status was not re-queried.
- Main Push `47047728894`: success, 2/2; KiCad CLI install/ERC/DRC skipped because no KiCad files changed. One-button branch Push/PR `45949196745`/`45949202860` and recursive-bootstrap branch Push/PR `45942875998`/`45942880235` all success, 2/2; their KiCad CLI/ERC/DRC steps skipped.
- Historical auxiliary branch results, each run and job list inspected once: ch07 Push `46806347239` failed (resistive-zero-event-probe); ci-closeout Push `46806234061` and `46806176324` failed (same probe; scaffold cancelled), `46806185439` cancelled/no jobs; ci-diagnostic Push `46806146515`, `46806067031`, `46806047218` failed (same probe; scaffold cancelled); ci-fixes2 Push `46811550556` failed (probe and KiCad DRC), `46811874874` cancelled/no jobs, PR `46811881708` cancelled/no jobs; ci-fixes Push `46808740059` and `46808619024` failed (scaffold/probe; KiCad cancelled in second run), `46808664345` cancelled/no jobs, PR `46808670972` failed (scaffold/probe); mna-event-heartbeat Push `46807779810` failed (scaffold, KiCad netlist export, probe), `46807833101` cancelled/no jobs. PR event lookups for several historical branches returned no runs. Empty jobs are unavailable, not success. No polling.

### TI-only retrieval retry
- Re-opened official TI product page `https://www.ti.com/product/TMS320F280039C`: lines 285–293 list the exact TMS320F28003x Technical Reference Manual Rev.C as a User Guide with PDF and HTML format options, dated 2024-03-28. <https://www.ti.com/product/TMS320F280039C>
- TI-hosted PDF search-indexed result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` returned TOC page 70. It explicitly lists Table 16-35 ADCCTL1 (p.1916), 16-36 ADCCTL2 (p.1918), 16-37 ADCBURSTCTL (p.1919), 16-38–16-43 interrupt fields (pp.1921–1928), 16-44 ADCSOCPRICTL (p.1930), 16-45–16-50 SOC control/status (pp.1932–1948), 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL (pp.1951–1981), and 16-67–16-69 event fields (pp.1983–1988). These remain TOC titles/page locators only, not field rows.
- TI-hosted PDF search index returned the Figure 16-12–16-18 captions and page locators (pp.1876–1881) on a TOC page. No artwork was returned. Exact Chapter 16 field-target searches returned the same TOC only; no field names, bit positions, access codes, reset values or descriptions were exposed.
- Re-attempted direct opens of the canonical TI PDF at #page=1876, #page=1881 and #page=1916; all returned internal access errors. Re-attempted a TI-hosted localized PDF URL; it also returned internal error. Cloud download of the canonical TI PDF failed. No alternate verified chapter endpoint/GUID was found; none invented. No unofficial copies or other MCU families used.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual field rows/descriptions NOT RETRIEVED. TRM remains **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions: SOC0/SOC1 same trigger; no other SOC converting or pending at trigger; round-robin pointer state selects SOC0 first; ADCINTSEL sets ADCINT flag on SOC0 EOC (CPU propagation depends on PIE configuration). IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This snapshot precedes this documentation update. New resulting HEAD requires its own exact-head Push/PR run and one-time job inspection; do not inherit this CI evidence.


## 2026-12-08 — live refresh #3: exact-head branch CI and TI-only ADC retry

### Live repository state
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bc63321026b83eef3d356126654bd7431626b5a1`; PR #4 `d3b2a484a3cf0e1f62fa3048d9f05662ba300ce5`. PRs #3/#4 Open/Draft/Unmerged. Eleven branches enumerated. No merge/rebase.

### Exact-head CI (each run and job list inspected once; no polling)
- main Push `47047728894`: completed success, 2/2 jobs. KiCad job success, but Install KiCad CLI, ERC and DRC steps skipped.
- PR #3 Push `47977834704`: run list In Progress; job list 8 success, MNA compare In Progress. PR `47977839179`: run list In Progress; job list 7 success, MNA compare and scaffold In Progress. Do not mark complete.
- PR #4 Push `47977855733` and PR `47977863095`: both completed success, 2/2 jobs each. KiCad CLI install/ERC/DRC steps skipped on both; no CAD validation.
- one-button branch Push `45949196745` and PR `45949202860`: completed success, 2/2 each; KiCad install/ERC/DRC skipped. recursive-bootstrap Push `45942875998` and PR `45942880235`: completed success, 2/2 each; KiCad install/ERC/DRC skipped.
- Historical failures/cancellations at current auxiliary branch heads: ch07 Push `46806347239` failed at resistive-zero-event-probe; scaffold cancelled. ci-closeout Push `46806234061` and `46806176324` failed at probe; scaffold cancelled; `46806185439` cancelled/no jobs. ci-diagnostic Push `46806146515`, `46806067031`, `46806047218` failed at probe; scaffold cancelled. ci-fixes2 Push `46811550556` failed at probe and KiCad DRC; scaffold/post-QRR cancelled; `46811874874` Push and `46811881708` PR cancelled/no jobs. ci-fixes Push `46808740059` and `46808619024` failed at scaffold contract/probe; KiCad cancelled in second run; `46808664345` cancelled/no jobs; PR `46808670972` failed at scaffold contract/probe. mna-event-heartbeat Push `46807779810` failed at scaffold contract, KiCad netlist export and probe; `46807833101` cancelled/no jobs. Empty job lists are unavailable, not passes. Historical PR lookups returned no run for some branches.

### TI official delivery retry
- TI official PDF index returned only TOC page 70 for the requested ADC tables. It lists Tables 16-35–16-69 names and page locators: 16-35 ADCCTL1 p.1916; 16-36 ADCCTL2 p.1918; 16-37 ADCBURSTCTL p.1919; 16-38–16-43 interrupt registers pp.1921–1928; 16-44 ADCSOCPRICTL p.1930; 16-45–16-50 SOC interrupt/status/overflow pp.1932–1948; 16-51–16-66 ADCSOC0CTL–ADCSOC15CTL pp.1951–1981; 16-67–16-69 ADC event registers pp.1983–1988. This is TOC metadata, not field rows.
- Official TI PDF searches for `ADCCTL1 Register Field Descriptions`, `ADCINTSEL1N2`, `ADCSOCPRICTL`, `ADCSOC0CTL` surfaced only the same TOC page. Figures 16-12–16-18 likewise surfaced captions/page locators only; no artwork. Actual Chapter 16 prose and table field names/bit positions/access/reset/descriptions remain unavailable.
- Direct opens of official TI PDF at pp.1876 and 1916 failed with internal access errors; official HTML document-viewer URL also failed. No verified alternate TI endpoint/GUID. No unofficial sources or other MCU families used. See official product landing page and PDF: https://www.ti.com/product/TMS320F280039C and https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.
- TRM remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**; no local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This entry precedes the resulting documentation commits; the new final HEADs require separate exact-head Push/PR inspection.
## 2026-12-08 — live refresh #4: final branch-wide CI and TI Rev.C source retry

### Current refs
- main: `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3: `69f05fff53e4e6ff6b5c478c7fc16f58c9420797`, Open/Draft/Unmerged.
- PR #4: `906b8c6dc985d21cd297812cf448abbab1d2809c`, Open/Draft/Unmerged.
- All 11 branches were re-enumerated and their refs refreshed: main `3d9c08d...`; AEL-002 `69f05fff...`; ch07 `dc72d8c1...`; ci-closeout `0c50c282...`; ci-diagnostic `9ace4635...`; ci-fixes2 `d31dccc6...`; ci-fixes `0dd9c49f...`; mna-event-heartbeat `72c7e217...`; mandatory-session-closeout `906b8c6d...`; one-button `2c5d2765...`; recursive-bootstrap `ec2845ae...`. Full SHA values are in the current branch refs and session report. No merge/rebase.

### Exact-head CI — one run and job-list inspection only; no polling
- main Push `47047728894`: completed success, 2/2 jobs; KiCad CLI install/ERC/DRC skipped.
- PR #3 HEAD Push `47978315012`: completed success, 9/9 jobs. Scaffold, MNA compare, RK4, post-Qrr slice, PWR models, KiCad netlist/ERC/DRC and disposable-copy C11 diagnostics all passed.
- PR #3 HEAD PR `47978321950`: run was In Progress; 8/9 jobs succeeded. `resistive-zero-event-mna-compare` remained In Progress at the single inspection. Do not call PR CI complete.
- PR #4 HEAD Push `47978336114` and PR `47978344273`: completed success, 2/2 jobs each. KiCad CLI install/ERC/DRC skipped because no KiCad files changed; not CAD validation.
- one-button Push/PR `45949196745`/`45949202860` and recursive-bootstrap Push/PR `45942875998`/`45942880235`: completed success, 2/2 each; KiCad install/ERC/DRC skipped.
- Historical auxiliary heads: ch07 Push `46806347239` failed (resistive-zero-event-probe; scaffold cancelled); ci-closeout Push `46806234061`/`46806176324` failed at probe and `46806185439` cancelled/no jobs; ci-diagnostic Push `46806146515`, `46806067031`, `46806047218` failed at probe; ci-fixes2 Push `46811550556` failed at probe and KiCad DRC, `46811874874` Push/`46811881708` PR cancelled/no jobs; ci-fixes Push `46808740059` and `46808619024` failed at scaffold/probe, `46808664345` cancelled/no jobs, PR `46808670972` failed at scaffold/probe; mna-event-heartbeat Push `46807779810` failed at scaffold/netlist/probe, `46807833101` cancelled/no jobs. Empty job lists are unavailable, not passed. Historical runs remain distinct from active PR heads.

### TI official delivery retry
- TI-hosted SPRUIW9C Rev.C PDF search result `turn537002search12` / `turn999431search12` exposes TOC page 70 and exact Table 16-35–16-69 names/page locators (pp.1916–1988), not field rows.
- TI-hosted TOC result `turn537002search13` / `turn999431search13` exposes Figure 16-12–16-18 captions/page locators (pp.1876–1881), not artwork.
- Exact TI-domain searches for `ADCPWDNZ`, `ADCCTL1`, `Figure 16-12`, `Table 16-51` and `ADCSOC0CTL` returned only TOC/index material or unrelated results; no actual SPRUIW9C Chapter 16 body/field row was retrieved.
- Direct official TI PDF opens at pp.1876, 1916, 1930 and 1951 returned internal errors. No verified alternate TI chapter endpoint/GUID was found. No unofficial source or other MCU family used.
- Actual Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field rows NOT RETRIEVED. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- This is a pre-write snapshot. Resulting branch HEADs require their own exact-head Push/PR inspection after the documentation updates.
## 2026-12-08 — live refresh #5: CI completion and official TI retry

### Live refs
- main `3d9c08d701631d4adb2892d56fb4308d08659c0b`.
- PR #3 `735737a331e6853cc4e8d482bfe05541634ab700`, Open/Draft/Unmerged.
- PR #4 `ea906cfb2517e72d4c4b5bc0103ae32c15383ff1`, Open/Draft/Unmerged.
- All 11 branch refs refreshed; all match the previous branch snapshot. No merge/rebase.

### Final exact-head CI
- main Push `47047728894`: success, scaffold + KiCad jobs. KiCad install/ERC/DRC skipped.
- PR #3 Push `47978969883`: **success, 9/9**. Includes Qrr, resistive zero-event probe, independent MNA compare, post-Qrr slice, scaffold/parameter host tests, PWR-01/02 model tests, RK4/Lian regressions, KiCad netlist export, hierarchical ERC, DRC, C11 disposable-copy refresh/FootprintNeedsUpdate and pad-orientation diagnostics.
- PR #3 PR `47978973616`: **success, 9/9**, same validation stages including KiCad.
- PR #4 Push `47978988817` and PR `47978998321`: **success, 2/2** each. Scaffold passed; KiCad job passed but CLI install/ERC/DRC skipped (no KiCad files changed), so this is not CAD validation.
- one-button Push/PR `45949196745`/`45949202860` and recursive-bootstrap Push/PR `45942875998`/`45942880235`: success, 2/2 each; KiCad install/ERC/DRC skipped.
- Historical auxiliary failures/cancellations remain distinct: ch07 `46806347239` failed at resistive zero-event probe (scaffold cancelled); ci-closeout `46806234061`/`46806176324` failed at probe and `46806185439` cancelled/no jobs; ci-diagnostic `46806146515`, `46806067031`, `46806047218` failed at probe; ci-fixes2 `46811550556` failed at probe and DRC, `46811874874`/`46811881708` cancelled/no jobs; ci-fixes `46808740059`/`46808619024` failed at scaffold/probe, `46808664345` cancelled/no jobs, PR `46808670972` failed at scaffold/probe; mna-event-heartbeat `46807779810` failed at scaffold/netlist/probe, `46807833101` cancelled/no jobs. Every surfaced run and jobs endpoint inspected once only; no polling.

### TI official delivery retry
- Official TI PDF search result `turn411508search12` exposes TOC page 35: Figure 16-12–16-18 captions and page locators 1876–1881, plus register figure index.
- Official TI PDF search result `turn411508search13` exposes TOC page 70: Table 16-35–16-69 names and page locators 1916–1988.
- Direct official TI PDF opens at pp.1876, 1916 and 1951 returned internal errors; official PDF download attempt failed. Exact TI searches did not expose field rows. No verified alternative TI HTML/chapter route or GUID.
- Chapter 16 prose NOT RETRIEVED; figure artwork NOT RETRIEVED; field rows NOT RETRIEVED. Do not substitute other TI MCU families or unofficial sources. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device or hardware activity.


## 2026-12-08 — SPRUIW9C Rev.C delivery-boundary and live CI review

- Official TI PDF route `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` was opened through the TI-hosted search result. The extracted document is truncated: 13,287 lines and ends at printed page 196 (Chapter 3), not at the ADC chapter. This does not provide Chapter 16 body content.
- Official TI TOC extraction confirms Chapter 16 starts at p.1849; Figures 16-12–16-18 are located at pp.1876–1881; Tables 16-35–16-69 are located at pp.1916–1988. These are locator/caption metadata only. No actual requested figure artwork or field rows were obtained.
- TI PDF opens with page anchors at pp.1876/1916/1930/1951 remain inaccessible; official HTML viewer route also remains inaccessible. No guessed endpoint/GUID, unofficial source or other MCU family used. TRM remains **OPEN / NOT SIGNED OFF**.
- Live exact-head CI on PR #3 HEAD `1812c72d47a110b9ef43de4ad3361bdadb4b12ca`: Push run `47979659072` and PR run `47979668178` both completed success. Push jobs inspected once: all nine jobs successful, including KiCad netlist export, hierarchical ERC, DRC, and disposable-copy C11 diagnostics. PR run completed success; do not transfer to later SHAs.
- `IA=A0`, `IB=B0`, `IC=C0` and `VBUS=A1` remain candidate-only. All other ADC settings remain TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**.
- Access date: 2026-12-08. No electrical, physical or hardware sign-off is implied. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — live continuation: exact-head CI and official TI index recheck

- Live refs re-fetched: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `bbe868ca6dba568e42646447903f03bcfa1bf348` (Open/Draft/Unmerged); PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b` (Open/Draft/Unmerged). All 10 repository branches enumerated; no merge/rebase.
- Exact-head CI: PR #3 Push `47985395945` SUCCESS (9/9 jobs); PR #3 PR `47985401360` SUCCESS (9/9); PR #4 Push `47985440667` SUCCESS (2/2); PR #4 PR `47985447504` SUCCESS (2/2). Each run's jobs list inspected exactly once; no polling. PR #3 KiCad CLI, netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics all succeeded. PR #4 KiCad install/ERC/DRC steps were skipped, so this is not KiCad validation for PR #4.
- Official TI-only recheck: TI-hosted SPRUIW9C Rev.C PDF search result exposes TOC/index metadata. Figure 16-12–16-18 captions and printed-page locators are visible; the indexed register-table sequence begins at Table 16-35 (p.1916) and continues through the listed Chapter 16 register tables. Direct official PDF page opens for printed pp.1849, 1876 and 1916 remain inaccessible. No Chapter 16 body, actual figure artwork or register field rows were retrieved. No alternate endpoint/GUID was guessed; no unofficial source or other MCU family used.
- Evidence boundary: TOC captions/page numbers are locators only, not ADC behavior or register definitions. SPRUIW9C Rev.C remains **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings remain TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — continuation checkpoint: PDF index inspection and CI completion

- Reopened the official TI-hosted SPRUIW9C Rev.C PDF via TI search result and inspected its extracted text. The extraction has 13,041 lines, but the Chapter 16 matches are TOC/index entries only: Chapter 16 p.1849; subsections 16.1–16.x locators; Figure 16-12–16-18 captions/pages; Table 16-35–16-69 names/pages. Searching the extracted document for "ADCCTL1 Register Field Descriptions" and "Figure 16-12" returns TOC lines only, not field rows or artwork. The extracted body remains truncated before Chapter 16. Actual prose, figures and requested register field rows remain NOT RETRIEVED. This is an official TI PDF extraction limitation, not evidence that the material is absent from the full manual.
- No alternate official page image, chapter split, verified HTML chapter/GUID, or page-range delivery route surfaced. No guessed endpoint/GUID, unofficial source or other MCU family used. TRM remains **OPEN / NOT SIGNED OFF**.
- Exact PR #3 HEAD `cd37713f82eaa0982866f76a80ebde9b73e412db`: Push run `47986115415` **SUCCESS 9/9 jobs**; PR run `47986121445` **SUCCESS 9/9 jobs**. Every surfaced run and job list was inspected once; no polling. KiCad job completed successfully; see job artifacts for actual netlist/ERC/DRC scope and any conditional skips. These CI results do not sign off ADC settings or physical hardware.
- PR #3 remains Open/Draft/Unmerged; PR #4 remains Open/Draft/Unmerged at `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`; main remains `3d9c08d701631d4adb2892d56fb4308d08659c0b`. No merge/rebase.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, physical assembly, PCB routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — live refresh at PR #3 HEAD 40777f45

- Refreshed live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `40777f45e1f802245615f020ae0edd83c8a08c13` (Open/Draft/Unmerged); PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b` (Open/Draft/Unmerged). Eleven branch refs enumerated. No merge/rebase.
- Exact PR #3 HEAD CI inspected once: Push run `47988857391` was In Progress; eight of nine jobs completed success, with `resistive-zero-event-mna-compare` still In Progress. PR run `47988864212` completed SUCCESS, 9/9 jobs. Do not claim Push completion or poll.
- Exact PR #4 HEAD CI: Push `47985440667` and PR `47985447504` SUCCESS, 2/2 jobs each. main Push `47047728894` SUCCESS, 2/2.
- Other branch exact-head CI inspected once. Historical failures/cancellations remain on ch07, ci-closeout, ci-diagnostic, ci-fixes2, ci-fixes and mna-event-heartbeat branches; the one-button and recursive-bootstrap branches have successful 2/2 Push and PR runs. See session closeout for run/job detail. No polling.
- Official TI-only search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` exposes Figure 16-12–16-18 captions: early/late 12-bit interrupt timing (pp.1876–1877), basic synchronous operation (p.1878), multiple trigger sources (p.1879), uneven SOC numbers and asynchronous trigger overflow (p.1880), and synchronous-equivalent non-overlapping conversions (p.1881). TI index also lists Tables 16-35–16-69 (ADCCTL1 through ADCEVTSEL) at pp.1916–1988. This is TOC/index metadata only.
- Targeted TI-only searches for ADCCTL1/ADCPWDNZ, ADCSOC0CTL, acquisition window and Chapter 16 prose returned no actual Rev.C field rows or chapter body. Direct TI PDF page opens and direct download remain inaccessible; extracted PDF body stops at Chapter 3 / printed p.200. Actual Chapter 16 prose, figure artwork and field rows remain NOT RETRIEVED. No guessed endpoints/GUIDs, unofficial sources or other MCU families used.
- TRM OPEN / NOT SIGNED OFF. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — refreshed TI ADC retrieval and live CI evidence
- Official TI-only search was retried against the canonical SPRUIW9C Rev.C PDF and TI HTML-viewer route. Relevant Rev.C result remains TOC/index metadata only; it does not expose ADC Chapter 16 prose, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field rows. Search results from other MCU families were excluded. No guessed URL/GUID or unofficial copy used.
- Exact-head GitHub refresh: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `3c63c18aea5a6c4e517eb870ea759e357ecf7121`; PR #4 `4ba1d340052c6d4ca6127b98cf149ac85bd57a4b`; both PRs Open/Draft/Unmerged; 11 branches.
- PR #3 Push `47989609232` and PR `47989617538` SUCCESS 9/9 each; PR #4 Push/PR `47985440667`/`47985447504` SUCCESS 2/2 each; main Push `47047728894` SUCCESS 2/2. Auxiliary historical failures/cancellations and job-level diagnoses are recorded in `docs/SESSION_CLOSEOUT.md`. Each run and jobs list inspected once; no polling.
- TRM OPEN / NOT SIGNED OFF. Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — ADC fundamentals companion scope
- Added `docs/academy/15A-adc-sampling-and-conversion-foundations.md` as an original Korean teaching supplement for general ADC concepts: sampling, quantization, ideal LSB, first-order RC settling derivation, aliasing, sequential/simultaneous sampling and event timing.
- The equations are explicitly identified as idealized educational models with assumptions and limitations. The document does not assert F28003x register semantics, ADC timing values, ACQPS, channel mappings or configuration.
- TI SPRUIW9C Rev.C remains the only accepted device-specific ADC primary source for the active AEL-002 task. Its Chapter 16 prose, figure artwork and register field rows remain NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF.


## 2026-12-08 — SPRUIW9C official product-page and CI evidence refresh

- Primary source landing page: Texas Instruments, TMS320F280039C product page, https://www.ti.com/product/TMS320F280039C. The extracted Technical documentation table identifies the exact TMS320F28003x Real-Time Microcontrollers Technical Reference Manual (Rev. C) as a User guide with PDF | HTML format options (retrieval lines 289–293; page content current at 2026-12-08).
- Evidence class: document availability/metadata only. The extracted page does not provide the HTML href; TI-domain searches for SPRUIW9C document-viewer/lit/html did not yield a verifiable HTML destination. Do not infer a document-viewer URL.
- The TI-hosted PDF search index returns Chapter 16 TOC and figure/register index captions/page locators. These are navigation metadata, not the underlying prose, figure artwork, bit-field layouts, or register semantics. Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field contents remain NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.
- CI evidence is separate from hardware/source sign-off: PR #3 HEAD fdb57531d58597ab4c684bb9e207be0d802bd777 Push 47992796611 and PR 47992806548 each SUCCESS 9/9 jobs. This validates repository workflows only.


## 2026-12-08 — SPRUIW9C Rev.C official PDF extraction boundary clarified

**Primary source:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C Rev.C, revised March 2024. Official product page: https://www.ti.com/product/TMS320F280039. Official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.

- The TI-hosted PDF opens in the available reader and identifies SPRUIW9C Rev.C. Its extracted text has 13,041 lines and exposes the Chapter 16 TOC and register/figure index, but the extracted body ends around printed p.198 / early Chapter 3. The target chapter begins at printed p.1849; do not mistake successful PDF opening for access to its later pages.
- TOC-confirmed Chapter 16 map: 16.1 Introduction p.1850; 16.2 ADC Configurability p.1853; 16.3 SOC Principle of Operation p.1856; 16.4 SOC Configuration Examples p.1859; 16.5 ADC Conversion Priority p.1861; 16.6 Burst Mode p.1864; 16.7 EOC and Interrupt Operation p.1866; 16.8 PPBs p.1868; 16.9 OSDETECT p.1872; 16.10 Power-Up Sequence and 16.11 Calibration p.1874; 16.12 ADC Timings p.1875; 16.13 Additional Information p.1878; 16.14 Software p.1886; 16.15 ADC Registers p.1891.
- Figure 16-12–16-18 captions/pages and Table 16-35–16-69 titles/pages are index-only evidence. Actual Chapter 16 prose, figure artwork and field rows remain NOT RETRIEVED. Exact TI HTML href/GUID remains not exposed by the product-page extraction; no viewer URL guessed.
- Evidence status: TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — exact-head refresh #7 and additional official TI retrieval attempts

- Live main HEAD: `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 HEAD before this record: `4f68239070418df720bb3aa97a2d65c374e9599b`; PR #4 HEAD before its parallel governance refresh: `6a5964340a3d62d5c65d98637aa4b35251c0f910`. PR #3/#4 Open/Draft/Unmerged. Eleven branches were enumerated; all report `protected: false`. No merge/rebase.
- Live compare: PR #3 diverged 1,905 ahead / 2 behind / 199 changed files; PR #4 diverged 148 ahead / 3 behind / 11 changed files. The branches remain independent; PR-only files are not in main.
- Exact-head CI, each run and jobs inspected once; no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48000951256` and PR `48000962031` SUCCESS 9/9 each; PR #4 Push `48002060420` and PR `48002069854` SUCCESS 2/2 each. PR #3 netlist export, hierarchical ERC, DRC and disposable-copy C11 diagnostics passed. PR #4/main KiCad steps were skipped because no KiCad files changed. GitHub combined commit-status API separately returned `pending`, zero contexts for all three SHAs; Actions workflow-run conclusions are the CI evidence, and this API discrepancy must not be misreported as failed or running Actions jobs.
- Additional official TI-only searches were run against TI-hosted SPRUIW9C Rev.C PDF/index and TI product/document-viewer routes. Search results reconfirm the Chapter 16 TOC (section 16.3.3 ADC Acquisition Window p.1857), Figure 16-12–16-18 captions/page locators (pp.1876–1881), and Table 16-35–16-69 names/page locators (pp.1916–1988). These remain index/navigation metadata only. Searches for ADCCTL1/ADCCTL2/ADCSOC0CTL field strings did not return the target register rows. Direct PDF open at pp.1876/1916 still returns inaccessible; exact HTML href/GUID remains undisclosed. Do not infer or invent a viewer URL.
- Actual Chapter 16 prose, actual Figure 16-12–16-18 artwork, and Tables 16-35–16-69 field/bit/access/reset descriptions remain **NOT RETRIEVED**. No non-TI copy or other MCU family substituted. TRM **OPEN / NOT SIGNED OFF**.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**.
- **NO-CHARGE / NO STACK / NO POWER**. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — official HTML link target recovered; chapter body still not exposed

- Opened TI product page `https://www.ti.com/product/TMS320F280039` and followed its actual HTML link for the SPRUIW9C Rev.C Technical Reference Manual. Verified destination: `https://www.ti.com/document-viewer/lit/html/SPRUIW9`. This is a TI-hosted document-viewer URL discovered by following the page's link, not a guessed GUID or route.
- The viewer header identifies `SPRUIW9C`, October 2021–March 2024, and the TMS320F28003x family including TMS320F280039C. Its extracted 1,775-line content exposes the manual's complete table of contents, including ADC Chapter 16 and detailed subsections (16.1–16.15; acquisition window; input models; synchronous operation; choosing acquisition duration; simultaneous sampling; result-register mapping; software examples; ADC registers). It does **not** expose the Chapter 16 prose, figure artwork or register tables in the current extraction; the page is currently parsed as the manual TOC.
- Official source route and viewer identity are now VERIFIED; actual Chapter 16 technical content remains **NOT RETRIEVED**. Continue navigating from the verified HTML entry without synthesizing undocumented subpaths or GUIDs. Do not treat the newly recovered HTML link as sign-off.
- TRM **OPEN / NOT SIGNED OFF**. Preserve SPRSP61C Rev.C Figure 6-45 preconditions; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — TI official PDF extraction boundary rechecked

- Official TI-hosted PDF opened: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`; PDF metadata confirms SPRUIW9C, October 2021–Revised March 2024. Official HTML viewer entry remains `https://www.ti.com/document-viewer/lit/html/SPRUIW9`.
- The extracted PDF exposes the TOC and substantial early manual body, but the latest full extraction has 13,041 lines and reaches only printed page 186 (Chapter 3). Chapter 16 begins at printed page 1850. The requested Chapter 16 pages are therefore outside the current extracted body; direct screenshot/page extraction requests at target PDF page indices returned inaccessible. This is a parser/delivery limitation, not evidence that TI's PDF is missing.
- The TI PDF TOC/index confirms Figure 16-12 and 16-13 (pp.1876–1877), Figure 16-14 through 16-18 (pp.1878–1881), Table 16-35 through 16-69 (pp.1916–1988). These are navigation metadata only. The HTML viewer extraction exposes Chapter 16's TOC entries (16.1–16.15) but no target body/table rows.
- Exact searches for `ADCCTL1 Register Field Descriptions`, `ADCSOC0CTL Register Field Descriptions`, and Table 16-35 on the HTML viewer resolve only to the PDF TOC/index. No actual ADC register field/bit/access/reset rows were obtained. Figure captions are known; figure artwork is not retrieved.
- **Status:** official source identity/entry links verified; actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 rows remain **NOT RETRIEVED**. Do not infer a GUID, page endpoint, bitfield or ADC configuration from the index. Continue only through documented TI routes or a verifiable official downloadable artifact.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. TRM **OPEN / NOT SIGNED OFF**. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — official TI PDF index extraction route refined

- A TI-indexed search result for the exact official PDF was opened successfully: `https://www.ti.com/lit/ug/spruiw9c/spruiw9.pdf` (TI-hosted SPRUIW9C, Oct 2021–Rev. Mar 2024). The opened PDF extraction exposes 10,116 lines, including the complete TOC and body material through printed page 186. This is a better verified route than opening the bare PDF URL directly, which returned an internal access error.
- In the extracted PDF, `find("ADCCTL1 Register Field Descriptions")` resolves to TOC entries only (Table 16-35, printed p.1916); `find("ADC Control 1 Register")` resolves to unrelated early material. `find("SOC Acquisition (Sample and Hold) Window")` resolves to TOC at printed p.1857. Thus the target Chapter 16 body still is not in the extracted 10,116-line range.
- Verified TOC details from this official PDF extraction: Figure 16-12/16-13 at pp.1876/1877; Figure 16-14 through 16-18 at pp.1878–1881; Table 16-35 through 16-69 at pp.1916–1988. These remain navigation metadata, not the actual figure artwork or register field rows.
- Direct bare-PDF open and direct `#page=1876` / `#page=1916` opens remain inaccessible. No undocumented URL path or GUID was inferred. Official HTML viewer still exposes TOC only.
- **Conclusion unchanged:** actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/bit/access/reset rows remain **NOT RETRIEVED**. Continue investigating official TI-supported document navigation/download; do not use other MCU families or nonofficial copies to fill gaps.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. TRM **OPEN / NOT SIGNED OFF**. OPAx320 SBOM437G Rev.G **BLOCKED / NOT RUN**. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-08 — additional official TI search and post-write CI visibility

- Additional searches were restricted to TI-owned domains. The SPRUIW9C Rev.C search results again expose the ADC Chapter 16 TOC, Figure 16-12–16-18 captions and Table 16-35–16-69 names/page locators only; no actual Chapter 16 prose, figure artwork or ADC register field/bit/access/reset rows were surfaced. Do not substitute the older F2802x/F2803x guide or other MCU-family documents returned by broad indexing.
- A separate TI-hosted SPRSP61C Rev.C datasheet search result exposes Table 6-18: the S+H duration is (ACQPS + 1) SYSCLK cycles, individually configurable per SOC, and the sample capacitor value is captured approximately 5 ns before the end of the S+H window. This is a datasheet timing cross-check only, not retrieval of the SPRUIW9C Chapter 16 text or register table; it does not select ACQPS or authorize any ADC configuration.
- Post-write one-time exact-head Actions lookup for documentation commit `af6f9cd836a7f54fe85f103c166d56fe36034c6f` returned no Push or PR workflow runs; combined status returned zero contexts. No polling was performed. Do not claim CI success for that documentation commit.
- Source routes checked: official TI product page `https://www.ti.com/product/TMS320F280039`, official SPRUIW9C PDF search result `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf`, official HTML viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9`, and official SPRSP61C datasheet search results. Search snippets are not a substitute for page-level extraction.
- Status remains TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-08 — live refresh and official TI PDF extraction audit (current session)

### GitHub state and exact-head validation
- Live refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `agent/ael-002-48v-modular-servo-brief` HEAD `4d2455b69ddafdfc968b2e1e47aa07735756c236`; PR #4 `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open/Draft/Unmerged; no merge/rebase.
- Enumerated all 11 branch refs; all report `protected=false`.
- Latest compare: PR #3 1,911 ahead / 2 behind / 199 files; PR #4 150 ahead / 3 behind / 11 files.
- Exact-head Actions runs and jobs each inspected once, no polling: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48013978883` SUCCESS 9/9; PR #3 PR `48013988743` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. All listed jobs completed successfully, including KiCad jobs for both PR #3 and PR #4.
- Combined commit-status API has zero contexts for all three exact SHAs; record separately from Actions results.

### Official TI-only SPRUIW9C Rev.C investigation
- Opened TI-hosted PDF through two official indexed variants: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` and `https://www.ti.com/jp/lit/ug/spruiw9c/spruiw9c.pdf?ts=1781643365273`. The latter extraction reports 13,456 lines, but visible body still reaches only Chapter 3 / printed page approximately 150; the Chapter 16 content is not included in extracted body. Earlier extraction variant reported 10,116 lines and likewise stopped far before Chapter 16.
- Confirmed Chapter 16 TOC metadata: starts printed p.1849; 16.1 p.1850; 16.2 p.1853; 16.3 p.1856–1858; SOC examples 16.4 pp.1859–1861; ADC timing 16.12 pp.1875–1877; register tables begin 16-35 at p.1916 and continue through Table 16-69 p.1988. Figure 16-12 and 16-13 captions are at pp.1876–1877. These are TOC/caption locators only.
- PDF find operations on the 13,456-line extraction return Chapter 16 headings and register-table names only; `ACQPS` and target body phrases do not occur in extracted text. Thus no Chapter 16 prose or register field rows were extracted.
- Screenshot requests for PDF page indices 1875 and 1915 returned inaccessible/internal errors. Do not treat page indices as evidence of page artwork. No guessed URL/GUID/page endpoint and no nonofficial/other-MCU substitution.
- Official TI Driverlib F28003x ADC module guide search result states the `sampleWindow` parameter is in SYSCLK cycles, with 1–512 cycle range, at least one ADCCLK cycle and a datasheet minimum-ns requirement. This is official supporting collateral but does not replace SPRUIW9C Chapter 16 text or authorize a selected ACQPS. Record as collateral only, not as TRM table content.
- TI SPRSP61C Rev.C Table 6-18 remains a separate datasheet cross-check for tSH=(ACQPS+1) SYSCLK cycles and approximately 5 ns pre-end sample-capacitor capture; not TRM evidence and not configuration approval.
- Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 actual fields/access/reset rows NOT RETRIEVED. TRM OPEN / NOT SIGNED OFF.

### Academy and design boundary
- Updated this evidence note in the Korean-first ADC foundations lesson 15A as an explicit source-status update; general sampling theory remains distinct from device-specific facts.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only. All other ADC settings TBD, including SOC, clock/prescale, resolution/mode, ACQPS, trigger/phase, priority, interrupt and DMA/ISR.
- Preserve SPRSP61C Rev.C Figure 6-45 preconditions. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, physical assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.

### Next action
Continue only with verifiable TI-hosted Chapter 16 delivery routes or page-level content. If the official artifact remains inaccessible, keep the blocker explicit and proceed only with Korean general ADC fundamentals, never device-specific bitfields or settings inferred from TOC or adjacent MCU documents.


## 2026-12-08 live refresh and official TI delivery re-audit

- Live repository snapshot: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` parent HEAD `d4b7131f67a0533731be9559b8e8d5d8e5e01593`; PR #4 branch `agent/mandatory-session-closeout` HEAD `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs remain Open / Draft / Unmerged. No merge or rebase was performed.
- Branch inventory: 11 branches; none reports branch protection enabled. PR #3 compare against main: 1,912 ahead / 2 behind. PR #4 compare against main: 150 ahead / 3 behind.
- Exact-head Actions snapshot before this documentation commit: main Push run 47047728894 SUCCESS (kicad, scaffold); PR #3 Push 48016463377 SUCCESS (9/9 jobs) and PR 48016471156 SUCCESS (9/9 jobs); PR #4 Push 48004195004 SUCCESS (2/2) and PR 48004204452 SUCCESS (2/2). Each run was inspected once; no polling. Combined commit-status contexts were empty for all three SHAs; this is separate from Actions.
- Official TI source route rechecked: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (SPRUIW9C, October 2021, revised March 2024). TI-hosted PDF indexing exposes a 13,287-line parsed document view and its complete table of contents. The TOC confirms Chapter 16 starts at printed p.1849; Figure 16-12/16-13 captions at pp.1876/1877 and Figures 16-14–16-18 at pp.1878–1881; Table 16-35 ADCCTL1 at p.1916, Table 16-36 ADCCTL2 at p.1918, and Table 16-69 ADCEVTSEL at p.1988. This is TOC/caption metadata only, not body or register field data.
- TI PDF extraction still does not expose Chapter 16 body prose or register field tables. Search for `ACQPS` in the indexed PDF returned no match. Direct TI PDF page opens at pages 1849, 1876 and 1916 and PDF screenshots for zero-based pages 1875 and 1915 failed as inaccessible. No endpoint/GUID was guessed and no non-TI or other-MCU source was substituted.
- Therefore Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. Official Driverlib `sampleWindow` SYSCLK-cycle guidance remains collateral only; it is not the TRM table and does not authorize an ADC configuration. TRM OPEN / NOT SIGNED OFF.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 as candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Safety: NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: continue official TI-hosted page-level retrieval if a verifiable delivery route becomes available; otherwise develop only Korean general ADC fundamentals while retaining the device-specific evidence blocker.


## 2026-12-08 official TI HTML viewer route discovered; content still blocked

- Live refresh: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `517865ac5c9182ac69377db99b73fa10bda59237` on `agent/ael-002-48v-modular-servo-brief`; PR #4 `e24134876728467a15a8d512511eb3c2ee1813e5` on `agent/mandatory-session-closeout`. PR #3/#4 remain Open / Draft / Unmerged. 11 branches enumerated, all report protected=false. Compare: PR #3 1,913 ahead / 2 behind; PR #4 150 ahead / 3 behind.
- Exact-head Actions for those SHAs: main Push run 47047728894 SUCCESS (2/2); PR #3 Push 48017481648 SUCCESS (9/9) and PR 48017493214 SUCCESS (9/9); PR #4 Push 48004195004 SUCCESS (2/2) and PR 48004204452 SUCCESS (2/2). Each surfaced run and its job list was inspected once; no polling. Combined commit-status contexts empty for all three SHAs.
- New official TI path discovered from TI product page: the product page explicitly lists SPRUIW9C Rev.C as both PDF and HTML. The HTML link resolves to https://www.ti.com/document-viewer/lit/html/SPRUIW9. The viewer's section link resolves to the observed GUID route https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1. This is an observed TI-generated URL, not a guessed endpoint.
- The official HTML viewer extraction returns the full outline/TOC (Chapter 16 at lines 706–789 in the fetched page), including sections 16.1–16.15 and subsection names such as 16.3.3 ADC Acquisition (Sample and Hold) Window, 16.12 ADC Timings, and 16.15 ADC Registers. But the response remains outline-only: searching the opened GUID route for `ADCCTL1` returns no match and no chapter body text. The HTML viewer route is therefore a confirmed official delivery path, but actual Chapter 16 prose/register rows have NOT yet been retrieved through the accessible extraction.
- The outline confirms ADC content organization, not the body itself. The previously established printed-page TOC references remain only metadata: Figures 16-12–16-18 are not retrieved as artwork; Tables 16-35–16-69 field/access/reset rows remain unavailable. No other MCU document or nonofficial copy was used.
- Status: Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 fields/access/reset rows NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF. Driverlib sampleWindow guidance remains collateral only and cannot approve configuration.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Safety remains NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: pursue the TI HTML viewer's actual section-body delivery via only observed/official links and page navigation; if the viewer continues returning outline only, record the limitation and retain the configuration hold.


## 2026-12-08 live refresh — exact-head CI and TI HTML recheck

- Live refs: `main` = `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 branch `agent/ael-002-48v-modular-servo-brief` = `717169dd3e801cf5797b95a1b8bb22fa88be8088`; PR #4 branch `agent/mandatory-session-closeout` = `e24134876728467a15a8d512511eb3c2ee1813e5`. Both PRs Open / Draft / Unmerged. No merge or rebase. Branch inventory: 11; all report `protected=false`. Compare to main: PR #3 1,914 ahead / 2 behind; PR #4 150 ahead / 3 behind.
- Exact-head Actions: main Push `47047728894` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no applicable files); PR #3 Push `48019459357` SUCCESS (9/9) and PR `48019467911` SUCCESS (9/9); PR #4 Push `48004195004` SUCCESS (2/2) and PR `48004204452` SUCCESS (2/2; KiCad install/ERC/DRC skipped because no KiCad changes). Each surfaced run and job list inspected once; no polling. PR #3 KiCad job includes netlist export, hierarchical ERC and C11 disposable-copy checks. This is software/document validation, not physical hardware testing. Combined commit-status contexts are empty and separate from Actions.
- TI official HTML pages reopened: `https://www.ti.com/document-viewer/lit/html/SPRUIW9` and observed `https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1`. Both accessible extractions still render the document outline/TOC, not Chapter 16 body content. The outline lists 16.1–16.15, including SOC/sample-and-hold, timing, calibration and ADC registers, but is not technical prose or register data. Searching the opened document for `ADCCTL1` returns no match. No additional section-body URL/GUID was observed or guessed.
- Retrieval remains: SPRUIW9C Rev.C Chapter 16 prose NOT RETRIEVED; Figures 16-12–16-18 artwork NOT RETRIEVED; Tables 16-35–16-69 field/access/reset rows NOT RETRIEVED. Official HTML route confirmed, but output remains outline-only. TRM OPEN / NOT SIGNED OFF. No other MCU family or nonofficial source substituted.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing.
- Next: continue TI-hosted HTML navigation only when an actual section link/body response is observable; otherwise maintain the evidence blocker and work only on device-independent Korean ADC fundamentals. Re-fetch changed blobs and inspect exact-head CI before claiming persistence.


## 2026-12-08 — live GitHub refresh and exact-head validation

- Verified refs: main `3d9c08d701631d4adb2892d56fb4308d08659c0b`; PR #3 `f3172067392c349d6bb63160259d32f8ec3640c9` on `agent/ael-002-48v-modular-servo-brief`; PR #4 `e24134876728467a15a8d512511eb3c2ee1813e5` on `agent/mandatory-session-closeout`. Both PRs Open / Draft / Unmerged. Branch count 11; all `protected=false`. Compare: PR #3 1,915 ahead / 2 behind; PR #4 150 ahead / 3 behind. No merge/rebase.
- Exact-head Actions: main Push `47047728894` SUCCESS 2/2; PR #3 Push `48020446871` SUCCESS 9/9; PR #3 PR `48020456249` SUCCESS 9/9; PR #4 Push `48004195004` SUCCESS 2/2; PR #4 PR `48004204452` SUCCESS 2/2. Every surfaced run's jobs inspected once; no polling. PR #3 KiCad job passed CLI setup, custom symbol/footprint checks, netlist export, hierarchical ERC and disposable-copy C11 checks. main and PR #4 KiCad install/ERC/DRC skipped because no applicable KiCad changes. Combined commit-status contexts empty; separate from Actions.
- TI official HTML output remains outline-only; actual Chapter 16 prose, Figures 16-12–16-18 and Tables 16-35–16-69 remain NOT RETRIEVED. No nonofficial or other-MCU substitution.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; other ADC settings TBD; TRM OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER; no local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-08 — SPRUIW9C Rev.C Chapter 16 delivery recheck

- Official TI PDF extraction and indexes: turn303023view0, turn451048view0, turn451048view1 and turn451048view2; no Chapter 16 body, register rows or figure artwork exposed.
- Official TI HTML viewer route https://www.ti.com/document-viewer/lit/html/SPRUIW9C/GUID-B96F8D28-3802-4C3D-A4D8-5F7DEAC61AA1 returns outline-only Chapter 16 entries (turn995993view0, turn137860view0).
- Fresh TI searches turn196762search0 through turn196762search3 remain TOC/index excerpts. Direct PDF page opens at pp.1876 and 1916 failed (turn303023view1, turn303023view2).
- Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset rows not retrieved. TRM OPEN / NOT SIGNED OFF. Do not infer register settings.


## 2026-12-09 — ADC source and acquisition settling education

- Expanded docs/academy/15A-adc-sampling-and-conversion-foundations.md with a first-order source-impedance/sample-capacitor settling model, full-scale step and half-LSB educational bound, channel-to-channel memory effect, external RC filter/acquisition interaction, driver amplifier large-signal settling, and an integrated filter/acquisition/timing workflow.
- Clearly separated filter group delay, acquisition residual settling error and aperture timing jitter as distinct effects and budget items.
- All numerical examples are explicitly educational models, not F280039C specifications. No ADC clock, sample capacitor, switch resistance, ACQPS, SOC priority or trigger timing was inferred. Official SPRUIW9C Rev.C evidence gate remains open.


## 2026-12-09 — SPRUIW9C Rev.C official TI index-only retrieval

- TI official product page identifies the TMS320F28003x Technical Reference Manual Rev.C, HTML/PDF, dated March 28, 2024: https://www.ti.com/product/TMS320F280039C.
- Official HTML viewer identifies SPRUIW9C (October 2021–March 2024) and displays Chapter 16 TOC sections 16.1–16.15, including 16.3.3 ADC Acquisition (Sample and Hold) Window, 16.12 ADC Timings and 16.15 ADC Registers. Viewer currently returns outline/navigation only.
- Official PDF search index confirms TOC locators: Chapter 16 p.1849; 16.3.3 p.1857; Table 16-35 ADCCTL1 Register Field Descriptions p.1916; Table 16-69 ADCEVTSEL Register Field Descriptions p.1988. It also exposes table names/pages but not field rows.
- Direct official PDF opens for pp.1857, 1876 and 1916 fail. No actual Chapter 16 prose, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field/access/reset rows retrieved. Index hits must not be cited as register content.
- TI search result SPRUI33H is another MCU family and excluded. TI product datasheet SPRSP61C is a different document and is not a substitute for the requested TRM chapter.
- Disposition: OPEN / NOT RETRIEVED / NOT SIGNED OFF. No device-specific ADC settings promoted.

## 2026-12-09 — ADC sampling, filter dynamics and uncertainty review

- Added device-independent Korean Academy Sections 11–14: aperture-jitter error and sine-wave jitter-limited SNR; filter order/Q and group delay; interaction between external RC and ADC acquisition settling; complete measurement uncertainty budgeting.
- Equations state assumptions and units. RSS is restricted to independent standard uncertainties; covariance is required for correlated inputs. Worst-case limits, calibration residuals, datasheet guaranteed maxima, typical values and measured distributions remain distinct.
- No MCU-specific clock, ADC jitter, sample capacitor, switch resistance, acquisition window, filter value or SOC setting inferred. IA=A0, IB=B0, IC=C0 and VBUS=A1 remain candidate-only; all other ADC settings TBD.
- Education only; no physical measurement, energization, motor drive, flashing or HIL.

## 2026-12-09 — source access boundary clarification

- TI official PDF web-reader access improved: PDF metadata and TOC/index lines are readable, but the exposed extracted body stops at printed page 147, before Chapter 16 (starts p.1849). Figure 16-12–16-18 and Table 16-35–16-69 references are index-only. This is not actual technical-content retrieval.
- Do not infer register field semantics, reset values, access type or ADC configuration from table names or captions. Preserve TRM OPEN / NOT SIGNED OFF.
- Device-independent ADC theory in Academy Sections 11–14 remains educational, not an F280039C setting source.


## 2026-12-09 — SPRUIW9C Rev.C delivery boundary and ADC aperture-skew lesson

- Official TI PDF reader confirms SPRUIW9C identity/revision and Chapter 16 TOC locators. The current reader response still does not expose the actual Chapter 16 body, Figures 16-12–16-18 artwork or Tables 16-35–16-69 field/access/reset/description rows. Index metadata is not accepted as technical content.
- Evidence: official TI PDF https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf (reader refs turn484704view0 and turn755226view0); official TI index result turn867876search0. These refs support identity and locators only.
- Academy Section 15 adds device-independent aperture-skew reasoning: Δi ≈ (di/dt)Δt; it explicitly does not assign an F280039C skew, trigger, SOC or timing value.
- Keep TRM OPEN / NOT SIGNED OFF. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## 2026-12-09 — ADC aperture-skew uncertainty budget (device-independent Academy Section 17)

| Claim / method | Evidence basis | Applicability and limitation | Provenance |
|---|---|---|---|
| Channel aperture time can be decomposed into trigger reference plus synchronization, path and acquisition-start timing terms for review bookkeeping. | Explicit analytical bookkeeping model in Academy 15A §17.1; terms are not asserted to map to physical silicon blocks. | Use the manufacturer's own definitions and timing diagrams when available. This decomposition is a checklist, not a F28003x microarchitecture claim. | MODEL_DERIVED |
| A conservative skew bound can be formed by summing justified absolute bounds without assuming statistical independence. | Interval / worst-case arithmetic, Academy 15A §17.2. | Do not double-count correlated causes; each bound must carry its own source, conditions and reference point. RSS is not justified unless independence or covariance is established. | MODEL_DERIVED |
| First-order signal error scales with maximum local signal slope and aperture-time difference. | Taylor first-order relation, Academy 15A §17.3; previously taught as Δv ≈ (dv/dt)Δt and Δi ≈ (di/dt)Δt. | Valid as a local first-order approximation; nonlinear regions require waveform evaluation or a higher-order model. | MODEL_DERIVED |
| SPRUIW9C Rev.C Chapter 16 locator information is confirmed, but actual body, artwork and register field rows are not. | TI-hosted PDF search-index results for SPRUIW9C: Chapter 16 p.1849; §16.3.3 p.1857; Figures 16-12–16-18 pp.1876–1881; Tables 16-35–16-69 pp.1916–1988. Product page lists PDF and HTML. | Index metadata is navigation evidence only. It does not establish field semantics, access types, reset values, timing bounds or register settings. | DATASHEET_NOMINAL (document identity/revision only; no technical ADC value extracted) |

**Design disposition:** IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. All ADC settings remain TBD. TRM OPEN / NOT SIGNED OFF. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-09 — first-order ADC acquisition-settling derivation (device-independent)

| Claim / method | Evidence basis | Applicability and limitation | Provenance |
|---|---|---|---|
| A single-pole source-to-sampling-capacitor model has \(\tau=(R_{src}+R_{sw})C_s\) and residual error \(|E|=|\Delta V_0|e^{-t_{acq}/\tau}\). | Explicit ideal RC model and algebraic derivation in Academy 15C §12. | Educational approximation only. Does not establish any F280039C switch resistance, sampling capacitance, acquisition time, nonlinear behavior or guaranteed accuracy. | MODEL_DERIVED |
| For an allowed residual error, the ideal model requires \(t_{acq}\geq\tau\ln(|\Delta V_0|/E_{allow})\). | Solve the first-order exponential error inequality in Academy 15C §12. | Requires \(0<E_{allow}<|\Delta V_0|\); real designs must use the official device input model, timing definitions and operating conditions. | MODEL_DERIVED |
| A full-span N-bit ideal unipolar step settling to half LSB requires \((N+1)\ln 2\,\tau\) in that model. | LSB definition plus the ideal RC inequality, Academy 15C §12.1. | This is not total ADC accuracy and is not a device ACQPS recommendation. Example values 9.01τ (12-bit) and 11.78τ (16-bit) are mathematical illustrations only. | MODEL_DERIVED |
| Channel history can change the initial sampling-capacitor error \(\Delta V_0\). | Charge-storage interpretation of the initial condition in Academy 15C §12.2. | Actual mux/sampling-capacitor behavior must be established from the exact device's official input model. Do not prescribe channel ordering or dummy conversions from this generic model. | MODEL_DERIVED |

**Disposition:** No F280039C analog input parameter or ADC setting is inferred. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only; all other ADC settings TBD. TRM OPEN / NOT SIGNED OFF. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-09 — ADC error-budget aggregation (device-independent)

| Claim / method | Evidence basis | Applicability and limitation | Provenance |
|---|---|---|---|
| Deterministic simultaneous absolute bounds may be conservatively summed: \(|e_{total}|\leq\sum_i B_i\). | Triangle inequality applied to bounded error terms in Academy 15C §13.1. | Conservative bound only; requires each bound valid under the same operating conditions. No cancellation is assumed. | MODEL_DERIVED |
| Zero-mean mutually uncorrelated random-noise RMS terms combine by RSS: \(\sigma_{total}=\sqrt{\sum_i\sigma_i^2}\). | Variance addition for uncorrelated random variables in Academy 15C §13.1. | Not valid as an unconditional worst-case or peak bound. Correlated terms require covariance terms. | MODEL_DERIVED |
| Correlated noise requires covariance terms: \(\sigma^2_{total}=\sum_i\sigma_i^2+2\sum_{i<j}\operatorname{Cov}(n_i,n_j)\). | Variance of a sum, Academy 15C §13.1. | Requires a meaningful stochastic model and covariance information; not a device-specific noise claim. | MODEL_DERIVED |
| Do not double-count component errors already included in a manufacturer aggregate metric. | Measurement-definition review rule in Academy 15C §13.2. | The exact definition, bandwidth, operating conditions and included terms must be read from the applicable official source. | ENGINEERING_RULE |

**Disposition:** Educational only. All example values are hypothetical; no F280039C accuracy or ADC setting is inferred. IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD. TRM OPEN / NOT SIGNED OFF. OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.


## Source access limitation — TI SPRUIW9C Chapter 16 extraction retry (2026-12-09)

- Source: Texas Instruments, SPRUIW9C, official viewer `https://www.ti.com/document-viewer/lit/html/SPRUIW9`, TMS320F280039C family listing.
- Observed: viewer extraction exposes 1,775 lines; Chapter 16 is represented by its table of contents only (viewer lines 706–789). Targeted search for Table 16-35 returns no match. Figure 16-12 and Figure 16-18 searches return TOC context, not caption/artwork.
- Evidence classification: OFFICIAL_SOURCE_METADATA_AND_TOC_ONLY. This is not evidence for Chapter 16 prose, figure contents, or register-field data.
- Not retrieved: Chapter 16 body prose; Figures 16-12–16-18 artwork; Tables 16-35–16-69 bit/field, access, reset, and description rows.
- Engineering disposition: TRM OPEN / NOT SIGNED OFF. Do not fill missing facts from inference, unofficial sources, or other MCU families. All device-specific ADC settings remain TBD except existing channel mapping candidates.


## SPRUIW9C Rev.C — official PDF retrieval update (2026-12-10)

- **Source:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, Literature No. SPRUIW9C, October 2021 – Revised March 2024. Official PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf?ts=1794210538823. Official HTML viewer: https://www.ti.com/document-viewer/lit/html/SPRUIW9. PDF identity/revision confirmed from TI document front matter; official HTML coverage lists TMS320F280039C.
- **Verified navigation only:** Chapter 16 begins p.1849. Figures 16-12–16-18 are listed on pp.1876–1881. Tables 16-35–16-69 are listed on pp.1916–1988. See the dated delivery audit for the exact per-item page mapping and TI search evidence.
- **Evidence boundary:** PDF extraction currently returns only early document pages and cannot retrieve the requested later Chapter 16 body pages. The listed pages are navigation metadata, not evidence of field definitions or diagram details. Actual Chapter 16 prose, Figure artwork, and Table 16-35–16-69 bit/field/access/reset/description rows remain NOT RETRIEVED.
- **Review status:** OPEN / NOT SIGNED OFF. Do not use other C2000 family TRMs, datasheets, community-hosted files or search snippets as substitutes. Do not infer ADC settings from page titles or table names.


## TI SPRUIW9C Rev.C ADC Chapter 16 — extraction status update (2026-12-10)

- **Primary source identity verified:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, Literature Number SPRUIW9C, October 2021–Revised March 2024. Official PDF URL: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf. PDF front matter is visible in TI-hosted parsed document (web ref `turn293868view0`, lines 0–8).
- **TOC evidence retrieved:** Chapter 16 ADC section map is visible in the official PDF TOC (web ref `turn221946view0`, lines 573–649). It confirms 16.2 configurability; 16.3 SOC/trigger/acquisition/input-model/channel selection; 16.4 examples; 16.5 priority; 16.6 burst; 16.7 EOC/interrupt; 16.8 PPB; 16.9 OSDETECT; 16.10 power-up; 16.11 calibration; 16.12 timings; 16.13 additional information; 16.14 software; and 16.15 registers.
- **Figure index:** Figures 16-12–16-18 titles and printed pages 1876–1881 verified from TI PDF TOC (web refs `turn860882view3`, `turn860882view4`).
- **Register table index:** Tables 16-35–16-69 titles and printed pages 1916–1988 verified from TI PDF TOC (web ref `turn860882view2` lines 5278 onward; `turn547780search16`).
- **Hard limitation:** TI PDF extraction is 13,041 lines but its body currently ends at printed p.196 / section 3.16.3.9. Chapter 16 actual pages 1849 onward are not included; late-page screenshot is inaccessible. Actual Chapter 16 prose, original Figure 16-12–16-18 artwork and Table 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. TOC titles/page numbers do not establish the technical details.
- **Review disposition:** OPEN / NOT SIGNED OFF. Official TI only. Do not substitute other C2000 family documents or infer configuration.


## 2026-12-10 — SPRUIW9C Rev.C official indexed TOC evidence (locator only)

- Official TI indexed PDF source refs: `turn533059search13`, `turn533059search15`, `turn622613search12`, `turn622613search13`; opened extraction `turn234153view0` and end-of-extraction `turn425149view0`.
- Verified Chapter 16 locator map: §16.3 SOC principle p.1856; acquisition window and ADC input models p.1857; ADC timings p.1875; Figures 16-12–16-18 pp.1876–1881; ADC registers §16.15 p.1891; Tables 16-35–16-69 pp.1916–1988.
- Table-name locator details and figure captions are recorded in `docs/experiments/2026-12-08-spruiw9c-ch16-delivery-audit.md`.
- Extraction boundary: 10,116 lines, ending at printed p.200 / §3.16.3.11. This is before Chapter 16 p.1849. Direct canonical PDF open is inaccessible. Search-index snippets only expose TOC; no register body rows or figure artwork.
- Evidence classification: TOC locator verified; actual Chapter 16 prose, figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description remain **NOT RETRIEVED**. No MCU settings inferred.
- Disposition: **OPEN / NOT SIGNED OFF**. Official TI only; no other MCU family substitution.


## 2026-12-10 — Official TI PDF parser re-open, TOC caption correction, and retrieval boundary

- Official source: TI TMS320F28003x Technical Reference Manual SPRUIW9C Rev.C, October 2021–Revised March 2024, canonical PDF: https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf.
- The official PDF is now accessible through a search-mediated open (`turn280752view0`), reporting 13,041 extracted lines. This is an improvement over the earlier direct-open failure, but the returned extraction still stops at printed p.200 / §3.16.3.11, lines 13013–13039. It does not include Chapter 16.
- Official TOC locator evidence: `turn586749view0` lines 573–649; figures caption index `turn805707view2` lines 2520–2523; table locator rows `turn805707view1` lines 5278–5312; extraction cutoff `turn607891view0` lines 13013–13039.
- Correct Figure captions: 16-12 12-bit early interrupt timing; 16-13 12-bit late interrupt timing; 16-14 basic synchronous operation; 16-15 synchronous operation with multiple trigger sources; 16-16 synchronous operation with uneven SOC numbers; 16-17 asynchronous uneven SOC numbers—trigger overflow; 16-18 synchronous equivalent non-overlapping conversions. Page locators pp.1876–1881.
- Chapter 16 section locators include §16.3 SOC principle p.1856; trigger, acquisition window and input models p.1857; §16.12 ADC timings p.1875; §16.13 additional information p.1878; simultaneous sampling §16.13.3 p.1883; §16.15 ADC registers p.1891.
- Evidence classification: TOC and captions are verified locator evidence only. Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain **NOT RETRIEVED**. A direct p.1849 open and screenshot attempt both failed. Do not treat the TOC as register semantics or configuration guidance.
- Status: **TRM OPEN / NOT SIGNED OFF**. Official TI only; no unofficial source, guessed URL/GUID, or other MCU family used.


## TI-ADC-TRM-CH16-HTML-RETRY-2026-12-10 (Session 64)

- **Source:** Texas Instruments, *TMS320F28003x Real-Time Microcontrollers Technical Reference Manual*, SPRUIW9C, October 2021–March 2024; official HTML viewer https://www.ti.com/document-viewer/lit/html/SPRUIW9.
- **Scope requested:** Chapter 16 prose; Figures 16-12–16-18 artwork; Tables 16-35–16-69 register field, access, reset and description rows.
- **Verified:** TI viewer document identity/revision and device coverage include TMS320F280039C (official viewer extraction, lines 0–1; web ref `turn317547view0`). Chapter 16 table of contents is exposed at lines 706–789, including SOC acquisition window/input models, ADC timings and ADC registers.
- **Targeted retrieval:** Exact viewer find for `ADCCTL1 Register Field Descriptions` and `ADCSOC0CTL Register Field Descriptions` returned no matching text (web refs `turn153907view0`, `turn153907view1`). Find for `Figure 16-12` exposed only TOC surroundings, not figure artwork (web ref `turn153907view2`).
- **Evidence classification:** OFFICIAL_SOURCE_IDENTITY_AND_TOC_ONLY. No target Chapter 16 prose, figure artwork or register field rows retrieved. TOC is not evidence of bit positions, access types, reset values, descriptions or timing semantics.
- **Rejected:** Search results from other MCU families, unofficial copies, and adjacent F28003x datasheet/Driverlib collateral as substitutes for TRM body pages. No guessed section GUID, asset URL or viewer route.
- **Disposition:** **TRM OPEN / NOT SIGNED OFF**. Preserve candidate-only channel mapping and all existing engineering holds. No device-specific ADC configuration inferred.


## 2026-12-10 — Session 65 official PDF extraction retry

- Re-opened the canonical TI official PDF from TI's own search result: `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` (web ref `turn742371view0`). Document identity is SPRUIW9C, revised March 2024; extracted PDF has 10,361 lines.
- This extraction exposes Chapter 16 TOC locator entries (including ADC acquisition, input models, ADC timings, and register table titles) at lines 577–588 and 2,420–2,477. Exact find results for `ADCCTL1 Register Field Descriptions` and `ADCSOC0CTL Register Field Descriptions` still land only on TOC rows (web refs `turn381340view0`, `turn381340view1`); Figure 16-12 find returns caption-index rows only (web ref `turn381340view2`).
- Opened the end of the extraction: it stops at printed page 200 / Chapter 3 §3.16.3.11 CLBCLKCTL (web ref `turn439371view0`, lines 10292–10360). It does not include Chapter 16 body pages.
- A direct PDF screenshot request for PDF page index 1875 returned Internal Error / inaccessible (web ref `turn420272view0`).
- Therefore actual Chapter 16 prose remains NOT RETRIEVED; Figures 16-12–16-18 artwork remains NOT RETRIEVED; Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. TOC/caption metadata is locator evidence only, not technical evidence.
- No other MCU family, unofficial mirror, guessed GUID/URL, datasheet or Driverlib substitute used. No register semantics inferred. **TRM OPEN / NOT SIGNED OFF.**


## 2026-12-11 — TI ISO774x bypass requirement applied to CTRL-02

**Source record**
- Manufacturer: Texas Instruments
- Document: ISO774x High-Speed, Robust-EMC Reinforced and Basic Quad-Channel Digital Isolators
- Document ID / revision: SLLSEP4K Rev.K, August 2026
- Sections: §8.2.1, Table 8-1 (design requirements); §8.2.2, Figure 8-2 (typical circuit hook-up and placement)
- Official URL: https://www.ti.com/lit/ds/symlink/iso7741.pdf
- Retrieved facts: 0.1 µF between VCC1/GND1 and 0.1 µF between VCC2/GND2; each capacitor within 2 mm maximum of the corresponding VCC pin.
- Application: six schematic-only generic 100-nF capacitors C201–C206, two per ISO7741F U201–U203. MCU-side and isolated-side supply/return labels remain separate.
- Limitations: no capacitor MPN/package/voltage rating, footprint, PCB placement, isolated supply, isolation-layout approval or hardware validation. The 2-mm placement requirement remains OPEN.


## 2026-12-11 — TI official supply-decoupling source records for CTRL-03

**AMC1300**
- Document: AMC1300 Precision, ±250-mV Input, Reinforced Isolated Amplifier, SBAS895D Rev.D (May 2022).
- Sections: §10 Power Supply Recommendations; Figure 10-1.
- Official URL: https://www.ti.com/lit/ds/symlink/amc1300.pdf
- Retrieved facts: VDD1 and VDD2 each require low-ESR 100-nF in parallel with low-ESR 1-µF; all four close to device. MLCC effective capacitance must be checked under DC bias. GND1 requires a separate trace to the shunt's INN-side outer lead; INN uses the inner Kelvin lead.

**AMC1311**
- Document: AMC1311x High-Impedance, 2-V Input, Reinforced Isolated Amplifiers, SBAS786C Rev.C (June 2022).
- Sections: §10 Power Supply Recommendations; Figure 10-1.
- Official URL: https://www.ti.com/lit/ds/symlink/amc1311.pdf
- Retrieved facts: VDD1 and VDD2 each require low-ESR 100-nF in parallel with low-ESR 1-µF; all four close to device. MLCC effective capacitance must be checked under DC bias.

**OPA320**
- Document: OPAx320x Precision, 20-MHz, 0.9-pA, Low-Noise, RRIO CMOS Operational Amplifier With Shutdown, SBOS513F Rev.F (December 2016).
- Sections: §9 Power Supply Recommendations; §10.1 Layout Guidelines; Figure 49.
- Official URL: https://www.ti.com/lit/ds/symlink/opa320.pdf
- Retrieved facts: 0.1-µF bypass capacitors close to supply pins; connect between supply pins and ground. AEL-002 single-supply implementation uses +3V3_MCU and AGND.

Application: C401–C416 for four isolated amplifiers and C417–C420 for four OPA320 stages, all schematic-only with no footprints. Exact capacitor selection and placement remain OPEN.


## 2026-12-11 — Session 103 OPA320 operating-range conditions and AMC1311 divider reference

**OPA320 / OPAx320**
- Manufacturer: Texas Instruments; official datasheet SBOS513F Rev.F, August 2010–revised December 2016.
- Official URL: https://www.ti.com/lit/ds/symlink/opa320.pdf
- §6.3 Recommended Operating Conditions: VS = 1.8 V to 5.5 V; TA = −40°C to +125°C.
- §6.7 Electrical Characteristics (table precondition: VS = 1.8 V to 5.5 V, TA = 25°C, RL = 10 kΩ to VS/2, VCM = VOUT = VS/2 unless otherwise noted): VCM range = (V−)−0.1 V to (V+)+0.1 V. The table specifies output swing from both rails: RL=10 kΩ at 25°C, 10 mV minimum / 20 mV maximum; RL=2 kΩ at 25°C, 25 mV / 35 mV; RL=10 kΩ over −40°C to +125°C, 30 mV maximum; RL=2 kΩ over −40°C to +125°C, 45 mV maximum.
- §3 Description's “typically within 10 mV” is typical wording, not the full-temperature maximum. Do not use it as a guaranteed limit.
- Application: AEL-002 four OPA320 stages on +3V3_MCU/AGND. No output-range sign-off: actual amplifier load, differential input range, resistor tolerance, ADC input loading/acquisition and bias-source impedance/accuracy are not yet fully established. No output range or bias network is authorized by this record.
- Evidence locator: TI PDF printed pp. 6–8; PDF extraction references in Session 103 (turn449984view0, turn895632view1).

**AMC1311 high-side divider reference**
- Manufacturer: Texas Instruments; AMC1311 SBAS786C Rev.C, June 2022; §10 and Figure 10-1; official URL https://www.ti.com/lit/ds/symlink/amc1311.pdf.
- Retrieved facts: Figure 10-1 depicts the VDC resistive divider and RSNS input network referenced to GND1; §10 states VDD1 is supplied from a high-side ground-referenced 3.3-V/5-V rail or an isolated DC/DC supply, with decoupling referenced to GND1.
- Design implication: the divider return and VDD1/GND1 supply reference must be treated as one defined high-side domain. The schematic's GND_FIELD_AFE_TBD remains a placeholder, not proof of connection to DC-link negative or any named node. Divider resistor values, DC-link reference, supply source and isolation arrangement remain unresolved. Do not wire by assumption.

**Session 103 validation evidence (artifact from earlier SHA only)**
- Artifact 16474149459 from failed PR run 48689102396 / SHA 511c345fc99c476749cc8827fbf8929749e9be9b was downloaded and inspected. Its exported hierarchical netlist contains 85 components and all 26 bypass capacitor references C201–C206/C401–C420; an independent replay of the validator's 312 explicit connected-pin contracts found 312/312 matches and no unexpected connected pins. This artifact is not a CI result for later commits.
- Artifact ERC report: 8 errors, all eight exactly match the then-current documented allowlist in scripts/validate_ael002_erc.py; 156 warnings. DRC report: 0 hard DRC violations, 40 unconnected pads, 0 footprint errors; only unconnected_items category. This is a placement-only checkpoint, not fabrication readiness.
- Artifact does not include PCB/netlist-comparison execution logs or the failed job log. Failed run's exact failing job/step remains unknown; do not guess the CI failure cause.


## 2026-12-11 — SPRSP61C Rev.C ADC architecture source record (Session 110)

- **Manufacturer:** Texas Instruments.
- **Document:** *TMS320F28003x Real-Time Microcontrollers Datasheet*, SPRSP61C Rev.C; official PDF https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf.
- **Device scope:** The document's device list includes TMS320F280039C. Keep the device-family datasheet distinct from the SPRUIW9C Rev.C Technical Reference Manual.
- **Evidence locations:** §6.13.3, printed p.124; Figure 6-42 / Table 6-12, printed pp.125–126; §6.13.3.1.1, printed p.126; Figure 6-45, printed p.132.
- **Retrieved facts:** ADC is 12-bit SAR; one sample-and-hold circuit per ADC module; SOC-based wrapper; 16 configurable SOCs and 16 individually addressable result registers per ADC; single-ended ADCINx referenced to VREFLO. Table 6-12 distinguishes ADC clock, EOC location and burst mode as module-scoped from trigger source, converted channel and acquisition-window duration as SOC-scoped; resolution and signal mode are fixed, and reference selection applies across ADC modules. TI warns differing module-scoped settings between ADC modules can cause asynchronous operation.
- **Figure 6-45 conditions:** SOC0 and SOC1 use the same trigger; no other SOC is converting or pending at trigger time; round-robin pointer state selects SOC0 first; ADCINTSEL sets the ADCINT flag at SOC0 EOC; CPU interrupt propagation additionally depends on PIE configuration.
- **Evidence classification:** OFFICIAL_DATASHEET_ARCHITECTURE. This source supports ADC architecture/configurability teaching only. Figure 6-45 is conditional example evidence, not a general timing guarantee.
- **AEL disposition:** No SOC/channel/priority/trigger/ACQPS/clock/interrupt/DMA/aperture timing or firmware value selected. IA=A0, IB=B0, IC=C0, VBUS=A1 remain candidate-only. Actual SPRUIW9C Rev.C Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED; TRM OPEN / NOT SIGNED OFF.
- **Retrieval boundary:** Official TI HTML route exposes the Chapter 16 TOC but no target body. The current TI PDF search result turn867261search0 again exposes Table 16-35–16-69 titles/page locators only; direct PDF page open at printed p.1916 returned inaccessible (turn202866view0). Do not use unrelated MCU family results or infer fields from table names.


## Session 151 — authoritative sources added (2026-12-14)

- TI AMC1300 Rev.D SBAS895D: §6 Table 6-1 (INP/INN DC path to GND1), §9.2.2 (four-terminal Kelvin mapping and separate GND1 trace to INN-side outer lead), §10/Fig.10-1 and §11/Fig.11-1 (reference/decoupling/layout). https://www.ti.com/lit/ds/symlink/amc1300.pdf
- TI AMC1311x Rev.C SBAS786C and exact OPN package addendum dated 2026-02-06: https://www.ti.com/lit/ds/symlink/amc1311.pdf and https://www.ti.com/ods/sysadd/oa/symlink/amc1311_oa.pdf
- TI AMC1300 package option addendum dated 2026-02-06: https://www.ti.com/ods/sysadd/oa/symlink/amc1300_oa.pdf
- TI product detail pages currently identify AMC1300BDWV and AMC1311BDWV as ACTIVE, DWV/8-pin, but show out-of-stock/not available. Active/Production status is not inventory availability.
- TI SLYT762, “Selecting amplifiers for shunt-based current sensing in 3-phase motor drives,” ADJ 1Q 2019, Table 1 and pp.4–5: https://www.ti.com/lit/an/slyt762/slyt762.pdf

Scope: authoritative source review only; no hardware topology or component selection.

## Session 152 — primary-source review additions (2026-12-14)

- TI AMC1300 Rev.D SBAS895D §10 / Fig.10-1: if a four-terminal shunt is used, INP/INN connect to inner leads; GND1 connects by a separate trace to the outer lead on the INN side. The AEL-002 RSH_U/V/W symbols are logical placeholders with no manufacturer, MPN or physical terminal drawing, so the physical outer terminal cannot be assigned. https://www.ti.com/lit/ds/symlink/amc1300.pdf
- TI SLYT762, “Selecting amplifiers for shunt-based current sensing in 3-phase motor drives,” ADJ 1Q 2019, Fig.1/Fig.2/Table 1: documents DC-link, low-side and in-line placements; continuous-current and fault-detection trade-offs; high common-mode/CMRR for inline and low-side conduction-window limitations. 10 kV/µs in Fig.2 is an illustrative example, not an AEL design limit. https://www.ti.com/lit/an/slyt762/slyt762.pdf
- No manufacturer four-terminal shunt drawing or exact shunt orderable MPN is currently present in the AEL-002 project tree. No vendor-specific terminal geometry or ratings are claimed.
## Session 153 — TI AMC1300B terminal-reference source detail (2026-12-14)

- **Document:** Texas Instruments AMC1300 Precision, ±250-mV Input, Reinforced Isolated Amplifier, SBAS895D Rev.D (May 2018, revised May 2022), official PDF: https://www.ti.com/lit/ds/symlink/amc1300.pdf.
- **Pin evidence:** §6 / Figure 6-1 / Table 6-1, printed p.4: DWV-8 top-view pins 2=INP, 3=INN, 4=GND1; either INP or INN must have a DC current path to GND1.
- **Operating vs transient evidence:** §7.3, printed p.5: normal operating input common-mode range is −0.16 V to VDD1−2.1 V relative to GND1. §5 / Table 5 device comparison, printed p.3: AMC1300B CMTI 100 kV/µs minimum, 150 kV/µs typical. Do not treat CMTI as the steady-state input common-mode range.
- **Four-terminal shunt:** §9.2.2, printed p.24, and §10 / Figure 10-1, printed p.27: INP/INN connect to inner leads; GND1 connects to the outer lead on the INN side using a separate trace directly to the shunt. Do not short GND1 to INN at the IC. TI's description does not assign numeric terminal IDs to an unspecified shunt.
- **Layout:** §11.1 / Figure 11-1, printed p.28: place the shunt near INP/INN and keep both input connections symmetrical.
- **Signal delay:** Table 9-1, printed p.24, specifies 3 µs maximum for the stated 50%-input to 90%-output signal-delay condition. This is not the total protection-chain latency.
- **Placement trade-off:** TI SLYT762 ADJ 1Q 2019, Table 1 printed p.2 and low-side/in-line discussion pp.2–4: https://www.ti.com/lit/an/slyt762/slyt762.pdf. Low-side ON-time and settling, in-line continuous sensing/common-mode burden and fault observability are generic trade-offs, not an AEL topology approval.
- **Repository evidence:** exact PR #3 tree at HEAD f9e9f5723ee9800a0ce5505e6a4a91097bce2d58 contains 475 entries and no shunt/RSH/current-sense vendor/datasheet path. Native RSH_U/V/W remain logical placeholders only. No manufacturer drawing/MPN or physical terminal numbering found.
- **Disposition:** source interpretation only. No shunt, placement, ground, filter, ADC or protection decision.



## Session 154 — current-sense timing/error budget source map (2026-12-14)

- TI AMC1300 Rev.D SBAS895D §§6, 7.3, 9.2.2, 10/Fig.10-1, 11/Fig.11-1 remains the primary source for IC pin names, operating input common mode, CMTI distinction, inner Kelvin leads and separate GND1 trace to the INN-side outer shunt lead: https://www.ti.com/lit/ds/symlink/amc1300.pdf.
- TI SLYT762 ADJ 1Q 2019 Table 1 / Figs.1–2 remains generic evidence for low-side switch-ON-only current visibility versus in-line continuous phase current, common-mode burden and fault observability: https://www.ti.com/lit/an/slyt762/slyt762.pdf.
- Existing Academy 15C documents the device-independent single-pole ADC acquisition-settling model and error separation. New Academy 15D adds symbolic PWM-state timing, shunt I²R/pulse/TCR, AFE recovery, ADC aperture and independent protection-latency budget. No F280039C-specific ADC setting or unverified component limit is introduced.
- Repository search at exact PR #3 HEAD found no path named for a shunt/RSH/current-sense vendor artifact; native RSH_U/V/W remain logical placeholders. The validator contract is logical pin-to-net mapping only and does not assert the physical GND1 outer-terminal geometry. No numeric shunt terminal assignment is source-supported.


## Session 155 — current-sense worksheet equation review

Reviewed Academy 15D for interval and dimensional consistency. Corrected the duplicated escape in the PWM-period inline math; defined the low-side usable sample region as the set difference between the lower-switch conducting interval and the union of blanking, AFE-recovery and guard intervals, so overlapping exclusions are not double-subtracted and disjoint valid windows are not incorrectly summed. Clarified that the sample aperture must fit within one contiguous valid interval. Replaced the temperature-varying shunt average-loss shortcut with the time integral; the familiar I_RMS²R form is now explicitly limited to effectively constant resistance. TCR unit conversion and serial-vs-parallel protection-path delay summation are explicit. No component parameters or design decisions added.

Evidence boundary: these are mathematical definitions, not manufacturer performance claims. Exact shunt and gate-driver parts remain BLOCKED; no physical mapping, topology, ADC timing or protection latency selected.


## Session 156 — ADC-mediated protection latency decomposition (2026-12-14)

- Rechecked the exact-head Academy 15D worksheet, exact-part review and source-review register. No exact shunt orderable MPN/package terminal drawing/vendor thermal-pulse source was added; RSH_U/V/W remain logical-only and physical AMC1300B GND1-to-INN-side outer-lead mapping remains BLOCKED.
- No exact gate-driver MPN plus primary-source electrical contract for the AEL 380/650-V bus was found in the current source records. ISO7741F remains a digital isolator only; the gate-driver gate remains BLOCKED.
- Added a symbolic ADC-mediated fault-to-switch-off decomposition distinct from the analog-comparator hardware path. ADC acquisition/conversion, interrupt entry, scheduling, software detection, PWM trip, driver propagation and switch turn-off remain separate TBD terms. No timing value or device rating was inserted.
- Academy 15D delimiter regression now includes this worksheet. This checks source delimiter balance only; it does not render MathJax/KaTeX or validate the ChatGPT host/mobile UI.
- The PR #3 compare endpoint reports 300 file entries while PR metadata reports 442 changed files. Treat the compare listing as incomplete/capped; do not claim it is a complete current tree inventory. The Session 155 full-tree source absence findings remain the baseline, and no new exact-part evidence was found in the rechecked active records.


## 2026-12-15 — Session 160 post-CI primary-source candidate refresh

| Candidate | Official primary evidence | Verified facts | AEL disposition / boundary |
|---|---|---|---|
| Bourns CSS2H-2512K-5L00J (constructed candidate code) | Bourns CSS2H-2512 datasheet, electrical table, ordering key, dimensions and recommended pad layout: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf | CSS2H-2512K-5L00x is 5.0 mΩ / 2.5 W at 70°C terminal temperature; J=±5%, F=±1% (5L00F available upon request); K alloy; ±75 ppm/°C including copper terminals; <5 nH; 4-terminal pad pattern with outer I_A/I_B current pads and inner sense pads. 5× rated power / 5 s overload test has ΔR max 0.50%. | Candidate only; exact code orderability/stock unverified. Datasheet does not number physical pads or define sense polarity. The overload qualification is not a repetitive pulse SOA. 2.5 W rating does not approve AEL current/thermal use. No RSH symbol/net/footprint/BOM or GND1 terminal map changed. |
| TI UCC21520DWR / UCC21520ADWR | TI UCC21520/UCC21520A SLUSCJ9F Rev.F: https://www.ti.com/lit/ds/symlink/ucc21520.pdf; package addendum dated 2026-02-06; official orderable pages https://www.ti.com/product/UCC21520/part-details/UCC21520DWR and https://www.ti.com/product/UCC21520/part-details/UCC21520ADWR | Active DW-16 orderables; UCC21520 has 8-V output UVLO version, UCC21520A has 5-V version. Dual channel; 4-A source / 6-A sink peak; 3–18-V VCCI; output bias up to 25 V; 33-ns typical propagation; 20-ns minimum pulse; 6-ns max pulse-width distortion; minimum CMTI >125 V/ns; 5.7-kVrms isolation withstand. DW and ADW non-reel variants are obsolete. | Real gate-driver candidates, not selected AEL parts. Inventory not established. No gate-drive voltage, switch technology/Qg, count/allocation, supply sequence, fault response, insulation coordination, SCWT or safe-off system proof. ISO7741F remains a digital isolator only. |

The exact-part review now records the active orderable variants and the CSS2H four-terminal geometry distinction. All facts remain candidate evidence only. No purchase, CAD footprint, BOM, net, grounding, ADC, firmware or hardware change. Preserve all existing BLOCKED / OPEN states and NO-CHARGE / NO STACK / NO POWER.


## Session 163 — exact-head ERC spatial classification and primary-source refinement (2026-12-15)

| Evidence | New source-backed detail | Remaining boundary |
|---|---|---|
| KiCad ERC artifact `16824631045`, PR run `49420566960`, exact branch HEAD `97efab67f35f7175a7c9d41f0b2c1f8086972ee9` | 164 messages / 8 errors / 156 warnings. Off-grid warning class: 129 entries, all root sheet `/`; 71 symbol-pin endpoints + 58 wire endpoints, 111 unique coordinate pairs. Coordinate bins and report SHA-256 are in `docs/experiments/2026-12-15-ael002-erc-offgrid-triage.md`. | Coordinate inventory does not prove electrical connectivity or active grid. No snapping or schematic change. Eight staged errors and 24 dangling labels / 3 same-name warnings remain. |
| Bourns CSS2H-2512 datasheet, printed pp.1–2 | 5L00x K-type: 2.5 W at 70°C terminal temperature; ±75 ppm/°C including copper terminals; short-time overload 5× rated power for 5 s, ΔR max 0.50%; outer current I_A/I_B and inner sense terminals. | No repetitive pulse SOA, numeric pad IDs or sense polarity. Candidate only; no AEL thermal/current approval. |
| TI UCC21520/UCC21520A SLUSCJ9F Rev.F, §§6.3, 6.8, 8.3.1, 8.4.1; 2026-02-06 package addendum | UCC21520A 5-V UVLO variant: 6.5-V minimum recommended output bias; 6.0-V typ rising / 5.7-V typ falling. UCC21520 8-V UVLO variant: 9.2-V minimum recommended output bias; 8.5-V typ rising / 7.9-V typ falling. DWR/ADWR active production DW-16 reel orderables; DW/ADW non-reel variants obsolete. DISABLE is effective only while VCCI is above UVLO; open/ground permits normal operation. | Component UVLO/active-clamp behavior is not system safe-off proof. External switch gate OFF margin, Miller behavior, supplies, fault/latch, independent inhibit, SCWT and insulation coordination remain open. |

Primary sources:
- Bourns CSS2H-2512 series datasheet: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf
- TI UCC21520/UCC21520A datasheet SLUSCJ9F Rev.F: https://www.ti.com/lit/ds/symlink/ucc21520.pdf (revised November 2024); package option addendum dated 2026-02-06.

No part selected, no design value promoted, no CAD/BOM/net/footprint/ADC/firmware change. Preserve NO-CHARGE / NO STACK / NO POWER.
