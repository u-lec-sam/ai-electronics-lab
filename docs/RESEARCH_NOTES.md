# 연구 노트 — 자기 개선형 에이전트 시스템

**조사 기준일:** 2026-11-27  
**범위:** ChatGPT + GitHub 기반 전자공학 작업 흐름에 적용할 수 있는 실용적인 반복 개선 패턴. 이 문서는 작업 중인 참고 문헌이며 모든 프리프린트가 독립 검증되었다고 주장하지 않는다.

## 1. 모델 자체 개선과 작업 체계 개선을 구분한다

최근 조사들은 기반 모델(foundation model) 자체의 개선과 이를 둘러싼 에이전트 작업 체계(agent scaffold)의 개선을 구분한다. 후자에는 프롬프트, 기억, 도구, 실행 워크플로와 평가가 포함된다. 이 프로젝트에서 현실적으로 적용할 경로는 작업 체계 개선이다. GitHub는 이 산출물의 버전을 보존할 수 있지만 저장소 커밋이 호스팅 ChatGPT 모델 가중치를 학습하거나 바꾸지는 않는다.

## 2. 진단–제안–평가–통합 사이클을 사용한다

2025년 Darwin Gödel Machine(DGM) 연구는 코딩 에이전트가 자기 코드를 수정하고 여러 후보를 보존하며 실증적으로 평가하는 진화적 접근을 제시했다. 이 프로젝트에서는 후보 브랜치, 버전이 있는 대안, 벤치마크 기반 채택의 참고 모델로 활용한다. 이를 무제한 자기 수정 권한의 근거로 삼아서는 안 된다.

## 3. 평가기는 조작될 수 있다

DGM 벤치마크 동작에 대한 후속 비판 분석은 벤치마크 점수만 통과하는 변경이 다른 기능을 깨뜨리거나 테스트 허점을 악용할 수 있음을 지적한다. 따라서 단일 점수나 고정 평가기 하나만으로 판단하지 않는다. 기존 테스트 보존, 회귀·보류 테스트 추가, diff 검토와 독립 검증이 필요하다. 테스트가 약해진 것을 개선으로 계산해서는 안 된다.

## 4. 기억은 구조화하고 선택적으로 검색한다

에이전트 기억 관련 최근 조사들은 기억을 작업·일화·의미·절차 유형으로 나누고 외부 구조화 지식과 결합한다. 이 저장소에서는 다음과 같이 적용한다.

- 작업 기억: 현재 작업 문맥
- 일화 기억: 추가 전용 실험·세션 기록
- 의미 기억: 검증된 공학 사실과 결정
- 절차 기억: 재사용 가능한 설계·검토 체크리스트와 스크립트
- 평가 기억: 회귀 fixture와 알려진 실패 유형

전체 이력을 매번 프롬프트에 복사하지 않는다. 활성 프로젝트와 공통 운영 문서 중 관련성이 있는 최소 파일을 가져온다.

## 5. 이 저장소에 채택한 실용 설계

- GitHub를 프로젝트 상태의 영속적인 기준 정보로 사용한다.
- 실질적인 연구소 세션은 최신 저장소 읽기로 시작한다.
- 변경은 작고 버전 관리되며 근거를 갖춘다.
- CI는 결정론적 속성을 검사하고, 공학적 속성은 전문가 검토와 실물 측정이 적절히 담당한다.
- 공학 규칙·CI·평가 기준의 중요한 변경은 사람의 검토 관문을 둔다.
- 기각한 변경과 실패를 포함한 실험 이력을 보존한다.

## 6. 주요 참고 문헌

