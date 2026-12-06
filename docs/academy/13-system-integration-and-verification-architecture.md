# 13장 — 시스템 통합과 검증 아키텍처

> **핵심 질문:** 회로·센서·FOC·실시간 펌웨어·통신이 각각 동작한다는 사실을 넘어, 전체 서보드라이브가 요구된 시간 안에 올바른 데이터를 사용하고 고장 시 정해진 안전 상태로 전이한다는 것을 어떻게 증명할까?

이 장은 특정 MCU나 보드 설정을 확정하지 않는다. 08~12장의 기능을 종단 간(end-to-end) 계약과 시험 증거로 묶는다. 모든 숫자 예제는 가상값이며 AEL-002 정격·주기·안전 임계값이 아니다.

## 1. 학습 목표와 용어

학습 후 다음을 할 수 있어야 한다.
1. 요구사항을 측정 가능한 요구사항 의무문(shall statement)과 합격 기준(acceptance criteria)로 바꾼다.
2. 요구사항–아키텍처–인터페이스–시험–결과의 양방향 추적성을 만든다.
3. 검증(verification)과 타당성 확인(validation), 분석(analysis)·검사(inspection)·시연(demonstration)·시험(test)를 구분한다.
4. ADC 샘플 시점부터 PWM 활성 갱신까지의 종단 간 타이밍 예산을 계산한다.
5. 08~12장 interface contract를 단위·범위·timestamp·validity·ownership·deadline으로 정의한다.
6. 호스트 단위 시험(unit test), 통합 시험(integration test), SIL, HIL, 물리 시험의 증거 범위를 구분한다.
7. 안전 고장 검출부터 독립 차단(independent inhibit)까지의 시간·권한 경계를 분석한다.
8. 재현 가능한 시험 기록(test record), 구성 기준선(configuration baseline), 릴리스 게이트를 만든다.
9. 여러 공식·전문 출처를 교차 확인하고 불일치·미확인 상태를 기록한다.

**Verification(검증):** 정해진 요구사항을 제품/산출물이 만족하는가?  
**Validation(타당성 확인):** 실제 사용 목적과 운용 시나리오에 적합한가?

NASA Systems Engineering Handbook는 요구사항별 검증 방법/행렬(verification method/matrix), 타당성 확인 행렬(validation matrix), 통합 계획(integration plan), 종단 간 검증·타당성 확인(V&V)을 구분해 다룬다. IEEE 1012-2024는 시스템·소프트웨어·하드웨어 및 인터페이스에 대한 V&V 생명주기 절차를 다룬다. 이 강의에서는 두 자료의 개념을 학습용 절차로 활용한다. 이 설명은 인증 획득이나 표준 적합성 평가를 의미하지 않는다.

## 2. 요구사항을 시험 가능한 문장으로 바꾸기

### 2.1 요구사항의 최소 구조

예시:
- TIM-ADC-001: 정의된 최악 실행 부하에서 전류 제어 계산은 해당 PWM shadow-load deadline 전에 완료되어야 한다.
- COM-CMD-002: 수신 명령(command)은 스키마(schema), 순번(sequence), 최신성(freshness), 범위(range), 드라이브 상태(drive-state) 검사를 모두 통과하기 전까지 제어 메일박스(control mailbox)에 게시해서는 안 된다.
- SAFE-FAULT-003: 래치된 안전 고장(latched safety fault)이 존재하는 동안 원격 통신 요청만으로 고장 래치(fault latch)를 해제(clear)하거나 PWM 활성화(enable)를 허가해서는 안 된다.

요구사항마다 다음을 기록한다.

| 필드 | 질문 |
|---|---|
| ID | 유일하고 변경에 안정적인가? |
| Source | 고객 요구, 위험 분석, 표준, 설계 결정 중 어디서 왔나? |
| Rationale | 왜 필요한가? |
| Shall statement | 주체·행위·조건·결과가 분명한가? |
| Operating condition | 전압/온도/속도/부하/통신 부하 등 적용 조건은? |
| Metric/unit | 무엇을 어떤 단위로 측정하나? |
| Acceptance criteria | pass/fail 경계가 정의됐나? |
| Verification method | analysis/inspection/demonstration/test 중 무엇인가? |
| Evidence | test ID, report, tool, version, artifact, SHA는? |
| Owner/status | 담당·미확인·승인 상태는? |

“빠르게”, “안전하게”, “충분히”, “정확하게”와 같은 정성적 표현만으로는 합격 기준(acceptance criteria)이 되지 않는다. 값이 정해지지 않았다면 수치를 만들어 넣지 말고 TBD 요구사항으로 남긴다. 또한 어떤 입력 자료와 위험 분석을 통해 값을 결정할지 명시한다.

### 2.2 요구사항 품질 규칙

- 하나의 요구사항은 한 가지 검증 의무를 표현한다.
- 주어·조건·동작·관찰 가능한 결과가 명확하다.
- 단위·부호·좌표계·시간 기준을 정의한다.
- 구현 방법을 불필요하게 강제하지 않는다.
- 모순·중복·순환 참조가 없다.
- 요구사항 자체가 시험 가능한 acceptance criteria를 포함한다.
- 변경 시 상위 요구사항, 하위 설계, 코드, 테스트 영향이 추적된다.

### 2.3 추적성 그래프(Traceability graph)

~~~text
이해관계자 / 위험요인 / 표준
              |
              v
        시스템 요구사항
              |
              v
       아키텍처 요소
              |
              v
     인터페이스 / 타이밍 계약
              |
              v
       설계 / 구현
              |
              v
         검증 사례
              |
              v
       시험 결과 / 증거
              |
              v
        릴리스 결정
~~~

요구사항에서 시험 결과까지, 시험 결과에서 상위 요구사항까지 양방향으로 추적한다. 연결된 시험이 없는 요구사항은 검증 공백(verification gap)이다. 반대로 상위 요구사항이 없는 시험은 시험 목적과 위험을 다시 검토한다. 모든 shall 요구사항에는 최소 하나의 검증 계획 사례(planned verification case)가 있어야 한다. 안전 핵심 요구사항(safety-critical requirement)은 분석·검사·시험처럼 서로 다른 독립 방법을 조합한다.

## 3. V&V 방법과 증거 수준

### 3.1 네 가지 검증 방법

