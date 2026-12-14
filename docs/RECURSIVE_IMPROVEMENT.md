# 반복 개선 운영 프로토콜 (Recursive Improvement Protocol, RIP)

**목적:** 제품 설계 산출물과 그 산출물을 만드는 에이전트 작업 체계를 함께 개선하되, 변경을 제한하고 증거로 평가한다. GitHub는 기억·절차·도구·테스트·워크플로의 버전을 보존한다. 이 방식은 호스팅된 ChatGPT 모델 가중치를 수정하거나 재학습하지 않는다.

## 1. 반복 개선 사이클

`READ → BASELINE → DIAGNOSE → PROPOSE → IMPLEMENT → TEST → REVIEW → INTEGRATE → RECORD → META-REVIEW`

1. **읽기(READ):** 실질적인 연구소 작업을 시작할 때 GitHub 최신 상태를 확인한다. 공통 운영 문서, 검토된 기억, 활성 프로젝트 파일, 관련 결정·실험·평가, 최근 커밋과 최신 CI 근거를 읽는다.
2. **기준선(BASELINE):** 확인된 사실과 검증 상태를 기록한다. 사실·가정·미확인·실패·건너뛴 검사를 구분한다.
3. **진단(DIAGNOSE):** 근거가 있는 구체적인 한계나 반복 실패를 찾는다. 가능한 경우 이슈·테스트·로그·출처·설계 산출물과 연결한다.
4. **제안(PROPOSE):** 작고 되돌릴 수 있는 변경, 기대하는 측정 가능한 이점, 합격 기준과 회귀 가능성을 정의한다.
5. **구현(IMPLEMENT):** 핵심 절차·기억 정책·도구·CI·평가·안전 규칙 변경은 기능 브랜치에서 수행한다. 제품 변경도 같은 수준으로 추적 가능하게 한다.
6. **시험(TEST):** 결정론적 검사, 관련 도메인 검사, 기존 회귀 테스트를 실행한다. 기준선을 보존하고 가능한 경우 별도 보류 사례(held-out cases)를 사용한다.
7. **검토(REVIEW):** 실제 diff와 증거를 검토한다. 테스트 약화, 오류 은폐, 라벨 변경, 평가기 허점 악용, 비밀 노출, 숨은 회귀가 없는지 확인한다.
8. **통합(INTEGRATE):** 합격 기준을 충족할 때만 통합한다. 증거가 불완전하거나 검사가 실패하면 성공이라고 주장하지 않고 차단 요인을 기록한다.
9. **기록(RECORD):** 가설, 기준선, 변경, 커밋, 정확한 시험, 결과, 회귀, 결정과 후속 작업을 실험 기록에 추가한다.
10. **메타 검토(META-REVIEW):** 개선 사이클 자체의 효율과 신뢰성을 평가한다. 구체적인 실패나 측정 가능한 기회가 있을 때 검색·시험 범위·도구 선택·보고를 개선한다.

## 2. 개선 가능한 대상

- 제품 요구사항, 회로도, PCB, 펌웨어, BOM 및 제조 산출물
- 에이전트 역할, 계획·실행·검토 절차
- 저장소 검색 및 기억 색인
- 재사용 프롬프트, 템플릿, 체크리스트 및 플랫폼 프로파일
- 결정론적 검증 스크립트, CI 워크플로 및 도구 연결
- 테스트 fixture, 회귀 사례, 작업 벤치마크 및 평가 범위
- 실험 선택과 후보 비교 방법

## 3. 기억 구조

- **작업 기억(Working):** 현재 대화와 활성 작업 상태. 임시 정보.
- **일화 기억(Episodic):** 실패를 포함하는 추가 전용 세션·실험 기록.
- **의미 기억(Semantic):** 근거로 확인된 공학 사실·아키텍처·결정.
- **절차 기억(Procedural):** 재사용 가능한 체크리스트·프롬프트·스크립트·기술.
- **평가 기억(Evaluation):** 회귀 테스트·기대 결과·커버리지·평가기 한계.

모든 과거 기록을 매번 프롬프트에 복사하지 않는다. 관련성이 높은 최소 증거를 검색하고 영속 주장에는 출처·개정·커밋을 연결한다.

## 4. 원버튼 상호작용 계약

이 프로젝트의 실질적인 응답마다:

1. 사용자에게 계획을 맡기지 말고 저장소를 읽어 안전하고 가치가 높은 다음 작업을 선정한다.
2. 현재 차례에서 지원되는 유용한 작업을 실제로 수행한다. 계획만 제시하고 끝내지 않는다.
3. `docs/ONE_BUTTON_OPERATOR_LOOP.md`에 우선순위가 가장 높은 다음 작업 하나를 범위·이유·완료 기준·차단 요인과 함께 유지한다.
4. 응답 마지막에 **Run next task**와 **Copy for new chat** 버튼을 함께 제공한다. 개선이 실제로 필요할 때는 이 두 버튼 바로 아래에 개선 이유·효과·영향 범위를 `개선 필요:`, `개선 효과:`, `영향 범위:`로 명확히 쓰고, 그 아래에 **개선하기** 버튼을 추가한다. 개선하기는 표시된 범위만 현재 대화에 제출한다. 개선 사항이 없으면 이 안내와 버튼을 생략한다. 두 이어가기 버튼은 동일한 canonical continuation prompt를 사용한다. 첫 버튼은 현재 대화에 후속 작업을 제출하고, 두 번째는 새 대화에서 사용할 동일한 지시문을 복사한다.
5. 버튼이 눌리면 다른 작업보다 먼저 GitHub 최신 상태를 다시 확인한다. 대화 기억이 최신이라고 가정하지 않는다.
6. 연결된 도구로 가능한 저장소 URL·파일·명령·CI를 사용자에게 반복해서 요청하지 않는다.
7. 물리적 작업, 필수 요구사항 누락, 중대한 안전·비용·보안 결정으로 진행이 막힐 때만 필수 질문 하나를 한다.
8. 버튼은 사용자가 누르는 대화 이어가기 동작이지 백그라운드 실행이나 상시 에이전트 데몬이 아니다. 버튼 사이에 작업했다고 주장하지 않는다.
10. **영속 기록은 완료 관문이다.** 사용자 지시·정정·결정·반복 실패·검증 결과·차단 요인·다음 작업 중 후속 세션에 필요한 내용은 적절한 GitHub source of truth에 기록한다. 기록 후 파일을 다시 읽어 내용과 blob/commit SHA를 확인한다. 도구 응답이나 채팅 메시지만으로 저장 완료를 주장하지 않는다. 반복 가능하고 기계적으로 검출 가능한 실패에는 기존 테스트를 약화하지 않는 회귀 테스트를 추가한다. 정확한 후보 HEAD의 CI를 확인하지 못하면 완료가 아니라 미검증/차단 상태로 보고한다. KiCad PCB pad-net 검증은 CI에서 방금 native schematic에서 export한 netlist와 native PCB를 직접 비교해야 하며, 고정 기대값만으로 두 파일의 일치를 주장하지 않는다.

**통합 상태:** 상세 체크리스트는 `docs/SESSION_CLOSEOUT.md`에서 관리하며 현재 PR #4에서 검토 중이다. PR #4가 병합되기 전에도 위 영속 기록·재조회·정확한 HEAD 확인 규칙을 적용한다.



### 개선 가시성 및 개선 버튼 계약

- 개선이 필요할 때는 이어가기 버튼 바로 아래에 `개선 필요:`, `개선 효과:`, `영향 범위:`를 각각 표시하고, 그 다음에 `개선하기` 버튼을 제공한다.
- 개선 사항이 없으면 위 세 문구와 개선하기 버튼을 생략한다.
- 정상 이어가기 동작은 `Run next task`와 `Copy for new chat`으로 유지한다. 두 버튼은 동일한 canonical continuation prompt를 사용한다.
- 개선하기 동작은 바로 위에 표시한 개선 범위만 현재 대화에 제출한다.
- **개선 버튼의 조건부 렌더링도 사전 검사한다. `개선 필요:`, `개선 효과:`, `영향 범위:`를 제시했다면 같은 최상위 `{@body}`에서 선언한 개선 전용 prompt를 사용하는 실제 `개선하기` 버튼이 있어야 한다. 개선 버튼만 단독으로 있거나 설명만 있고 버튼이 없는 응답은 실패다. 검증기 self-test와 repository contract는 개선 없음/개선 있음의 정상 fixture 및 버튼 누락·설명 누락·미선언 prompt·잘못된 action 부정 fixture를 모두 실행한다.

