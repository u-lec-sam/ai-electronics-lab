# 원버튼 운영 루프 (One-Button Operator Loop)

**목표:** 사용자가 매번 작업을 계획하거나 저장소 파일을 직접 관리하지 않아도 되도록 합니다. 실질적인 작업 응답에는 현재 대화용 **Run next task**와 새 대화창용 **Copy for new chat** 버튼을 함께 제공합니다. 두 버튼은 같은 canonical continuation prompt를 사용합니다.

## 프로젝트 관련 모든 실질적 응답의 운영 계약

1. **먼저 스스로 계획한다.** 최신 GitHub 저장소와 프로젝트 상태를 읽고, 의존성·차단 요인·근거·프로젝트 목표를 바탕으로 가장 가치 있고 안전한 다음 작업을 선정합니다.
2. **현재 응답에서도 실제 작업을 한다.** 버튼 클릭을 안내하는 것만으로 현재 차례의 작업을 대신하지 않습니다.
3. **활성 다음 작업은 하나로 유지한다.** 우선순위가 바뀌면 이 문서를 갱신합니다. 작업에는 구체적인 범위, 선정 이유, 완료 기준 및 차단 요인이 있어야 합니다.
4. **두 가지 이어가기 동작을 함께 제공한다.** 실질적인 진행 보고의 맨 아래에 **Run next task**와 **Copy for new chat** 버튼을 함께 제공합니다. 두 버튼은 동일한 canonical continuation prompt를 사용합니다. 첫 버튼은 현재 대화에 후속 메시지를 제출하고, 두 번째는 새 대화창에 붙여 넣을 수 있도록 같은 문구를 복사합니다.
5. **지속 실행을 과장하지 않는다.** 버튼은 백그라운드 데몬이 아닙니다. 사용자가 눌렀을 때만 실행되며, 실행할 때마다 GitHub 최신 상태를 다시 확인합니다.
6. **같은 설정을 반복해서 요구하지 않는다.** 연결된 도구로 가져올 수 있는 저장소 주소, 파일 내용, 명령어, 테스트 출력을 사용자에게 붙여 넣으라고 하지 않습니다.
7. **차단 질문은 최대 하나만 한다.** 물리적 작업, 필수 요구사항 누락 또는 중대한 안전·비용·보안 결정으로 안전한 진행이 막힐 때만 질문합니다.
8. **간결하고 검증 가능하게 보고한다.** 변경 사항, 확인된 결과, 미확인 항목, 다음 작업을 구분합니다.
9. **한국어를 기본 언어로 사용한다.** 설명·강의·설계 판단·작업 지시·테스트 보고는 한국어 우선이며, 전문 용어와 약어는 최초 등장 시 영어를 병기합니다. 공식 식별자와 원문 인용은 보존합니다. 세부 규칙은 docs/LANGUAGE_POLICY.md를 따릅니다.
10. **수식은 읽을 수 있게 제공한다.** 사용자용 설명에서는 raw LaTeX 명령어만 내놓지 않습니다. 일반 텍스트/Unicode 수식, 한국어로 읽는 문장, 기호 정의, 단위와 적용 조건을 함께 제공합니다. LaTeX 렌더링은 복잡한 식의 보조 표현으로만 사용합니다.
11. **프로젝트 현황판을 시작점으로 삼는다.** 작업 시작·종료 시 docs/PROJECT_DASHBOARD.md와 memory/PROJECT_STATE.md를 맞추고, branch/HEAD/PR/CI를 구분합니다. 이전 SHA의 성공을 최신 HEAD의 성공으로 옮겨 쓰지 않습니다.

## 자율 실행의 경계

- 사용자는 통상적이고 되돌릴 수 있는 저장소 작업을 자율적으로 수행하는 것을 선호합니다. 단, 이 선호가 새로운 플랫폼 권한을 부여하지는 않습니다.
- 사용자의 로컬 장치·컴퓨터·파일시스템·브라우저 프로필 또는 연결 도구 외부의 비공개 계정에 접근하지 않습니다.
- 비용을 발생시키거나, 민감한 정보를 공개하거나, 자격 증명을 노출하거나, 계정 권한을 변경하거나, 중대한 물리·전기 안전 결정을 내리기 전에는 적절한 승인과 보호 절차가 필요합니다.
- 백그라운드 실행을 주장하지 않습니다. GitHub Actions는 설정된 결정론적 워크플로만 실행합니다.
- **NO STACK / NO POWER:** 물리적 보드 결합·전원 인가·모터 구동·물리적 플래시 기록·HIL을 하지 않습니다. 문서·회로·PCB·펌웨어 설계, 호스트 테스트, SIL/시뮬레이션은 안전한 범위에서 계속합니다.

## 활성 다음 작업

### Engineering Academy Chapter 07 — capacitor-input phase-resolved rectifier completion gate

**범위:** Chapter 07의 31개 수식 읽기 카드와 유도 노트를 유지한다. 완료한 6다이오드 연속 DC 전류(DC 초크) 모델은 상별 R_s/L_s, upper/lower diode 전류 이동, 3-diode commutation overlap, RK4 및 KCL 검증이 있다. 이상적인 center-aligned min/max-injection SVPWM 전류 모델과 FFT bin도 추가했고 Kolar-Round Eq. (28)과 대조했다. 이제 **capacitor-input 펄스 정류기**에서 상별 6개 다이오드, 소스 R-L, DC-link capacitor/load, 도통 전환과 Q_rr를 함께 푸는 별도 모델을 개발한다. PWM 스펙트럼, 주파수별 ESR, 제조사 K_f, 코어/캔 온도, 수명식은 이미 문서화했으나 실제 capacitor series가 없으므로 기호식/가상 예제만 유지한다.

**선정 이유:** 현재 연속전류 모델과 capacitor-input DC측 등가 모델은 서로 다른 부하 모드다. 연속전류 모델의 overlap/다이오드 RMS를 capacitor-input 제품 스트레스에 적용하면 안 된다. 실제 iX7 입력 임피던스·정류기 부품·커패시터 시리즈가 TBD이므로 제품 정격을 꾸며내지 않고 이 모델 경계를 닫는 것이 우선이다.

**완료 기준:** 상별 6다이오드/커패시터 결합 시간영역 모델과 기존 DC측 등가 모델의 차이를 수치 비교하고, source R/L·부하·C·Q_rr 민감도를 회귀 테스트로 확인한다. 제조사 정확한 다이오드/커패시터 부품 자료가 확보되기 전에는 Q_rr, ESR(f,T), K_f, core/can temperature, lifetime을 symbolic/illustrative로 둔다. 공식 출처, 전체 diff, 정확한 최종 SHA Push CI와 PR CI를 각각 확인하고 한국어 표/용어 감사를 계속한다. 실제 AC 입력·전원 인가·물리 시험은 하지 않는다.

