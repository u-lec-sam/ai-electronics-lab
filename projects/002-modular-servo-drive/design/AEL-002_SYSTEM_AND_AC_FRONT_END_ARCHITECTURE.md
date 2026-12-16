# AEL-002 시스템·AC 입력 전력단 예비 설계

**문서 상태:** 예비 설계 검토안 (Preliminary Design Review, PDR) 입력 자료  
**작성일:** 2026-11-29  
**적용 요구:** AEL2-IN-3P380 / AEL2-IN-1P220  
**안전 상태:** **NO STACK / NO POWER**  
**중요:** 이 문서는 전력 토폴로지 선택과 계산의 출발점이다. 완성 회로도·부품 정격·절연 협조·제품 승인 또는 제작 지시가 아니다.

## 1. 설계 목표와 시스템 경계

AEL-002는 단축 3상 PMSM/IPMSM/BLDC 서보 드라이브 제품군이다. 제품 입력 요구는 **3상 380 VAC(선간 RMS)**와 **단상 220 VAC(RMS)** 두 구성을 모두 포함한다. 24–48 VDC BOOSTXL 경로는 제어 알고리즘·센싱·펌웨어 평가용 별도 플랫폼이며 AC 입력 제품의 전력단이 아니다.

```mermaid
flowchart LR
  AC3["3상 380 VAC"] --> P3["3상 입력 모듈\n보호·정류·PFC/AFE"]
  AC1["단상 220 VAC"] --> P1["단상 입력 모듈\n보호·정류·Boost PFC"]
  P3 --> DC["공통 DC 링크 후보\n650 VDC급 검토"]
  P1 --> DC
  DC --> INV["3상 인버터\n6-switch bridge"]
  INV --> M["3상 PMSM / IPMSM / BLDC"]
  CTRL["저전압 제어 보드\nC2000 후보·ADC·PWM·eQEP"] <--> INV
  FB["엔코더·온도·고장 피드백"] --> CTRL
  CTRL <--> HOST["서비스·CAN FD·상위 제어"]
  DC --> BRK["제동 초퍼/저항 또는 회생 경로"]
```

고전압 전력단과 저전압 제어 보드는 물리·전기적으로 분리한다. 제어/전력 인터페이스는 PWM, ADC feedback, hardware trip, enable, isolated communication, power sequencing, connector keying, creepage/clearance를 포함한 별도 인터페이스 계약으로 관리한다.

## 2. 입력 전압의 의미와 1차 계산

아래는 정격 입력의 이상적인 파형 관계를 보여주는 **MODEL_DERIVED 설명 계산**이다. 설계 정격·최대 DC 링크·부품 전압 정격이 아니다.

단상 220 VAC 정현파의 피크:

[
V_{pk,1phi}=220\sqrt{2}=311.1\;V
]

즉 단상 브리지 정류 후 커패시터 입력의 이상 무부하 피크는 약 311 V다.

3상 380 VAC의 선간 피크:

[
V_{LL,pk}=380\sqrt{2}=537.4\;V
]

3상 6-pulse 다이오드 브리지의 이상 연속전류 평균 DC 값은:

[
V_{DC,avg}\approx1.35V_{LL}=513\;V
]

입력 허용차를 가정한 민감도 예시(+10%, 아직 제품 요구로 승인되지 않음):
- 단상 242 VAC 피크: 약 342 V
- 3상 선간 418 VAC 피크: 약 591 V
- 3상 6-pulse 평균 근사: 약 564 V

따라서 단순히 311 V와 537 V만 보고 공통 DC 링크나 부품 정격을 결정하면 안 된다. 입력 허용차, surge/transient, 정류 전도각, commutation overlap, DC-link ripple, 회생, 제어 과도, 온도 및 수명 여유를 포함해야 한다.

같은 출력 전력에서 역률과 효율이 같다고 가정하면:

[
I_{1\phi}=\frac{P_{out}}{V_{1\phi}\eta PF},\qquad
I_{3\phi}=\frac{P_{out}}{\sqrt{3}V_{LL}\eta PF}
]

명목 입력에서 단상 입력선 전류는 3상 선전류보다 약 `√3 × 380 / 220 = 2.99`배 크다. 이 비교는 같은 유효 출력전력·효율·역률을 가정한 모델 관계이며 실제 입력전류 정격은 출력전력과 역률/효율/고조파 조건이 정해져야 산정할 수 있다.

단상 입력은 순간 전력의 2배 계통 주파수 성분이 DC 링크 에너지 리플로 나타난다. 커패시터 크기는 전력·DC 전압·허용 리플·최저 주파수·수명/온도·리플전류 정격으로 산정한다. 3상 균형 입력의 저주파 전력 리플은 단상보다 작지만, 6-pulse 정류 리플과 불평형·결상 조건을 따로 검토한다.