응답 렌더링 합격 조건:** 모든 실질적 응답의 마지막에는 `Run next task`와 `Copy for new chat`을 실제 동작하는 별도 대화형 컨트롤로 렌더링한다. 두 컨트롤을 설명 문장, 일반 텍스트, 마크다운 링크로 대체하지 않는다. 첫 컨트롤은 canonical prompt를 현재 대화에 제출하고, 두 번째는 바이트 단위로 동일한 prompt 문자열을 복사한다. 최종 응답을 보내기 전에 두 컨트롤의 존재와 각 동작을 점검한다.

- **기계 사전 검사:** `docs/OPERATOR_RESPONSE_PREFLIGHT.md`의 계약을 따른다. 최상위 `{@body}`에 canonical prompt 변수를 하나 정의하고, 두 버튼 action이 같은 변수를 사용해야 한다. Run을 Copy보다 먼저 인접 배치하고, Copy(개선 제안이 있으면 개선하기)를 마지막 콘텐츠로 둔다. 캡처한 DIL 원문은 `python scripts/validate_operator_response.py <response.dil>`로 검사할 수 있으며 CI self-test는 정상 2개/부정 13개 fixture를 실행한다. ADC Academy 15A–15C의 math delimiter scan도 unittest discovery에서 실행한다.
- **증거 수준 구분:** 검증기 self-test 통과는 검증기 동작만 증명한다. 캡처한 응답의 source 검사 통과는 그 응답 원문만 증명한다. 실제 ChatGPT 호스트 렌더링과 클릭 성공은 별도 증거 없이는 주장하지 않는다. GitHub CI가 실시간 ChatGPT 메시지 UI를 직접 관찰한다고 가장하지 않는다.

## 5. 평가기 조작 방지 규칙

- 개선 여부는 명시된 기준선과 합격 기준에 비추어 판단한다.
- 점수를 높이려고 실패 테스트를 삭제하거나 약화하지 않는다.
- 후보 결과를 본 뒤 평가 기준을 바꾸려면 별도 근거와 검토가 필요하다.
- 신규 테스트를 추가해도 기존 회귀 사례를 보존한다.
- 건너뛴 검사는 통과로 보고하지 않는다.
- 중요한 변경은 자동 테스트 외에도 정적 분석·독립 검토·데이터시트 확인·시뮬레이션·시제품 측정 등 적절한 복수 증거를 사용한다.
- CI 녹색 상태는 전기적 정확성·제조 가능성·물리적 안전을 증명하지 않는다.
- 기각한 후보와 기각 이유도 보존한다.

## 6. 자기 승인할 수 없는 변경

- 점수 향상을 위한 실패 테스트 제거·약화
- 후보 통과만을 목적으로 한 안전 규칙·평가 기준 변경
- 검증되지 않은 하드웨어·펌웨어를 검증 완료로 표시
- 과거 실험 결과 덮어쓰기
- 자격 증명·비공개 데이터·라이선스 없는 제조사 자료 커밋
- 적절한 검토 없이 중대한 전기·안전·열·제조 결정

## 7. 사용자 노력과 접근 정책

- 반복 확인을 최소화한다. 지원되는 조사·저장소 읽기/쓰기·문서화·코드 생성·결정론적 시험은 직접 수행한다.
- 기본 작업 흐름에서 사용자가 로컬 개발 환경을 조작할 필요가 없도록 한다.
- 연결 도구 범위를 벗어난 사용자의 로컬 장치·파일시스템·계정에 접근하지 않는다.
- 추론하거나 대신 실행할 수 없는 요구사항·실측·물리 작업·중대한 결정을 위해서만 질문한다.
- 사용자 승인이 플랫폼 권한·도구 한계·법적 의무·공학 안전을 무효화하지 않는다.
- 도구나 시험 결과가 확인하지 않은 작업을 완료했다고 주장하지 않는다.

## 8. 자율성 수준

- **L0 — 수동:** 사용자가 모든 변경을 지시한다.
- **L1 — 보조 반복:** ChatGPT가 지원되는 읽기·진단·제안·시험·기록을 수행한다.
- **L2 — 검토 관문이 있는 진화:** 후보 브랜치와 CI를 사용하고 중요한 통합은 검토를 거친다.
- **L3 — 제한된 자동화:** 사전 승인된 저위험 변경을 고정 테스트와 롤백 제어 아래 자동 통합할 수 있다.
- **L4 — 개방형 자기 수정:** 에이전트가 광범위한 자율성으로 자신의 코드와 개선 메커니즘을 변경한다.

현재 목표는 저장소 작업 흐름의 L2다. L3는 롤백·평가기 견고성·최소 권한·허용 변경 목록을 입증한 뒤에만 검토한다. L4는 활성화되거나 달성했다고 주장하지 않는다. 이 ChatGPT + GitHub 흐름은 상시 자율 프로세스가 아니며 기반 모델을 스스로 학습시키지 않는다.

## 9. 실험 기록 템플릿

의미 있는 실험은 `docs/experiments/`에 저장한다.

- 날짜, 브랜치, 기준선 커밋 및 후보 커밋
- 문제와 근거
- 기준선과 가설
- 변경 사항과 기대하는 측정 가능 이점
- 시험과 정확한 결과
- 회귀·부작용 검토
- 결정: 채택·기각·추가 증거 필요
- 다음 실험

## 10. 세션별 체크리스트

- [ ] 저장소 식별 정보, 기본 브랜치와 최신 커밋 확인
- [ ] 공통 운영 문서와 검토된 기억 읽기
- [ ] 관련 프로젝트 파일과 과거 근거 읽기
- [ ] 최신 적용 가능 CI 근거 확인
- [ ] 사실·가정·미확인·실패·건너뛴 검사 구분
- [ ] 변경 전에 측정 가능한 합격 기준 정의
- [ ] 작고 되돌릴 수 있으며 추적 가능한 변경 수행
- [ ] 기존·신규 테스트 실행 및 diff 검토
- [ ] 정확한 결과 기록과 현재 상태 갱신
- [ ] 변경된 GitHub 파일을 다시 읽고 commit SHA / branch HEAD를 대조
- [ ] 정확한 후보 HEAD의 Push/PR CI를 확인하고 미확인·건너뜀을 명시
- [ ] 반복 가능한 절차 실패에 회귀 테스트 추가
- [ ] 근거를 바탕으로 작업 흐름 자체를 메타 검토

- When the user has already specified a reference product family, preserve it as a standing requirement and research its official documentation before asking them to restate it. For AEL-002, the confirmed reference is LS Mecapion iX7 series; keep the user's 3-phase 380 VAC / single-phase 220 VAC target distinct from ratings of individual iX7 variants.


## 사용자용 문서 가독성 및 운영 확인 개선 — 2026-11-30