**차단/안전 경계:** iX7-style 단상 220 VAC와 삼상 380 VAC 제품 입력은 별도 변형으로 유지한다. 24–48 VDC는 프로젝트 저전압 평가 후보, BOOSTXL-3PHGANINV의 12–60 VDC는 제조사 EVM 범위로 각각 분리한다. **NO STACK / NO POWER**. PR #3 Open/Draft/Unmerged, PR #4 Draft 유지.
### AEL-002 — 실제 제품 설계 및 저전압 제어 보드 KiCad 구현

**범위:** 강의 추가를 주 작업에서 내리고 실제 설계 산출물을 우선한다. 제품 입력 요구는 3상 380 VAC 및 단상 220 VAC다. 입력별 AC front-end, 공통 DC-link/inverter/control platform, precharge/discharge/regen/protection, 3상 bridge/gate driver/current sensing/hardware trip을 설계한다. 현재 제안은 입력별 power module + 공통 DC link/인버터/제어 플랫폼이며 ADR Proposed 상태다. 저전압 제어 보드는 TI TMS320F280039C PZ 100-pin LQFP를 후보로 하여 pin audit 후 native KiCad schematic/PCB를 작성한다. 24–48 VDC BOOSTXL은 저전압 제어 검증용으로만 분리한다.

**현재 산출물:** 위 예비 설계 문서와 native KiCad schematic/PCB가 존재한다. 회로도에는 U1 전원·접지·리셋·JTAG 및 C1–C10/R1/R2가 캡처되었고, PCB에는 13개 풋프린트와 net assignment가 있다. 정확한 PR #3 HEAD의 netlist/pad-net 검증과 ERC/DRC 결과는 2026-11-30 최신 상태 기록을 참조한다. 외부 I/O 회로, copper, 최종 footprint, 전원/AGND/GND 계약은 미완료다.

**완료 기준:** F280039C PZ pin map 후보를 기준으로 custom KiCad symbol과 exact footprint/land pattern을 독립 감사하고, boot/JTAG/reset/power/decoupling, PWM/ADC/encoder/CAN FD/fault interface를 확정한 뒤 실제 KiCad schematic/PCB를 커밋한다. ERC/DRC를 실행하고 모든 경고/예외를 검토한다. AC front-end는 source-backed calculation, rating/thermal/isolation/EMC/protection review로만 진행한다. 기존 테스트를 삭제·약화하지 않고 설계 산출물 추적성 회귀 테스트를 추가한다. SOURCE_REVIEW_REGISTER, PROJECT_STATE, LANGUAGE_AUDIT 및 이 큐를 갱신하고 최종 SHA Push/PR CI를 확인한다.

**차단/안전 경계:** motor/output power/current, encoder electrical interface, power tolerance, regen sink, thermal, EMC/safety standard, AC front-end ratings remain TBD. 실제 측정·타깃 빌드·SIL/HIL·물리 시험을 수행했다고 주장하지 않는다. **NO STACK / NO POWER** 유지. PR #3 Open/Draft/Unmerged 유지.

### 하드웨어 작업 보류

- AEL-002 실물 샘플 리비전·핀 1·점퍼 확인, 보드 결합, 전원 인가 및 모터 시험은 금지 상태입니다.
- 네이티브 회로도/PCB 설계는 별도의 실제 엔지니어링 작업으로 계속 추진할 수 있습니다. 네이티브 KiCad 파일이 없으므로 ERC/DRC 통과를 주장하지 않습니다.

### AEL-001: STM32G0B1CET6 핀맵 및 예비 전원 트리 확인 (보류)

**보류 이유:** 현재 AEL-002의 파라미터 저장·서보 제어 의존성이 더 높은 우선순위입니다. AEL-002 제어/플랫폼 인터페이스가 충분히 정리된 뒤 재개하되, 구체적인 의존성 변화가 있으면 우선순위를 다시 평가합니다.

**완료 기준:** 정확한 주문 가능 MCU/패키지, 데이터시트·레퍼런스 매뉴얼·정오표 핀 교차 확인, 리셋/부트/디버그 및 전원 트리 검토, 출처 기록 갱신, 호스트/CI 검사. 물리적 전원 인가나 하드웨어 조립은 하지 않습니다.


**추가 진행 기록(2026-11-29, Chapter 16 지연 모델 정밀 검토):**
- 기준 HEAD f1938977813b30a48afa8c0981710a7613337d5a와 PR #3 Open/Draft/Unmerged, Push CI #718 및 PR CI #719 성공을 확인했다.
- Chapter 16의 sample-to-actuation 지연 정의를 ADC aperture 중심부터 유효 전압 적용까지로 구체화했다. 겹치는 DMA/CPU 구간의 중복 합산을 금지하고, AFE/센서 필터의 주파수 의존 위상은 전달함수 또는 교차 주파수 군지연으로 취급하도록 보강했다.
- PWM shadow-load 대기와 ZOH hold 응답을 별도 요소로 명확히 구분했다. ZOH를 이산시간 모델에 직접 포함하면 Ts/2 등가 지연을 중복 적용하지 않는다. 전류 루프가 속도 루프보다 빠른 5~10배 분리는 초기 휴리스틱으로만 표시했다.
- 기존 Chapter 16 계약 검사와 FOC-IL-001~012/FI16-01~25를 유지하고, 지연·교차 도메인 계약 회귀 검사를 추가했다. 기존 테스트 삭제·약화 없음.
- Chapter 16은 **부분**으로 유지한다. 독립 검토, 표/그림의 잔여 한국어 문장 감사, 정확한 MCU/SDK/ADC/PWM/AFE 설정 근거 확인이 남아 있다.
- 정적 문서·계약 검토만 수행했다. 타깃 빌드, Bode 측정, ADC/PWM 타이밍 캡처, current reconstruction 측정, OCP/OT injection, board inspection, stacking, power-up, motor test, HIL은 수행하지 않았다. **NO STACK / NO POWER**.


**계약 검사 진단(2026-11-29):** 중간 SHA 0b38c22daf89db355654c2f6f3d373aa16a48989에서 새 회귀 검사의 ZOH 문구가 LaTeX inline delimiter를 포함한 실제 본문과 정확히 일치하지 않아 CI가 실패했다. 본문 기술 계약이나 기존 테스트를 약화하지 않고 assertion을 실제 문구에 맞춰 수정했으며, 최종 Push/PR CI를 다시 확인한다.