| 방법 | 의미 | 예 |
|---|---|---|
| Analysis | 모델·수식·정적 분석으로 입증 | timing budget, thermal model, CAN response-time analysis |
| Inspection | 문서·회로·코드·실물의 정적 확인 | pin map, BOM, source review |
| Demonstration | 계측 정밀도보다 기능의 존재/절차를 확인 | 진단 화면, maintenance workflow |
| Test | 입력을 주고 관찰값을 측정해 기준과 비교 | parser fault injection, ADC timing capture |

시뮬레이션은 모델을 실행하는 분석 또는 시험의 한 형태로 분류할 수 있다. 모델 검증(model verification)은 방정식과 구현이 정의된 모델을 올바르게 따르는지 확인하는 것이며, 모델 타당성 확인(model validation)은 그 모델이 실제 시스템을 목적에 맞게 충분히 대표하는지 확인하는 것이다.

### 3.2 AEL 증거 단계

아래 단계는 AEL 프로젝트 내부에서 사용하는 증거 분류이며 ISO/IEC가 정의한 공식 성숙도(maturity level)가 아니다.

| Level | 이름 | 증거 | 주장 가능한 범위 |
|---|---|---|---|
| E0 | 주장/가설 | 아이디어, 요구사항 초안 | 설계 의도 |
| E1 | 문헌·분석 | 표준/공식 문서, hand calculation | 이론/조건부 예측 |
| E2 | 정적 산출물 | schematic/code/config review, static checks | 산출물의 정적 특성 |
| E3 | Host test | target-independent unit/property/fuzz tests | host 실행 경로의 동작 |
| E4 | SIL/model | 명시된 모델에서 closed-loop/fault test | 모델 범위 내 동작 |
| E5 | Target/HIL | exact target build, I/O/plant HIL, measured timing | 시험한 target/configuration 범위 |
| E6 | Physical verification | 통제된 실제 하드웨어·부하·계측 시험 | 시험한 sample, 조건, revision만 |

한 단계의 통과가 다음 단계의 통과를 자동으로 증명하지 않는다. E3 호스트 파서 시험 통과는 MCU DMA, CAN 트랜시버, FOC 마감시간을 입증하지 않는다. E4 SIL 통과는 실제 MOSFET, 절연, 방열 성능을 입증하지 않는다. E6 물리 시험도 실제로 시험하지 않은 온도·부하·전압·수명 범위까지 보장하지 않는다.

**현재 AEL-002 상태:** 승인된 실제 하드웨어 시험 증거는 없다. **NO STACK / NO POWER**를 유지한다.

## 4. 종단 간 제어 타이밍 예산

### 4.1 기준 시점 정의

- \(t_m\): rotor sensor measurement timestamp
- \(t_s\): current ADC effective aperture timestamp
- \(t_c\): control computation start
- \(t_f\): control computation finish
- \(t_w\): PWM shadow register write completion
- \(t_u\): new PWM value becomes active at hardware load event

\[
T_{sample\to active}=t_u-t_s
\]
\[
T_{compute}=t_f-t_c,\quad T_{write}=t_w-t_f,\quad T_{wait}=t_u-t_w
\]
\[
T_{sample\to active}=T_{compute}+T_{write}+T_{wait}
\]

ADC conversion latency before CPU reads data is a separate segment from analog aperture to data-ready. Do not count it twice. Sensor measurement age \(t_s-t_m\) is another segment; do not silently equate sensor timestamp and ADC timestamp.

### 4.2 마감시간 부등식

\[
T_{ADC\_ready}+T_{dispatch}+T_{FOC}+T_{write}\leq T_{deadline}
\]

완전한 타이밍 예산에는 제한된 인터럽트 마스킹 시간, 더 높은 우선순위 ISR의 간섭, DMA 중재 지연, 해당하는 경우 캐시/버스 정체, 측정 불확도를 포함한다. 최악 실행 시간(Worst-Case Execution Time, WCET)은 평균 실행 시간이 아니다.

주기 태스크의 CPU 이용률(utilization)은 초기 가능성 점검 지표다.

\[
U=\sum_i\frac{C_i}{T_i}
\]

\(C_i\) is worst-case execution time and \(T_i\) is period. \(U<1\) alone does not prove deadline feasibility when priorities, blocking, release jitter, non-preemptive sections, interrupt interference and shared buses exist.

### 4.3 08~12장 통합 타이밍 경로

~~~text
회전자 센서 edge/샘플
      | timestamp + 유효성(09장)
      v
센서 추정값 / 각도 예측
      |
PWM 이벤트 → ADC SOC → 아날로그 샘플 취득 → 변환 완료
      |                                  |
      +----------------------------------+
                         |
                  ISR/디스패치(10장)
                         |
            스냅샷 + 소유권 검사(10·11장)
                         |
             Clarke/Park 변환 + PI + 제한기(08장)
                         |
                 PWM shadow register 기록
                         |
                 PWM load 이벤트
                         v
                  인버터 활성 출력

통신 수신(12장) → DMA/링 버퍼 → 파서 → 검증
                         -> 메일박스 스냅샷
                         -> 제어 주기 경계 검사
                         (FOC/상태기계/안전 게이트를 우회하지 않음)
텔레메트리(12장) ← 불변 스냅샷 / DMA 소유권
~~~

통신 파서, CRC 계산, 진단 메시지 formatting, NVM 기록을 전류 루프 ISR에 넣지 않는다. 통신 태스크가 제어 태스크를 block해서는 안 된다. 제어 태스크가 명령 스냅샷을 수락했더라도 제어 주기 경계에서 센서 유효성, 고장 래치, 제한값, 명령 age를 다시 검사한다.

### 4.4 가상 타이밍 계산 — 단일 FOC 주기

| 구간 | 가상 최악 시간 |
|---|---:|
| ADC aperture부터 변환 완료까지 | 2.0 µs |
| 인터럽트 디스패치 + 제한된 고우선순위 간섭 | 1.5 µs |
| 센서 스냅샷/각도 예측 | 1.0 µs |
| Clarke/Park/current PI/제한/SVPWM | 7.0 µs |
| PWM shadow register 기록 + validation | 0.5 µs |
| **합계** | **12.0 µs** |

가정한 deadline이 20 µs라면 slack:

