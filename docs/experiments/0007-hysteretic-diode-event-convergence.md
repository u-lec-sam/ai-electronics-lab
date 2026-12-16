# 실험 0007 — 히스테리시스 기반 다이오드 도통 상태 이벤트 수렴성

- 날짜: 2026-12-02
- 비교 모델: 6다이오드 midpoint 모델 및 독립 active-set MNA / RK4 기준 모델
- 안전 경계: **NO STACK / NO POWER**. 시뮬레이션과 문서 작업만 수행한다.

## 조사 질문

기존 등가 저항 부하 회귀 테스트는 상전류의 원시 부호 교차(raw zero crossing) 이벤트를 추출하고 시간 간격별 이벤트 key가 같아야 한다고 검사한다. 이 검사는 시간 간격을 줄일수록 실패한다. 이 현상이 실제 다이오드 정류 도통 상태 전환인지, 아니면 전류가 0 A 부근에서 수치적으로 부호를 왕복하는 현상인지 구분한다. 기존 히스테리시스 임계값을 이용하면 더 안정적인 도통 상태 이벤트를 얻을 수 있는지 확인한다.

## 방법

- Lian 기준 등가 저항 부하 조건, 한 주기, 다이오드 전압 강하 0 V를 사용한다.
- 시간 간격은 0.50 µs, 0.25 µs, 0.125 µs로 설정한다.
- 6다이오드 midpoint 모델과 독립 active-set MNA / 고전적 RK4 기준 모델을 각각 실행한다.
- 두 모델의 샘플 상전류에서 원시 부호 교차 이벤트를 추출한다.
- 별도로 기존 모델의 히스테리시스 기준인 도통 ON 0.50 A / OFF 0.25 A를 동일하게 적용해 상단/하단 다이오드 도통 상태 전환을 추출한다. 이는 진단용 후처리이며 실제 solver 식이나 임계값을 변경하지 않는다.
- 전기 파형의 주요 수치와 도통 상태 전환 횟수를 비교한다. 기존 raw zero-event assertion은 그대로 유지하며 현재도 실패 상태다.

## 결과 — PR CI #46808670972, 정확한 SHA 0dd9c49f46c0244023503c7f8b80c5c7482904b9

| 시간 간격 | 6다이오드 원시 부호 교차 | Active-set MNA 원시 부호 교차 | 6다이오드 히스테리시스 전환 | Active-set MNA 히스테리시스 전환 |
|---:|---:|---:|---:|---:|
| 0.50 µs | 9,952 | 2,472 | 19,931 | 1,638 |
| 0.25 µs | 19,881 | 4,860 | 3,004 | 24 |
| 0.125 µs | 39,980 | 9,616 | 24 | 24 |

원시 부호 교차 수는 두 모델 모두 시간 간격을 절반으로 줄일 때 거의 두 배로 증가한다. 6다이오드 모델의 이벤트 수는 MNA보다 약 4.1배 많다. 따라서 이 원시 부호 교차 목록을 실제 다이오드 정류의 이산 commutation 이벤트 수로 간주하기 어렵다.

히스테리시스 상태 전환도 거친 시간 간격에서는 안정적이지 않다. 0.50 µs에서 두 모델 모두 과도한 전환이 발생하고, 0.25 µs에서도 6다이오드 모델은 3,004회로 과다 전환한다. 0.125 µs에서는 두 모델 모두 총 24회(상단 그룹 12회, 하단 그룹 12회)를 보고하며 각 상/그룹 key마다 ON/OFF 두 이벤트가 나타난다. 이는 충분히 작은 시간 간격에서 도통 상태 전환을 더 잘 분해한다는 증거이지, 이벤트 시각 수렴까지 입증한 것은 아니다.

0.125 µs에서 6다이오드 모델 − MNA 기준 모델의 주요 파형 차이는 다음과 같다.

- DC 링크 평균 전압: +0.003344 V
- DC 링크 리플: −0.104334 V
- 정류기 피크 전류: −0.063240 A
- 정류기 RMS 전류: −0.027964 A
- 커패시터 RMS 전류: −0.053584 A

시간 간격을 0.50 µs에서 0.125 µs로 줄일수록 이 scalar waveform 차이는 작아지는 경향을 보였다.

## 동일 SHA의 추가 CI 검증