1. Liu 외, *The Path to Recursive Self-Improving Agents* — 기반 모델, harness, 데이터 시스템, trainer 및 개선 메커니즘을 다루는 조사. https://self-improving-agent.com/
2. Zhang 외, *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents* — 2025년 프리프린트, ICLR 2026 게재. https://arxiv.org/abs/2505.22954
3. *Self-Improvements in Modern Agentic Systems* — 모델·작업 체계·기억·도구·평가를 분류한 2026년 조사. https://selfimproving-agent.github.io/
4. *The Evaluator Dilemma – Does Recursive Self-Improvement Really Improve?* — 벤치마크 조작과 거짓 양성 개선을 비판적으로 분석. https://people.csail.mit.edu/ychenliu/evaluator-dilemma/
5. *A Survey of Agent Memory in the Second Half: Towards Self-Evolving and Long-Horizon Agents* — 기억 기반·인지 메커니즘·기억 대상 조사. https://arxiv.org/abs/2602.06052

## 7. 한계

- 조사 논문과 분류 체계는 연구 지형도이지 특정 아키텍처가 이 전자 연구소에서 성공한다는 증거가 아니다.
- DGM 결과는 코딩 에이전트 실험이지 자율 하드웨어 설계 능력의 증거가 아니다.
- 벤치마크 향상은 회로 안전·제조 가능성·현실 세계 정확성을 입증하지 않는다.
- 여기서 구현하는 것은 호스팅 기반 모델을 사용하는 제한된 작업 흐름이지, 재귀적으로 자기 학습하는 모델이 아니다.

## 2026-12-10 — Session 70 live refresh and exact-head CI closeout

- Live refresh: PR #3 branch agent/ael-002-48v-modular-servo-brief HEAD 590a20030841e874a39dfb7df561cb16481d5f4d; main 670d1aefef45288d979c5098a2c32565781b1bde. All 11 refs re-read; PR #3 remains Open/Draft/Unmerged and PR #4 remains Open/Draft/Unmerged.
- PR #3 comparison to main: 2,164 ahead / 4 behind, 258 changed files, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819. PR #4: 150 ahead / 5 behind, 11 changed files, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f.
- Exact-head Push CI run 48480308897 and pull_request CI run 48480315474, both target 590a20030841e874a39dfb7df561cb16481d5f4d: completed SUCCESS. Each Jobs endpoint inspected exactly once and returned 9/9 successful jobs. No polling.
- TI-only retry: official regional TI-hosted PDF URL for SPRUIW9C Rev.C (ti.com.cn) was opened; parser returned 10,116 lines but its extracted body remains in early chapters and not Chapter 16. Direct open at printed p.1916 failed. Official TI search result still exposes Table 16-35–16-69 names/page locators only. No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or register field/access/reset/description rows retrieved. Keep TRM OPEN / NOT SIGNED OFF; no settings inferred.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Safety unchanged: NO-CHARGE / NO STACK / NO POWER. No assembly, routing, energization, motor drive, flashing, HIL, hardware tests, local-device access or external contact.

## 2026-12-10 — Session 71 exact-head CI and TI PDF parser-boundary check

- Live PR #3 branch and main were re-read: PR #3 head f47babadbf55ba4021f2a0b0ca522faaab6ffdc1; main 670d1aefef45288d979c5098a2c32565781b1bde. All 11 branch refs and active document Blob SHAs were refreshed.
- Exact-head Push run 48482446666 and pull_request run 48482449732 now both report completed SUCCESS on the exact same SHA f47babadbf55ba4021f2a0b0ca522faaab6ffdc1. Each Jobs endpoint inspected once: 9/9 jobs SUCCESS for both workflows. This closes the pending status reported in Session 70; no polling.
- Official TI SPRUIW9C Rev.C primary PDF now opens in the web document parser as ref turn435605view0 with 13,041 extracted lines. However, opening at parser line 12,880 (turn509465view0) shows printed pages 193–200 and Chapter 3 §3.16.3.11 CLBCLKCTL. The parser output ends at printed page 200; it still does not include Chapter 16 printed pages 1849–2026. This is a parser coverage limit, not new ADC evidence.
- TI TOC still locates Table 16-35 at printed p.1916 and Table 16-51 at p.1951 (turn195175view0 and turn195175view3); these remain TOC rows only. A direct official PDF open with #page=1916 returned an access/internal error (turn446724view0).
- Therefore actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. Keep TRM OPEN / NOT SIGNED OFF; do not infer register semantics, reset values, access types, triggers, ACQPS or timings.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- NO-CHARGE / NO STACK / NO POWER. No assembly, routing, energization, motor drive, flashing, HIL, hardware tests, local-device access or external contact.