\[
S=20-12=8\ \mu s,\quad S_r=8/20=0.40=40\%
\]

이는 이 가상 workload에서만 성립한다. 12 µs가 실제 F280039C 또는 STM32 실행시간이라는 뜻이 아니다. 실측/정적 WCET, compiler optimization, memory wait states, ISR interference, DMA contention, temperature/clock condition을 반영해야 한다.

### 4.5 가상 위상 지연 계산

전기각 속도 2,000 electrical rad/s, sample-to-active delay 12 µs라고 가정하면:

\[
\Delta\theta_e=\omega_e\Delta t
=2000\times12\times10^{-6}=0.024\ rad
\]
\[
0.024\times180/\pi=1.375^\circ
\]

지연이 전기각 오차로 변환되는 방법을 보이는 예다. 허용 오차와 보상 방식은 motor speed, pole pairs, sensor latency, PWM update timing, control design으로 결정한다.

## 5. 인터페이스 계약 — 모든 경계에서 정의할 정보

| 계약 항목 | 반드시 정의할 내용 |
|---|---|
| 생산자 / 소비자 | 데이터를 생성하는 주체와 사용하는 주체 |
| 데이터 의미 | 물리량 또는 상태가 정확히 무엇을 뜻하는가 |
| 자료형/표현 | 비트 폭, 부호 유무, 고정소수점 scale, 바이트 순서 |
| 단위/부호/좌표계 | SI 단위, 양의 방향, dq/abc 규약 |
| 유효 범위 | 최소/최대, 포화, invalid sentinel |
| 유효성 | valid/stale/degraded/faulted 상태의 의미 |
| Timestamp | 클록 도메인, 캡처 시점, 불확도, wrap 처리 |
| 소유권 | CPU/ISR/DMA/드라이버 소유자 및 인계 규칙 |
| 주기/마감시간 | 공칭/최대 갱신률, 데이터 age와 deadline |
| 원자성 | 스냅샷 일관성과 동시성 규칙 |
| 오류 동작 | invalid, timeout, overflow, 연결 해제 시 동작 |
| 안전 권한 | 해당 인터페이스가 명령할 수 있는 동작과 금지 동작 |
| 버전 | 스키마/API 호환성 |
| 검증 | 요구사항 ID, 시험 ID, 증거 수준 |

### 5.1 인터페이스 목록

| 인터페이스 | 계약 검토 핵심 | 관련 장 |
|---|---|---|
| ADC → 전류 제어 | 샘플 취득 시점, scale, offset, 극성, 포화, 샘플 유효성 | 08/10 |
| QEP/Hall/Resolver → 추정기 | 기계각/전기각, timestamp, 방향, 유효성, 지연 | 09/10 |
| FOC → PWM | 정규화 명령, 전압 제한, 갱신 deadline, inhibit 우선순위 | 08/10 |
| DMA → CPU | 소유권, 버퍼 수명, 완료 통지, cache/alignment, overrun | 10/11 |
| 통신 → 명령 메일박스 | schema, session, sequence, age, 단위, 제한값, 상태별 허용 권한 | 11/12 |
| 고장 원천 → 안전 관리자 | 원천, 이벤트 timestamp, set 우선 래치, 해제 권한 | 11/12 |
| 파라미터 서비스 → 활성 구성 | schema, CRC, 범위, 필드 간 일관성, 원자적 commit | 11/12 |
| 텔레메트리 → 전송 계층 | 불변 스냅샷, timestamp, 유효성, backpressure | 10/12 |

### 5.2 Invalid는 0과 다르다

센서 오류를 전류 0, 속도 0, 각도 0으로 치환하면 실제 정상 측정값과 구분할 수 없다. 모든 측정 인터페이스는 값(value)과 함께 validity/status를 전달해야 한다. invalid data는 제어 계산에 투입하지 말고 사전에 정의한 degraded/fault response를 적용한다.

## 6. 고장에서 안전 상태까지의 추적

### 6.1 안전 경로

~~~text
위험요인 / 고장 원천
      |
      +--> 독립 하드웨어 경로(설계된 경우)
      |        비교기 / 게이트 드라이버 고장 / inhibit
      |                    |
      |                    v
      |             PWM/게이트 차단
      |
      +--> MCU 검출 경로
               |
          고장 이벤트 캡처
               |
          set 우선 래치
               |
          제어 상태 전이
               |
          명령 무효화
               |
          고장 기록 + 진단 보고
               |
          감독된 해제 절차만 허용
               |
          DISARMED(직접 RUNNING으로 전이하지 않음)
~~~

소프트웨어 진단은 독립 하드웨어 차단을 대체하지 않는다. 하드웨어 inhibit의 존재 여부, 극성, 지연, 래치 동작, reset 동작은 정확한 회로도·데이터시트·타깃 검사로 확인해야 한다. 실제 AEL-002 보드에 특정 comparator/Trip Zone 경로가 구현되어 있다고 단정하지 않는다.

### 6.2 고장 응답 계약

각 고장에 대해 다음 항목을 기록한다: 고장 원천과 검출 조건, 검출 지연과 샘플링 불확도, 하드웨어 inhibit 경로와 최악 지연, 소프트웨어 래치 설정 지연과 우선순위, 출력/명령 상태, 고장 기록 캡처 및 overflow 처리, 복구/해제 권한, 재시작 전제조건, 시험/증거 수준, 잔여 위험.

### 6.3 고장 설정 우선 래치(Set-dominant fault latch)

\[
Fault_{next}=Fault_{set}\lor(Fault_{current}\land\neg Clear_{authorized})
\]

개념적인 상태식이다. 실제 구현의 동시성·원자성·하드웨어 Trip clear 순서는 11장과 정확한 MCU 문서를 따라야 한다. 원격 통신에는 fault clear 권한을 부여하지 않는다.

### 6.4 가상 고장 응답 지연 예산

| 구간 | 가상 최악값 |
|---|---:|
| 비교기 전파 지연 | 0.8 µs |
| 하드웨어 inhibit 전파 지연 | 0.4 µs |
| 게이트 드라이버 차단 전파 지연 | 0.7 µs |
| **하드웨어 경로 합계** | **1.9 µs** |