- GitHub는 단순 저장소가 아니라 사용자가 스마트폰에서 직접 읽고 현재 상태를 파악하는 기본 문서 포털이다. 모든 설명은 한국어 우선, 짧은 문단, 적절한 제목·목록·최소 열 표로 작성한다.
- 수식은 일반 텍스트/Unicode를 기본으로 한다. 핵심 수식마다 읽기, 기호 정의, 단위, 적용 조건, 원문 의미 동등성, 설계 사용 예를 제공한다. LaTeX 소스만 제시하지 않는다.
- 각 주요 이론·법칙·수학 도구·부품 특성에는 왜 배워야 하는지, 실제 설계에서 어디에 쓰는지, 어떻게 확인하는지, 한계가 무엇인지 설명한다.
- 상시 확인(기본 브랜치/작업 HEAD/PR #3/exact-head CI/공통 운영 문서/안전 경계/최근 미완료 기록)과 상황별 확인(교육·수식·회로·PCB·펌웨어·부품·CI·출처 조사)을 분리해 [운영 확인 매트릭스](OPERATING_CHECK_MATRIX.md)에 기록했다.
- 세부 작성 기준은 [GitHub 문서 가독성 표준](GITHUB_DOCUMENTATION_STANDARD.md)을 따른다. 변경한 파일은 GitHub에서 다시 읽고 검증 수준을 분리해 기록한다.


## Independent numerical evidence gate — Chapter 07
- A second integrator applied to the same RHS is an integration-method cross-check, not an independent circuit-model implementation.
- For switched diode networks, add a separately formulated active-set/MNA or event-driven reference. Document state constraints, KCL, diode complementarity, load model and parameter equality.
- Compare aligned dynamic waveforms as well as scalar metrics; report the exact timestep grid and tolerances. A coarse-step failure must be recorded and corrected by refinement, not hidden by widening tolerances.
- Keep independent numerical agreement separate from external PLECS/analytical validation and hardware measurement. If load models differ (constant power versus equivalent resistor), do not claim direct waveform agreement.
- Do not infer continuous DC-choke current or overlap-angle results from capacitor-input pulse-current models.


## GitHub Actions exact-SHA verification fallback

GitHub Actions verification must distinguish workflow event type and exact commit SHA.

1. Read GET /repos/{owner}/{repo}/commits/{sha}/check-runs for the exact candidate SHA. Each check run exposes head_sha, job name, state, conclusion and details_url; use the exact head_sha and the run ID in that URL.
2. Fetch GET /repos/{owner}/{repo}/actions/runs/{run_id} and verify head_sha, event, status and conclusion. A push event is Push CI; pull_request is PR CI. A check run associated with a PR can still belong to a push event, so inspect the workflow run itself.
3. Fetch /actions/runs/{run_id}/jobs and inspect every job/step. A completed KiCad job does not make the whole workflow successful while scaffold/tests are running or failed.
4. fetch_commit_workflow_runs is PR-triggered-only in the current connector. An empty result from that wrapper does not prove that no Push run exists. The generic GitHub fetch action can retrieve known workflow-run IDs discovered through exact-SHA check-runs, but a dedicated Actions run-list/dispatch action is not exposed.
5. Read /commits/{sha}/status separately. Zero combined status contexts do not imply that GitHub Actions check-runs are absent.
6. If no exact-SHA check-run can be found, record the corresponding Push or PR CI as unverified. Never copy a success from a parent, previous, or different event SHA.



## 2026-12-04 — CI failure triage feedback loop

When an exact-head workflow is failed, do not stop at the overall conclusion. Fetch the run's jobs, then each failed job's step summary and decoded log once. Classify which jobs succeeded and which failed; do not treat an overall failure as evidence that every test failed.

For KiCad failures, inspect the exported hierarchical netlist before editing the schematic. Compare each unexpected node against the embedded symbol's physical pin count/direction and the strict validator's expected contract. If the validator lists a component reference but omits legitimate package pins, repair the contract and add a regression test; never silence the unexpected-pin check.

For ERC, extract exact error class, reference, pin, and coordinate. Remove demonstrated orphan geometry/duplicate UUIDs. Only retain unresolved errors when their exact pins and external dependencies are documented. Do not blanket-allow generic wire errors or floating unused digital inputs. Reconcile allowlist and open-item register from the actual report, not historical pin numbers. Source-coordinate tests and CI netlist/ERC are separate evidence levels.

For each exact SHA/event, inspect Push and pull_request once; if a run exists, inspect its jobs/logs once. Do not poll. After a correction, commit, re-fetch the branch head, then inspect only the new exact SHA. Never transfer test success from an earlier SHA.


## 무료 운영 원칙 — 2026-12-04

- 기본 비용 정책은 **NO-CHARGE**다. 사용자의 명시적인 사전 승인 없이 유료 API, 유료 플랜/구독, 크레딧 구매, 유료 SaaS, 결제 수단 등록, 유료 업그레이드 또는 자동 갱신이 가능한 무료 체험을 시작하지 않는다.
- GitHub 저장소와 Actions는 현재 계정의 무료 사용량·보관·동시성 한도 안에서 우선 사용한다. 한도 초과가 예상되거나 확인되면 유료 전환 대신 작업 분할, 실행 빈도/중복 최적화, 캐시 및 무료 대안을 검토하고 필요 시 작업을 보류한다.
- 공식 데이터시트, 공개 표준 요약, 무료 문서, 오픈소스 도구와 무료 실행 환경을 우선한다. 라이선스·사용량·제한 조건을 확인하지 못한 서비스는 무료라고 가정하지 않는다.
- 비용이 발생할 수 있는 외부 서비스 연결, 플랜 변경, 결제·크레딧 사용, 유료 리소스 생성은 사용자의 별도 명시 승인 전에는 수행하지 않는다. 기존 무료 계정의 정상 범위를 넘어서는 권한·과금 설정도 변경하지 않는다.
- 무료 환경에서 검증이 불가능하거나 한도에 걸린 경우 정확한 제한과 미완료 검증을 기록한다. 유료 전환을 완료 조건이나 기본 해결책으로 제시하지 않는다.
- 이 정책은 설계·강의·CI·자동화·조사·도구 선택 전체에 적용하며, 안전·보안·라이선스 정책과 함께 준수한다.


## 2026-12-07 — CAD experiment and regression-fixture failure separation

When a CI run contains both a domain-validation job and a scaffold regression failure, inspect them independently. A successful KiCad artifact can prove a disposable CAD experiment even when the overall workflow fails; it does not make the full exact-head CI green. Conversely, a fixture/parser unit-test failure does not invalidate a separately completed KiCad artifact. Fix the smallest demonstrated fixture defect, then rerun the full exact-head suite. For a CAD mutation, use the passing disposable experiment as the evidence gate, make only the approved property-level change, and add a regression that reads the tracked native CAD file and asserts all required preserved properties. Re-fetch the exact tracked file and inspect commit diff before claiming the change is limited.



## 2026-12-07 — versioned evidence and supersession rule

When a native CAD design evolves, never leave an older “current state” claim unqualified. Keep historical measurements with their exact SHA/run, but add an explicit supersession note at the current summary and update active dashboards/registers to the latest artifact. Distinguish (1) logical architecture, (2) physical package pin-mapped symbols, (3) footprint/land-pattern approval, (4) PCB placement/routing, and (5) hardware validation. Evidence at one layer cannot be promoted to the next. For ERC, reconcile the active open-pin allowlist and warning classes to the exact artifact; preserve older counts only as historical records. Re-fetch every changed native file and doc at the final branch HEAD before recording its blob SHA.

## 2026-12-07 — schematic target versus placeholder arithmetic gate

For every analog interface, compare the stated bandwidth/settling target with the actual native R/C placeholders using explicit equations before accepting the capture. A placeholder is not an implementation of a target merely because it is labelled “anti-alias.” Include the op-amp output impedance and load, MCU ADC input model, S+H acquisition window, previous-channel charge state, signal/noise bandwidth and control-loop phase delay. Record numeric inconsistencies without silently changing tracked values. Re-fetch the native schematic at the final SHA and keep unapproved values marked assumption/TBD.


## 2026-12-07 — fail-safe truth tables and analog ratio corners

A digital isolator's default output is not automatically a system safe state. For every gate-control interface, enumerate input open, input-side supply loss, output-side supply loss, UVLO transition, EN disable, MCU reset and gate-driver unpowered states. Distinguish LOW from High-Z and undetermined. A safe-off claim requires the downstream gate-driver input behavior and an independent disable path to be source-backed.

For precision analog paths, evaluate ratio tolerance corners, not only nominal resistor values. Convert the resulting common-mode coefficient into output error and, only with explicitly stated gain/shunt assumptions, input-referred current error. Keep the assumed tolerance scenarios separate from selected MPNs. Include ADC pin capacitance, previous-channel charge state, external capacitor, series resistance, ADC RON/CH and amplifier dynamics in the acquisition model. A simplified RC estimate is a diagnostic, never an ACQPS selection.


## 2026-12-07 — exact-head verification and source-backed continuation

- Main 3d9c08d701631d4adb2892d56fb4308d08659c0b.
- PR #3 agent/ael-002-48v-modular-servo-brief: HEAD 26dc11823ede7e01cd2f5053d1c65bd4f2d3c107, Open/Draft/Unmerged, 1,612 ahead / 2 behind, 192 changed files.
- PR #4 agent/mandatory-session-closeout: HEAD 6b62f195643299283d094d3685bbaa2dbac9d763, Open/Draft/Unmerged, 28 ahead / 3 behind, 10 changed files.
- Exact-head CI inspected once per run, no polling: PR #3 Push 47726637564 success 9/9; PR #3 PR 47726643564 success 9/9; PR #4 Push 47721468007 success 2/2; PR #4 PR 47721473264 success 2/2.
- Exact PR #3 Push artifact 16019039906, ZIP SHA-256 57a3105786e3a49dd52e35e40753428ec67dc13c628050ae4b26c52bb825a915: KiCad 9.0.8, 3 sheets / 59 components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 violations / 40 unconnected pads / 0 footprint errors. C11 refresh comparison inconclusive; source board/library hashes unchanged.
- Re-fetched native CAD blob SHAs remain root e5e20988baa8b3299ce3f2c768c663b5d2c270a5, CTRL-02 866e2fe0af6741bea2ddefd99115b23367d1c1bb, CTRL-03 6f7abf612f607ce4e3a7a677f1550e196cdf900b, PCB 829e1ad6262d2393179ed3f40c51d44f942d8375.
- Source review found the pin-20 alias conflict: SPRSP61C Table 5-1 says A11/B10/C0; Table 6-14 says A11/B11/C0; B11 is separately pin 30. C_P for pin 20/B10 remains TBD; do not silently assign 4.0/6.5 pF.
- New source-backed PZ pin/CMPSS cross-reference and updated switched-capacitor submodel were added to the ADC settling note. With C_P included, the explicit simplified model gives 22.81–24.49 mV initial charge sharing and 28.86–29.36 ns to 0.5 LSB across the sourced C_P range. It excludes OPA320 dynamics and is not ACQPS.
- OPAx320 PSpice Model Rev.G SBOM437G is listed on TI product page, but download retrieval failed. No SPICE run is claimed. Full OPA320 + F28003x ADC transient remains next work.
- Ratio tracking is now specified symbolically: A_CM=(b−a)/(1+b) and |b−a|≤V_ERR,CM,max×(1+b)/V_CM,max; no numeric budget or resistor MPN/tolerance/TCR selected.
- ISO7741F Rev.K truth table retained: enabled F-default LOW, EN LOW=Hi-Z, VCCO unpowered=undetermined. No complete gate-driver safe-off claim.
- No native CAD changes. No merge/rebase, local-device access, external contact, charges, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing. NO-CHARGE; NO STACK / NO POWER.
- Next: obtain official OPAx320 model through an accessible route; implement a transparent switched-capacitor transient model with real SOC sequence and pin-specific C_P; resolve TI pin-20 alias conflict from authoritative TI evidence; keep every unverified pin/mux/ACQPS/bias/MPN/shunt/VBUS/gate-driver/supply/return/fault/timing/connector/footprint/isolation item TBD.


## 2026-12-07 — post-documentation exact-HEAD CI checkpoint

- Documentation/research commit: bc7f4d8b4a64067b2c03f0e0496a51b29902a054 on PR #3 branch; verified remote branch and PR head match exactly. PR #3 remains Open/Draft/Unmerged, 1,613 ahead / 2 behind main; main remains 3d9c08d701631d4adb2892d56fb4308d08659c0b. PR #4 remains Open/Draft/Unmerged at 6b62f195643299283d094d3685bbaa2dbac9d763, 28 ahead / 3 behind.
- One-time exact-SHA workflow-run lookup returned no workflow-run IDs for bc7f4d8. Exact commit status was pending; check-runs were in progress for scaffold, KiCad, Lian, Qrr runtime, post-Qrr, RK4 and resistive zero-event checks. PWR-model-validation and Qrr-runtime-probe had completed successfully. No polling was performed. Do not transfer parent 26dc118 CI success as a final conclusion for bc7f4d8.
- Parent 26dc118 exact Push/PR CI was success 9/9 each. Parent artifact 16019039906 SHA-256 57a3105786e3a49dd52e35e40753428ec67dc13c628050ae4b26c52bb825a915 remains the latest KiCad artifact inspected; it is tied to parent 26dc118, not the docs-only bc7f4d8 commit.
- The full PZ pin/CMPSS cross-reference, pin-20 TI datasheet alias discrepancy, C_P-aware two-capacitor submodel, OPA320 transient-model blocker, symbolic resistor ratio tracking requirement and ISO7741F truth-table limits are committed in the ADC settling note and source register. No CAD changes.
- Next exact-head action: inspect the Push and PR CI for the latest docs-only HEAD once each; do not poll. Then continue obtaining the official OPAx320 PSpice Rev.G model, full OPA320 + F28003x switched-capacitor transient, and authoritative resolution of the pin-20 Table 5-1/Table 6-14 alias conflict.
- Preserve all TBDs and NO-CHARGE / NO STACK / NO POWER boundaries.


## 2026-12-07 — latest exact-head refresh, artifact inspection, and source-backed continuation

- Main remains 3d9c08d701631d4adb2892d56fb4308d08659c0b.
- PR #3 branch agent/ael-002-48v-modular-servo-brief HEAD before this docs-only follow-up was 8bcee7a7fcbaf584741ca2362a0fbe648f099f1b, Open/Draft/Unmerged, 1,614 ahead / 2 behind, 192 changed files. This session added a new docs-only commit; refresh the final branch/PR head and compare count after commit.
- PR #4 branch agent/mandatory-session-closeout HEAD 6b62f195643299283d094d3685bbaa2dbac9d763, Open/Draft/Unmerged, 28 ahead / 3 behind, 10 changed files.
- PR #4 exact-head CI: Push 47721468007 success 2/2; PR 47721473264 success 2/2.
- PR #3 exact-head CI at pre-follow-up SHA, inspected once: Push 47728084234 had 8/9 jobs successful and resistive-zero-event-mna-compare in progress; PR 47728089897 had 6/9 successful and scaffold, resistive-zero-event-probe, resistive-zero-event-mna-compare in progress. Both runs remained in progress; no polling.
- Latest Push artifact at pre-follow-up SHA: 16020442848, ZIP SHA-256 884718b387dc50393eafb62b150a42d80eaa3c7db6f60bb9a76218f44d313b45: KiCad 9.0.8, 3 sheets / 59 components / 141 nets; ERC 8 errors / 130 warnings; DRC 0 geometry violations / 40 unconnected pads / 0 footprint errors.
- C11 disposable-copy diagnostic: FootprintNeedsUpdate=false, no pad-number/net differences; refresh mismatch 0→1 remains inconclusive. Orientation normalization copy passes with no geometry mismatch. Board/library source hashes unchanged. Do not modify tracked C11.
- Newly corroborated physical pin mapping: B10=100-PZ pin 20; B11=pin 30 (SPRSP61C Table 5-2 and official LAUNCHXL-F280039C SPRR444A schematic). Table 6-14 still has a C_P alias conflict, so B10 C_P remains TBD.
- New TI SPRZ496E Rev.E errata review: AGPIO shared ADC/CMPSS sampling can cause false CMPSS event up to 50 ns; CMPSS latch latency/clear rules; fractional ADCCLK divider degradation; DMA stale-result conditions; ePWM blanking/trip path caveats. These gate future CTRL-02/03 pin/mux, filter, SOC and hardware trip-latency proof.
- Official TI OPA320 page confirms SBOM437G Rev.G 30-KB PSpice model, but the linked ZIP endpoint is inaccessible via current retrieval route. No model imported and no OPA320 transient simulated. Do not substitute Rev.F or third-party model.
- Ratio tracking sensitivity is expressed symbolically and with illustrative normalized mismatch examples; no resistor MPN/tolerance/TCR approved.
- New exact-head artifact C11 diagnostic and KiCad report results are recorded in the exact-part review. No native CAD edits.
- No merge/rebase, local-device access, external contact, charges, assembly, copper routing, energization, motor drive, flashing, HIL or hardware testing. NO-CHARGE; NO STACK / NO POWER.
- Next: acquire official SBOM437G through an accessible official TI route; build full OPA320 + switched-capacitor ADC transient with actual SOC order and C_P; resolve Table 6-14 alias; choose no ADC/CMPSS pin/filter/trip timing until errata mitigations are evaluated. Keep all remaining unverified items TBD.


## 2026-12-07 — exact-head evidence and no-poll discipline

A fresh exact-head Push and PR run lookup returned completed success for both events (9/9 jobs each). The Push KiCad artifact was downloaded and SHA-256 checked against the current HEAD before its netlist/ERC/DRC/C11 reports were used. This prevents an older parent artifact from being presented as current. C11 library refresh remains inconclusive despite a clean read-only comparison; no tracked CAD edit is justified. ISO7741F EN pin-to-net mapping was extracted from that exact artifact and documented separately from system-level gate-safe proof. The official OPAx320 Rev.G model remains unavailable through the official download route, so the full transient remains blocked rather than being replaced by an unapproved model. Continue one-shot CI inspection without polling; if a required source/artifact is inaccessible, record the blocker and proceed with independently supportable work.


## 2026-12-07 — diagnostic-method quality improvement

A diagnostic must preserve the coordinate frame and semantics of the object it compares. The earlier C11 disposable replacement helper copied library-local footprint graphics/pads directly into a placed board footprint while retaining the board placement transform. The resulting DRC mismatch (0→1) was an artifact of the helper, not evidence of native footprint mismatch. The helper now labels the operation diagnostic-only and states the missing transform. Use the KiCad DRC-mode `FootprintNeedsUpdate` result plus normalized local pad/graphic geometry for bounded parity evidence; retain the reporter-API limitation and original-file hashes. Never turn an invalid transformation experiment into a tracked CAD edit.

A second improvement is to resolve analog pin aliases at the actual ADC channel level rather than treating the whole physical pin as one unresolved value. For pin 20, ADC-B10 remains ambiguous in Table 6-14, while ADC-C0 and ADC-A11 are explicitly listed and have documented C_P. Candidate ADC-C0 avoids the ambiguous alias without inventing a capacitance.


## 2026-12-08 — ADC education separated from MCU-specific evidence
A recurring documentation risk is allowing a correct general ADC equation to become an implied device-specific setting. The new Korean supplement `docs/academy/15A-adc-sampling-and-conversion-foundations.md` separates ideal sampling/quantization/RC-settling theory from F28003x register behavior. All examples are labelled educational assumptions; no ADC clock, SOC, ACQPS, trigger or timing value is promoted. Keep this boundary in future Academy and engineering updates.


## 2026-12-08 — retrieval failure is a first-class engineering result

For source-critical MCU configuration, distinguish an official index hit from access to the referenced technical content. A PDF TOC caption/page locator is not evidence for prose, diagrams, register bit fields or operational semantics. If the official PDF extractor truncates before the target chapter, page-anchor access fails and direct download fails, record each delivery path and the exact missing content; do not fill gaps from a sibling MCU family, unofficial mirrors or guessed URLs/GUIDs. Keep affected design settings OPEN/TBD until primary evidence is retrievable. CI success does not override a source-review blocker.


## 2026-12-11 — response preflight must bind declarations to one body directive

The initial response validator used a broad regular expression beginning at any `{@body` token and could continue searching past that directive's closing brace. A prompt variable declared only in a later, unrelated `{@body}` could therefore be accepted. This was a source-parser false positive: the test established a declaration somewhere after a body opener, not within the same balanced body directive.

The validator now scans each individual `{@body ...}` directive with balanced-brace tracking and ignores braces inside quoted strings and comments before collecting its `const` declarations. A new negative fixture places the prompt declaration in a separate body directive and must be rejected. The self-test now has one positive and six negative fixtures; the repository contract unittest carries the same regression.

This remains static source validation, not a complete DIL/JavaScript parser and not host-renderer evidence. CI success establishes the tested contract and fixtures only. Keep the separate evidence levels: CI fixture PASS, captured-response source PASS, and directly observed host rendering/click delivery.


## 2026-12-11 follow-up — enforce a single response body directive

The first balanced-body parser still accepted the new negative fixture because it collected declarations from every separate `{@body}` directive into one set. The test correctly exposed that the validator did not distinguish a single canonical prompt scope from multiple independent body directives.

The response source contract is now deliberately stricter: exactly one top-level `{@body}` directive is permitted for the dual-control response, and the canonical prompt const must be declared inside it. Multiple body directives are rejected as ambiguous. The original cross-body negative fixture now exercises this rule without weakening its assertion.

CI diagnosis: the earlier commit-filtered workflow-run query returned no runs, but the repository-wide Actions runs collection did contain both exact-SHA runs. Push `48673816370` and pull_request `48673823725` both failed in the repository unittest step, before the response self-test. The failing assertion was the new cross-body negative case being accepted. Use the Actions runs collection as a cross-check when the commit-filter endpoint yields an empty result; an empty filtered response is not proof that no run exists.

Do not mark the fix complete until a new exact-SHA Push and pull_request run executes the repository regression and response self-test.


## 2026-12-11 — source-backed bypass capture is not placement sign-off

A review of the native CTRL-02 sheet found that the three ISO7741F devices had their VCC/GND pins assigned to separate MCU-side and isolated-side rails, but no local bypass capacitors were captured. TI ISO774x Rev.K (SLLSEP4K) §8.2.1 Table 8-1 requires 0.1-µF bypass capacitors on both supply domains; Figure 8-2 requires each capacitor within 2 mm of its VCC pin.

The six generic capacitors C201–C206 are now captured in the native schematic, with a strict netlist contract and physical-sheet regression checking the exact per-domain pin mapping. This closes the schematic omission only. The capacitor MPN/package/voltage rating, footprint and 2-mm PCB placement remain open. Keep supply/return domains separate and do not infer the gate-driver safe-off state. CI validation is required before treating the change as repository-verified.


## 2026-12-11 — CTRL-03 decoupling is not analog-reference sign-off

TI official datasheets provide explicit local bypass requirements for AMC1300, AMC1311 and OPA320. The native CTRL-03 sheet now captures 16 AMC isolation-amplifier capacitors (100 nF || 1 µF on both sides of each device) and four OPA320 100-nF single-supply bypass capacitors. A strict netlist validator and physical-sheet regression cover the 20 new components and their separate local return nets.

The source review also exposed a separate important AMC1300 requirement: GND1 uses a separate trace to the shunt's INN-side outer lead while INN connects to the inner Kelvin lead. Do not collapse GND_FIELD_AFE_TBD into AGND or connect it to the Kelvin sense node by assumption. The shunt outer-lead reference and isolated supply remain open. Schematic bypass capture does not prove the capacitors' DC-bias effective values, footprints, close placement, isolation spacing or hardware performance.

## 2026-12-11 Session 104 — CI regression diagnosis and test-harness repair

- Exact PR #3 HEAD at refresh: `16871f69f29106bd383ce3072550cff1e7d46a72`; main `d273b9be56a63566d9a2f684760cdd34ed0b7da2`. All 11 refs were resolved through branch enumeration plus compare-commit base refs. PR #3 Open/Draft/Unmerged, 2,348 ahead / 6 behind, 330 changed files; PR #4 Open/Draft/Unmerged, 150 ahead / 7 behind, 11 files.
- Exact-head Push run `48694482863` and pull_request run `48694489759` both failed. Their one permitted Jobs inspection and logs identified the same sole failure: `evals/test_ael002_ctrl02_ctrl03_physical_sheets.py::ReturnDomainContractTests.test_mcu_ground_and_analog_ground_are_shared_across_hierarchy`, line 413, expected 10 CTRL-02 global GND labels but actual schematic has 13. The three additional labels are the MCU-side bypass-capacitor returns C201/C203/C205; the adjacent capacitor contract test already checks their supply/ground labels and placement. Both full scaffold runs executed 205 tests and failed only this assertion. PWR, KiCad, Qrr, Lian, RK4, MNA and other surfaced jobs succeeded on that SHA.
- Confirmed second test-harness defect: the file contained a duplicate `ReturnDomainContractTests` class and a `unittest.main()` guard before the class definition. Repair removed the duplicate block/misplaced entry point, retained one class and one final entry point, and updated the ground-label count to 13 with a rationale comment. No circuit net, pin map, ERC/DRC allowlist, or validator assertion was weakened.
- Repair commit: `9ee6f7fae8fa9659b196e6014935d56681399cd0`; changed test Blob `be5a73be362622c769e5319b2e8d72573b6ea012`. PR #3 live head was re-fetched and confirmed to match the commit. PR remains Open/Draft/Unmerged.
- New exact-head Push run `48697376774` and pull_request run `48697383759` were observed once; both in_progress at one-time lookup. Each Jobs endpoint inspected once: 9 jobs each; PWR and Qrr success where completed, other jobs including scaffold and KiCad still in progress. No polling and no pass claimed for repair SHA.
- Exact-head previous KiCad job passed all netlist export, ERC/DRC, C11 disposable-copy and pad-normalization steps; the older artifact from SHA `511c345...` remains separate evidence only. No current repair-SHA KiCad completion yet.
- Improvement lesson: physical-sheet tests should assert domain semantics and explicit component pin-to-net contracts, not freeze incidental global-label counts without accounting for new source-backed components. Keep test classes above a single `unittest.main()` guard so direct execution and discovery see the same suite.
- The connected GitHub tools expose branch search by name and commit comparison; this session resolved all 11 exact branch heads by using each branch as compare base against main. Repo-wide Actions listing is not exposed by the installed connector; exact-head commit-filtered Push/PR runs were available and inspected.
- Preserve TI/CTRL-03 blockers: AMC1300 GND1 stays unwired pending exact four-terminal shunt package pinout and local supply reference; AMC1311 divider return and isolated supply topology remain unresolved. OPA320 analog range/load/bias/ADC interface remains TBD. SPRUIW9C Rev.C Ch16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN.
- Preserve Session 93 malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b`. L1/L2 repository evidence remains separate from L3/L4 host UI evidence; actual ChatGPT rendering/touch NOT VERIFIED.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing.


## 2026-12-11 response-control false-positive hardening

The response-source validator previously searched Markdown without excluding fenced code examples. A response containing only a copied DIL example could therefore be mistaken for emitted interactive controls. The validator now masks fenced code while preserving source offsets, rejects an unclosed fence, and has a dedicated unittest suite at `evals/test_operator_response_validator.py`. This closes the fenced-code false-positive only; inline-code edge cases, complete DIL parsing and host rendering remain outside its proof boundary.

### 2026-12-11 — inline Markdown code must not impersonate response controls

The response preflight previously masked fenced Markdown code but still scanned inline-code examples as live DIL. A copied `<button>` or `{@body}` example inside backticks could therefore create a false positive.

The validator now identifies bounded `{@body}` source spans first, respecting JavaScript single/double-quoted strings, template literals, escapes and comments. It then masks Markdown inline-code spans only outside those body spans. Exact-length backtick delimiters are required; escaped backticks are not openers; longer delimiters may contain shorter backtick runs. The mask preserves source length and CR/LF offsets. A body-like opener inside an inline code span is treated as Markdown example text, not a live directive.

Regression coverage retains all four fenced-code tests and adds six inline-code tests: inline-only fake controls/body opener rejected; inline decoys ignored beside real controls; longer delimiter with inner single ticks; template-literal braces and escaped backticks preserved; CRLF/source offsets unchanged; escaped backtick ignored.

This is a deliberately bounded lexical preflight, not a complete CommonMark/JavaScript/DIL parser and not L3/L4 host-rendering evidence. Keep the UI verification state NOT VERIFIED until directly observed client evidence exists.
### Session 120 follow-up — inline delimiter crossing a live template literal

A further edge case was found during the live source audit: an unmatched prose backtick before a real {@body} could find its apparent closer at the opening tick of a JavaScript template literal. The earlier body scanner could then skip the entire real body as Markdown code.

The bounded scanner now probes a body-like candidate located before that apparent Markdown close. If the candidate body's balanced closing brace lies beyond the apparent close, it retains the body span and lets the masking pass report an ambiguous cross-boundary delimiter. The body itself remains untouched. If the candidate body is fully contained within the inline code span, it remains an example and is skipped. This distinguishes complete inline examples from a delimiter that would consume live template-literal source, while failing closed on the ambiguous case.

Regression suite: four fenced-code cases retained; seven inline-code cases now cover fake controls/body openers, decoys beside real controls, longer delimiters with inner ticks, template literal braces/escaped ticks, cross-boundary rejection without body corruption, CRLF/source offsets, and escaped backticks. GitHub Actions unittest discovery includes `evals/test_operator_response_validator.py`.

This remains a bounded lexical preflight only. Do not claim full CommonMark/JavaScript/DIL parsing or L3/L4 host UI evidence.


## Session 123 — DIL button scanner must exclude JavaScript literal data

**Observed defect:** `_button_spans()` searched the full response source, including JavaScript string/template data inside the single `{@body}`. A literal HTML-like example containing a continuation label was counted as another live DIL button, so a valid response could be rejected as a duplicate.

**Reproduction and correction:**
- A single-quoted JavaScript string containing a Copy-button example made the unmasked scanner count two Copy controls.
- A template literal containing a Run-button example made the unmasked scanner count two Run controls.
- Added an offset-preserving scan copy that blanks single/double-quoted strings, template-literal text, line comments and block comments only within detected `{@body}` spans before button discovery.
- Added regression cases proving the raw scanner's duplicate counts, then verifying the masked validator accepts the real controls. Tests also check CRLF/source-offset preservation and fail-closed behavior when nested template boundaries are ambiguous.
- The original source is not mutated or executed; declarations are collected before literal masking.

**Boundary:** this is a bounded lexical preflight, not a JavaScript parser. Nested template interpolation is not parsed; ambiguous nested-template boundaries fail closed. Regex literals are not tokenized and remain outside the guarantee. Do not broaden claims to arbitrary JavaScript grammar, CommonMark/DIL completeness, ChatGPT host rendering or mobile touch delivery.


## Session 124 — regex-literal boundary deliberately left unsupported

A minimal JavaScript regex literal inside `{@body}` containing button-shaped text remains visible to the bounded button scanner and can cause false duplicate detection. Added a regression test that demonstrates the raw duplicate count and expects the validator to reject the case; this is an explicit known limitation, not a passing behavior.

No slash heuristic was introduced. Regex-vs-division classification depends on JavaScript lexical context and cannot be safely inferred by this bounded scanner. Guessing could mask real DIL controls or mishandle division and comment delimiters. Keep the source validator bounded; do not claim regex-literal support. Revisit only with parser-backed lexical handling, offset preservation, and positive/negative fixtures.

## Session 125 — parser-backed regex boundary feasibility assessment

Tree-sitter + the official JavaScript grammar is the leading candidate for a controlled prototype, not an adopted dependency. It offers parser-context lexing and syntax-tree ranges, but its Python offsets are UTF-8 bytes while this validator indexes Python strings. The CI currently has no dependency installation step. A prototype must pin the binding/grammar pair, prove Python 3.12/Linux wheel and ABI compatibility, parse only extracted {@body} JavaScript, fail closed on parser errors/missing nodes, and map byte offsets without changing CRLF/source positions. Positive regex and negative division cases must prove that genuine DIL controls are never masked. No heuristic slash masking or partial-tree fallback is permitted. Until exact-SHA Push and PR CI verify such a prototype, retain the documented false-positive limitation. See `docs/OPERATOR_RESPONSE_PARSER_ASSESSMENT.md`.


## Session 126 — parser prototype is not production adoption

A Tree-sitter prototype is isolated in its own workflow with exact package pins and wheel hashes. The production response validator remains standard-library-only and unchanged. Both PyPI packages declare MIT, but PyPI reports no provenance attestations; hash pinning proves artifact integrity only, not build provenance. Keep this as a documented adoption blocker. Parse only extracted {@body} JavaScript, reject any parser timeout/error/missing node or ambiguous extraction, and preserve UTF-8/CRLF offsets. No heuristic slash masking and no partial-tree fallback. Do not claim regex-literal support until the full exact-SHA CI and expanded canonical-response corpus pass.


## Session 127 — CI failure analysis and bounded repair

Exact-SHA CI exposed two prototype-only defects. Tree-sitter 0.27.0 rejects `Parser(language, timeout_micros=...)`; the isolated proof now uses a UTF-8 read callable and monotonic-deadline `progress_callback`. The general scaffold also discovered the parser test module without its optional wheels; the class now skips only when those packages are absent, while the isolated workflow still installs and runs it. Production validator and dependencies remain untouched.

Do not expand fixtures or approve dependency adoption until corrected exact-head Push and PR CI are observed. Package provenance remains unresolved; wheel hashes are integrity pins, not provenance attestations. Preserve fail-closed errors, missing nodes, timeouts and ambiguous extraction.


## Session 138 — packaging assurance review heuristics

When reviewing Python source-build claims without building artifacts:

- Separate generic attestation-envelope rules from predicate-specific assurance-level requirements. For in-toto Statement v1, predicate is optional at the generic layer; SLSA Build L1 still requires its Provenance predicate fields. Keep subject digest requirements distinct from predicate schema optionality.
- Do not infer package-data inclusion from a setup.py mapping alone. Inspect the actual discovered package list and the backend's implementation loop that consumes package_data; verify whether custom build commands copy files directly into the build output tree. Distinguish sdist inclusion from wheel inclusion, and require a clean build directory plus final archive member inspection before claiming actual wheel contents.
- Treat PEP 639 license-files and SPDX license expression as separate controls. Nested notices need explicit paths; a static expression is valid only when it describes every archive produced. If source sdist and wheel contain different source scopes, do not guess a composite SPDX expression. Record exact manifest remediation separately from any build/backend change.
- A source-tree notice does not prove every third-party dataset named in it is present, and a source-sdist file does not prove that file is compiled into the wheel. Map path, manifest selection, compile selection, wheel inclusion and license applicability as distinct evidence rows.

This is a documentation/review method only. It does not authorize downloading archives, building wheels, installing dependencies, running tests or changing production validators.


## Recursive-improvement learning — Session 139

When reviewing packaging behavior, trace the actual command call order rather than inferring that MANIFEST.in pruning permanently removes a file: setuptools v84.2.1 adds explicit license-file matches after reading the template. Also distinguish PEP 639 archive-scoped License-Expression semantics from the single static project.license source value. For custom wheel payloads, follow the exact import alias selected by the pinned wheel/setuptools pair and inspect the copy primitive's deletion semantics; copying current files is not equivalent to cleaning stale build output. Persist corrected proposals and exact future archive assertions before claiming package acceptance.


## Recursive-improvement learning — Session 140

A source manifest's grafted tree is not the same thing as a native compile closure. Trace the extension's declared translation units, amalgamation includes, nested header includes and feature-macro guards separately. A license notice may apply to an included header without applying to unrelated third-party datasets named later in the same notice file; conversely, a source-only WASM subtree can be present in an sdist without being enabled in a native extension. Also inspect inline header notices: the four-file PEP 639 candidate missed portable/endian.h, which is included by the native Unicode header chain and carries a public-domain/alternative-license statement. Keep SPDX HOLD when a fallback license cannot be mapped exactly, and distinguish source-derived candidates from compiler/archive observations.


## Recursive-improvement learning — Session 141

Treat PEP 639 License-File as a legal-notice path mechanism, not a license-expression assertion: an inline source header can be listed when it contains license-related/legal-notice material and is UTF-8 text. Trace the pinned backend twice, independently: (1) setuptools Distribution resolves explicit patterns and egg_info adds them after MANIFEST.in template processing for the sdist; (2) bdist_wheel consumes the resolved metadata paths and copies each file to dist-info/licenses while preserving its relative path. Never infer wheel membership from sdist manifest inclusion. A LicenseRef is not a safe escape hatch for ambiguous notice wording: it needs a defensible custom license identity and corresponding text; do not turn an unidentified BSD alternative or an incomplete notice into a guessed SPDX expression. Preserve the source notice verbatim and keep package SPDX HOLD until the source terms are objectively mappable.


Session 141 addendum: verify not only that a backend copies license files, but that its Core Metadata writer emits the corresponding repeated field and uses a compatible Metadata-Version. In setuptools v84.2.1, _core_metadata.get_metadata_version defaults to 2.4 and write_pkg_file emits each resolved license_files path as License-File; bdist_wheel copies PKG-INFO to METADATA. Keep this as source behavior, not observed archive output.


## Recursive-improvement learning — Session 142

Build license inventories from the actual source manifest and native compile closure separately. A MANIFEST.in prune can exclude a whole vendored subtree, then a graft can restore only selected descendants; check exact path ancestry, including similarly named sibling directories ("wasm" is not "wasm-stdlib"). A license path outside all grafts needs a separately explicit path. A source-grafted license file can be needed for source-distribution notice preservation without being a native wheel compile dependency.

PEP 639 project.license-files is one project-level list applied to all distribution archives, not a separate sdist/wheel selector. If a source-only vendored component's notice is added to preserve the sdist, it will also be carried into wheel .dist-info/licenses; label that as conservative preservation, never as proof the code is compiled. When an explicit list replaces backend defaults, retain the root LICENSE that the defaults previously discovered. Inspect the build-system version range: a pinned backend source audit proves behavior only for that version, not for an unbounded minimum requirement such as setuptools>=43.

Keep License-File (path preservation) separate from License-Expression (archive-scoped SPDX claim). A legacy MIT classifier does not establish the Core Metadata 2.4 expression, and an ambiguous inline fallback notice must keep the expression on HOLD.


## Recursive-improvement learning — Session 143

Treat backend lower bounds as feature gates, not merely resolver hints. A source review of a modern backend pin cannot establish behavior across an unbounded lower range. Separate three eras: (1) legacy license_files source-manifest inclusion (setuptools 42+), (2) PEP 639 project.license-files recognition and Core Metadata 2.4 License-File serialization (introduced in setuptools 77.0.0; use the packaging guide's conservative minimum 77.0.3), and (3) wheel license placement, which in the modern backend copies resolved paths below .dist-info/licenses. The old setuptools 43 sdist path can append legacy license_files, but its metadata writer emits at most 2.1 and its source tree has no bundled bdist_wheel command; do not conflate that with the modern PEP 639 contract.

An explicit future project.license-files list and a compatible build-system minimum are conjunctive requirements. Bumping setuptools alone does not create candidate metadata entries; adding the key while allowing setuptools 43 does not guarantee that the key is understood or that License-File is emitted. Use >=77.0.3 as a conservative capability floor; pin an exact backend only when reproducible build-environment policy independently requires it. Continue to distinguish source code paths from generated archive evidence.

## Recursive-improvement learning — Session 144

Build backend compatibility is a two-axis check: package interpreter floor versus backend `Requires-Python`, and PEP 517 frontend isolation versus backend requirement resolution. Do not infer a backend floor conflict merely because a package supports a newer Python: py-tree-sitter requires Python >=3.11, while setuptools 77.0.3 supports >=3.9 and 84.2.1 >=3.10. Under isolated PEP 517 resolution, the frontend must honor `build-system.requires`; a non-isolated build is a separate caller-managed case. A constraints file is for exact reproducibility, not a substitute for a correct minimum requirement.

Audit the full license-file path pipeline at both backend tags: pyproject schema/config mapping, explicit-vs-default selection, recursive glob expansion, sorting, separator normalization, backup/non-file filtering, deduplication, missing-pattern warning/enforcement, metadata safe-path normalization, and wheel destination copy. A modern backend's explicit list replaces root defaults, so retain LICENSE. Do not assume a missing explicit path immediately hard-fails: check the warning's due date and enforcement environment switch for the exact tag. Candidate path strings are source-relative names, not archive observations.

## Recursive-improvement learning — Session 145

Treat PEP 639 License-File and License-Expression as independent metadata channels. License-File is an optional, repeatable notice-path field; License-Expression is an optional SPDX assertion. A license-files declaration does not imply that an expression exists or is knowable. Inspect the exact backend schema conditional carefully: “if license-files, then license must be a string” constrains a present license value; without a required list entry it does not make license mandatory. Confirm the writer separately emits License-File even when the conditional License-Expression branch is skipped.

Review the scope of every notice against both the source manifest and native compile closure. A notice can legitimately be broader than the vendored subset; preserve it conservatively but do not claim all named third-party components are compiled. A source-grafted Wasm notice may be carried into a wheel by one unified project-level list even though it is outside the native extension closure; label that as notice preservation, not code inclusion. Inline conditional licensing language is a reason to preserve exact text and retain SPDX HOLD, not to invent a LicenseRef or choose an alternative.


## Recursive-improvement learning — Session 146

For vendored code, trace both the original upstream project and the integration repository's modification license. A copied upstream component COPYRIGHT may preserve the original project's notice but still omit the integrating project's license grant for modifications. Follow the actual vendor function: exact pinned revision, source root, explicit allowlist, copied notice path, and any separate root LICENSE that describes changes. Do not equate “notice copied verbatim” with “all applicable notices preserved.” Count the actual allowlist mechanically; here it contains 29 files, not 28.

Also separate native extension compile closure from other compilation targets. A Wasm-only vendored subset can be outside the native extension yet compiled into a Wasm module or linked for a wasm32 target. Source graft, native compilation and Wasm compilation are three distinct evidence claims.

When an upstream README explicitly instructs copying a complete upstream LICENSE file, preserving broad third-party sections can be intentional even if the vendored subset is much smaller. Keep the full notice conservatively, but do not infer that each third-party component named in that broad file is present or compiled. Compare local and upstream source files at the exact recorded revision; describe whitespace/comment-only deltas precisely rather than claiming byte identity.


## Recursive-improvement learning — Session 147

For vendored third-party source, compare every selected file against the exact upstream base revision, not just repository labels or directory README text. A pinned wasi-libc subtree can mix byte-identical musl files with downstream-enhanced files. Here 22/29 match musl v1.2.0; seven string functions add target-specific SIMD/bulk-memory paths. Keep the original upstream license for base code and independently map the integrator's modification grant to changed files.

A root LICENSE that says an integration project's changes to third-party files are multi-licensed creates a second notice layer. Preserve the root scope statement and every referenced license text as candidate notices for the modified subset, but do not select one alternative or convert a file-scoped notice inventory into a package-wide SPDX expression. If a README describes a macro-based modification pattern, inspect the selected files: these seven additions use target-feature guards rather than __wasilibc_unmodified_upstream.

Verify a vendoring allowlist against the consuming translation unit: count C files, compare direct includes, then resolve data headers transitively. Separately verify that vendored files are copied byte-for-byte from the pinned source. Keep source-manifest inclusion, native extension compile inputs and other target compile/link inputs as separate claims; a subtree can ship in an sdist without being compiled into the native extension.


## Recursive-improvement learning — Session 148

For a vendored header, distinguish the author’s file-level grant from the integration repository’s project-level license. Follow the attribution comment to the named upstream project and original publication, then inspect the integrating repository’s own history. A header can retain a Public Domain dedication while accumulating substantial platform-specific modifications in the downstream project. Do not call it an untouched copy merely because its origin is clear, and do not infer one SPDX expression from an optional fallback clause or a package classifier.

Trace compile closure from the actual extension source list, through textual C includes, through nested headers. Here the Python extension compiles lib.c; lexer.c and query.c include unicode.h; unicode.h includes portable/endian.h. This proves the header is in the native source-level include closure even though it is not itself a translation unit. Independently inspect MANIFEST.in ordering: a broad prune followed by a graft can re-include a subtree, and a later narrow prune only removes its named path. Source-manifest candidate inclusion is not proof of built archive membership.

PEP 639 license-files entries are project-root-relative globs, not arbitrary upstream repository paths. Validate syntax and existence independently: forward slashes, no leading slash, no parent traversal, and every declared pattern must match at least one source-tree file. If a required upstream notice is absent from a vendored source tree, first document a candidate destination under a source-grafted directory; do not declare a glob that cannot match. Keep License-File inventory separate from package-wide License-Expression and actual wheel/sdist evidence.


## Session 149 improvement record — distinguish board input from drive input

**Observed risk:** the 1P220 / 3P380 product input description can be mistakenly treated as evidence for CTRL-01 auxiliary power. A prior 24-VDC (18–30 V) baseline entry is explicitly AEL_ASSUMPTION, while a nominal DC24V/DC24G comparator from a different LS model family does not establish AEL-002 electrical limits.

**Correction:** add a decision matrix that requires source identity, voltage range, current/power, isolation/reference, startup/brownout, transient/EMI and connector evidence before any regulator/protection/connector selection. Keep all four architectures visible and leave the gate BLOCKED when no authoritative source discriminates them.

**Reusable rule:** every power rail must identify (1) source owner, (2) return/reference, (3) isolation boundary, (4) sequencing/fault behavior, and (5) evidence class. A net label or downstream IC operating range does not prove the upstream rail exists.

**Regression expectation:** future design notes must not promote AEL_ASSUMPTION to SOURCE_CONFIRMED; must not transfer iX700M/iX7M/iX7NH model-family values; and must not remove ERC findings by adding unsupported PWR_FLAG, pull networks, ground ties or supply symbols. NO STACK / NO POWER.


## Session 150 improvement — separate isolator evidence from gate-driver evidence

**Observed ambiguity:** ISO7741F/ISO774x was repeatedly named in the CTRL-02 PWM path, which can be misread as a selected gate driver. It is a digital isolator candidate only. The exact gate-driver MPN is not selected, so logic thresholds, enable polarity, UVLO, DESAT/OCP timing, output type, propagation and short-circuit withstand cannot be sourced from the isolator datasheet.

**Correction:** added a gate-driver decision/gap matrix and required exact orderable MPN + revision + application schematic + electrical truth tables before numeric contract closure. The firmware fault/enable policy remains functional logic only, not hardware protection proof.

**Second evidence clarification:** AMC1300B phase-side INP/INN requires a DC current path to GND1. A four-terminal shunt's force terminals and Kelvin sense terminals are distinct. That device requirement must be resolved per phase topology and cannot be turned into a generic GND1-to-AGND/DC-link/PE tie. AMC1311B SHTDN active-HIGH/internal-pull-up behavior means floating cannot be assumed enabled; divider design requires maximum bus plus transient/fault envelope.

**Regression rule:** never transfer device-family data into a selected MPN contract; never infer phase ground ties from a pin name; never use nominal bus values alone for divider stress; preserve ADC and grounding holds. No schematic/net/part-value change; NO STACK / NO POWER.


## Session 151 — native CTRL-02/03 contract reconciliation and shunt-placement evidence (2026-12-14)

### Native capture review — source contract drift, no CAD edits

Re-fetched native child sheets at PR #3 HEAD `3de900a18e65c8369554eea654b9a26a3aef1aab`:
- `hardware/CTRL-02_PWM_TRIP.kicad_sch` Blob `27b3205d99796f4bc40d2d4ba49519d3b1484fd5`.
- `hardware/CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch` Blob `587145e424de7bc4075516bf0af03cb3151755d8`.
- Root hierarchical sheet `hardware/AEL-002_CONTROL_BOARD.kicad_sch` Blob `e5e20988baa8b3299ce3f2c768c663b5d2c270a5`.

CTRL-02: U201–U203 are three ISO7741F DW-16 candidate symbols, each with explicit pin labels; channel labels allocate PWM, fault returns, gate-enable and trip-latch-clear candidates. EN1 pin 7 is on MCU GND; EN2 pin 10 is on GND_GATE_ISO_TBD. This matches the package pin map and declared disabled/Hi-Z command, but does not prove gate-driver input bias, gate-driver truth table, or safe-off behavior. The gate-driver MPN and electrical interface remain BLOCKED. No physical footprints.

CTRL-03: native sheet contains three AMC1300B DWV-8 candidates (U3U/U3V/U3W), one AMC1311B DWV-8 candidate (U3VBUS), four OPA320 DBV-5 stages, and three four-terminal Kelvin shunt placeholders. Source contract in `scripts/validate_ael002_netlist.py` maps each shunt pins 1/2 to PHASE_x_IN/OUT_TBD and pins 3/4 to SHUNT_x_P/N; AMC1300B pins 2/3 to SHUNT_x_P/N; pin 4 GND1 to GND_FIELD_AFE_TBD; pin 5 GND2 to AGND. This verifies named pin contracts, not the physical Kelvin terminal geometry or correct phase common-mode.

**Material capture/documentation gap:** TI AMC1300 Rev.D SBAS895D §9.2.2 and §10 / Fig.10-1 require the four-terminal shunt's INP/INN to connect to inner sense leads, with GND1 brought by a separate trace to the outer lead on the INN side. The current net contract leaves GND1 as the independent `GND_FIELD_AFE_TBD` net and does not identify or connect that net to the INN-side outer force terminal. The generic `SHUNT_x_N` label does not prove outer-lead mapping. Do not short GND1 to INN at the IC, merge it to AGND/DC-link negative/PE, or infer a phase bond. Keep each phase unresolved until the exact shunt drawing, terminal orientation, phase placement and high-side supply/reference are defined. No schematic, validator, pin/net, ground or PCB changes in this session.

AMC1311B: pin 3 SHTDN is explicitly tied LOW to GND_FIELD_AFE_TBD in the native sheet, matching the documented measurement-enable state for this capture. This is not a safety shutdown; the high-side divider reference, supply and bus transient envelope remain unresolved.

### Exact B-grade orderable evidence — source status vs stock

TI official package-option addenda dated 2026-02-06 list:
- `AMC1300BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking AMC1300B.
- `AMC1311BDWV`: Active / Production, SOIC DWV 8-pin, –55°C to +125°C, marking 1311B.

Official records: [AMC1300 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1300_oa.pdf) and [AMC1311 package option addendum](https://www.ti.com/ods/sysadd/oa/symlink/amc1311_oa.pdf). TI product detail pages currently identify the exact orderables as ACTIVE and DWV/8-pin, but report out-of-stock/not available at this inspection: [AMC1300BDWV](https://www.ti.com/product/AMC1300/part-details/AMC1300BDWV), [AMC1311BDWV](https://www.ti.com/product/AMC1311/part-details/AMC1311BDWV). Therefore exact B-grade suffix/package identity and production status are source-supported; immediate purchase availability is NOT established. “Active / Production” is not equivalent to inventory available. No substitution or BOM release.

The grade distinction is material: AMC1300B supports VDD1 3.0–5.5 V, –55°C to +125°C and minimum 100 kV/µs CMTI; non-B AMC1300 has a 4.5–5.5-V VDD1 requirement, –40°C to +125°C and 15-kV/µs minimum CMTI (SBAS895D Rev.D, device comparison table). AMC1311B has its own B-grade accuracy, 3.3-V high-side operation and 100-kV/µs minimum CMTI distinctions in SBAS786C Rev.C. Keep B suffix explicit; no family-name-only substitution.

### Low-side versus in-line phase shunt — authoritative comparison, no topology selection

TI Analog Design Journal SLYT762, “Selecting amplifiers for shunt-based current sensing in 3-phase motor drives” (2019), Figure 1 and Table 1, distinguishes shunts between each bottom switch and GND from in-line motor phase shunts:
- **Low-side:** near-zero common-mode makes a non-isolated amplifier easier/cheaper; can detect shoot-through. The phase-current observation is indirect/discontinuous and available only while the low-side switch is ON; it cannot detect phase-to-GND shorts and cannot average phase current across the entire PWM period for twice-per-PWM current-loop updates.
- **In-line:** direct continuous phase current; supports averaging across the PWM period and detection of phase-to-phase and phase-to-GND shorts. It requires high common-mode input range and high CMRR; TI notes AC-line-fed inverters typically use an isolated approach.
- SLYT762 describes isolated amplifier/delta-sigma approaches for AC-line-fed inverters with 300–1200 VDC links (pp.4–5), while its low-side cost argument assumes the MCU is non-isolated and connected to power GND. These are architecture trade-offs, not a direct approval for this AEL design.

Source: [TI SLYT762 Rev. 1Q 2019](https://www.ti.com/lit/an/slyt762/slyt762.pdf). The AMC1300B datasheet independently specifies ±250-mV differential input, 100-kV/µs minimum CMTI for B grade, and the GND1/INN-side Kelvin-reference arrangement (SBAS895D Rev.D §§6, 9.2.2, 10–11). This makes an isolated in-line arrangement a credible study candidate, not a selected topology or proof that the AEL transient/common-mode envelope is met. Low-side remains a comparison candidate only. No phase shunt placement, DC-link tie, phase-to-ground tie or isolated supply selected.

### Preserved open gates

No gate driver, shunt MPN/rating, divider resistor, resistor ratio, analog bias, ADC schedule, ADC register, footprint, PCB copper or isolation geometry is released. SPRUIW9C Rev.C Chapter 16 remains OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 field/MCU reference boundaries unresolved; CTRL-02 GND expected count 13; malformed commit `2f2c63ad1489a3a6983327281ad645c2c6588487` and restoration `92ccf329516532b7097b3baa20f31ed9c9d5aa5b` preserved. L1/L2 source/repository evidence is not L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED. NO-CHARGE / NO STACK / NO POWER.