- Qrr stress-only / no-feedback probe: 성공.
- Lian matched waveform / harmonic regression: 성공.
- Midpoint 대 RK4 독립 테스트: 32.854초에 성공. 단계별 실행시간은 coarse midpoint 5.217초, fine midpoint 10.532초, RK4 기준 17.105초다. 따라서 Qrr 다음에 실행된 이 테스트는 과거 30분 취소의 원인이 아니다.
- KiCad: 성공. 14개 부품의 회로도 pin-to-net 47/47, 14개 footprint의 PCB pad-net 47/47, ERC 오류 0 / 경고 0, DRC 기하 위반 0, 배치 전용 단계의 미배선 pad island 40개, footprint 오류 0.
- 전체 scaffold는 heartbeat runner가 명시적 top_level_dir를 사용해 evals 디렉터리를 import 가능한 package로 요구하면서 테스트 실행 전에 실패했다. 후속 runner는 저장소 루트를 sys.path에 추가하되 기존 unittest discover -s evals import 방식을 유지하도록 수정했다.
- 원시 zero-event probe는 기존 event-key 동일성 assertion에서 실패했다. assertion을 완화하거나 제거하지 않았다.

## 해석과 한계

1. 0 A 부근의 전류 부호 변화가 곧 다이오드 도통 상태 전환을 뜻하지 않는다. 매 샘플의 부호 반전을 세면 시간 간격에 따라 이벤트가 증가한다.
2. 히스테리시스는 더 물리적인 상태 정의를 제공하지만, 시간 간격이 거칠면 여전히 가짜 상태 전환이 생긴다. 0.125 µs에서의 24회 일치는 유망한 결과이지 제품 검증 기준이 아니다.
3. 0.125 µs에서 두 모델의 이벤트 수는 같지만 거의 동시에 발생한 전환의 시간 순서는 달라질 수 있다. 후속 probe는 phase/group/action별로 정렬하고 key별 이벤트 시각을 비교하며 0.0625 µs까지 세분화한다.
4. 기존 raw zero-event key assertion은 아직 교체하거나 완화하지 않는다. 이벤트 정의와 허용 오차를 근거 있게 재설계하기 전까지 명시적인 실패 진단으로 유지한다.
5. 이 결과로 전력 하드웨어의 안전성, 제품 정격, 실물 동작 또는 전원 인가 검증을 주장하지 않는다.

## 다음 작업

- 62.5 ns MNA 비교에서 125 ns 대 62.5 ns의 key별 이벤트 시각 차이를 각 모델별로 계산한다.
- 수정된 전체 unittest heartbeat runner를 실행해 전체 테스트에서 장시간 소요되는 정확한 method를 찾는다. RK4 method는 30분 지연 원인 후보에서 제외됐다.
- 이벤트 의미를 검토한 후 별도 히스테리시스 기반 도통 상태 전환 회귀 테스트를 제안한다. 그 전까지 기존 raw crossing 테스트와 KCL/branch-current/waveform assertion은 모두 보존한다.


## 62.5 ns 추가 결과 — PR CI MNA job #46809204345

- 62.5 ns에서도 두 모델 모두 히스테리시스 도통 상태 전환은 24회(상단/하단 각각 12회)로 유지됐다.
- 원시 부호 교차는 6다이오드 80,467회, active-set MNA 19,559회로 계속 증가했다. raw zero-crossing 목록은 여전히 수렴 지표로 사용할 수 없다.
- 125 ns 대비 62.5 ns key별 이벤트 시각 최대 차이는 6다이오드 모델 14.125 µs, MNA 모델 5.9375 µs였다.
- 같은 62.5 ns에서 두 모델 간 key별 최대 이벤트 시각 차이는 9.625 µs로, 125 ns에서 관측된 23.75 µs보다 작았다.
- 62.5 ns의 6다이오드−MNA 파형 차이: VDC 평균 +0.002616 V, VDC 리플 −0.048372 V, 정류기 피크 −0.026903 A, 정류기 RMS −0.015567 A, 커패시터 RMS −0.028793 A. 125 ns 결과보다 모두 작아지는 방향이다.
- 이 결과는 MNA 비교 job의 성공 로그에서 확인했으며, 전체 PR CI와 Push CI가 모두 통과했다는 뜻은 아니다.