별도 MCU software path가 ADC sample wait 10 µs + dispatch 2 µs + latch 1 µs라면 13 µs다. 두 path는 병렬일 수 있지만 실제 안전 성능은 회로·전력소자·게이트 드라이버·모터의 물리적 turn-off와 energy decay까지 포함해 분석해야 한다. 1.9 µs는 교육용 숫자이며 실제 AEL-002 보호시간이 아니다.

## 7. 시험 아키텍처 — 호스트부터 물리 시험까지

~~~text
물리/제품 수준 타당성 확인(E6)
             ^
         HIL / 타깃 I/O(E5)
             ^
       SIL / 플랜트 모델(E4)
             ^
  호스트 통합 / 퍼징 / 속성 기반 시험(E3)
             ^
  단위 시험 / 정적 검사 / 검토(E2)
             ^
       분석 / 출처(E1)
~~~

- **단위 시험(Unit):** 순수 함수, 파서, CRC, sequence 산술, 고정소수점 포화, 상태 전이를 검증한다.
- **컴포넌트 통합:** 드라이버 어댑터와 가상 주변장치, DMA 소유권 상태, 메일박스, 고장 관리자를 함께 검증한다.
- **호스트 퍼징/속성 시험:** 잘못된 길이, 무작위 바이트 스트림, wrap 경계, 정수 overflow, 큐 포화 조건을 주입한다.
- **SIL:** 모터/인버터/센서/플랜트 모델을 연결해 제어 응답과 고장 시나리오를 평가한다.
- **타깃 시험:** 정확한 MCU, compiler, SDK, linker, clock, 보드 revision을 고정해 빌드와 타이밍을 확인한다.
- **HIL:** 실제 제어기 I/O를 실시간 플랜트 시뮬레이터에 연결한다. HIL 모델의 충실도와 지연도 별도로 검증한다.
- **물리 시험:** 승인된 고정구(fixture), 전류 제한 전원, 방호 구조, 비상 정지, 계측 계획과 승인된 작업자가 모두 갖춰진 경우에만 수행한다.

호스트 시험은 타깃 인터럽트 지연, ADC aperture/trigger routing, ePWM shadow/Trip Zone, QEP pin mux, DMA/cache, compiler ABI, 트랜시버 전파/절연, 게이트 드라이버 차단, 회생 에너지 거동을 입증하지 않는다.

### 7.1 결정론적 고장 주입

각 시험은 seed, 주입 이벤트, 시각, 기대 상태, 관찰 출력, pass/fail 판정이 재현되도록 고정한다. 무작위 퍼징은 seed와 corpus를 저장한다. 시험 하네스의 clock, scheduler, 모델 충실도, 센서 노이즈 설정도 버전 관리한다.

필수 고장 유형:
- ADC stuck-at, out-of-range, stale timestamp, conversion overrun
- encoder direction reversal, missed edge, index glitch, Hall invalid sector, Resolver amplitude/phase invalid
- DMA overrun, buffer reuse before completion, torn snapshot
- FOC execution overrun, interrupt storm, priority inversion, watchdog expiry
- UART framing/overrun/CRC/length/sequence error
- CAN error-passive/bus-off, queue overflow, stale command, peer loss
- parameter schema mismatch, CRC fail, interrupted NVM write, cross-field mismatch
- fault set/clear race, repeated fault, diagnostic queue overflow
- communication recovery while drive was RUNNING or FAULT_LATCH

## 8. 시험 기록과 재현성

| 항목 | 기록 규칙 |
|---|---|
| Test ID | 고유하고 안정적인 식별자 |
| 요구사항 ID | 검증 대상 shall 요구사항 |
| 시험 수준 | E1…E6 |
| 소스 revision | commit SHA, 문서 revision |
| 펌웨어/빌드 | compiler, flags, SDK, linker, binary hash |
| 하드웨어 시료 | 정확한 보드/PCB/BOM/시료 revision 또는 N/A |
| 시험 구성 | 배선, fixture, 계측기, 교정 상태 |
| 환경 | 전압/전류/온도/부하/clock/network |
| 입력/seed | 벡터, trace, 고장 주입, random seed |
| 기대 결과 | 수치/논리 합격 기준 |
| 실제 결과 | 원시 측정값/로그/결과 |
| 불확도 | 계측기 정확도, 타이밍 분해능, 모델 오차 |
| 판정 | pass/fail/blocked/not run |
| 이상 현상 | issue ID, 심각도, 격리/완화 조치 |
| 검토자 | 작성자와 독립 검토자 |
| 산출물 | 로그, 파형, 보고서 링크 |

합격(pass)은 합격 기준과 증거가 모두 있을 때만 기록한다. 미실행(not run), 차단(blocked), 결론 불가(inconclusive)는 실패와 구분하되 통과 건수에 포함하지 않는다.

## 9. 가상 통합 계산과 풀이

### A — 종단 간 타이밍

ADC 변환 완료까지 2 µs, 디스패치 1.5 µs, 스냅샷 1 µs, FOC 7 µs, PWM 기록 0.5 µs라고 가정한다.

\[
T=2+1.5+1+7+0.5=12\ \mu s
\]

deadline이 20 µs이면 여유 시간(slack)은 20−12=8 µs이고, 여유 비율은 8/20=40%다. 이 값은 가상 예제이며 타깃 WCET 증거가 아니다.

### B — 제어 위상 오차

\(\omega_e=2000\ rad/s\), \(\Delta t=12\ \mu s\):

\[
\Delta\theta=2000\times12\times10^{-6}=0.024\ rad
\]
\[
0.024\times180/\pi=1.375^\circ
\]

### C — 주기 태스크 이용률

- current loop C=12 µs, T=50 µs
- speed loop C=8 µs, T=1,000 µs
- diagnostics C=40 µs, T=10,000 µs

\[
U=12/50+8/1000+40/10000=0.252=25.2\%
\]

이 값만으로 schedulability를 증명하지 못한다. fixed-priority response-time analysis, ISR interference, blocking, jitter, DMA/bus stalls를 추가한다.

### D — 고장 경로 타이밍 예산

가정된 hardware path: 0.8+0.4+0.7=1.9 µs. MCU software path: sample wait 10 + dispatch 2 + latch 1 =13 µs. 경로의 시작 사건과 endpoint가 다르므로 단순 합산하지 않는다. 병렬 경로의 inhibit 시점과 실제 gate/phase current decay를 별도 측정/분석한다.

