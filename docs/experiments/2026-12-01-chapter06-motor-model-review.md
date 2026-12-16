# Chapter 06 — 모터 전기·기계·열 모델 검토 기록

**작업 기준 HEAD:** 0abd9fa1443216110b49525a4451a158b42bac04
**작업 브랜치:** agent/ael-002-48v-modular-servo-brief
**목적:** 모터 모델의 수식 가독성, 좌표/상수 정의, 기계·열 계산을 검토해 AEL-002 설계 입력의 오해를 줄인다.

## 변경 범위
- 표시 수식 86개와 인라인 수식 147개를 일반 텍스트/Unicode로 변환했다.
- 핵심 수식 읽기 카드 17개에 한국어 독음, 기호·단위, 가정, 차원 검산 및 AEL-002 적용 이유를 추가했다.
- AEL-002 제품 경계를 LS메카피온 iX7 series, 단상 220 VAC 변형 / 삼상 380 VAC 변형으로 정정했다. BOOSTXL-3PHGANINV는 별도 저전압 평가 경로로 분리했다.
- Ke/Kt 정의 차이를 명확히 했다. 본 장의 Kt,q,pk는 전체 토크 / q축 첨두전류이며 MathWorks DQ0의 상별 Kt 정의와 계수 위치가 다르다.
- 단일 열 노드 모델을 교육용 1차 근사로 한정하고, 다중 열 노드·권선 핫스팟·자석/베어링 온도 한계를 보강했다.

## 독립 수치 재검산
| 항목 | 재계산 | 판정 |
|---|---:|---|
| PMSM 토크 예제 | 6 × (0.3200 + 0.0024) = 1.9344 N·m | 일치 |
| 감속기 관성 | 0.020 / 5² = 0.0008 kg·m² | 일치 |
| 볼스크루 관성 | 20 × (0.010 / 2π)² = 5.066 × 10⁻⁵ kg·m² | 일치 |
| 4 A/8 A 각 0.5 s RMS | √40 = 6.3249 A | 일치 |
| 해당 3상 동손 | 3 × 6.3249² × 0.25 = 30.0 W | 일치 |
| 18 W 열 입력 최종 상승 | 18 × 1.5 = 27 K | 일치 |
| 열 시정수 | 1.5 × 120 = 180 s | 일치 |
| 1 시정수 후 온도 상승 | 27 × (1 − e⁻¹) = 17.06 K | 기존 17.1 K 반올림과 일치 |
| 6 A 0.5 s / 2 A 1.5 s RMS | √12 = 3.4641 A | 일치 |
| 10 W, 2 K/W 최종 상승 | 20 K | 일치 |
| 효율 예제 | 300 / 375 = 0.8 = 80% | 일치; 단위 없는 비율의 백분율 표기 보완 |
| 150 s, τ=150 s 온도 상승 | 20 × (1 − e⁻¹) = 12.642 K | 기존 12.64 K와 일치 |

## 기술 판단 및 한계
- PMSM d/q 전압·토크식은 진폭 불변 변환, 상전류 첨두값, d축 자석 정렬, 선언된 q축 부호를 기준으로 유지했다.
- Ke=Kt는 모든 PMSM 데이터시트 표기에 적용되는 보편 규칙이 아니다. 모델별로 상/선간, RMS/peak, 기계/전기 속도와 계수 위치를 확인해야 한다.
- P_cu=3 I_phase,rms² R_s는 상 권선 RMS 전류와 상 저항 기준이다. Δ 결선 선전류를 그대로 대입하지 않는다.
- 1차 열 모델은 일정 손실·열저항·열용량 가정이다. 실제 연속/피크 정격은 제조사 조건과 권선/자석/베어링 온도, 냉각, 반복 듀티 및 검증된 다중 노드 열 모델을 요구한다.
- 실제 모터 SKU와 Rs/Ld/Lq/λm/Ke/Kt/관성/냉각/듀티 값은 모두 TBD다.
- iX7 series는 제품 참조 기준이다. 단상 220 VAC 및 삼상 380 VAC는 별도 입력 변형으로 추적하며 단일 SKU 공통 지원을 가정하지 않는다.
- BOOSTXL-3PHGANINV EVM의 12–60 VDC 제조사 입력 범위와 프로젝트 정의 24–48 VDC 저전압 평가 후보 범위는 서로 다른 값이다. 둘 다 전원 인가 승인이 아니다.

## 근거 자료
- TI TIDUF67, *Universal Motor Control Reference Design for AM263x Arm® Based MCU Devices*, §3.1.5.1, Eqs. 37–44 and 45–50: IPMSM d/q 전압·토크식, 전류/전압 제약 및 SVPWM 전압 한계.
- imperix TN111, *Field oriented control (FOC) of PMSM*, equations (1)–(5): 회전자 기준 d/q 전압·자속·토크 모델과 FOC 해석. isotropic PMSM 가정 구간과 일반 d/q 식을 구분했다.
- MathWorks, *PMSM (DQ0)*: 상별 Ke/Kt 계수와 3/2 토크 계수 위치의 차이 확인. 해당 블록은 original, non-orthogonal Park transform을 사용하므로 본 장의 진폭 불변 변환과 파라미터 정규화를 직접 혼용하지 않는다.
- Kollmorgen, *Technical Data Terminology*: thermal resistance, thermal time constant, RMS torque/current, voltage constant 정의의 중요성.
- NASA, *Lumped Mass Thermal Model*, AIAA Aviation 2023: 권선·고정자 코어·회전자·냉각재의 다중 열 노드 모델 사례.

## 검증 상태
- 문서 정적 검토 및 수치 재계산 완료.
- CI #1143 (SHA 9da9970)와 #1144 (SHA 9a109a1)는 신규 회귀 테스트의 assertion 코드 변수명, BOOSTXL 전압 범위 단언 및 Ke/Kt 설명 단언 오류로 실패했다. 테스트 코드를 수정하고 Chapter 06 본문에 누락된 12–60 VDC EVM 제조사 범위 / 24–48 VDC 프로젝트 후보 범위와 MathWorks DQ0 계수 정의를 명시했다. 기존 테스트를 삭제하거나 약화하지 않았다.
- Push CI #1145 (SHA eebcb55)는 scaffold와 KiCad job 모두 SUCCESS로 완료되었다. 신규 4개 Chapter 06 회귀 테스트를 포함해 scaffold 테스트 79개가 실행되었다. 다음 source-correction commit의 exact-head CI는 별도로 확인한다.
- 회귀 테스트 추가; exact-head Push CI/PR CI는 이 변경 커밋 이후 별도 확인.
- 독립 외부 전문가 승인, 특정 모터 데이터시트 검토, 모터 파라미터 식별, 타깃 빌드, SIL/HIL, 물리 시험은 수행하지 않았다.
- **NO STACK / NO POWER**.