## 다음 세분화

후속 branch에서 31.25 ns까지 같은 모델/동일 기준전압 조건을 실행하도록 진단을 확장했다. 62.5 ns 대 31.25 ns의 key별 시간 차이와 파형 차이를 확인하기 전에는 14.125 µs / 5.9375 µs를 최종 수렴 오차로 확정하지 않는다.


**CAD 후속 메모:** 위 KiCad 검증 결과는 SHA 0dd9 기준이다. 이후 C11을 (91,108)에 배치하고 180° 회전해 VREFHI pad가 U1을 향하도록 변경했다. 회로도와 net assignment는 바뀌지 않았지만 새 PCB 배치의 exact-head DRC는 아직 검증되지 않았다.



## 2026-12-02 — full 31.25 ns MNA log extracted from PR run #1459

**Source:** PR-triggered workflow run #1459 / ID `46812310240`, job `resistive-zero-event-mna-compare` (job ID `143227087948`), synthetic merge SHA `43f5b16668481d565375e6f5bf89362847ee900d`. The MNA diagnostic job completed successfully; this is not an overall PR CI pass.

| dt | Six-diode raw zero crossings | MNA raw zero crossings | Six-diode hysteretic transitions | MNA hysteretic transitions | Six-diode ↔ MNA max event-time delta |
|---:|---:|---:|---:|---:|---:|
| 0.50 µs | 9,952 | 2,472 | 19,931 | 1,638 | no per-key match |
| 0.25 µs | 19,881 | 4,860 | 3,004 | 24 | no per-key match |
| 0.125 µs | 39,980 | 9,616 | 24 | 24 | 23.75 µs |
| 0.0625 µs | 80,467 | 19,559 | 24 | 24 | 9.625 µs |
| 0.03125 µs | 160,622 | 34,420 | 24 | 24 | 3.875 µs |

The raw event detector in `simulate_six_diode_cap_input` records every per-sample sign reversal where `left > 0 and right <= 0` or `left < 0 and right >= 0`; it does not use the solver's 0.50-A ON / 0.25-A OFF hysteresis. As dt halves, this sample-level crossing count approximately doubles in both models, while the six-diode model produces roughly 4.1× as many as MNA. This is consistent with repeated near-zero sign chatter being counted as separate events; it is not a stable count of diode commutations.

The diagnostic hysteretic post-processing uses the same 0.50-A ON / 0.25-A OFF thresholds for upper/lower phase-current conduction groups. At 31.25 ns, both models produce 24 events (12 upper and 12 lower group switches) with matching per-key counts. However, coarse steps still chatter badly (notably 0.50 µs and six-diode at 0.25 µs), so this is a resolution-dependent diagnostic, not yet a replacement regression oracle.

Timestep convergence of per-key event times:
- Six-diode 125 ns → 62.5 ns: maximum 14.125 µs; 62.5 ns → 31.25 ns: 6.53125 µs.
- Active-set MNA 125 ns → 62.5 ns: maximum 5.9375 µs; 62.5 ns → 31.25 ns: 1.875 µs.
- Cross-model maximum event-time difference decreases 23.75 → 9.625 → 3.875 µs at 125 / 62.5 / 31.25 ns.

Six-diode minus MNA scalar waveform differences also shrink from 125 ns to 31.25 ns:

| Metric | 125 ns | 62.5 ns | 31.25 ns |
|---|---:|---:|---:|
| VDC mean (V) | +0.003344 | +0.002616 | +0.001324 |
| VDC ripple p-p (V) | −0.104334 | −0.048372 | −0.028792 |
| Rectifier peak (A) | −0.063240 | −0.026903 | −0.016007 |
| Rectifier RMS (A) | −0.027964 | −0.015567 | −0.007448 |
| Capacitor RMS (A) | −0.053584 | −0.028793 | −0.014048 |

**Interpretation:** the evidence supports separating raw sample sign-crossing diagnostics from diode conduction-state transition metrics. It does not prove the six-diode model is physically exact, does not justify weakening the existing raw-event assertion, and does not establish a product or hardware rating. Before changing tests, review the event definition against diode complementarity, active-set admissibility, KCL and all six branch-current constraints. The raw assertion remains an explicit failing diagnostic until a defensible event contract is designed.