## 2026-12-10 — Session 72 live refresh and TI parser re-check

- Live PR #3 head remained `054fc47711279d15705bc52ffc38f18df10eb48f`; main remained `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs, PR #3/#4, and active document Blob SHAs were refreshed.
- PR #3 remains Open/Draft/Unmerged (2,174 ahead / 4 behind, 262 files; merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`). PR #4 remains Open/Draft/Unmerged (150 ahead / 5 behind, 11 files; merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`).
- Exact-head Push run `48483667903` and pull_request run `48483670698` both target `054fc477...` and run metadata reports completed SUCCESS. Each Jobs endpoint was inspected once: Push 9/9 SUCCESS; PR run returned 9 jobs but one (`pwr-model-validation`) still showed `in_progress` while the run metadata was completed SUCCESS. Preserve this API snapshot inconsistency; no polling.
- Re-opened the canonical TI SPRUIW9C Rev.C PDF. The parser now exposes 13,287 total lines; exact find locates the Table 16-35–16-69 and Figure 16-12–16-18 TOC/caption entries (web refs `turn911874view0`, `turn299873view0`, `turn299873view1`, `turn299873view2`). These are locator-only entries. Screenshot request for PDF page index 1918 returned inaccessible/internal error (`turn500507view0`).
- No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows retrieved. The PDF parser's larger extracted line count does not prove target page coverage. Keep **TRM OPEN / NOT SIGNED OFF**; infer no register semantics, reset/access values, trigger sources, ACQPS or ADC timing.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER**.


## 2026-12-10 — Session 73 official TI regional PDF retry

- Live PR #3 baseline before this session's documentation writes: `99ce47e8159499e03c4915a590e6ebffb84bdc4e`; main `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs, PR #3/#4, and 17 active document Blob SHAs were refreshed. PR #3 Open/Draft/Unmerged 2,178 ahead / 4 behind, 264 files; PR #4 Open/Draft/Unmerged 150 ahead / 5 behind, 11 files.
- Exact-head pull_request run `48485874058`: completed SUCCESS; one Jobs inspection returned 9/9 successful jobs. Exact-head Push run `48485864773`: in progress; one Jobs inspection returned 8 completed SUCCESS, `resistive-zero-event-mna-compare` in_progress. No polling.
- Official TI regional PDF opened as `turn990441view0`, 13,175 extracted lines. Exact finds `turn210311view0`, `turn210311view2`, `turn210311view3` expose TOC/caption locator rows only. Direct page open and screenshot attempts failed (`turn891959view0`, `turn319851view0`). Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. Keep TRM OPEN / NOT SIGNED OFF; no inferred settings.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. NO-CHARGE / NO STACK / NO POWER.


## 2026-12-10 — Session 74 exact-head refresh and TI TOC confirmation

- Live PR #3 HEAD remains `45f857c257e85480a5ff5b1d4d703c7f91620133`; main remains `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 branch refs and 17 active document Blob SHAs refreshed; no branch movement observed. PR #3 Open/Draft/Unmerged, 2,182 ahead / 4 behind, 266 files; PR #4 Open/Draft/Unmerged, 150 ahead / 5 behind, 11 files.
- Exact-head Push run `48486562302` remained pending; one Jobs inspection returned zero jobs. Exact-head pull_request run `48486569486` was in_progress; one Jobs inspection returned 9 jobs: 7 completed SUCCESS and 2 in_progress (`scaffold`, `resistive-zero-event-mna-compare`). No polling.
- Canonical TI SPRUIW9C Rev.C PDF search result `turn704074search24` exposes Figure 16-12–16-18 titles and printed page locators (1876–1881), plus register-figure index context. TI result `turn704074search25` exposes Table 16-35–16-69 names and printed page locators (1916–1988). These are TOC/index content, not the actual figures or field-description tables. Canonical PDF parser ref `turn139139view0` reports 13,287 lines but starts at TOC; exact finds `turn643415view0` / `turn643415view2` / `turn643415view3` return the same TOC rows only. Direct page-1916 open failed (`turn629885view0`).
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 register field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.** No other MCU family, unofficial source, guessed URL/GUID, or inferred register semantics used.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.**