**검증 완료 기록(2026-11-29):** 콘텐츠 SHA a24661773673c24aa10d3f0eb10ded02dce0497b에서 Push CI #726 / PR CI #727이 모두 성공했다. 8개 README의 로컬 Markdown 링크 96개 중 깨진 링크는 0개다. Chapter 16 계약 회귀, C scaffold, 파라미터 스키마/출처, parameter-store 및 payload-codec Host 테스트가 통과했다. KiCad ERC/DRC는 native design file 부재로 실행되지 않았다. PR #3 Open/Draft/Unmerged, NO STACK / NO POWER 유지. 다음 활성 작업은 Chapter 16 독립 기술 검토와 잔여 표·그림·실습 문장의 한국어 우선 감사다.


**사용자 요구 정정(2026-11-29):** 제품 입력 요구사항은 3상 380 VAC 및 단상 220 VAC다. 이전 24–48 VDC 단독 제품 범위는 잘못된 해석으로 폐기하고, 24–48 VDC BOOSTXL은 저전압 제어 검증 플랫폼으로만 분리한다. 현재 우선 작업은 AEL-002 요구사항/아키텍처/회귀 테스트의 정정이다. 버튼은 매 실질 응답 맨 아래에 표시한다.


**제품 설계 전환 기록(2026-11-29):** 시스템/AC 입력 토폴로지 문서와 F280039C PZ 제어 보드 예비 설계 입력을 추가했다. 다음 활성 작업은 F280039C PZ package pin-by-pin audit 및 native KiCad schematic/PCB 작성이다. 아직 KiCad 파일/ERC/DRC는 없다.


**2026-11-29 pin-map update:** F280039C PZ 100-pin package signal map and preliminary ePWM/ADC/eQEP/MCAN/JTAG assignments have been recorded in `design/TMS320F280039C_PZ_100PIN_PINMAP.csv`. Next step is custom KiCad symbol creation and independent package/land-pattern audit, then schematic capture, PCB placement/routing and ERC/DRC. Native KiCad files do not yet exist.


## 2026-11-29 — AEL-002 native CAD checkpoint

**산출물:** hardware/AEL-002_CONTROL_BOARD.kicad_sch, hardware/AEL-002_CONTROL_BOARD.kicad_pcb, custom 100-pin symbol, 100-pad provisional PZ footprint, F280039C_PZ_CAD_AUDIT.md. 현재는 MCU symbol/placement checkpoint다. 전원·decoupling·reset·boot·JTAG/cJTAG 회로는 아직 배선되지 않았고 PCB는 U1 배치만 있으며 copper routing/net 없음. ERC/DRC는 exact SHA CI 결과를 확인한 후 기록한다.

**다음 활성 작업:** AEL-002 제어보드 upstream auxiliary power source를 사용자에게 확인한다. 3.3/5V regulated, 별도 저전압 DC auxiliary(정격 범위 명시), main power module의 isolated auxiliary, mains/DC-link-derived isolated supply 중 실제 제품 계약을 확인한 뒤 regulator와 input protection을 설계한다. 답을 받기 전에는 24V/48V를 가정하거나 부품을 선택하지 않는다. NO STACK / NO POWER 및 PR #3 Open/Draft/Unmerged를 유지한다.


## 2026-11-29 — native KiCad baseline verified

MCU-only native schematic and U1-only PCB placement exist. KiCad 9 exact baseline SHA 28bc565f45d69e7be2af149170f0a874a03244c4: ERC 0 errors/0 warnings; DRC 0 violations/0 unconnected pads/0 footprint errors; Push #838 and PR #839 both passed. The zero ERC result is only an ERC-neutral parse baseline because all MCU pins are temporarily passive and no circuits are wired. DRC is only for U1 placement; there are no board nets or copper routes. Report artifact: https://github.com/u-lec-sam/ai-electronics-lab/actions/runs/46270289018/artifacts/15313813228.

**Next active work:** electrical pin type and GPIO mux audit against SPRSP61C/C2000Ware/SysConfig/errata; complete VDDIO/VDD/VDDA/VSS/VSSA/VREF power and decoupling, VREGENZ, XRSn, boot and JTAG/cJTAG circuits; then add PWM/ADC/eQEP/MCAN circuits under explicit TBD connector contracts. Route only after net definitions, stack-up and return-current constraints are approved. Maintain NO STACK / NO POWER and PR #3 Open/Draft/Unmerged.


## 2026-11-30 — next electrical design checkpoint

1. Use the 100-row pin electrical audit; eQEP1 GPIO6/7/9 PZ97/84/90; MCAN GPIO60/61 PZ44/91 to avoid GPIO50/51 eQEP conflict.
2. Capture VDDIO/VDDA/VDD/VSS/VSSA/VREF, decoupling and VREGENZ using TI SPRSP61C values.
3. Capture XRSn with 2.2–10 kΩ pull-up and ≤100 nF filter; external reset open-drain only; never distribute raw XRSn to other ICs due SPRZ496E BOR erratum.
4. Capture JTAG/cJTAG; retain debugger header contract TBD.
5. Preserve zero-pin Flash boot until USER OTP and recovery/security policy are defined.
6. Add PWM/ADC/eQEP/MCAN circuits only after interface voltage, direction, protection, termination and isolation contracts are approved.
7. Current native schematic/PCB remain MCU-only/U1-only without nets or copper; do not claim circuit capture/routing. Run exact-HEAD ERC/DRC after each native capture step.

Maintain PR #3 Open/Draft/Unmerged and NO STACK / NO POWER.


## 2026-11-30 — native netlist, PCB mapping and symbol audit checkpoint

- PR #3 baseline inspected at `1ba0771332ce6810efce295c2c03c4203e3bbece`.
- KiCad CLI exported the actual schematic XML netlist in Push/PR CI. 43 connected pin-to-net assignments across U1, C1–C10, R1 and R2 passed; the 13 actual PCB footprints carry the same 43 pad-net assignments.
- ERC: 0 errors / 0 warnings. DRC: 0 geometry violations / 37 expected unrouted pads / 0 footprint errors. No copper or zones.
- Corrected nine MCU symbol pin electrical types (pin 16 and pins 35–42 from bidirectional to input); adjusted audit rows for muxed DAC and GPIO/JTAG directions. Added a 100-pin symbol-vs-CSV validator and tightened schematic/PCB validators to reject unexpected connected pins/pads and extra/missing refs.
- Latest branch changes now require fresh exact-HEAD CI. Do not reuse the earlier baseline CI as evidence for the new commits.
- **Next active task:** inspect exact-HEAD Push/PR CI for these validator and symbol updates, re-fetch the changed files, then continue external connector-contract design.
- Safety: **NO STACK / NO POWER**. The PCB is placement-only; no physical assembly, energization, motor drive, or HIL.


### 2026-11-30 ERC follow-up