### E — 센서 샘플 데이터 age

sensor measurement timestamp \(t_m=1000\ \mu s\), ADC aperture \(t_s=1020\ \mu s\), PWM active update \(t_u=1032\ \mu s\):
- sensor age at ADC aperture = 20 µs
- sample-to-active delay = 12 µs
- sensor age at PWM update = 32 µs

센서 timestamp와 ADC aperture를 같은 시각으로 취급하면 20 µs의 sensor age를 놓친다.

## 10. 연습문제와 전체 풀이

1. verification과 validation의 차이를 설명하라.
2. "The drive shall be fast"가 불충분한 이유는?
3. 18 µs timing budget이 25 µs deadline에 들어오면 slack과 ratio는?
4. 10 kHz task의 period는 몇 µs인가?
5. 100 MHz clock에서 1 cycle은 몇 ns인가?
6. C=15 µs, T=50 µs task의 utilization은?
7. task utilization 70%이면 모든 deadline이 보장되는가?
8. ADC aperture=50 µs, PWM active update=62 µs일 때 sample-to-active delay는?
9. sensor measurement=40 µs, ADC aperture=50 µs, PWM update=62 µs일 때 PWM update 시 sensor age는?
10. Host parser test pass가 실제 RS-485 transceiver 동작을 증명하지 않는 이유는?
11. fault set과 clear가 같은 cycle이면 무엇이 우선해야 하는가?
12. link recovery 뒤 이전 torque command를 자동 재개하면 안 되는 이유는?
13. traceability에서 test가 없는 shall은 무엇을 의미하는가?
14. E4 SIL 성공이 실제 MOSFET turn-off를 증명하는가?
15. 가상 fault path 0.8+0.4+0.7 µs의 합은?
16. CRC pass만으로 parameter image를 commit해도 되는가?
17. test report에 commit SHA가 필요한 이유는?
18. 안전 요구사항 하나에 독립적인 verification method를 조합하는 이유는?

**전체 풀이**

1. Verification은 명세된 요구사항 만족 여부, validation은 실제 운용 목적/사용자 요구에 대한 적합성이다.
2. 측정량, 조건, deadline, acceptance boundary가 없다. 특정 worst-case load에서 computation 완료 deadline을 명시해야 한다.
3. 여유 시간(slack)=25−18=7 µs. 여유 비율=7/25=28%.
4. 1/10,000 s=100 µs.
5. 1/(100 MHz)=10 ns.
6. U=15/50=30%.
7. 아니다. priority, blocking, jitter, ISR, release pattern, WCET가 필요하다.
8. 62−50=12 µs.
9. 62−40=22 µs.
10. host에는 실제 transceiver, cable, common-mode, termination, DE timing, propagation delay가 없다.
11. set-dominant. fault clear가 fault event를 덮어쓰면 안 된다.
12. old command가 stale/replay일 수 있고, 기계 상태·sensor validity·interlocks가 복구됐다는 증거가 없다. DISARMED에서 새 arm을 요구한다.
13. verification gap이다. planned case를 만들거나 requirement를 정정해야 한다.
14. 아니다. model은 실제 power semiconductor, gate driver, layout parasitics, thermal/energy behavior를 포함하지 않을 수 있다.
15. 1.9 µs.
16. 아니다. schema/version/length/range/cross-field/compatibility/transaction integrity와 NVM read-back/commit이 필요하다.
17. 결과를 생성한 정확한 source/configuration을 재현하고 결과와 code baseline을 연결하기 위해서다.
18. 단일 분석/시험의 모델 가정이나 blind spot을 보완하고 independent failure mode를 드러내기 위해서다.

## 11. AEL-002 통합 요구사항·시험 행렬 초안

아래 ID는 검증 체계를 설명하기 위한 예시이며, 승인된 프로젝트 요구사항 기준선(project requirement baseline)이 아니다.

| 요구사항 ID | 요구사항 의도 | 예정 검증 방법 | 현재 증거 |
|---|---|---|---|
| TIM-001 | ADC-to-PWM update meets configured deadline | WCET analysis + target trace | TBD |
| TIM-002 | missed control deadline triggers defined response | host state test + target fault injection | TBD |
| SNS-001 | invalid sensor sample never enters FOC as valid | unit/property + SIL | TBD |
| SNS-002 | angle and current timestamps preserve clock-domain semantics | analysis + interface test | TBD |
| DMA-001 | CPU reads only completed/owned DMA snapshot | host ownership model + target stress | TBD |
| COM-001 | stale/replay command rejected | parser/property/fuzz | TBD |
| COM-002 | communication recovery does not auto-resume motion | state-machine test + HIL | TBD |
| PAR-001 | invalid parameter transaction never partially updates active config | host power-fail model + NVM target test | TBD |
| SAFE-001 | fault set dominates concurrent clear request | model/unit + target race test | TBD |
| SAFE-002 | communication cannot clear latched safety fault or directly enable PWM | API review + negative test + target I/O test | TBD |
| SAFE-003 | hardware inhibit path remains independent of application task | schematic analysis + target fault test | TBD |
| DIAG-001 | fault record captures source/time/state and overflow behavior | unit + stress test | TBD |
| SYS-001 | telemetry load cannot violate current-loop deadline | response-time analysis + max-load test | TBD |

모든 수치 임계값, 실제 clock, PWM 주파수, 전류/전압 제한, timeout, 센서 정확도, 고장 응답 시간, 버스 전송률과 부하 프로파일은 타깃 증거와 위험 분석이 확보될 때까지 TBD로 유지한다.

## 12. 고장 주입 행렬