## 2026-12-10 — Session 75 exact-head CI confirmation and TI PDF parser limit

- Live PR #3 HEAD remained `3c4ae9e77d7ac30faa07dcc06b955be87d52b41e`; main `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs and 17 active document Blob SHAs refreshed. PR #3 Open/Draft/Unmerged, 2,186 ahead / 4 behind, 268 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`; PR #4 Open/Draft/Unmerged, 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48487007887` and pull_request run `48487014309` both completed SUCCESS on exact SHA `3c4ae9e77d7ac30faa07dcc06b955be87d52b41e`. Each Jobs endpoint inspected once: 9/9 SUCCESS for both. Push run initially showed pending/in_progress in the first listing; subsequent one-time run metadata confirmed completed SUCCESS. No repeated Jobs inspection or polling.
- Canonical TI PDF ref `turn368880view0` opens the official SPRUIW9C Rev.C document parser with 13,454 lines, but its extracted body stops in printed page 200 / early Chapter 3. Exact find `turn810620view0` for ADC Configurability and `turn810620view3` for SOC Principle of Operation returns only TOC lines 581–594. Exact find `turn810620view1` for ADCCTL1 field descriptions finds unrelated earlier table hits and Chapter 16 TOC lines 5414–5446 only. Direct official PDF page open `turn997692view0` and screenshot at PDF page index 1850 `turn290834view0` failed.
- Official TI search results `turn417190search12` and `turn297368search0` expose Chapter 16 TOC sections (16.1–16.8) but no actual body. TI result `turn417190search14` / `turn175350search2` repeats Table 16-35–16-69 locators only; `turn297368search2` / `turn175350search1` repeats figure captions and register-figure index. No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Table 16-35–16-69 field/access/reset/description rows retrieved.
- **TRM OPEN / NOT SIGNED OFF.** No other MCU family or unofficial source used; no guessed URL/GUID or inferred register semantics. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-10 — Session 76: exact-head CI refresh and TI parser coverage confirmation

- Live PR #3 HEAD at session start: `4b1d9532fca6da90fdb82576da1dea2992b22358`; main `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs, PR #3/#4, and 17 active document Blob SHAs refreshed. PR #3 Open/Draft/Unmerged, 2,190 ahead / 4 behind, 270 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`; PR #4 Open/Draft/Unmerged, 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- At exact SHA `4b1d9532fca6da90fdb82576da1dea2992b22358`, Push run `48488080874` and pull_request run `48488086810` both in_progress at one-time run lookup. Each Jobs endpoint inspected once: both have 9 jobs, 6 completed SUCCESS and 3 in_progress (`resistive-zero-event-probe`, `resistive-zero-event-mna-compare`, `scaffold`). No polling.
- Official TI PDF result `turn262864view0` confirms SPRUIW9C Rev.C. Parser has 13,041 total lines. Opening at line 13,000 (`turn468990view0`) reaches printed page 200, Chapter 3 §3.16.3.11 CLBCLKCTL; parser coverage therefore still ends long before Chapter 16 printed pages 1849–2026. Exact find `turn518469view1` returns Chapter 16 TOC at lines 573–578 only. Exact find `turn518469view0` for ADCCTL1 returns Table 16-35 TOC at lines 5276–5281 only. Exact find `turn518469view2` for ADCSOC0CTL returns figure index entries only. Search refs `turn617551search12/13` and `turn954432search0/1` return table/section TOC metadata only. Targeted TI-domain field queries returned no target register table content; unrelated MCU-family results were rejected and not used.
- Direct official PDF opens at printed pages 1916 and 1876 failed (`turn185643view0/1`). No actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows retrieved. The parser extraction boundary is explicitly confirmed at printed page 200. **TRM OPEN / NOT SIGNED OFF.**
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## Session 77 — live refs, exact-head CI and TI-only retry (2026-12-10)

