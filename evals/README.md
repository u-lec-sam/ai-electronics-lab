# 평가·회귀 테스트 안내

이 디렉터리는 호스팅된 기반 모델의 지능을 측정하는 곳이 아니라, 에이전트 작업 체계와 저장소 계약을 검사한다.

## 평가 계층

1. **저장소 계약:** 필수 프로젝트 기억, 아키텍처 및 안전 경계가 유지되는지 확인한다.
2. **산출물 검증:** CSV 구조, 소스 문법, 프로젝트 문서 완결성 등을 검사한다.
3. **작업 벤치마크:** 고정·버전 관리된 공학 작업과 기대 출력·채점 기준을 추가한다.
4. **회귀 테스트:** 중요한 실패는 가능한 한 재현 가능한 테스트로 만든다.
5. **독립 검토:** 중요한 하드웨어 주장은 적절한 데이터시트 근거, 시뮬레이션, 독립 검토 또는 실제 측정을 요구한다.

## 평가기 편향·점수 조작 방지

- 점수를 높이려고 실패 테스트를 삭제하거나 약화하지 않는다.
- 테스트 기대값을 바꾸려면 별도 근거와 검토를 남긴다.
- 신규 테스트를 추가해도 기존 회귀 사례를 보존한다.
- 건너뛴 테스트는 통과 테스트와 구분한다.
- 소프트웨어 테스트 통과는 회로 안전·제조 가능성·물리적 정확성을 증명하지 않는다.

## 로컬 또는 CI 실행

```bash
python scripts/validate_project.py
python -m unittest discover -s evals -p 'test_*.py' -v
gcc -std=c11 -Wall -Wextra -Werror -fsyntax-only projects/001-stm32g0b1-sensor-io/firmware/src/main.c
```


## Chapter 07 rectifier numerical references
- three_phase_cap_input.py: legacy one-line-pair-current, one-group-at-a-time educational approximation.
- three_phase_cap_input_six_diode.py: phase-current capacitor-input model with six individually resolved diode branch currents and simultaneous upper/lower active-set changes.
- three_phase_cap_input_active_set_reference.py: separately formulated active-set MNA reference; use for dynamic waveform cross-checks, not as an external PLECS or hardware reference.
- test_three_phase_cap_input_six_diode.py: branch complementarity, KCL, simultaneous commutation, Q_rr isolation, active-set waveform agreement and three-level timestep refinement.