The first updated candidate head `420df9a4edf6ad0fbfc66ca3da0103a58fe62a7b` failed KiCad ERC due to one `lib_symbol_mismatch` warning after the external U1 symbol pin types changed but the schematic's embedded symbol copy remained stale. The embedded copy has now been synchronized, and the validator checks library/embedded/audit pin signatures. Latest candidate head `f09caa9f097b1c55c3893168f6a74850149b039f`; exact-head CI is pending. Do not report completion until Push/PR CI and ERC/DRC evidence are inspected.


## 2026-11-30 — next engineering task after native CAD verification

### AEL-002: review and design external low-voltage connector interfaces

**Scope:**
- Review the current PWM/gate-driver, trip/fault, ADC/sensing, encoder/eQEP, MCAN/CAN-FD and debug contracts.
- Check the F280039C electrical limits, mux assignments, analog input requirements, GPIO drive/thresholds, and applicable errata against official TI sources.
- Define candidate interface blocks (driver/buffer, fault receiver, analog protection/filter, differential encoder receiver, CAN transceiver, isolation and connector protection) only where source-backed requirements support them.
- Keep external equipment voltage, encoder standard, sensor ranges, cable length, isolation working voltage, connector family and termination values as TBD until the user/product requirement or selected part datasheet supports a value.
- Update schematic only for circuits whose electrical contract is sufficiently defined; otherwise record the missing requirement and design alternatives.

**Acceptance criteria:**
- Every interface signal has MCU pin/mux, direction, electrical domain, absolute/operating range, source/sink/current or analog range, frequency/bandwidth, protection and fail-safe requirements documented where known.
- Each proposed external IC has an exact part number and official datasheet/errata review before placement.
- No 5-V tolerance, encoder standard, isolation rating, CAN data rate, connector pinout or cable assumptions are invented.
- Open questions and decisions are explicit; no copper until stack-up, return path and AGND/GND strategy are approved.
- CI, ERC/DRC and GitHub persistence closeout are inspected on the exact candidate HEAD.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL, or hardware tests.


## 2026-11-30 — next task: interface block architecture

Create block-level interface options and a requirement-gap table for:
1. ePWM command and trip/fault return;
2. phase-current, DC-bus and temperature ADC sensing;
3. incremental encoder/eQEP (differential RS-422 vs single-ended alternatives kept separate);
4. MCAN/CAN-FD transceiver and bus protection;
5. debug/JTAG/cJTAG connector boundary.

Use the MCU-side limits now recorded in `F280039C_CONNECTOR_CONTRACTS.md`. Do not assume external voltage, signal standard, cable, connector, sensor output, CAN-FD data rate, isolation rating or termination. Each block should show the MCU-side pins/domain, external-side boundary, protection/translation/isolation function, power domains, fault behavior and unresolved inputs. Do not place an external IC until its exact datasheet and required interface contract are known.


## 2026-11-30 — next task: source-backed interface IC candidate review

Research candidate families and, where evidence is sufficient, exact parts for:
- CAN/CAN-FD transceiver (MCAN logic-side VIO, bus common-mode, data rate, standby/wakeup, ESD/surge, optional isolation);
- differential encoder receiver (RS-422 A/B/Z) versus single-ended buffer alternatives;
- ADC front-end options (precision amplifier, current-sense amplifier, differential/isolated amplifier) matched to still-TBD sensor topology;
- PWM logic buffer/digital isolator and fault receiver.

For each candidate, capture exact orderable part/package, supply rails, logic thresholds, data-rate/bandwidth, output drive, protection, isolation rating, temperature range, fail-safe behavior, errata and official datasheet revision. Do not choose a final component or value until the external equipment requirements and power/isolation domains are defined.


## 2026-11-30 — next task: low-voltage control-board power topology options

Develop source-backed options for the low-voltage control-board power tree:
- +3V3_MCU source and input protection;
- optional +5V_IF for CAN / interface devices;
- optional isolated +5V_BUS for ISO1042 or other isolated interfaces;
- internal 1.2-V VREG already generated by F280039C when VREGENZ is low;
- GND/AGND, isolated return and chassis/shield domains;
- sequencing, reset release, back-power prevention and safe PWM default state.

Do not assume the system provides 24 V, 48 V, or an auxiliary AC/DC rail. Compare possible source architectures and mark dependencies. Do not choose a regulator, input range, isolation working voltage or connector until the upstream power contract is known.


## 2026-11-30 — next task: upstream auxiliary power contract

Compare possible upstream sources without assuming one exists:
- externally regulated 3.3 V;
- externally regulated 5 V;
- a separate low-voltage DC auxiliary source with its actual voltage range **TBD**;
- an isolated auxiliary output from the main power-conversion assembly;
- a mains/DC-link-derived isolated supply (conceptual comparison only; no offline power-stage design or safety claim).

For each option, record the actual input range, available continuous/peak power, isolation relationship, startup/brownout/hold-up behavior, transient/surge/EMI environment, thermal and service implications. **Do not use 24 V or 48 V as assumed or default input values.** Do not select a regulator, fuse, connector, or isolation component until the actual upstream source contract is known. Ask the user only for the missing product-level source decision.

## 2026-11-30 — product-level blocker requiring one user decision

The control-board power-entry topology cannot be selected without the actual upstream auxiliary source and its voltage range/isolation relationship. The main 3-phase 380-VAC / single-phase 220-VAC drive input specification does not establish that the control board receives 24 V, 48 V, regulated 5 V, or a mains-derived isolated rail. The exact blocker and alternatives are documented in `design/AEL-002_UPSTREAM_AUX_POWER_SOURCE_DECISION.md`. Do not infer this requirement.


## 2026-11-30 — active task and verified power architecture comparison

### Completed in current turn
- Re-fetched the repository identity, active PRs, operating protocol, PR #4 closeout document, current AEL-002 power-domain documents and native KiCad CI artifact.
- Exact PR #3 candidate baseline `0aebc886bccfca4ffa68a76e3581913e5a63b320`, Push run `46381290175`: scaffold + KiCad jobs passed. Netlist has 43 connected assignments across 13 components; ERC 0/0; DRC 0 geometric violations, 37 expected unrouted pads, 0 footprint errors. PR CI for this SHA not observed.
- Compared five upstream auxiliary source architectures and separated the mandatory/conditional rail functions in `design/AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md`; experiment 0006 records the baseline and evidence.

### Deferred product blocker — obtain upstream auxiliary power contract (after Chapter 04)

**Scope:** ask for the actual source type and nominal/minimum/maximum voltage, available continuous/peak power, and isolation relationship to the HV DC link, PE/chassis and external interfaces. Then derive the power tree and rail budgets. Do not assume 24 V, 48 V or mains-derived power.

**Why:** A regulator/input protection design cannot be calculated without the source envelope. The 220/380-VAC product input does not define the control-board auxiliary rail.

