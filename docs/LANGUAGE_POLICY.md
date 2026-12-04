# 언어 및 문서화 정책 (Language and Documentation Policy)

**상태:** 프로젝트 전체에 적용하는 기본 정책  
**기본 언어:** 한국어  
**병기 언어:** 영어(전문 용어·약어·공식 명칭의 정확한 대응)

## 1. 최우선 원칙

AI Electronics Lab의 기본 독자 언어는 한국어입니다. 저장소의 첫 화면부터 강의, 설계 문서, 시험 절차, 운영 지시, 변경 기록까지 한국어로 읽고 이해하고 실행할 수 있어야 합니다.

영어 자료를 한국어로 단순 치환하는 것이 목적은 아닙니다. 기술적 정확성과 원문 추적성을 유지하면서 한국어 독자가 독립적으로 학습·설계·검증할 수 있도록 설명을 한국어로 작성합니다.

## 2. 표기 규칙

- 제목·요약·본문·학습 목표·설계 판단·경고·절차·시험 결과·사용자 안내는 한국어로 작성합니다.
- 전문 용어는 최초 등장 시 '한국어 용어(English term, 약어)' 형식으로 씁니다. 예: 필드 지향 제어(Field-Oriented Control, FOC), 롤백 방지(anti-rollback).
- 이후에는 문맥에 맞춰 한국어 또는 널리 쓰이는 약어를 일관되게 사용합니다.
- 약어는 처음 등장할 때 풀어 씁니다. 독자가 한국어 설명만으로 개념과 역할을 이해할 수 있어야 합니다.
- 영어 문장을 장식처럼 병렬 반복하지 않습니다. 영어 병기는 검색·표준 대응·기술 식별에 필요한 범위로 제한합니다.
- 표와 그림의 제목, 축, 범례, 주석도 한국어를 기본으로 합니다. 원본 데이터 필드명과 API 라벨은 필요하면 영어를 유지합니다.

## 3. 영어 원문을 유지해야 하는 경우

다음 항목은 정확한 식별과 추적성을 위해 공식 표기를 보존합니다.

- C/C++ 심볼, 함수·변수·타입, 레지스터·비트 필드, 명령어, API 및 파일·디렉터리명
- MCU·부품·보드의 정확한 주문 코드와 제조사 제품명
- IEC/ISO/IEEE/IETF/CiA 등 표준의 공식 명칭·번호·개정·조항
- 제조사 데이터시트·레퍼런스 매뉴얼·앱노트의 공식 제목, 문서 번호, 원문 링크
- 원문에서 직접 인용하는 문장. 인용 직후 한국어 해설을 제공
- JSON/YAML/CSV 스키마의 기계 판독 키, 프로토콜 필드명, wire-format 식별자

이 경우에도 주변 설명, 선택 이유, 적용 조건, 제한 사항은 한국어로 작성합니다.

## 4. 강의노트 작성 규칙

각 장은 쉬운 한국어 직관 설명에서 시작하고, 이어서 정확한 전문 정의·수식 유도·단위·부호·가정·계산 예제·실제 설계 적용·검증 방법을 제공합니다.