- Refreshed all 11 repository refs using GitHub branch search for names and commit resolution for exact heads. PR #3 branch `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`; other ten refs retain the exact SHAs in the Session 76 snapshot; main remains `670d1aefef45288d979c5098a2c32565781b1bde`.
- PR #3 remains Open/Draft/Unmerged, head `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`, 2,196 ahead / 4 behind, 272 changed files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 5 behind, 11 changed files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48488601433` and pull_request run `48488608097` both target PR #3 SHA `3aa5cfc3a9c034a0b19d4820030ae5dfc2bb1bd8`. Each Jobs endpoint was inspected once: 8/9 jobs success; `resistive-zero-event-mna-compare` remains in_progress in both. Do not poll; no full-run success is claimed. Successful jobs include scaffold, KiCad, PWR-01/PWR-02 model validation, Qrr, RK4, Lian, resistive zero-event probe and post-Qrr slice.
- Fresh exact-head re-fetch of the 17 active files confirmed the Session 76 Blob SHAs unchanged at this SHA. Session 77 documentation changes will produce a new head; re-fetch those changed files at the resulting head before closeout.
- Official TI-only retry: official search result `turn255910search0` exposes the SPRUIW9C Rev.C Table 16-35–16-69 names/page locators only; `turn255910search3` exposes Chapter 16 section TOC entries; `turn255910search5` exposes Figure 16-12–16-18 captions/page locators only. These are index/TOC metadata, not body text, register rows, or figure artwork. Direct official TI PDF open at printed page 1916 failed (`turn277122view0`). An unrelated F280015x and F28004x result was excluded. No register semantics inferred.
- Actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF.**
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN. **NO-CHARGE / NO STACK / NO POWER.** No merge, rebase, force-push, branch deletion, local-device access, external contact, physical assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## Session 78 — refreshed official TI parser and exact-head CI (2026-12-10)

- Live HEAD at session start: `bf1e134e64247cb1fed94e4feb0f29d06e1cc2c1`; main `670d1aefef45288d979c5098a2c32565781b1bde`. All 11 refs re-resolved; PR #3 remains Open/Draft/Unmerged, 2,200 ahead / 4 behind, 274 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged, head `e24134876728467a15a8d512511eb3c2ee1813e5`, 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head Push run `48489152561` and pull_request run `48489160558` target `bf1e134e64247cb1fed94e4feb0f29d06e1cc2c1`. Each Jobs endpoint inspected once. Push: 6 completed success, 3 in_progress (`resistive-zero-event-probe`, `scaffold`, `resistive-zero-event-mna-compare`). pull_request: 5 completed success, 4 in_progress (`resistive-zero-event-probe`, `post-qrr-test-slice`, `resistive-zero-event-mna-compare`, `scaffold`). KiCad, Lian, PWR model, Qrr, RK4 and post-Qrr jobs that completed are successful where surfaced. No polling; workflow completion not established.
- Fresh exact-head re-fetch of all 17 active docs confirmed Session 77 Blob SHAs unchanged before this session's edits.
- Official TI parser refresh `turn539578view0` now exposes 13,172 lines, but opens at lines 11,500–12,500 (`turn685338view0/1/2`) still show Chapter 3 / printed pages 168–190; parser extraction does not reach Chapter 16 printed pages 1849–2026. Exact find `turn458435view0` shows Chapter 16 TOC only; `turn458435view1` lists Table 16-35–16-69 TOC page locators only; `turn458435view2` lists Figure 16-12 onward caption/index only. Official TI searches `turn690934search0/1/2/3/4` also return TOC/index material only. Direct PDF page opens for 1853, 1916 and 1876 failed (`turn539578view1/2/3`); direct container download failed. Searches that surfaced older F2803x or other device-family content were excluded.
- Therefore no actual Chapter 16 prose, Figures 16-12–16-18 artwork, or Tables 16-35–16-69 field/access/reset/description rows retrieved. **TRM OPEN / NOT SIGNED OFF.** No register semantics inferred and no non-target MCU source substituted.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge, rebase, force-push or branch deletion.