**Acceptance:** source and voltage range explicit; available power and isolation boundary explicit; startup/brownout/transient environment specified or left as named TBDs; no regulator/fuse/connector/isolation component selected without evidence; exact-head CI and file re-fetch verified.

**Safety:** NO STACK / NO POWER. No physical assembly, energization, motor drive, HIL or hardware tests.

## Cross-chat continuation controls

Every substantive response must include both buttons with identical prompt text:

```text
Continue AI Electronics Lab autonomously from the latest GitHub state. First refresh the repository default branch, active PRs (especially PR #3 and PR #4), exact branch HEADs and CI, docs/PROJECT_DASHBOARD.md, docs/RECURSIVE_IMPROVEMENT.md, docs/SESSION_CLOSEOUT.md, docs/ENGINEERING_RULES.md, docs/ONE_BUTTON_OPERATOR_LOOP.md, memory/PROJECT_STATE.md, and the active project's source files. Keep equations human-readable: provide a plain-text/Unicode equation, Korean verbal reading, symbol definitions, units and assumptions; never leave raw LaTeX commands as the only presentation. Do not rely on prior chat summaries when GitHub can be checked. Execute the next Academy task, currently convert Chapter 04 AC circuits and three-phase power after reading its entire source, cross-checking authoritative references, and preserving equation meaning in Korean plain-text/Unicode. Include Korean readings, symbol/unit definitions, conditions, semantic review, learning rationale and AEL-002 applications for every core equation. Keep the separate AEL-002 upstream auxiliary source contract as an unresolved product blocker for a later task; do not assume 24 V, 48 V or mains-derived auxiliary power. Preserve NO STACK / NO POWER. Inspect actual native files and CI evidence; require CI to compare the just-exported schematic netlist against every connected native PCB pad; do not infer mappings from prose or hard-coded validator expectations alone. Report material GitHub/tool delays and independently useful intermediate findings promptly. Record user feedback, decisions, changes, exact test outcomes, failures, blockers, and next action in canonical GitHub files. Add regression tests for repeatable process failures. Commit on a traceable branch, re-fetch changed files and commit metadata, and inspect CI for the exact commit/PR HEAD before claiming completion. If any closeout step is blocked, explicitly say INCOMPLETE / NOT PERSISTED and record the blocker. Do not access my local device. NO STACK / NO POWER: no physical assembly, energization, motor drive, or hardware tests.
```


## 2026-11-30 — native schematic/PCB cross-check requirement

The native PCB currently contains 13 footprints and 43 connected pad-net assignments at the audited starting revision. That is a PCB-only observation, not a schematic-to-PCB match. CI must pass the netlist exported from the native schematic into the PCB validator and compare the complete connected pin/pad mapping in both directions. The former static PCB expectation table was removed from the cross-check path; its regression tests and exact-head CI remain pending until the current branch tip is validated.


## AEL-002 reference product — do not ask again

The user has explicitly identified the LS Mecapion iX7 series as the reference product family. Research official iX7 variant manuals first; distinguish iX700M (380–480 VAC family), iX7M (200–240 VAC), and iX7NH (100–120/200–240 VAC). AEL-002's stated target remains three-phase 380 VAC and single-phase 220 VAC. Do not apply one variant's ratings to another or assume control-power isolation from terminal separation alone. Never ask the user again which product example they meant.


## 사용자용 문서 가독성 및 운영 확인 개선 — 2026-11-30

