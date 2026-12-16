# ADR-002-001 — 3상 380 VAC / 단상 220 VAC 입력 모듈 경계

- 상태: **제안(Proposed), 승인 전**
- 날짜: 2026-11-29
- 범위: AEL-002 AC input architecture
- 결정권자: 사용자 검토 필요
- 안전: NO STACK / NO POWER

## 맥락

제품은 3상 380 VAC와 단상 220 VAC 입력을 모두 지원해야 한다. 두 입력은 입력 전류, 정류 전압, 전력 리플, 역률 보정, 회생 경로와 열 조건이 다르다. 24–48 VDC BOOSTXL은 저전압 제어 평가 장치일 뿐 제품 AC 입력 전력단이 아니다.

## 제안

입력별 전력 모듈을 분리하고, DC-link interface / 3상 inverter / control platform을 공통화하는 제품군 구조를 우선 검토한다. 단상/3상 전력 모듈은 각각의 정류·PFC·보호·EMC·열 경로를 독립 설계·검증한다.

## 대안

- 하나의 SKU 안에 두 입력 전용 front-end 경로를 넣고 하드웨어 키잉·입력 인터록으로 선택.
- 3상 AFE를 단상 입력에 재구성하는 공용 front-end.
- 3상 다이오드 브리지 직결과 단상 boost PFC를 조합.

## 제안 근거

- 220 VAC 단상 피크는 약 311 V, 380 VAC 3상 선간 피크는 약 537 V이며 정류 평균·리플·허용차는 서로 다르다.
- 같은 출력 전력 조건에서 단상 입력 RMS 전류 요구는 3상 입력보다 크게 증가한다.
- 단상 입력의 2×line-frequency energy ripple은 DC-link capacitor와 inverter torque ripple design에 영향을 준다.
- 3상 다이오드 브리지 단독은 회생 에너지를 AC source로 되돌릴 수 없다.
- 입력별 모듈 분리는 각 입력의 검증 범위·고장 경로·전류·열 요구를 분리한다.

## 결과와 위험

- BOM/기구/재고/외함 수가 늘 수 있다.
- 공통 DC-link voltage, connector, interlock, discharge, regen interface를 표준화해야 한다.
- 공통 DC bus voltage와 출력 전력은 motor/input tolerance/thermal requirements가 확정될 때까지 TBD다.
- 단상 입력 출력 디레이팅은 전력·전류·열 예산 이후 결정한다.

## 결정되지 않은 항목

- 1-SKU dual-input vs separate SKU/module 최종 제품 전략
- nominal DC-link target, max voltage, ripple budget
- input tolerance/frequency, output power/current, regen energy
- PFC topology and power factor/harmonic target
- cooling, enclosure, safety/EMC standards

## 승인 조건

사용자와 독립 전력전자 검토자가 입력 요구·제품군 구조·전력·열·회생·보호 요구를 검토하고, 계산서와 source-backed design review를 승인하기 전에는 이 ADR을 Accepted로 변경하지 않는다.