- 중학생 수준의 쉬운 설명은 전문적 정확성을 낮추지 않습니다.
- 전문 용어는 처음 등장할 때 영어 원어와 약어를 함께 제시합니다.
- 수식 기호, SI 단위, 부호 규약 및 좌표계는 장 사이에서 일관되게 유지합니다.
- GitHub 문서의 수식은 렌더링이 지원되는 `$...# 언어 및 문서화 정책 (Language and Documentation Policy)

**상태:** 프로젝트 전체에 적용하는 기본 정책  
**기본 언어:** 한국어  
**병기 언어:** 영어(전문 용어·약어·공식 명칭의 정확한 대응)

## 1. 최우선 원칙

AI Electronics Lab의 기본 독자 언어는 한국어입니다. 저장소의 첫 화면부터 강의, 설계 문서, 시험 절차, 운영 지시, 변경 기록까지 한국어로 읽고 이해하고 실행할 수 있어야 합니다.

영어 자료를 한국어로 단순 치환하는 것이 목적은 아닙니다. 기술적 정확성과 원문 추적성을 유지하면서 한국어 독자가 독립적으로 학습·설계·검증할 수 있도록 설명을 한국어로 작성합니다.

## 2. 표기 규칙

- 제목·요약·본문·학습 목표·설계 판단·경고·절차·시험 결과·사용자 안내는 한국어로 작성합니다.
- 전문 용어는 최초 등장 시 '한국어 용어(English term, 약어)' 형식으로 씁니다. 예: 필드 지향 제어(Field-Oriented Control, FOC), 롤백 방지(anti-rollback).
- 이후에는 문맥에 맞춰 한국어 또는 널리 쓰이는 약어를 일관되게 사용합니다.
- 약어는 처음 등장할 때 풀어 씁니다. 독자가 한국어 설명만으로 개념과 역할을 이해할 수 있어야 합니다.
- 영어 문장을 장식처럼 병렬 반복하지 않습니다. 영어 병기는 검색·표준 대응·기술 식별에 필요한 범위로 제한합니다.
- 표와 그림의 제목, 축, 범례, 주석도 한국어를 기본으로 합니다. 원본 데이터 필드명과 API 라벨은 필요하면 영어를 유지합니다.

## 3. 영어 원문을 유지해야 하는 경우

다음 항목은 정확한 식별과 추적성을 위해 공식 표기를 보존합니다.

- C/C++ 심볼, 함수·변수·타입, 레지스터·비트 필드, 명령어, API 및 파일·디렉터리명
- MCU·부품·보드의 정확한 주문 코드와 제조사 제품명
- IEC/ISO/IEEE/IETF/CiA 등 표준의 공식 명칭·번호·개정·조항
- 제조사 데이터시트·레퍼런스 매뉴얼·앱노트의 공식 제목, 문서 번호, 원문 링크
- 원문에서 직접 인용하는 문장. 인용 직후 한국어 해설을 제공
- JSON/YAML/CSV 스키마의 기계 판독 키, 프로토콜 필드명, wire-format 식별자

이 경우에도 주변 설명, 선택 이유, 적용 조건, 제한 사항은 한국어로 작성합니다.

## 4. 강의노트 작성 규칙

각 장은 쉬운 한국어 직관 설명에서 시작하고, 이어서 정확한 전문 정의·수식 유도·단위·부호·가정·계산 예제·실제 설계 적용·검증 방법을 제공합니다.

- 중학생 수준의 쉬운 설명은 전문적 정확성을 낮추지 않습니다.
- 전문 용어는 처음 등장할 때 영어 원어와 약어를 함께 제시합니다.
(문장 안 수식)와 `$...$`(독립 수식)를 사용합니다. 원시 `\\(...\\)`/`\\[...\\]` 구분자를 사용자 화면에 그대로 노출하지 않습니다.
- 핵심 수식 뒤에는 기호의 뜻·단위·부호·물리적 의미를 한국어 평문으로 설명합니다. 수식만 나열하지 않고, 가능하면 한 문장으로 계산 순서와 결과 해석을 덧붙입니다.
- ChatGPT 응답에서는 수식을 지원하는 수학 표시로 렌더링하고, 전압·전류·전력 등 중요한 결과에는 읽을 수 있는 평문 숫자/단위를 함께 제공합니다.
- 예제 수치가 실제 제품 데이터인지, 가정인지, 계산인지, 시뮬레이션인지 명시합니다.
- 출처가 영어여도 주장의 의미와 AEL 적용성은 한국어로 설명합니다.
- 표준 문구를 번역해 규범적 요구사항처럼 보이게 만들지 않습니다. 규격 원문 확인 여부와 번역/해설의 지위를 구분합니다.

## 5. 설계·코드·검증 문서 규칙

- 요구사항, 설계 근거, 위험, 인터페이스 계약, 시험 목적/절차/합격 기준/결과는 한국어로 설명합니다.
- 코드 식별자와 기계 판독 포맷은 영어를 유지하되, 주석과 사용 설명은 한국어를 기본으로 합니다.
- 로그의 원문 오류 문자열이나 컴파일러 출력은 보존하고, 원인과 조치 설명을 한국어로 덧붙입니다.
- DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED, MEASURED와 같은 증거 등급 식별자는 변경하지 않고 한국어 정의를 함께 제공합니다.
- 한국어 번역 때문에 테스트 계약, JSON 키, 프로토콜, ABI, 파일 경로 또는 외부 인터페이스를 깨뜨리지 않습니다.

## 6. 기존 문서 전환 원칙

기존 문서를 한 번에 기계 번역하지 않습니다. 다음 순서로 교정합니다.

1. 저장소 첫 화면, 아카데미 목차, 프로젝트 첫 화면, 운영 루프 등 탐색·실행의 진입 문서
2. 안전·품질·출처·증거·설계 규칙 등 모든 장에 적용되는 공통 정책
3. 강의 00장부터 순서대로 각 장의 제목·요약·본문·그림·표·연습문제·정답을 검토
4. 프로젝트별 요구사항·회로·펌웨어·검증 문서
5. 실험 기록·과거 변경 기록은 원문 추적성을 유지하면서 새 정책에 맞춰 필요한 설명을 보완

각 장의 번역·개정은 기술 검토와 함께 수행합니다. 수식·부호·단위·출처·링크·테스트를 확인하지 않은 채 번역 완료로 표시하지 않습니다.

## 7. 검토 체크리스트

- [ ] 제목과 첫 요약이 자연스러운 한국어인가?
- [ ] 한국어 설명만으로 목적·원리·절차·제한을 이해할 수 있는가?
- [ ] 전문 용어의 첫 등장에 영어 원어와 약어가 병기됐는가?
- [ ] 영어 문장·표제가 불필요하게 남아 있지 않은가?
- [ ] 코드/API/표준/부품의 공식 식별자는 정확히 보존됐는가?
- [ ] 수식·단위·부호·기술 의미가 변경되지 않았는가?
- [ ] 영어 원문 근거와 한국어 해설의 적용 범위가 분리됐는가?
- [ ] 테스트·링크·목차·상호 참조가 여전히 유효한가?

## 8. 적용 범위와 변경 통제

이 정책은 README, docs, memory, projects, evals, scripts 설명, 주석, 강의노트 및 사용자에게 노출되는 보고에 적용합니다. 단, 외부 도구나 표준이 요구하는 기계 판독 식별자는 예외입니다.

향후 문서 생성·수정·검토 작업은 이 정책을 기본값으로 삼습니다. 한국어와 영어의 병기 비율은 문서 목적에 따라 달라질 수 있지만, 한국어 설명이 영어 원문보다 부차적인 위치로 밀려서는 안 됩니다.



## Chapter 07 model-code language rule — 2026-12-01
- Explain each newly introduced power-electronics term in Korean at first use; preserve exact identifiers, API names, symbols, units, datasheet titles and standards.
- Write equations as readable Korean plain text/Unicode, followed by a Korean reading, symbol/unit definitions, assumptions and dimensional check. Do not insert raw LaTeX delimiters into Chapter 07.
- Distinguish model names in prose: ideal rectified-envelope model, DC-side equivalent R-L model, phase-resolved continuous-current DC-choke model, and phase-resolved capacitor-input model. Never use “phase-resolved” alone to conceal different load assumptions.
- Label approximations and feedback omissions next to the result. A stress-only Q_rr waveform must not be described as affecting bus dynamics or thermal results.


## Chapter 07 six-diode branch-current terminology — 2026-12-01
- Use “three phase-current dynamic states with six diode branch currents resolved individually”, not “six unconstrained independent diode-current states”. In a three-wire bridge, i_a+i_b+i_c=0, leaving two electrical current degrees of freedom.
- Explain that upper/lower active sets may change in the same solver step. Do not imply four diodes conduct in a three-phase three-wire bridge or that six independent inductors are modelled.
- Distinguish midpoint/RK4 numerical integration cross-check from independent circuit-model validation and from PLECS/manufacturer waveform validation.


## Chapter 07 numerical evidence terminology — 2026-12-01
- Say “독립 active-set MNA 수치 구현과의 교차검증” for the separately formulated diode-state enumeration reference.
- Say “동일 회로 방정식의 RK4 적분기 비교” for the earlier RK4 helper. Do not call it an independent circuit model.
- Say “외부 PLECS/해석식 파형 검증 미완료” until an executable PLECS result or a matched-condition analytical comparison exists.
- Always name the load assumption (constant-power or equivalent resistor), source R/L, diode drop and initial condition before comparing waveforms.
- Do not label six branch currents as six unconstrained state variables. Three phase-current states obey zero-sum KCL and have two independent electrical degrees of freedom.

## Chapter 07 — resistive-load sampled-data comparison rule (2026-12-01)

- Keep equivalent-resistive-load and constant-power-load models separate in code, tests, equations, tables and conclusions.
- When matching Lian–Perkins–Lehn (2008), state phase RMS voltage, frequency, per-phase source R/L, DC-link capacitance, R_L, diode assumptions, conduction mode and time reference.
- Explain γ as diode turn-on and η as conduction duration; identify current-zero extinction as the turn-off event.
- Distinguish a one-sixth-period reduced two-diode DCM reference from a full six-diode phase-current MNA model. Do not claim the former represents CCM, three-diode overlap or six unconstrained current states.
- Report paper Table I values separately from model-derived waveform statistics. Do not claim pointwise figure/harmonic agreement without traceable digitized data.
- Transition hysteresis used for diagnostic counters must be identified as non-physical bookkeeping if it does not feed back into the electrical state equations.

## 2026-12-01 — event-grid and digitized-figure reporting

- When waveform samples are nonuniform because of switching events, report time-weighted means and RMS values; do not substitute sample-count averages.
- Label manually read paper plots as approximate digitization with axis/raster uncertainty. Keep figure estimates distinct from exact table values and model outputs.
- Current-zero timestamps derived by interpolation are numerical event estimates, not physical switching measurements. State timestep convergence and event interpolation method.
- Diagnostic hysteresis may alter counters only when explicitly implemented outside the electrical state equations. Prove no-feedback by waveform equality tests.