- GitHub는 단순 저장소가 아니라 사용자가 스마트폰에서 직접 읽고 현재 상태를 파악하는 기본 문서 포털이다. 모든 설명은 한국어 우선, 짧은 문단, 적절한 제목·목록·최소 열 표로 작성한다.
- 수식은 일반 텍스트/Unicode를 기본으로 한다. 핵심 수식마다 읽기, 기호 정의, 단위, 적용 조건, 원문 의미 동등성, 설계 사용 예를 제공한다. LaTeX 소스만 제시하지 않는다.
- 각 주요 이론·법칙·수학 도구·부품 특성에는 왜 배워야 하는지, 실제 설계에서 어디에 쓰는지, 어떻게 확인하는지, 한계가 무엇인지 설명한다.
- 상시 확인(기본 브랜치/작업 HEAD/PR #3/exact-head CI/공통 운영 문서/안전 경계/최근 미완료 기록)과 상황별 확인(교육·수식·회로·PCB·펌웨어·부품·CI·출처 조사)을 분리해 [운영 확인 매트릭스](OPERATING_CHECK_MATRIX.md)에 기록했다.
- 세부 작성 기준은 [GitHub 문서 가독성 표준](GITHUB_DOCUMENTATION_STANDARD.md)을 따른다. 변경한 파일은 GitHub에서 다시 읽고 검증 수준을 분리해 기록한다.


## 2026-12-01 — Chapter 04 active task (equation conversion complete; final exact-head CI pending)

**Task:** Continue the sequential Engineering Academy readability and technical review with Chapter 04, AC circuits and three-phase power.

**Required start checks:** refresh main, PR #3/#4, branch HEAD, exact-head Push/PR CI, operating matrix and current active-task documents; read the entire Chapter 04 source, lesson checklist, language policy/audit, source register, and related AEL-002 AC input architecture and iX7 variant source records.

**Scope:** preserve AC peak/RMS/phase/phasor meanings, frequency/period, impedance and power-factor definitions, balanced three-phase line/phase relationships, active/reactive/apparent power, sign conventions and all applicability assumptions. Use Korean plain-text/Unicode equations and per-equation reading, symbols, units, conditions, semantic check, why it matters and AEL-002 application. Distinguish educational examples from product ratings.

**Acceptance:** full source comparison; source register update; chapter-specific audit/checklist; regression tests; GitHub re-fetch of changed files; exact final HEAD CI verified. Report only tests actually executed. PR #3 remains Open/Draft/Unmerged; no rebase/merge without explicit approval. **NO STACK / NO POWER**.

## 2026-12-01 — Chapter 04 execution correction

The active Academy task remains Chapter 04 AC circuits and three-phase power. The upstream auxiliary power source contract is a deferred AEL-002 product blocker, not the current active task. Do not allow the older auxiliary-power heading to override the latest Chapter 04 queue entry.

Chapter 04 was fully re-read. Its previous AEL-002 text incorrectly described a first 24–48 VDC prototype as the product baseline. The chapter's AEL-002 section, exercises and answers were corrected to the LS Mecapion iX7 series reference and the separate single-phase 220 VAC / three-phase 380 VAC product requirements. Exact SKU and phase capability remain TBD pending model-specific official manuals. BOOSTXL low-voltage evaluation context is kept separate.

The Chapter 04 source register, review checklist and equation audit were updated. A regression test was added. First run #1109 exposed an assertion wording mismatch (the test expected bold markdown not present in the actual heading); the assertion was corrected in the next commit. Do not claim the corrected test passes until exact-head CI for the corrected SHA completes.

## 2026-12-01 — Chapter 04 conversion closeout and next queue

**Current state:** the full Chapter 04 readability conversion is now implemented and GitHub-re-fetched. All 81 display-math blocks and 107 inline math expressions were converted to plain-text/Unicode. The chapter contains 21 core-equation reading cards with Korean reading, symbols/units, applicability, semantic/dimensional check, learning rationale and AEL-002 application. The examples and answer values were recomputed.

**CI distinction:** Push CI #1112 passed at exact SHA `da01e3f210ae3f42992158c86c93704a2305a433` with 71 tests and KiCad checks. That SHA predates the full Chapter 04 conversion and the four new conversion regression tests. The new tests have been added but must not be marked passed until Push CI for the final current SHA completes. PR-triggered CI remains a separate check; a missing PR run is not success.

**Product-source limitation:** LS Mecapion official product listings and model-specific manual post metadata for iX700M Ver1.4, iX7M Ver1.3 and iX7NH Ver1.7 were found. The manufacturer PDF download endpoint returned an invalid-access error, so model-specific input phase/wiring and exact SKU tables remain unverified and TBD. Do not claim PDF-body review. AEL-002 remains the user's iX7-series product reference with separate single-phase 220 VAC and three-phase 380 VAC input requirements; no single-SKU dual-input assumption. BOOSTXL 24–48 VDC remains separate.

**Chapter 04 closeout:** Push CI #1129 completed successfully on exact SHA `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`; 75 tests, all Chapter 04 tests, and KiCad jobs passed. Dashboard/state/checklist and changed files were re-fetched. PR-triggered CI was not observed and remains unverified.

**Next active Academy task:** Chapter 05 — magnetism, induction and motor fundamentals. Re-read the complete chapter, source register, checklist, related AEL-002 motor/encoder docs and adjacent chapters before editing. Apply the same full equation readability and source cross-check standard.

PR #3 stays Open/Draft/Unmerged; no rebase/merge. **NO STACK / NO POWER**.


## 2026-12-01 — Chapter 04 final closeout and Chapter 05 queue activation

Push CI #1129 completed successfully on exact branch HEAD `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`: 75 tests passed, all Chapter 04 checks passed, and KiCad netlist/ERC/DRC jobs passed. Artifact ID `15432032747`. PR-triggered CI was not observed. The dashboard, checklist, audit and project state have been reconciled with this evidence.

**Next active task:** Chapter 05 — magnetism, electromagnetic induction and motor fundamentals. Keep the LS Mecapion iX7 series product reference and separate single-phase 220 VAC / three-phase 380 VAC requirements. Continue NO STACK / NO POWER. Do not claim model-specific iX7 manual review until the PDF body is accessible.


## 2026-12-01 — Chapter 05 closeout and next task

Chapter 05 was reviewed against OpenStax University Physics Vol. 2 §§11.4, 11.5, 12.5–12.7 and 13.1–13.3/13.6, NIST CODATA 2022, imperix TN111 and TI C2000Ware MotorControl SDK documentation. The chapter now uses readable plain-text/Unicode equations (47 display blocks and 38 inline expressions converted) and 20 complete core-equation reading cards.

AEL-002 product correction: the reference product is LS Mecapion iX7 series; product input requirements are separate single-phase 220 VAC and three-phase 380 VAC variants. Do not assume a single SKU supports both. BOOSTXL-3PHGANINV 24–48 VDC remains a separate low-voltage evaluation path, not the product input. Exact iX7 SKU input wiring and motor parameters remain TBD until official model-specific source material is available.

The full Lorentz-force expression and magnetic-force component are distinguished; Ampère's integral form is scoped to magnetostatic/quasi-static conditions; μ₀ CODATA 2022 and the conventional engineering approximation are distinguished. No physical testing was performed. **NO STACK / NO POWER**.

The next active Academy task is **Chapter 07 capacitor-input phase-resolved six-diode/DC-link-capacitor coupling model**. Refresh Chapter 07, source register, checklist, language audit, dashboard/state and exact-head CI before editing. Keep the continuous-current DC-choke overlap model distinct from the capacitor-input pulsed model.


## User operating rule — no idle waiting (2026-12-01)

The user explicitly permits long substantive engineering work, potentially up to a day when justified, but prohibits idle waiting. Apply this to every autonomous operator-loop run:

1. Never leave the conversation silent while GitHub API, Actions, CI, downloads or remote review is pending. Report meaningful delays and the exact current status.
2. Use bounded remote checks. Do not run long polling loops or hold the entire task for one pending job.
3. When a remote job is queued/in progress, immediately switch to independent useful work: inspect logs from completed jobs, review source material, check calculations, audit artifacts, prepare regression tests, or improve documentation.
4. If the remaining step genuinely requires a remote result, return the verified partial state and resume after the result is available. Do not pretend a pending check passed.
5. Spend time on correctness, evidence, design rationale, tests and artifact quality—not on waiting. Record the reason, intended outcome, test evidence, unresolved items and next task in GitHub.
6. Long elapsed time is acceptable only when it produces substantive engineering value. No idle waiting, no unannounced delays, no fabricated completion.


## 2026-12-01 — Chapter 05 finalization and Chapter 06 preparation

Chapter 05 now distinguishes the AEL-002 project-defined 24–48 VDC evaluation candidate window from the BOOSTXL-3PHGANINV EVM's published 12–60 VDC input range (nominal 48 V, TI SLUUBP1A Rev. A §1.3.1 p.4). Do not treat either range as authorization to power hardware. EVM current/thermal values remain source-condition dependent and are not AEL-002 ratings.

Chapter 05 additionally distinguishes induction-machine rotor slip frequency f_r=s×f_s from synchronous rotor electrical frequency f_e=p×n/60. Its educational example at 3% slip and 60 Hz gives 1.8 Hz rotor frequency. This distinction is cross-checked against MIT OCW 6.685 and the Wiley induction-motor excerpt.

**Next active Academy task:** Chapter 06 — motor electrical, mechanical and thermal models. The current Chapter 06 source still contains the stale phrase that AEL-002 begins as a 24–48 VDC product and should be corrected to the iX7 product requirements (single-phase 220 VAC and three-phase 380 VAC variants), while keeping low-voltage evaluation as a separate path. Chapter 06 contains 86 display-math blocks and 147 inline math expressions; apply full readability conversion, source cross-check, data-sheet convention checks, example recalculation and regression tests.


**Chapter 06 closeout (2026-12-01):** 86 display equations and 147 inline expressions were converted to readable plain text/Unicode; 17 core equation cards were added. TI TIDUF67, imperix TN111, MathWorks PMSM DQ0, Kollmorgen terminology and NASA lumped-mass thermal model were cross-checked. Numerical examples were recalculated. Chapter 06 remains **partial** for remaining table/terminology localization and independent review. Actual motor parameters remain TBD. iX7 220/380 VAC input variants remain separate; BOOSTXL is a distinct low-voltage evaluation path. NO STACK / NO POWER.


## 2026-12-01 — Chapter 07 closeout and next task

Chapter 07 received a first-pass technical and numerical review. It distinguishes single-phase 220 VAC and three-phase 380 VAC iX7-style product input variants, keeps BOOSTXL-3PHGANINV low-voltage evaluation separate, and documents rectifier/PFC/AFE choices, DC-link energy/ripple/capacitor sizing, 2-level VSI states, SPWM/SVPWM voltage limits, deadtime, losses, precharge/discharge and regeneration/brake chopper models. Eighteen formula reading cards include Korean readings, symbols/units, assumptions, dimensional checks and AEL-002 relevance. Chapter 07 remains **partial** pending remaining language review and independent engineering review. No physical test or high-voltage design release is claimed. **NO STACK / NO POWER**.

**Next active task:** Chapter 07 independent review — verify rectifier waveform and capacitor recharge conduction-angle models, cross-check ripple/ESR and source applicability, finish Korean table/terminology audit. Chapter 08 Clarke/Park transforms and PMSM FOC begins only after the Chapter 07 review gate passes.

**Canonical continuation prompt for both controls:**

Continue AI Electronics Lab autonomously from the latest GitHub state. Refresh main, PR #3/#4, exact active branch HEAD, dashboard, project state, operating protocol, Chapter 07, source register, lesson checklist, language policy/audit and exact-head Push/PR CI. Next build a capacitor-input phase-resolved three-phase six-diode rectifier/DC-link model with per-phase source R/L, capacitor state, diode conduction transitions, commutation overlap and a clearly bounded Q_rr model; compare with the existing DC-side equivalent model and the completed continuous-current DC-choke model. Preserve iX7-style single-phase 220 VAC and three-phase 380 VAC as separate product input variants. Keep 24–48 VDC evaluation candidate and BOOSTXL 12–60 VDC manufacturer EVM range separate. Keep exact diode/capacitor series parameters symbolic unless manufacturer datasheets identify actual selected parts. Independently recalculate examples, cross-check authoritative sources, add regression tests without weakening existing tests, and update Chapter 07, source register, checklist, language audit, dashboard, project state, ONE_BUTTON_OPERATOR_LOOP and experiment record. Re-fetch changed files, inspect complete diff, verify exact final SHA Push CI and PR CI separately. Do not idle-wait for remote jobs. Preserve PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER, and no local-device access. Finish with Run next task and Copy for new chat controls.

## Chapter 07 CI #1150 correction — 2026-12-01

Push CI #1150 on SHA 1f4523bf790f860ae341a6ffb82e06b4810e40c4 found one new regression assertion mismatch: 85 of 86 scaffold tests passed; the KiCad job completed successfully. The chapter wording was made explicit and the assertion was preserved. Follow-up commit SHA: 6da5b96a0ae956ca4626540c14d10932a3c224f0. Do not idle-wait: continue review while exact-head CI starts. Keep PR #3 Open/Draft/Unmerged and NO STACK / NO POWER.


## Chapter 07 derivation expansion — 2026-12-01

Chapter 07 now includes a derivation supplement for the three-phase six-pulse rectifier average (60° line-to-line segment integration), capacitor charge/current/energy and sizing, SPWM/SVPWM voltage limits, dwell-time vector averaging, deadtime volt-seconds, ESR loss, RC precharge/discharge and regenerative/brake energy. The formula cards are 18. Prior exact-head Push CI #1152 passed on SHA 642526eac6c38182fff4f4f74507be5f6b69fda2 (86 tests + KiCad success); this derivation change needs a fresh exact-head run.


## Chapter 07 exact-head validation — 2026-12-01

Push CI #1153 succeeded on exact SHA 1f411d57f98e8f4fe7adf0af6c3eb977db96ae6a: scaffold 86 tests OK; KiCad job success. ERC 0 errors/0 warnings; DRC 0 geometry violations with 37 unconnected pads still present at placement-only stage. PR-triggered CI was not found for this SHA. Chapter 07 now contains 18 formula reading cards and a derivation supplement; it remains partial pending independent expert review, full Korean table audit and detailed rectifier waveform analysis. The current documentation closeout commit will need its own CI check. Next active task after the Chapter 07 review gate: Chapter 08 Clarke/Park transforms and PMSM FOC. NO STACK / NO POWER.


## Chapter 07 three-phase rectifier waveform refinement — 2026-12-01

The ideal six-pulse capacitor-input envelope model now distinguishes two estimates: 237 µF for the conservative assumption of no recharge during a full 60° interval, and 157.0 µF from a 2 µs discrete-time ideal-envelope/constant-power model at 380 V line-line, 50 Hz, 1 kW and 5% peak-to-peak ripple. The numerical model is validated by a new regression test. It omits finite source impedance, wiring inductance, diode drops/commutation overlap, ESR/ESL and thermal current stress. These are not AEL-002 component values. Continue Chapter 07 independent review and model refinement; Chapter 08 remains queued behind this review gate.


## Chapter 07 exact-head model regression — Push CI #1156

Push CI #1156 succeeded on content SHA 715253108261894af576800ae3370791b489ef84: 87 scaffold tests OK, KiCad job success. The added ideal 6-pulse rectifier-envelope model yields C≈157.0 µF for 380 V line-line, 50 Hz, 1 kW and 5% peak-to-peak ripple under zero-source-impedance, constant-power, instantaneous-clamp assumptions. The 237 µF full-60° no-recharge estimate remains a separate conservative bound. Neither is a component selection. Next active task remains Chapter 07 finite-source-impedance/diode-current/capacitor-thermal review and Korean table audit. PR CI remains unverified. NO STACK / NO POWER.


## Academy portal boundary alignment — 2026-12-01

The Engineering Academy README was corrected to match the AEL-002 iX7-style product concept: separate single-phase 220 VAC and three-phase 380 VAC product input variants; 24–48 VDC project candidate and BOOSTXL 12–60 VDC EVM remain separate low-voltage evaluation paths. It no longer describes AEL-002 as a 24–48 VDC bench prototype or 200/400 VAC as an unrelated product stage. Preserve NO STACK / NO POWER. The correction requires exact-head CI.


## Academy README alignment — exact-head Push CI #1158

The portal boundary correction passed Push CI #1158 on content SHA 4bcdf6a43f798b266013ccee578b40d272d3866c: 87 scaffold tests OK and KiCad job success. It now clearly separates the iX7-style 220 VAC single-phase / 380 VAC three-phase product input variants from the 24–48 VDC evaluation candidate and BOOSTXL's 12–60 VDC EVM range. PR CI for that SHA was not found. Continue Chapter 07 finite-source-impedance and capacitor thermal review; Chapter 08 remains queued.


## Chapter 07 phase-resolved bridge and PWM spectrum — current review gate

The continuous-current DC-choke six-diode model is implemented with per-phase R_s/L_s, upper/lower diode transitions, three-diode overlap, RK4 transfer and a phase-current KCL invariant. Its 380 V/50 Hz/1.889 A/0.50 mH case gives 2.688° overlap versus 2.693° analytical and 510.159 V average versus 510.141 V analytical. A separate illustrative triangular Q_rr pulse is a stress sensitivity, not a device model. The ideal min/max-injection PWM model gives 2.923 A capacitor ripple RMS versus 2.925 A Kolar-Round Eq. (28); FFT bins are recorded. Kolar Eq. (25) separated-band sum gives 3.9175 A; Eq. (26) fully correlated bound gives 5.5293 A.

**Not yet complete:** the continuous-current model is not the capacitor-input pulsed rectifier. Next build the phase-resolved capacitor-input six-diode/source-R-L/DC-link-capacitor coupled model and compare with the existing DC-side equivalent model. No actual diode or capacitor series is selected, so keep Q_rr/ESR(f,T)/K_f/thermal/lifetime inputs illustrative or symbolic. Chapter 07 remains partial. **NO STACK / NO POWER**.

### Chapter 07 finite-source model CI evidence — 2026-12-01
Push CI #1160 passed on exact content SHA 498ef34b7123011bbafb434fdff7012cf1fe1167: 89 scaffold tests OK, KiCad job success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. The model is a first-order DC-side equivalent with lumped R-L; the next gate is a phase-resolved six-diode source R-L model with commutation overlap/reverse recovery and PWM-band capacitor thermal-current analysis. Chapter 07 remains partial. **NO STACK / NO POWER**.


**추가 기술 구분:** Chapter 07에는 이제 연속 DC 전류 6펄스 브리지의 overlap-angle 근사식도 있다. 이는 stiff sinusoidal source 조건의 이론 참고이며, 커패시터 입력 정류기의 실제 펄스 도통/overlap을 대체하지 않는다. 다음 단계는 위상별 다이오드 상태를 직접 모델링하는 것이다.


**커패시터 열 모델 완료 기준 보강:** 제조사 시리즈별 주파수 보정계수와 ESR(f,T), 복합 주파수 손실 합산, 주변/코어 온도 및 수명 한계를 반영한다. 현재 저주파 정류 모델의 20 mΩ/5 K/W 예제는 가상 가정이며 제조사 열 한계를 의미하지 않는다.


### Chapter 07 exact-head CI #1163 and next review gate
Push CI #1163 succeeded on content SHA 3cfee5e663b2ea50cac89f4ac14b262dbba95be2: 89 scaffold tests OK; KiCad success; ERC 0/0; DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. Chapter 07 has 26 formula cards and manufacturer-backed frequency-dependent capacitor loss/thermal guidance. Continue with phase-resolved six-diode commutation/reverse-recovery and PWM-band capacitor-current/thermal analysis; Chapter 07 remains partial. **NO STACK / NO POWER**.


### Exact-head Push CI #1166
Content SHA a17214fe61411a97172f675824b0ee862c7032d7 passed Push CI #1166: 93 scaffold tests OK, KiCad job success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR CI was not found. The capacitor ripple note now includes both separated-band quadrature (3.9175 A) and fully correlated worst-case sum (5.5293 A) per Kolar-Round Eqs. (25)–(26). **NO STACK / NO POWER**.


### Exact-head Push CI #1167
SHA e13766d08a3a4475015e3ba41fe898169058e6af passed Push CI #1167: 93 scaffold tests OK, KiCad success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR CI was not found. Follow-up review keeps T_core and T_can separate; exact capacitor series remains unselected.


### Exact-head Push CI #1168 — final reviewed state
SHA ec74d3eba7fb0897a5089397021ff4c57f045c50 passed Push CI #1168: 93 scaffold tests OK, KiCad success, ERC 0/0, DRC 0 geometry violations with 37 unconnected pads. PR-triggered CI was not found. The core/can temperature notation is corrected: T_core=T_amb+ΔT_core; T_can is estimated separately from ESR loss and can-to-ambient thermal resistance. **NO STACK / NO POWER**.



## Active task — Chapter 07 capacitor-input phase-resolved rectifier

Continue from the latest GitHub state, not conversation assumptions. Refresh PR #3 active branch HEAD, PR #3/#4, main, dashboard, project state, operating rules, Chapter 07, source register, lesson checklist, language policy/audit, and exact-head Push/PR CI. Implement and independently verify the phase-resolved three-phase six-diode capacitor-input rectifier/DC-link model; compare against the existing DC-side equivalent and continuous-current DC-choke models. Keep Q_rr explicitly bounded and stress-only unless a selected diode datasheet supports a more detailed model. Keep iX7 single-phase 220 VAC and three-phase 380 VAC as separate product variants; keep AEL-002 24–48 VDC evaluation candidate separate from BOOSTXL 12–60 VDC EVM range. Do not invent exact diode/capacitor series values. Add regression tests without weakening existing tests, update all governing records and experiment notes, re-fetch every changed file, inspect the complete diff, and inspect final exact-SHA Push CI and PR CI separately. Do not idle-wait for remote jobs. Preserve PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER, no local-device access.



## Next active task — independently validate and refine Chapter 07 rectifier model

Continue from the latest GitHub state. First refresh main, PR #3/#4, active branch HEAD, dashboard, PROJECT_STATE, operating protocol, Chapter 07, source register, checklist, language policy/audit and exact-head Push/PR CI. Independently benchmark the capacitor-input model's dynamic waveforms and timestep convergence against an independently implemented numerical reference or a validated PLECS/analytical reference. Then assess the current one-group-at-a-time line-pair approximation and design a six-independent-diode phase-current model that supports simultaneous upper/lower commutation without confusing capacitor-input pulses with continuous DC-choke current. Keep Q_rr stress-only and symbolic unless an actual selected diode datasheet and test conditions support more. Update regression tests without weakening any existing test, update all records, re-fetch changed files, inspect complete diff, and verify final exact-SHA Push CI and PR CI separately. Do not idle-wait for remote jobs. Preserve iX7 single-phase 220 VAC and three-phase 380 VAC as separate variants, AEL-002 24–48 VDC evaluation candidate separate from BOOSTXL 12–60 VDC EVM, PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER, and no local-device access.