| ID | 주입 조건 | 유지되어야 할 불변조건 | 예정 증거 |
|---|---|---|---|
| INT-01 | ADC data stale | invalid data not consumed as fresh | host/SIL/target |
| INT-02 | sensor timestamp discontinuity | angle estimate invalid/degraded | host/SIL |
| INT-03 | QEP/Hall/Resolver implausible jump | diagnostic and defined state response | host/SIL/target |
| INT-04 | FOC execution overrun | no unbounded late PWM update | model/target |
| INT-05 | interrupt storm | deadline monitor detects violation | target |
| INT-06 | DMA buffer reused early | consumer rejects ownership violation | host/target |
| INT-07 | communication burst | current-loop deadline preserved | host/target |
| INT-08 | stale/replay command | mailbox unchanged | host/fuzz |
| INT-09 | CAN bus-off | TX stopped, fault recorded, drive disarmed | host/HIL/target |
| INT-10 | parameter NVM write interrupted | old or fully validated new slot only | host/target |
| INT-11 | fault set+clear same cycle | fault remains latched | host/target |
| INT-12 | remote clear request during fault | request rejected, no PWM enable | host/HIL |
| INT-13 | watchdog reset | reset begins output-inhibited | analysis/target |
| INT-14 | telemetry queue overflow | bounded loss, no control blocking | host/target |
| INT-15 | model parameter mismatch | validation discrepancy recorded | SIL/physical correlation |
| INT-16 | target compiler/SDK update | regression suite and timing re-baseline | build/target |

## 13. 출처 교차검증 — 강의의 근거를 확인하는 방법

### 13.1 출처 계층

| 출처 분류 | 역할 | 예 |
|---|---|---|
| 규범 표준 | 요구사항·용어·적합성 기준 | IEC/ISO/IEEE/TIA/CiA 규범 표준 문서 |
| 제조사 1차 자료 | 정확한 반도체/부품 한계와 구현 정보 | 데이터시트, 레퍼런스 매뉴얼, 정오표, 공식 SDK |
| 전문 기술 자료 | 공학적 해석과 시스템 설계 | CiA 기술 보고서, 제조사 애플리케이션 보고서 |
| 학술 자료 | 유도/모델/독립 해설 | 대학 교재, 동료 심사 논문 |
| 2차 웹 자료 | 탐색/보충 설명에 한정 | 블로그/포럼/영상 |

서로 다른 웹사이트 세 곳이 동일한 원문을 복제했다고 해서 독립적인 교차검증 자료 세 개가 되는 것은 아니다. 발행기관, 원문, 버전, 인용 관계를 확인한다.

### 13.2 주장별 증거 검토 행렬

| 주장 유형 | 최소 검토 경로 |
|---|---|
| 규범 프로토콜 동작 | 적용 표준의 정확한 판/개정 + 독립적인 공식 기술 해설 또는 컨트롤러 매뉴얼 |
| 장치별 레지스터/핀/타이밍 | 정확한 장치 데이터시트 + 레퍼런스 매뉴얼 + 정오표 + 일치하는 SDK 릴리스/예제 |
| 제어 이론/수식 | 권위 있는 교재/동료 심사 자료 + 독립 유도/단위 검산 |
| 회로/열 정격 | 정확한 부품 데이터시트의 동작 조건 + 제조사 애플리케이션 노트 + 최악 조건 계산 |
| 기능 안전 | 적용 안전 표준 + 위험 분석 + 아키텍처 증거 + 독립 검토 |
| 프로그래밍 언어 동작 | 언어 표준/공식 compiler 매뉴얼 + CERT/공인 코딩 지침 + 타깃 compiler 검증 |
| 수치 예제 | 문서화된 가정 + 차원 분석 + 독립 재계산 |

안전·정격·핀맵·절연·보호 시간에 영향을 주는 주장은 출처 하나만으로 확정하지 않는다. 규범 요구사항은 적용되는 표준 원문을 우선한다. 보조 자료가 원문과 충돌하면 원문 및 적용 판을 기준으로 차이를 기록한다.

### 13.3 출처 기록 템플릿

각 핵심 주장에 대해 주장 ID와 정확한 문장, 출처 역할(규범/제조사/전문/학술), 발행기관·제목·문서 번호·개정/판·날짜, 조항/페이지/표/그림/레지스터/API 심볼, URL/접근 날짜, 근거가 적용되는 조건, 독립 교차검증/불일치, AEL 적용성(일반/후보/정확한 타깃/실측), 신뢰 상태(확인/조건부/TBD/상충), 검토자/날짜/commit SHA를 기록한다.

### 13.4 13장에서 확인한 공식·전문 자료