## 3. 입력 아키텍처 후보 비교

| 후보 | 3상 380 VAC | 단상 220 VAC | 회생 | 장점 | 주요 위험/비용 |
|---|---|---|---|---|---|
| A. 입력별 전력 모듈 + 공통 DC 링크/인버터 | 3상 정류 + 승압형 PFC 또는 3상 AFE | 단상 브리지 + 승압형 PFC | 3상 AFE는 양방향 가능; 단상은 양방향 PFC/별도 제동 경로 | 각 입력의 전류·열·보호 최적화, 검증 경계 명확 | 모듈 SKU/재고 증가, DC 링크 인터페이스 표준화 필요 |
| B. 단일 범용 전력 모듈, 입력 선택형 | 3상 전용 정류/PFC 경로 | 단상 전용 정류/PFC 경로 | 선택된 입력 모듈 구조에 종속 | 외함·제어·인버터 공통화 가능 | 잘못된 배선/선택 위험, 접촉기·인터록·감지·고장 분석 복잡 |
| C. 단일 공용 active front end | 3상 3-leg AFE | 단상 2-leg/재구성 PFC 운용 검토 | 양방향 제어 가능성 | 공통 스위치/제어 플랫폼 잠재적 공용화 | 입력 모드별 전류 경로·중성선·공통모드·필터·제어 검증 부담 큼; 토폴로지 적합성 미확정 |
| D. 3상 다이오드 브리지 직결 + 단상 boost PFC | 3상 브리지 DC 링크 | 단상 boost로 DC 링크 승압 | 다이오드 브리지는 회생 불가; 제동 초퍼 필요 | 3상 입력 회로 단순 | 380 VAC 상한에서 버스 과전압 여유 부족 가능; 입력전압 범위에 따라 별도 승압/제어 필요 |

**현재 권고 방향:** A를 기준 아키텍처로 삼아 상세 설계한다. 즉 3상 입력 전력 모듈과 단상 입력 전력 모듈은 구분하고, 검증된 DC 링크 인터페이스와 공통 인버터/제어 플랫폼을 공유하는 모듈형 제품군을 우선 검토한다. B/C는 비용·외함·SKU 수요 자료가 생기면 비교한다. 이는 PDR 제안이며 최종 SKU 결정이 아니다.

## 4. DC 링크 후보

공통 DC 링크의 **650 VDC급 제어 목표**를 비교 기준 후보로 둘 수 있다. 3상 380 VAC +10%의 6-pulse 평균 근사 564 V보다 높고, 단상 220 VAC는 승압 PFC를 필요로 한다. 다만 650 V는 설계 승인 정격이 아니다. Surge, line tolerance, PFC overshoot, regenerative energy, braking clamp, ripple, component tolerance, capacitor life와 inverter modulation headroom 검토 후 조정한다.

- 3상 입력: 6-pulse diode bridge + boost PFC(단방향) 또는 3상 active front end(AFE, 양방향). 회생이 요구되면 AFE가 유리하지만 제어·EMC·보호·비용이 증가한다.
- 단상 입력: bridge rectifier + interleaved/단일상 boost PFC 후보. 연속 출력 전력에 따른 높은 입력 RMS 전류와 2×line-frequency ripple이 설계 병목이다.
- DC link: 직렬 필름/전해 커패시터 조합, balancing 필요성, ripple-current life, discharge path, voltage sensing, busbar/lamination, fuse segmentation 검토.
- 방전: 전원 차단 후 안전 전압까지 방전하는 독립 방전 경로와 잔류전압 확인 절차. 단일 bleeder 저항의 전력·고장모드만으로 안전을 가정하지 않는다.
- 회생: 외부 전원 sink capability가 불명확하면 회생 가능하다고 가정하지 않는다. brake chopper + resistor thermal/energy budget 또는 양방향 AFE 중 선택.
- 보호: independent bus overvoltage comparator/trip, undervoltage, precharge timeout, contactor weld detection, phase loss/unbalance, overtemperature, input surge, ground/PE fault detection.

## 5. 인버터·게이트 드라이버·센싱의 시스템 수준 결정