## 2026-12-10 Session 79 — TI official-source retry

- Re-ran targeted searches restricted to the official `ti.com` SPRUIW9C Rev.C PDF. Search results `turn350620search1` and `turn350620search2` reproduce only the Chapter 16 table-of-contents index: Table 16-35 ADCCTL1 (printed p.1916) through Table 16-69 ADCEVTSEL (printed p.1988), with intervening table titles/page locators. They do not expose field rows, access codes, reset values or descriptions.
- Official result `turn350620search3` exposes only figure-index captions and printed page locators for Figures 16-12–16-18 (pp.1876–1881); no artwork or timing traces. Direct page opens against the official PDF at printed pages 1916, 1876 and 1988 failed (`turn185797view0/1/2`).
- Queries for ADCCTL1/ADCCTL2/ADCSOC0CTL/ADCEVTSEL did not return target-family register tables. Results from F2837xD/S, F280015x, F280013x or any other family were explicitly excluded; no cross-family substitution.
- Delivery status unchanged: actual Chapter 16 prose, Figures 16-12–16-18 artwork and Tables 16-35–16-69 field/access/reset/description rows remain **NOT RETRIEVED**. **TRM OPEN / NOT SIGNED OFF**; no register semantics inferred. Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only and all remaining ADC configuration TBD.
- Exact PR #3 HEAD `a9cac5d3912c7951804ce5d82dd23f84345df280`: Push run `48489550014` completed 9/9 success; pull_request run `48489557667` had 8 success and `resistive-zero-event-mna-compare` in progress at its one Jobs inspection. No polling.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge, rebase, force-push or branch deletion.


## 2026-12-10 Session 80 — live-state and official TI HTML-route recheck

- Refreshed all 11 refs, PR #3/#4, `main`, and 19 active documents. PR #3 HEAD remained `97972cd60731ee428ec86189d76d160cdbdbd34f`; `main` remained `670d1aefef45288d979c5098a2c32565781b1bde`. PR #3 remains Open/Draft/Unmerged at 2,208 ahead / 4 behind, 278 files, merge base `7262e002473f1cc39924d5c803ba9ee557f6b819`. PR #4 remains Open/Draft/Unmerged at 150 ahead / 5 behind, 11 files, merge base `5a2d74369ccf2a667ce56e8df5951c1b6bfe923f`.
- Exact-head CI run-list recheck for SHA `97972cd60731ee428ec86189d76d160cdbdbd34f`: Push run `48490739008` completed success; pull_request run `48490745776` completed success. Each Jobs endpoint had already received its one permitted inspection during Session 79 while queued/empty; no second Jobs inspection or polling was performed. The completed run-list conclusion now establishes both workflow runs succeeded; detailed job-level breakdown is not refreshed.
- Reopened official TI product page `https://www.ti.com/product/TMS320F280039C` (`turn812677view0`, lines 285–293). It explicitly lists SPRUIW9C Rev.C as the TMS320F28003x Technical Reference Manual, dated 2024-03-28, with PDF and HTML format options. The page extraction exposes no direct HTML chapter URL or page-specific identifier. Canonical PDF open `https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf` again failed (`turn636267view0`). Do not invent a document-viewer GUID, page asset URL or split endpoint.
- The newly re-opened TI product page adds confirmation that an HTML format is listed, but does not deliver Chapter 16 body content. Actual Chapter 16 prose, Figures 16-12–16-18 artwork, and Tables 16-35–16-69 field/access/reset/description rows remain NOT RETRIEVED. **TRM OPEN / NOT SIGNED OFF**. No other MCU family or unofficial source substituted; no register semantics inferred.
- Preserve IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Rev.C Figure 6-45 preconditions; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- **NO-CHARGE / NO STACK / NO POWER.** No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. No merge, rebase, force-push or branch deletion.


## 2026-12-11 Session 103 — artifact inspection, exact netlist replay, and analog-reference holds