1. NASA, *Systems Engineering Handbook* — requirements verification matrix, validation matrix, integration plan, end-to-end integration, test article과 V&V method.
2. IEEE 1012-2024 — system/software/hardware와 interface의 V&V lifecycle process를 정의하는 active standard. 공개 scope/abstract만 확인했으며 유료 전문의 세부 조항 준수 주장은 하지 않는다.
3. IEC 61508-3:2010 — safety-related software lifecycle 요구사항의 현행 공개 catalogue entry. IEC 61508-3:2026은 2026-10-02 pre-release/FDIS로 표시되고 최종 publication forecast가 2027-01-22이므로 아직 published edition으로 인용하지 않는다.
4. IEC 61800-5-2:2016+AMD1:2026 — adjustable-speed power drive system의 safety-related PDS functional safety 범위. AEL-002가 해당 표준을 준수하거나 STO를 구현했다는 뜻은 아니다.
5. TI, *The Essential Guide for Developing With C2000 Real-Time Microcontrollers* (SPRACN0F Rev. F) — PWM/ADC synchronization, sample aperture, interrupt latency, update timing. C2000 사례를 다른 MCU에 일반화하지 않는다.
6. TI, *C2000 ePWM Developer’s Guide* (SPRAD12A Rev. A) — ePWM event, ADC SOC, Trip Zone architecture. 정확한 device routing은 device datasheet/TRM/errata로 확인해야 한다.
7. TI MotorControl SDK [software guide](https://software-dl.ti.com/C2000/docs/software_guide/mcsdk.html) 및 [official SDK release page](https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK) — SDK 지원 솔루션과 release version을 확인하는 출발점. 현재 TI page의 SDK 6.00.00.00이 보여도 AEL-002가 그 버전을 사용한다는 근거가 아니다.

공식 원문/카탈로그 확인 링크:
- NASA Systems Engineering Handbook: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ (Appendix D/E/H와 V&V/integration 내용)
- IEEE 1012-2024 catalogue: https://standards.ieee.org/ieee/1012/7324/
- IEC 61508-3:2010 catalogue: https://webstore.iec.ch/en/publication/5517
- IEC 61508-3:2026 pre-release/FDIS status: https://webstore.iec.ch/en/publication/117298
- IEC 61800-5-2:2016+AMD1:2026 consolidated publication: https://webstore.iec.ch/en/publication/117563
- TI SPRACN0F Rev. F: https://www.ti.com/lit/an/spracn0f/spracn0f.pdf
- TI SPRAD12A Rev. A: https://www.ti.com/lit/an/sprad12a/sprad12a.pdf

2026-11-28 확인. 유료 표준 전문을 열람하지 못한 경우에는 공개 카탈로그/적용 범위(scope)만 확인했다고 명시한다.

### 13.5 출처 간 충돌 처리

- 규격의 적용 판(edition)과 제품/지역별 요구사항을 먼저 확인한다.
- 제조사 문서가 표준보다 더 엄격한 부품 제한을 제시하면 해당 부품의 제한을 따른다.
- 개정 간 수치가 달라지면 폐기된 개정판과 현재 적용판을 구분해 표시한다.
- 논문/블로그의 수치가 데이터시트 동작 조건과 다르면 조건 차이를 기록한다.
- 표준 원문 전문을 확인할 수 없다면 공개된 적용 범위/초록의 수준까지만 설명하고 조항 단위 적합성을 주장하지 않는다.
- 출처마다 가정한 조건이 다르면 값을 평균해 하나의 숫자로 만들지 않는다.

## 14. 릴리스 게이트와 구성 기준선

### G0 — 요구사항 기준선
- 시스템 경계, 운용 모드, 위험요인, 가정, 미해결 요구사항을 식별한다.
- 모든 shall 요구사항에 검증 방법과 합격 기준을 정의한다.
- 인터페이스/타이밍 계약의 담당자와 버전을 지정한다.

### G1 — 아키텍처/설계 검토
- 전력/제어/센서/통신/고장 경계를 검토한다.
- 독립 inhibit 가정과 잔여 위험을 문서화한다.
- 부품 및 타깃 선정은 정확한 1차 자료로 뒷받침한다.
- 미해결 값은 TBD로 유지한다.

### G2 — 호스트/정적 분석 증거
- 단위/속성/퍼징 시험이 결정론적이며 재현 가능해야 한다.
- 정적 분석/compiler 경고 정책을 기록한다.
- 파서, 산술, 상태기계, 파라미터 트랜잭션 시험을 통과한다.
- CI 실행 결과와 commit SHA를 기록한다.

### G3 — SIL 증거
- 플랜트/제어기/센서/네트워크 모델 버전을 고정한다.
- 공칭/경계/고장 시나리오를 통과한다.
- 모델 충실도와 한계를 문서화한다.
- 모델 결과를 물리 시험 결과로 표시하지 않는다.

### G4 — 타깃/HIL 증거
- 정확한 MCU, silicon revision, compiler, SDK, linker, 보드/BOM revision을 고정한다.
- 타깃 빌드와 주변장치 라우팅을 공식 자료로 검증한다.
- I/O 타이밍, DMA 소유권, watchdog 및 고장 경로를 시험한다.
- HIL 지연, 모델 오차, 시험 커버리지를 기록한다.

### G5 — 물리 시험 승인
- 승인된 시험 계획, 위험 평가, 고정구, 전류 제한 전원, 독립 inhibit, 방호 구조, 비상 절차를 검토한다.
- 정확한 하드웨어 시료, 커넥터, 점퍼, pin 1, 접지, 계측 구성을 승인된 담당자가 실물 확인한다.
- 모터/부하/전원 정격과 회생 에너지 경로를 확정한다.
- 어떤 보드 결합/전원 인가 작업도 명시적 승인을 받은 뒤에만 수행한다.

**현재 게이트:** G0/G1의 문서 기반 아키텍처 작업 단계다. 이 장의 설명만으로 G2/G3/G4 증거를 추정하지 않는다. G5는 차단 상태다. **NO STACK / NO POWER.**

재현 가능한 시험 기준선에는 소스 commit SHA, compiler/version/flags/ABI/linker, SDK/revision/generated config, MCU 주문 코드/silicon revision, PCB/조립체/BOM revision, 프로토콜/schema/파라미터 버전, 모델/시험 하네스 revision/seed, 교정·계측기 인증서, 절차 revision/작업자/검토자, 산출물 hash를 포함한다. 기준선이 없으면 후속 결과와 신뢰성 있게 비교하기 어렵다.

## 15. AEL-002 현재 미확인 사항

| 영역 | 증거 확보 전까지 TBD인 항목 |
|---|---|
| 모터/플랜트 | 정확한 모터, 극쌍수, R/L/자속, 관성, 부하, 속도/토크 프로파일 |
| 전력단 | 정확한 BOM, 전류/전압/열 제한, DC-link 정전용량, 회생 에너지 흡수 경로 |
| MCU | 정확한 주문 코드, silicon revision, clock, 주변장치 경로, compiler/ABI |
| FOC 타이밍 | PWM/ADC 주파수, aperture, WCET, ISR 간섭, shadow-load deadline |
| 센서 | 정확한 encoder/Hall/Resolver, scale, 방향, timestamp 지연, 유효성 임계값 |
| DMA | 채널, 소유권, 버스 경합, cache/coherency, 메모리 배치 |
| 통신 | 트랜시버, 커넥터, pin mux, bit rate, topology, ID map, 절연 |
| 안전 | 위험 분석, 하드웨어 inhibit 구조, 실측 전파 지연, 안전 정지 동작 |
| 타당성 확인 | SIL 모델, HIL 플랜트, 시험 고정구, 계측기, 물리 시험 승인 |

후보 MCU나 SDK가 특정 기능을 지원한다는 사실만으로 AEL-002 보드에 해당 회로·핀·배선·펌웨어가 구현되어 있다고 판단하지 않는다.

## 16. 완료 기준

- [ ] verification과 validation을 구분한다.
- [ ] 모든 shall 요구사항이 unique ID, source, acceptance criteria, verification method를 가진다.
- [ ] 양방향 traceability가 있다.
- [ ] timing budget에 measurement aperture, compute, write, load event가 분리돼 있다.
- [ ] WCET와 평균 execution time을 구분한다.
- [ ] interface마다 unit/range/validity/timestamp/ownership/deadline이 정의돼 있다.
- [ ] invalid sensor data가 정상 zero로 위장되지 않는다.
- [ ] fault set이 clear보다 우선한다.
- [ ] host/SIL/HIL/physical evidence 범위가 분리돼 있다.
- [ ] fault injection이 deterministic/reproducible하다.
- [ ] test result에 SHA/configuration/measurement uncertainty가 포함된다.
- [ ] 핵심 주장이 공식·전문 자료로 교차 확인된다.
- [ ] 출처의 edition/revision와 적용 범위가 기록된다.
- [ ] 실제 AEL-002 미확인 항목은 TBD로 유지한다.
- [ ] G5 승인 전 NO STACK / NO POWER를 지킨다.

**현재 판정:** 13장은 통합 요구사항, 타이밍/인터페이스 계약, 고장 추적, V&V 증거 계층, 출처 교차검증, 릴리스 게이트를 정의한다. 실제 AEL-002 타깃 빌드, SIL/HIL, 하드웨어 타이밍 측정, 안전 인증 또는 물리 검증을 수행했다는 증거는 아니다.

**안전 상태: NO STACK / NO POWER.**


## 8. KiCad footprint 좌표계와 회전 — 배치 각도와 패드 로컬 각도

### 8.1 두 개의 각도를 구분한다

PCB 풋프린트에는 서로 다른 좌표계가 있다.

- **풋프린트 좌표계(local/library frame):** 라이브러리에서 패드·실크·외곽선의 위치와 방향을 정의하는 기준이다.
- **보드 좌표계(board/world frame):** PCB 위에 배치된 풋프린트의 위치와 회전을 반영한 기준이다.

풋프린트의 회전각을 \(\theta_f\), 보드 좌표계에서 본 패드 절대 회전각을 \(\theta_b\), 풋프린트 기준 패드 회전각을 \(\theta_l\)이라고 두면, 일반적인 회전 관계는 다음과 같다.

\[
\theta_l=\operatorname{wrap}_{360}(\theta_b-\theta_f)
\]
\[
\theta_b=\operatorname{wrap}_{360}(\theta_l+\theta_f)
\]

여기서 \(\operatorname{wrap}_{360}\)은 각도를 0° 이상 360° 미만으로 정규화한다. 핵심은 풋프린트가 90° 회전했다고 해서 라이브러리 기준 패드 방향까지 90° 회전한 것으로 해석하면 안 된다는 점이다. 라이브러리 기준 방향을 유지하려면 보드 좌표계의 패드 각도에도 풋프린트 회전이 반영되어야 한다.

### 8.2 C11에서 관찰된 숫자

이번 AEL-002 KiCad 9.0.8 진단에서 C11 풋프린트 회전은 90°였다. 보드 파일의 두 패드 각도는 0°로 저장되어 있었고, pcbnew가 반환한 풋프린트 기준 상대 각도는 두 패드 모두 -90°였다. 라이브러리 패드 상대 각도는 0°였다.

따라서 라이브러리 기준 패드 각도 0°를 유지하면서 풋프린트 회전 90°를 적용하는 좌표 변환의 목표 보드 각도는 90°다. 이 좌표 변환은 KiCad 9.0.8 disposable-copy 실험에서 검증됐다. DRC mismatch 1→0, pcbnew `FootprintNeedsUpdate` true→false, 패드 로컬 기하 동일, 풋프린트 그래픽 11개 동일, unrouted pads 40→40, 원본 PCB/라이브러리 SHA-256 불변이 확인됐다. 그 증거에 따라 추적 PCB의 C11 패드 1·2에만 보드 직렬화 각도 +90°를 적용했다. 변경 후 전체 exact-head KiCad 검증은 별도 CI 대기 상태다.

### 8.3 KiCad 소스가 설명하는 동작

KiCad의 `PAD::SetOrientation` 구현은 부모 풋프린트가 있으면 전달받은 절대 각도에서 부모 풋프린트 회전을 빼서 라이브러리 기준 방향을 저장한다. 반대로 `SetFPRelativeOrientation`은 상대각을 저장하고 부모 회전을 더해 pad stack 방향을 설정한다. `GetFPRelativeOrientation`은 저장된 라이브러리 기준 각도를 반환한다. 라이브러리 parity DRC는 보드 패드와 라이브러리 패드의 `GetFPRelativeOrientation()`을 비교한다.

KiCad 자체 회귀 테스트도 라이브러리 풋프린트를 복제해 90° 회전·뒤집기·reference/value/net/override를 적용한 배치 인스턴스가 원본 라이브러리와 동일한 footprint digest를 가져야 하고, 패드 크기를 변경하면 parity가 달라져야 함을 검사한다.

### 8.4 검증 순서와 금지 사항

1. 원본 PCB와 라이브러리의 SHA-256을 먼저 기록한다.
2. PCB, footprint library, fp-lib-table을 각각 독립 disposable copy로 복제한다.
3. 패드 번호·net·UUID·로컬 위치·크기·형상·drill·layer set 및 모든 footprint graphics를 baseline과 비교한다.
4. 패드 각도만 좌표계 변환 가설에 따라 변경한 candidate copy에서 DRC mismatch와 pcbnew `FootprintNeedsUpdate`를 모두 재검사한다.
5. unrouted-pad 수가 그대로인지, 원본 SHA-256이 그대로인지 확인한다.
6. 모든 조건을 만족한 경우에만 tracked board에서 해당 pad angle만 변환하고, pad 번호/net/UUID/위치/크기/형상/drill/layer와 footprint의 나머지 데이터를 고정값으로 검사하는 source-level regression을 추가한다.

DRC의 mismatch가 사라졌다는 사실만으로 패드 위치·크기·net·UUID·그래픽 보존을 증명하지 않는다. 반대로 시각적으로 같은 모양이라는 사실만으로 library parity를 증명하지도 않는다. **ERC 오류/경고, DRC footprint mismatch, unconnected pads는 서로 다른 검사 결과로 따로 기록한다.**

**현재 C11 실험 판정:** disposable-copy 정규화 실험은 다섯 수용 조건을 모두 통과했다. 추적 PCB의 C11 패드 1·2 각도만 0°→90°로 수정했고, 별도 회귀 테스트가 패드 속성과 풋프린트 메타데이터 보존을 검사한다. 변경 후 exact-head KiCad CI는 아직 대기/미검증이다. 기존 baseline artifact의 DRC 1 mismatch / 40 unrouted pads와 ERC 8 errors / 130 warnings는 서로 다른 검사 결과다.