| 블록 | 설계 방향 | 공식 근거/후보 | 미해결 |
|---|---|---|---|
| 3상 브리지 | 6-switch 2-level bridge; 1200 V class IGBT 또는 SiC MOSFET 후보를 비교 | TI TIDA-010025는 200–480 VAC drive용 3상 inverter subsystem, 최대 14 Arms reference design | AEL 출력 전력·전류·switching frequency·열·short-circuit withstand 미정 |
| Gate drive | 절연형 driver, UVLO, disable, Miller clamp/negative bias 필요성, DESAT/OCP 또는 별도 fast comparator 검토 | TI UCC21520: dual isolated driver, 4-A source/6-A sink, 5.7 kVrms isolation; TI TIDA-010025는 UCC23513 적용 | 정확한 switch gate charge, isolation working voltage, creepage, CMTI, fault propagation |
| Phase current | 초기 구조는 3-shunt in-phase 또는 phase-inline를 비교; PWM 동기 ADC sample | TIDA-010025는 3상 shunt + AMC1300B isolation amplifier 및 <5 μs OCP reference claim | AEL의 shunt topology, ADC range, gain, bandwidth, thermal |
| DC bus voltage | 분압/절연 amplifier 방식은 isolation boundary와 bus range로 결정 | TIDA-010025는 AMC1311로 최대 800 V DC-link sensing reference | 분압 저항 chain, power dissipation, working voltage, accuracy, creepage |
| Hardware trip | MCU software와 독립된 fast path로 gate inhibit; fault latch/re-arm는 별도 조건 | C2000 CMPSS/ePWM Trip Zone은 MCU 내부 fast action 후보; gate driver disable path 별도 검토 | 정확한 trip threshold/time, single-point failure, STO와 구분 |

TIDA-010025는 IGBT 기반의 참고 설계이며 AEL 회로를 그대로 복제하는 근거가 아니다. 해당 레퍼런스는 200–480 VAC 구동의 3상 인버터 서브시스템(최대 14 Arms)을 대상으로 하고, AC 입력 정류/PFC/DC 링크 전체 제품을 완성해 주는 문서는 아니다.

## 6. 프리차지·입력 차단·회생의 기능 시퀀스

1. 입력 유형 및 정격 범위를 안전하게 식별한다. 잘못된 입력/동시 입력은 하드웨어 키잉·인터록으로 방지한다.
2. PE와 protective bonding 경로를 먼저 구성하고, 입력 차단 장치가 열린 상태인지 확인한다.
3. 프리차지 경로를 통해 DC 링크 커패시터를 충전한다. 전압 상승 기울기, 시간 초과, 저항 펄스 에너지 및 contactor 상태를 감시한다.
4. main contactor를 닫을 수 있는 조건을 확인하고 프리차지 저항을 우회한다. welded contactor/비정상 전압 차이는 fault.
5. 인버터 enable은 DC bus, gate-driver UVLO, thermal, feedback, current sensor validity, emergency inhibit가 모두 유효할 때만 허용한다.
6. 정지 시 PWM을 먼저 inhibit하고 회생 에너지를 검증된 경로로 처리한다. 입력 차단 뒤 DC 링크를 방전하고 잔류전압을 확인한다.
7. 재기동은 자동으로 허용하지 않는다. fault 원인 제거·버스 상태·인터록을 확인한 뒤 별도 re-arm.

이 흐름은 기능 설계 초안이다. 안전 관련 성능 수준, STO, contactor architecture 또는 규격 적합성을 선언하지 않는다.

## 7. 설계 입력이 없어 아직 정할 수 없는 값

- 연속/피크 출력 전력, 출력 상전류 RMS/peak, overload duration, 최대 모터 속도/전압
- 3상 입력 허용차, 주파수, 결상/불평형 허용 범위, 단상 입력 허용차와 최소 주파수
- 역률·고조파 목표, 효율, EMC category/environment
- 회생 에너지, 외부 전원 sink capability, 제동 듀티/저항 열환경
- 냉각 방식, ambient, enclosure, pollution degree, overvoltage category, altitude
- motor cable length, PE bonding, encoder type and isolation
- 적용 안전/EMC/전력변환 규격과 시장별 인증 범위

이 값들이 정해지기 전에는 AC 입력 회로의 퓨즈·정류기·PFC switch·DC-link capacitor·busbar·IGBT/SiC switch·brake resistor의 정격을 확정하지 않는다.

## 8. 검토 근거

- TI, *TMS320F28003x Real-Time Microcontrollers*, SPRSP61C Rev. C, 2023-12: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI, *TIDA-010025 — Three-phase inverter reference design for 200–480 VAC drives*, design guide TIDUEG8A Rev. A: https://www.ti.com/tool/TIDA-010025
- TI, *UCC21520, UCC21520A 4A, 6A, 5.7kVRMS Isolated Dual-Channel Gate Drivers*, SLUSCJ9F Rev. F, 2024-11: https://www.ti.com/lit/ds/symlink/ucc21520.pdf

**검증 구분:** 위 내용은 제조사 문서 기반 조사와 모델 계산이다. AEL 회로·PCB, PFC 제어, 전력 손실, thermal, EMC, surge, isolation, safety test 또는 hardware test는 아직 수행하지 않았다. **NO STACK / NO POWER**.