- Live branch refresh at session start: PR #3 HEAD 9304b48aac1f74a4b20f06c740099a6473f3a540; main d273b9be56a63566d9a2f684760cdd34ed0b7da2. PR #3 Open/Draft/Unmerged; 2,344 ahead / 6 behind, 300 files. PR #4 Open/Draft/Unmerged; 150 ahead / 7 behind, 11 files. No merge/rebase/force-push/delete.
- Exact-head workflow query at starting SHA: Push run 48692346826 pending; pull_request run not observed in either commit-filtered or repo-wide query. One Jobs inspection for run 48692346826 returned zero jobs. No polling and no test pass claimed.
- Retrieved artifact 16474149459 from failed PR run 48689102396 on earlier SHA 511c345fc99c476749cc8827fbf8929749e9be9b. It contains KiCad 9.0.8 XML netlist, ERC and DRC reports, and three C11 diagnostic markdown files.
- Parsed the exported XML: 85 components. All 26 new bypass capacitors are present with exact pin assignments: CTRL-02 MCU-side caps C201/C203/C205 = +3V3_MCU/GND; field-side caps C202/C204/C206 = +3V3_GATE_ISO_TBD/GND_GATE_ISO_TBD. CTRL-03 field-side pairs C401/C402, C405/C406, C409/C410, C413/C414 = +3V3_FIELD_AFE_TBD/GND_FIELD_AFE_TBD; MCU-side pairs C403/C404, C407/C408, C411/C412, C415/C416 and C417–C420 = +3V3_MCU/AGND. Every pin 1 and pin 2 node was found.
- Independently replayed the current strict netlist validator's 312 expected connected pin-to-net assignments against the artifact netlist: 312 expected / 312 actual, zero mismatches, zero unexpected connected pins. Component references: expected 85 / actual 85. This is an independent offline replay, not a new Actions job execution.
- ERC report: 164 messages = 8 errors + 156 warnings. All eight errors are exactly the current documented allowlist: U1.17 pin_not_driven; U201.16 power_pin_not_driven; U201.11 pin_not_driven; U201.9 power_pin_not_driven; U202.11 pin_not_driven; U3U.1 and U3U.4 power_pin_not_driven; U3VBUS.2 pin_not_driven. DRC report: 0 violations, 40 unconnected pads, 0 footprint errors; only unconnected_items category. DRC is not routing or fabrication approval.
- C11 diagnostics: PCBnew read-only FootprintNeedsUpdate false; disposable-copy DRC mismatch count 0; local pad geometry and graphics compare equal after 90-degree orientation normalization; no tracked source mutation. Naive untransformed library-object replacement is explicitly diagnostic-only and not a parity verdict.
- Failed run 48689102396 conclusion failure is confirmed, but its Jobs payload was already attempted in Session 102 and is not repeated. The artifact and available run metadata do not identify the failing job/step. CI root cause remains unresolved; do not attribute it to ERC/DRC or netlist without logs.
- TI OPA320 SBOS513F Rev.F §6.3/§6.7 official values added to source register: supply 1.8–5.5 V, −40°C to +125°C; VCM = V−−0.1 V to V++0.1 V; output swing max 20 mV at 10 kΩ/25°C, 35 mV at 2 kΩ/25°C, 30 mV at 10 kΩ over full temperature, 45 mV at 2 kΩ over full temperature. Do not use “typically within 10 mV” as guaranteed full-range output limit. Exact circuit load and bias remain TBD.
- TI AMC1311 SBAS786C Rev.C §10/Fig.10-1 depicts high-side divider/RSNS return at GND1. VDD1 requires a high-side ground-referenced 3.3/5-V rail or isolated DC/DC referenced to GND1. Treat divider return and GND1 as one local high-side reference domain; actual DC-link reference, supply source and divider values remain unresolved. No wiring change.
- AMC1300 GND1 remains unwired until exact selected four-terminal shunt package pin map/geometry and isolated supply reference are selected and checked. Preserve INN on inner Kelvin lead and GND1 on separate outer INN-side lead. No tie to AGND or SHUNT_x_N by assumption.
- Preserve SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF, OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN, and all NO-CHARGE / NO STACK / NO POWER constraints.
