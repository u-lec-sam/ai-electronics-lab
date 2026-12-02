# 엔지니어링 아카데미 — 강의노트 품질 검토 체크리스트

새 장을 작성하거나 기존 장을 수정할 때마다 아래 항목을 검토한다. 확인하지 못한 항목은 통과 처리하지 않고 미확인으로 기록한다.

## A. 교육 품질
- [ ] 학습 목표가 구체적이고 측정 가능하다.
- [ ] 중학교 수준의 직관적 설명이 먼저 있고 전문적 정의가 뒤따른다.
- [ ] 비유의 한계를 설명해 비유를 물리적 사실로 오해하지 않게 한다.
- [ ] 용어·약어를 처음 등장할 때 풀어 쓴다.
- [ ] 앞 장의 선수지식과 다음 장의 연결을 설명한다.

## B. 수학·물리 정확성
- [ ] 모든 기호를 정의하고 첨자·부호·기준 방향을 설명한다.
- [ ] 모든 식의 단위와 차원을 검산한다.
- [ ] 수식 유도에서 생략한 가정과 초기조건을 적는다.
- [ ] 미분·적분·좌표변환의 변수와 범위를 정의한다.
- [ ] 근사값과 정확한 값, 이상 모델과 실제 모델을 구분한다.
- [ ] 예제 계산의 중간 단계와 반올림 기준을 보여준다.
- [ ] 극한값·초기값·정상상태 등 경계 조건으로 결과를 검산한다.

## C. 부품·데이터시트 품질
- [ ] 부품 종류와 동작 원리를 설명한다.
- [ ] 정격과 권장 동작 조건을 구분한다.
- [ ] 공차·온도·주파수·열·수명·레이아웃 영향 중 해당 항목을 검토한다.
- [ ] 제조사·정확한 부품번호·문서 개정·페이지/표를 기록한다.
- [ ] 부품 선정 근거가 없으면 수치를 확정하지 않고 TBD로 둔다.

## D. 프로젝트 연결
- [ ] AEL-002의 어느 설계 결정/산출물에 적용되는지 명시한다.
- [ ] 첫 프로토타입 범위와 미래 산업용 확장 범위를 혼동하지 않는다.
- [ ] 교육용 예제 수치를 실제 하드웨어 정격으로 오인하지 않게 표시한다.
- [ ] 실제 보드/SDK/부품에서 확인하지 않은 사항은 미확인으로 둔다.
- [ ] 하드웨어 안전 게이트와 기존 NO STACK / NO POWER 경계를 유지한다.

## E. 학습 평가
- [ ] 직접 풀 수 있는 연습문제가 있다.
- [ ] 정답에 풀이와 단위가 포함된다.
- [ ] 시뮬레이션/실습의 조건과 한계를 명시한다.
- [ ] 장을 완료했다고 판단할 객관적 기준이 있다.

## F. 출처·저작권
- [ ] 핵심 주장에 권위 있는 출처가 있다.
- [ ] 제조사 1차 문서와 교과서/강의 자료를 구분한다.
- [ ] 외부 출처의 긴 문장을 복제하지 않고 독자적으로 설명한다.
- [ ] 링크가 실제 해당 주제를 뒷받침하는지 확인한다.
- [ ] 핵심 주장마다 출처 역할(규격/제조사 1차/전문기관/학술)을 구분한다.
- [ ] 안전·정격·핀맵·절연·보호 시간 등 핵심 주장은 원문 규격 또는 정확한 제조사 1차 문서와 독립적인 전문 자료/구현 근거를 교차 확인한다.
- [ ] 동일 원문을 복제한 여러 웹페이지를 독립 출처 여러 개로 세지 않는다.
- [ ] 정확한 문서 번호·개정·발행일·조항/페이지/표/그림·확인일을 기록한다.
- [ ] 표준의 normative requirement와 informative guide/application note를 구분한다.
- [ ] 문서 간 불일치는 숨기거나 평균하지 않고 적용 조건·개정 차이로 기록한다.
- [ ] 계산은 단위/차원과 독립 재계산으로 검산한다.
- [ ] 출처 전문을 확인하지 못했으면 공개 초록/범위 이상으로 주장하지 않는다.
- [ ] 출처를 확인하지 못한 사실을 출처가 있는 것처럼 쓰지 않는다.

## H. 전류 측정·아날로그 프런트엔드 (Chapter 15 해당 시)
- [ ] 저측 1/2/3션트, 상 직렬 3션트, DC 링크 션트, 절연형 션트/홀 센서의 전류 경로와 관측 가능 구간을 PWM 상태별로 검토했다.
- [ ] 2션트 재구성은 3선식·중성선 경로 부재·동시 표본화 가정을 명시하고, 1션트/DC 링크 재구성은 독립 활성 벡터 표본과 blind window를 검증했다.
- [ ] 션트 부담 전압·삽입 손실·연속 RMS 전력·펄스 에너지·TCR·공차·자기발열·단자 온도·기생 인덕턴스를 검토했다.
- [ ] Kelvin force/sense 분리, sense node 위치, 병렬 션트의 전류 분배·동일 길이 라우팅, 차동 입력 및 RC 대칭성을 검토했다.
- [ ] amplifier 입력 공통 모드·차동 범위·절대최대 정격·CMRR·CMTI·과도 응답·회복·출력 swing·대역폭·슬루율·오프셋/이득 드리프트를 데이터시트 조건으로 구분했다.
- [ ] CMRR의 소신호 dB 환산을 CMTI/대전압 PWM step 회복과 혼동하지 않았고, 출력 정착 허용오차·측정 지점을 명시했다.
- [ ] anti-alias filter의 감쇠·위상/군지연과 ADC S+H acquisition settling·kickback·source impedance·채널 전환 이력을 함께 계산했다.
- [ ] PWM edge·blanking·증폭기 회복·유효 표본 창·ADC aperture/capture timestamp·FOC deadline을 연결하고 중복 지연 계상을 방지했다.
- [ ] offset/gain/polarity/phase calibration과 uncertainty budget의 독립성·상관관계·최악값 가정을 기록했다.
- [ ] fast hardware comparator trip과 ADC/software diagnostic을 분리하고, 공유 센서 경로의 common-cause fault·latch/re-arm·filter delay를 검토했다.
- [ ] exact MCU datasheet/TRM/errata 및 silicon revision 적용성을 확인하거나 TBD로 남겼다.
- [ ] BOOSTXL EVM 문서의 5 mΩ/INA240 20 V/V/1.65 V/12 A OCP 값과 AEL-002 설계값을 구분했다. EVM 약 2 µs transient 설명과 INA240 datasheet 0.5% settling metric을 서로 대체하지 않았다.
- [ ] CS-01~CS-16 고장 주입 계약을 유지하고 host/replay/SIL과 실제 계측·CMTI·열·OCP 시험의 증거 등급을 분리했다.
- [ ] 실제 AEL-002 shunt·amplifier·ADC·PWM·current limit·OCP threshold·보정 상수는 근거 전까지 TBD / NOT MEASURED로 유지하고 NO STACK / NO POWER를 지켰다.

## I. FOC 전류 루프·디지털 제어기 (해당 장에 적용)
- [ ] PMSM d/q 부호·Park convention·극쌍수·전기각속도 규약을 고정했다.
- [ ] decoupling/feed-forward 부호를 plant 식에 대입해 검산했다.
- [ ] continuous PI plant assumptions, pole-zero cancellation 및 gain 단위를 검산했다.
- [ ] Forward Euler/Backward Euler/Tustin의 recurrence와 state indexing을 혼합하지 않았다.
- [ ] 실제 inverter voltage vector limit, DC bus measurement, modulation reserve와 axis priority를 검토했다.
- [ ] anti-windup residual이 feed-forward 포함 applied voltage와 일관되며 reset/freeze semantics가 명시됐다.
- [ ] sensor/AFE/ADC/ZOH/compute/PWM delay를 중복 없이 합산하고 worst-case jitter를 검토했다.
- [ ] idealized delay phase와 실제 loop phase/gain margin을 구분했다.
- [ ] Rs/Ld/Lq/flux/Vdc/speed/delay corner sweep을 정의했다.
- [ ] host/SIL 결과와 target timing/physical evidence의 경계를 구분했다.

## G. 변경 및 CI
- [ ] 기존 장의 수식·기호·단위와 용어 일관성을 확인했다.
- [ ] 변경된 링크와 목차를 확인했다.
- [ ] 기존 CI/테스트 정의를 불필요하게 바꾸지 않았다.
- [ ] 최종 커밋 SHA와 해당 SHA에서 실행된 CI 결과를 기록했다.
- [ ] CI 성공을 물리적 하드웨어 검증 성공으로 표현하지 않았다.

## L. 한국어 우선·영어 병기 품질
- [ ] 제목·요약·본문·학습 목표·절차·경고·시험 결과가 한국어를 기본으로 작성됐다.
- [ ] 전문 용어와 약어는 최초 등장 시 한국어와 영어 원어를 병기했다.
- [ ] 불필요하게 영어로만 남은 설명·표제·표·그림 주석이 없다.
- [ ] 표준·데이터시트·API·코드·레지스터·부품 주문 코드의 공식 식별자는 정확히 보존했다.
- [ ] 영어 원문을 인용한 경우 원문과 한국어 해설을 구분했다.
- [ ] 번역·편집으로 수식, 단위, 부호, 좌표계, 요구사항 ID, 파일 경로 및 테스트 계약을 변경하지 않았다.
- [ ] 한국어화 과정에서 링크·목차·상호 참조·검색 가능성이 유지됐다.

## 승인 기준

모든 필수 항목이 체크되거나, 미확인 사항과 그 이유가 명확하게 기록되어야 한다. 안전·정격·핀맵에 영향을 주는 미확인 사항은 설계 확정의 근거로 사용하지 않는다.


## J. 속도·위치 상위 루프·모션 레퍼런스 (Chapter 17 해당 시)
- [ ] 기계 플랜트의 토크/속도/위치 부호, \(J,B,T_L,T_c\) 단위와 관성 환산을 검토했다.
- [ ] \(K_t\)의 Park scaling 및 peak/RMS/phase-current 정의가 명시됐다.
- [ ] 속도 PI의 characteristic equation, \(K_p/K_i\) 유도 가정, 출력 단위를 검산했다.
- [ ] 위치 P/PI/PID의 필요성과 nested integrator, derivative noise/filter delay trade-off를 검토했다.
- [ ] current/speed/position bandwidth와 task sample rate를 구분하고, loop ratio를 universal rule로 과장하지 않았다.
- [ ] encoder speed estimator quantization, sample age, filtering group delay와 Chapter 09/10 timing을 연결했다.
- [ ] outer-loop torque/speed saturation, feed-forward-inclusive anti-windup residual, reset/hold/mode-transfer semantics를 명시했다.
- [ ] trajectory generator의 velocity/acceleration/jerk/position constraints, short move, reversal, blend, endpoint continuity를 검토했다.
- [ ] torque/current/voltage/back-EMF/thermal/duty constraints를 공통 feasible envelope로 연결했다.
- [ ] kinetic energy와 DC-link capacitor headroom, source sink capability, brake path/thermal duty를 비교했다.
- [ ] local/remote ownership, lease/timeout/sequence, mode transition, disable, fault latch/ack/re-arm semantics를 정의했다.
- [ ] host/SIL, target, HIL, physical evidence의 경계를 분리하고 fault-injection cases를 작성했다.
- [ ] 실제 inertia, friction, torque constant, current/torque envelope, encoder limit, loop rates, regen path와 motion profile을 근거 전까지 TBD로 유지했다.


## K. 모터·부하 파라미터 식별·커미셔닝 (Chapter 18)
- [x] \(R_s,L_d,L_q,\psi_f,K_t,J,B,T_c,T_L\)의 단위·기준 온도·좌표계·전류 규약을 정의했다.
- [x] Y/Δ 저항 환산, winding temperature, saturation/frequency dependence, torque convention을 구분했다.
- [x] Offline/online identification, rank deficiency, persistent excitation, model bias와 estimator validity를 설명했다.
- [x] Inertia/friction/load regression과 양방향·다중 속도/가속도 조건을 설명했다.
- [x] Encoder PPR/CPR, x1/x2/x4, gearbox ratio, direction/index와 quantization을 검토했다.
- [x] Measurement record, Type A/B uncertainty, covariance/propagation과 calibration traceability를 정의했다.
- [x] Evidence-based G0–G7 commissioning gates, hard stops, current→speed→position tuning sequence를 명시했다.
- [x] Parameter schema/version, CRC, atomic commit, dual-slot rollback 및 CRC 한계를 명시했다.
- [x] 완전 풀이 가상 계산과 host/SIL test specification, fault injection을 포함했다.
- [x] Claim-level 다중 출처와 출처별 적용 한계를 기록했다.
- [x] 실제 motor/load/encoder/power/instrument 값은 TBD, NO STACK / NO POWER 유지.
- [x] Host test suite passed on SHA 1c8a2578e828d115d7e5272839602bf19ddc406f (push CI #315 / run 46198843125).
- [x] Exact-candidate push CI #324 / run 46198973783 and PR CI #325 / run 46198976523 both passed on SHA 8df14ca45752044a4929adf8c5c986183811807f.
- [ ] SIL 동역학 모델은 실제 실행/검증 전까지 계획으로만 분류한다.
- [ ] 독립 엔지니어가 식별 수식·측정 불확도·commissioning gate를 검토한다.


## L. 비휘발성 파라미터 저장·복구 (Chapter 19)
- [x] flash record의 byte order, field offset, format/schema version, length, reserved 값과 CRC 범위를 명시했다.
- [x] CRC-32C의 polynomial/init/final XOR와 known-answer vector를 검증했다.
- [x] 두 슬롯이 독립 erase 영역이어야 하며 active slot은 candidate 검증 전 erase하지 않는다.
- [x] commit marker를 마지막에 기록하고 readback/CRC/semantic validation을 수행한다.
- [x] sequence wrap, equal/half-range ambiguity, schema mismatch 정책을 명시했다.
- [x] byte-cut fault injection으로 header/payload/marker 중단을 검증했다.
- [ ] exact MCU flash program granularity, ECC, erase geometry, RWW, watchdog, endurance, errata 확인 (MCU 미선정).
- [ ] linker reservation, bootloader/update overlap, migration/authentication policy의 독립 검토.
- [ ] target build와 physical power-failure test는 현재 NO STACK / NO POWER 경계 때문에 미수행.

## M. Canonical parameter payload and evidence provenance (Chapter 19 follow-up)
- [x] 62-byte layout is explicit little-endian; no C struct padding/ABI serialization.
- [x] Encoder/decoder round-trip and byte-level golden assertions cover every field family.
- [x] valid_mask unknown bits, unset-zero, required nonzero, signed extremes and malformed lengths are tested.
- [x] Rs reference temperature and psi_f/Kt pole-pair dependencies are enforced.
- [x] Unit scales, signed torque direction, absolute-temperature floor and model-specific SPM helper overflow are documented/tested.
- [x] Dual-slot storage callback rejects malformed v1 payloads end-to-end.
- [x] Provenance sidecar binds SHA-256, valid mask and exact scaled values for every valid field.
- [x] DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED and MEASURED require distinct evidence fields; MEASURED requires instrument/calibration/uncertainty.
- [x] Empty template contains no invented motor data; valid_mask=0 and every field UNPOPULATED.
- [ ] Signature/authentication, signer key lifecycle, authorization and anti-rollback policy need a separate threat model.
- [ ] Exact MCU Flash adapter, target build, ECC/erase/program geometry and physical testing remain deferred. NO STACK / NO POWER.

## N. 임베디드 C·메모리·동시성 (Chapter 11 해당 시)
- [ ] 승인된 C standard/dialect, compiler version, ABI, startup, linker script 및 build flags를 정확한 타깃 기준으로 고정했다.
- [ ] integer promotions/usual arithmetic conversions, signedness, implementation-defined/unspecified/undefined behavior를 구분했다.
- [ ] 모든 덧셈·곱셈·누산·shift·나눗셈·index에 입력과 중간 결과의 범위를 증명했다.
- [ ] fixed-point의 총 비트 폭, fractional bits, scale, rounding tie, saturation 위치와 단위를 명시했다.
- [ ] float의 IEEE-754 가정, NaN/Inf/subnormal, fast-math, FPU context 비용을 타깃과 분리해 검토했다.
- [ ] object lifetime, storage duration, alignment, effective type, strict aliasing, endian 및 struct padding을 검토했다.
- [ ] const/volatile/atomic의 보장을 구분하고 volatile을 lock/atomic/cache maintenance 대용으로 쓰지 않았다.
- [ ] atomic width/alignment, lock-free 여부, runtime helper, ISR preemption/deadlock과 generated code를 확인했다.
- [ ] C CPU memory model과 DMA bus/cache coherency를 구분하고 ownership·completion·barrier/cache API를 정의했다.
- [ ] ISR/task/DMA producer-consumer 수, buffer ownership, sequence/timestamp, overrun 및 deadline behavior를 명시했다.
- [ ] stack/heap/sections/startup/linker placement, nested ISR, FPU context와 WCET의 근거를 기록했다.
- [ ] host fake/fixture와 production adapter의 경계를 분리하고 host test 결과를 target/HIL 증거로 과장하지 않았다.
- [ ] 실제 MCU·compiler·ABI·SDK·memory map·atomic 구현이 미확정이면 TBD로 유지했다.



## O. 전력 반도체·게이트 드라이버 (Chapter 14 해당 시)
- [ ] Si MOSFET, e-mode GaN HEMT, IGBT의 도통·역방향 전류·스위칭 특성을 일반 경향과 부품별 보장값으로 구분했다.
- [ ] RDS(on), VCE(sat), Qg/Qgd/Qgs, Ciss/Coss/Crss, Eon/Eoff, Qrr/Qoss, SOA, Zth의 시험 조건·온도·바이어스를 기록했다.
- [ ] 게이트 전압 권장값과 절대최대 정격, threshold, negative bias 허용 범위를 각 부품 데이터시트에서 확인했다.
- [ ] Miller 전류 계산은 전압 의존 유효 Cgd 또는 gate-charge 자료를 사용하고 단일 소신호 Crss를 무조건 상수로 취급하지 않았다.
- [ ] 게이트 구동 전류·저항 계산에서 source/sink 방향, 드라이버 출력 저항, 외부/내부 Rg와 전압 기준을 구분했다.
- [ ] gate loop/power loop, Kelvin source/emitter, 공통 인덕턴스, dv/dt·di/dt, CMTI와 측정 프로브 영향을 검토했다.
- [ ] 데드타임 예산은 경로 지연 기준점·최악/최소 공차·채널 불일치·지터를 정의하고 지연 중복 계상을 방지했다.
- [ ] bootstrap 전하 예산에 Qg, 바이어스 전류×온타임, level-shift/leakage/other charge, 유효 커패시턴스 derating, refresh 조건을 반영했다.
- [ ] UVLO, OCP, DESAT, Miller clamp, soft-off/TLTO의 적용 가능성과 blanking·전파 지연·고장 에너지 trade-off를 소자별로 구분했다.
- [ ] 도통·스위칭·게이트 구동·다이오드/역방향 도통·Coss/recovery·열 손실의 포함/제외 범위를 명시했다.
- [ ] DPT·게이트 파형·전력단 고장 주입 등 물리 시험은 별도 승인·위험성 평가 없이는 수행하지 않으며 NO STACK / NO POWER를 유지했다.
- [ ] AEL-002 부품 코드·게이트 전압·Rg·deadtime·보호 임계값·열 경로·실측값을 추정하지 않고 TBD / NOT MEASURED로 유지했다.
- [ ] 공식 제조사 문서의 제목·개정판·링크·적용 소자 범위와 IEC 공개 범위/규범 본문 검토 여부를 구분했다.



## P. 임베디드 통신·진단 서비스 (Chapter 12 해당 시)

- [ ] UART baud와 bit/s를 구분하고, 8-N-1 start/data/parity/stop bit 수와 payload throughput을 계산했다.
- [ ] UART byte stream과 application framing을 구분하고, overrun/framing/parity error 후 bounded resynchronization을 정의했다.
- [ ] RS-485 2-wire half-duplex와 4-wire full-duplex의 배선·driver 충돌 차이를 구분하고, DE/RE polarity를 정확한 transceiver datasheet로 확인하며 FIFO empty가 아닌 UART transmission-complete(TC) 이후 DE를 해제한다.
- [ ] RS-485 termination은 cable impedance·node loading·stub·receiver fail-safe·bias noise margin·저항/전원 공차를 함께 계산하고, 외부 bias network의 중복 병렬 부하를 검토했다.
- [ ] CAN/CAN FD physical layer의 CAN_H/CAN_L, transceiver common-mode, cable topology, stub와 물리적 양 끝 termination을 검토했다.
- [ ] CAN termination을 RS-485 fail-safe bias와 혼동하지 않고, 내장 termination/terminated cable의 중복을 방지한다.
- [ ] Classical CAN 8-byte와 11/29-bit identifier, CAN FD 64-byte와 BRS/nominal-data phase, CAN XL 범위를 구분했다.
- [ ] Arbitration은 dominant/recessive bit와 base/extended frame 형식의 arbitration field 전체를 고려했다.
- [ ] CAN bit timing에서 time quantum, prescaler, sample point, SJW, propagation delay, oscillator tolerance와 CAN FD TDC를 검토하고 레지스터 인코딩의 N−1/0-based 차이를 확인했다.
- [ ] 평균 bus load와 worst-case response time을 구분하고 arbitration, burst, stuffing, retry, error frame, priority blocking을 포함한다.
- [ ] TEC/REC threshold와 error-active/error-passive/bus-off 상태를 구분하고 controller별 counter update/recovery 규칙을 확인했다.
- [ ] Bus-off 복구는 bounded retry, fault record, peer/session/heartbeat 재검증을 포함하며 복구 뒤 DISARMED를 유지한다.
- [ ] Framing, escaping, payload length의 의미, endian, signedness, version, reserved flags, CRC coverage/parameter/wire order를 명시했다.
- [ ] CRC는 우발적 오류 검출이지 sender authentication이 아님을 설명하고 threat model에 따라 MAC/signature/key lifecycle/replay 방지를 별도 설계했다.
- [ ] Sequence wrap은 half-range 모호성을 reject하고 C integer promotion/unsigned wrap 의미를 명시했다.
- [ ] Sender/receiver timestamp clock domain을 구분하고, sync 없는 one-way latency 계산을 금지하며 local monotonic arrival time으로 freshness를 판단한다.
- [ ] Message class별 timeout 경계와 stale action을 정의하고 통신 복구 뒤 이전 setpoint를 자동 재생하지 않는다.
- [ ] Received/validated/accepted/applied/rejected ACK를 구분하며 CAN ACK를 application completion으로 취급하지 않는다.
- [ ] Command/telemetry/diagnostic/parameter/update 서비스를 분리하고 DMA buffer ownership 및 FOC deadline을 보호한다.
- [ ] Arm, fault clear, PWM enable의 권한 경계를 확인하고 통신만으로 FAULT_LATCH를 해제할 수 없게 한다.
- [ ] COM-01~COM-26 fault injection ID와 호스트/SIL 시험 절차·합격 기준을 유지한다.
- [ ] 제조사·ISO/CiA 공식 문서의 정확한 제목·개정·링크·적용 범위를 확인하고, MCU/transceiver/network 실측 미확인 항목은 TBD / NOT MEASURED로 유지한다.
- [ ] 실제 UART/CAN 신호, EMC, 절연, HIL 및 모터 시험을 수행했다고 주장하지 않고 NO STACK / NO POWER를 유지한다.


## Q. MCU 실시간 타이밍·스케줄링 (Chapter 10 해당 시)
- [ ] SYSCLK와 각 peripheral clock domain을 분리하고, oscillator·PLL·divider·clock failure 경로를 정확한 MCU TRM/datasheet로 확인했다.
- [ ] prescaler encoding(P 또는 P−1), inclusive/exclusive counter endpoint, up/down count, overflow/wrap 횟수와 capture delta를 계산했다.
- [ ] input capture timestamp와 ISR entry timestamp를 구분하고, compare shadow/active register 및 load event를 확인했다.
- [ ] QEP x1/x2/x4 decode, PPR/CPR/counts-per-rev 정의, index reset policy, eCAP timestamp 및 최대 edge rate를 확인했다.
- [ ] 비동기 입력 synchronizer·A/B 채널 지연 일치·digital qualification/filter의 glitch reject와 정상 pulse 지연을 함께 검토했다.
- [ ] C28x/ePIE와 Cortex-M NVIC의 interrupt priority/nesting semantics를 혼동하지 않고 peripheral flag·PIEACK·CPU mask/IFR/IER의 순서를 exact TRM/errata로 확인했다.
- [ ] ISR latency/jitter의 측정 기준, critical-section blocking, higher-priority interference, memory/bus wait와 WCET 상한을 구분했다.
- [ ] volatile과 atomicity를 혼동하지 않고 sequence counter/double-buffer의 memory ordering·single-writer·bounded retry·ownership을 검토했다.
- [ ] DMA request route·priority/arbitration·pipeline/overrun·buffer reuse·cache/coherency·in-flight reset을 검토했다.
- [ ] PWM event→ADC SOC→acquisition aperture→result latch/EOC→DMA/ISR→PWM shadow write→active load의 시각을 구분했다.
- [ ] ADC acquisition settling의 source impedance·S+H model·channel switching·late interrupt·SOC arbitration을 확인하고 0.5-LSB 근사식을 exact device minimum과 혼동하지 않았다.
- [ ] sensor measurement timestamp와 ADC effective aperture timestamp의 clock domain·offset·drift·sample age를 정합하고 Park angle prediction을 검증했다.
- [ ] CPU utilization과 deadline guarantee를 구분하고 release jitter·blocking·response-time recurrence·overrun policy를 검토했다.
- [ ] watchdog feed가 필수 task progress를 확인하고, independent hardware trip과 CPU ISR/fault logging/re-arm을 분리했다.
- [ ] F28003x Rev. E silicon revision 0 errata의 ADC INTxCONT/fractional ADCCLK/stale DMA, PIE nested interrupt, FID/DIVF64, ePWM blanking/trip, eQEP index advisory 적용성을 exact silicon revision으로 확인했다.
- [ ] F28003x candidate datasheet/TRM/DriverLib/ePWM guide의 part/revision/SDK scope를 구분하고 다른 MCU family의 peripheral semantics를 복사하지 않았다.
- [ ] TIM-01~TIM-09 및 RT-01~RT-12 식별자를 유지하고 host/SIL/계측 evidence와 아직 수행하지 않은 물리 시험을 구분했다.
- [ ] AEL-002의 exact MCU·silicon revision·clock·pin mux·QEP/eCAP/ePWM/ADC route·DMA·interrupt priority·PWM/ADC frequency·WCET·watchdog 값은 근거 전까지 TBD / NOT MEASURED로 유지하고 NO STACK / NO POWER를 지켰다.


## R. BOOSTXL-3PHGANINV / SENS007 인터페이스·전원 점퍼 문서 감사
- [ ] SPRUJ26A Rev. A §3.2.12/Table 3-1/Figure 3-14와 MotorControl SDK 5.02 release notes의 F280039C + BOOSTXL pairing 근거를 확인했다.
- [ ] SDK 6.00.00.00 최신 feature list에서 Universal Motor Control SysConfig Lab의 named device list와 F280039C의 부재를 기록하되, 이 사실을 제거·비호환 증거로 과장하지 않았다.
- [ ] TI BOOSTXL user guide SLUUBP1A, SENS007 Rev. A schematic SLURAY0A, assembly SLURAY2/PCB SLURAY3, LaunchPad SPRR444A Rev. A를 board revision과 sheet/page별로 대조했다.
- [ ] EVM J1/J3 analog/power/ground와 J2/J4 six-PWM pin crosswalk를 LaunchPad Site-1 J1/J3/J4/J2와 일치시켰고, connector designator 충돌을 board-qualified name으로 표기했다.
- [ ] SENS007 J2/J4-11 nEn_uC → LaunchPad Site-1 J4/J2-11 = GPIO23, GPIO22=pin12, J2/J4-19 DIR=GPIO5_BP, pin33 OT=GPIO48을 구분했다.
- [ ] nEnable은 내부 U12 output→U4 OE이며 connector pin이 아님을 명시했다. U4 package pin 22와 header pin 22를 혼동하지 않았다.
- [ ] U16 SN74LVC1G332는 3-input positive OR, U12 SN74LVC1G32는 2-input positive OR, U4 SN74AVC8T245는 DIR/OE-controlled bus transceiver임을 정확한 datasheet로 확인했다.
- [ ] R79 0-Ω OCP path는 제거·우회하지 않고, comparator/OR/U12/U4 경로를 combinational inhibit로 구분했다. OCP latch·MCU status·fault recovery가 검증되었다고 주장하지 않았다.
- [ ] TMP302BQDRLRQ1에 정확한 TMP302-Q1 SLOS889C datasheet를 사용하고 OUT active-low/open-drain, 5°C/10°C hysteresis와 actual resistor population/TMP threshold 미확인을 분리했다.
- [ ] EVM J5 schematic feed, guide J6 label, LaunchPad JP1/JP2A/JP2B/JP4–JP7/J101의 기능을 구분하고 actual shunt population을 추정하지 않았다.
- [ ] EVM 3.5-A SDK table, product-page 7-A RMS rating, guide 12-A OCP/1-A hysteresis를 조건이 다른 vendor claims로 구분했다. OCP threshold를 continuous rating으로 사용하지 않았다.
- [ ] USB/XDS110/MCU GND, PGND, signal GND, instrument earth, regenerative sink, supply limits와 pin-1 orientation의 physical inspection hold를 유지했다.
- [ ] Actual board revision, pin-1, jumper population, continuity, GPIO23 firmware ownership, OCP/OT dynamic behavior, current/thermal ratings는 NOT INSPECTED / NOT MEASURED로 유지했다.
- [ ] No physical stacking, power, motor, HIL, continuity or protection test was performed. NO STACK / NO POWER remains active.


## S. PMSM FOC 전류 루프·샘플 관측·PWM 비이상성 (Chapter 16 해당 시)
- [ ] PMSM d/q 전압식, Chapter 08 Park 부호/정규화, \(\omega_e=p\omega_m\), pole-pair 정의를 대입 검산했다.
- [ ] PI가 parallel form인지 normalized form인지 확인하고, Forward Euler/Backward Euler/Tustin의 상태·인덱스·초기화·포화 갱신식을 서로 섞지 않았다.
- [ ] AFE/센서 필터의 주파수 의존 위상을 전달함수 또는 교차 주파수 군지연으로 모델링하고, 대역폭 역수·정착 시간·겹치는 DMA/CPU 구간을 순수 지연에 중복 합산하지 않았다.
- [ ] 크기 최적법(magnitude optimum) 초기 이득의 순수 지연/극점 상쇄 가정, ZOH의 \(e^{-j\omega T_s/2}\mathrm{sinc}(\omega T_s/2)\), PWM shadow-load 및 sample-to-actuation 지연을 중복 합산하지 않았다.
- [ ] discrete open-loop 주파수 응답으로 PM/GM·민감도·폐루프 응답을 검토하고, 5–10× cascade bandwidth 분리는 초기 휴리스틱으로만 취급했다.
- [ ] vector saturation, axis priority, Vdc reserve, modulation/minimum-pulse clipping 및 실제 적용 전압 추정값을 anti-windup residual에 반영했다.
- [ ] deadtime/device propagation/device drop/minimum-pulse voltage error의 크기·부호·current polarity·zero-current hysteresis를 검토하고 기존 PWM library compensation과 중복되지 않게 했다.
- [ ] current reference의 dq vector/phase peak/RMS, sensor/ADC range, motor continuous/peak/thermal derating, voltage feasibility 및 slew limit를 별도 감독 계층에서 정의했다.
- [ ] 3-inline/2-shunt/single-DC-link 토폴로지별 current observability, measurement matrix rank, active-vector window, amplifier settling, ADC aperture, sample skew 및 reconstruction assumption을 구분했다.
- [ ] ADC validity에는 timestamp/age, saturation, overrun, channel coherence, DMA buffer ownership, PWM sector/sample window와 calibration status가 포함된다. Invalid data를 0 A 또는 stale value로 정상 피드백 처리하지 않는다.
- [ ] BOOSTXL의 3 INA240 inline channels와 실제 F280039C ADC SOC/DMA/ISR mapping을 구분하고, 후자는 target evidence 전까지 TBD로 유지했다.
- [ ] SENS007 comparator→U16→U12→U4 OE path를 combinational PWM-buffer inhibit로 기술하고 MCU-visible latch, direct driver shutdown, TZ route 또는 STO라고 과장하지 않았다.
- [ ] Hardware comparator/inhibit, MCU CBC/OST, software FAULT_LATCH, thermal OT and supervised explicit re-arm are separate safety layers; comparator deassert does not authorize automatic restart.
- [ ] FOC-IL-001~012 및 FI16-01~25의 ID·기대 증거를 유지하고, host/SIL/model evidence와 physical protection evidence를 구분했다.
- [ ] Motor parameters, phase/dq current limits, bus range, PWM/ADC timing, deadtime, voltage compensation, bandwidth and PM/GM remain TBD / NOT MEASURED until source/target evidence exists.
- [ ] No target build, physical current measurement, OCP/OT injection, board stacking, power-up, motor test or HIL is claimed; **NO STACK / NO POWER** remains active.


## AEL-002 산업용 입력 요구 계약
- [ ] 제품 입력 요구사항에 3상 380 VAC와 단상 220 VAC가 모두 명시되어 있다.
- [ ] 24–48 VDC BOOSTXL은 저전압 제어 알고리즘 평가 경로로만 분류되고 제품 입력 사양으로 오인되지 않는다.
- [ ] 단상/3상 정류 후 DC 링크, ripple, input current, derating, inrush/precharge, regen, discharge, isolation/clearance, PE, EMC 및 thermal 검토가 분리되어 있다.
- [ ] 단일 SKU dual-input 여부와 입력별 power module/SKU 여부를 근거 없이 확정하지 않는다.
- [ ] 이상 정류 피크 계산을 DC-link rating이나 safety spacing으로 사용하지 않는다.
- [ ] 220/380 VAC의 위험을 반영하고 NO STACK / NO POWER를 유지한다.
- [ ] GitHub 문서 수식은 렌더링 가능한 math delimiter를 쓰고 핵심 결과에 평문 풀이를 병기한다.


## GitHub 가독성·학습 연결 체크

- [ ] GitHub 모바일 화면에서 핵심 설명이 읽히며 과도한 가로 스크롤이 없다.
- [ ] 한국어 설명을 기본으로 하고 전문 용어·약어를 처음에 정의했다.
- [ ] 주요 이론/법칙/수학 도구/부품 특성마다 왜 배워야 하는지 설명했다.
- [ ] 실제 회로·펌웨어·부품 선정·검증 중 어디에 쓰는지 연결했다.
- [ ] 핵심 수식은 일반 텍스트/Unicode로 읽을 수 있고 한국어 독음·기호·단위·조건을 포함한다.
- [ ] 원문 수식과 변환본의 부호·첨자·차수·단위·가정을 대조했다.
- [ ] 변환 파일을 GitHub에서 재조회하고 잔존 LaTeX와 링크를 검사했다.
- [ ] 회귀 테스트의 추가 여부와 실제 실행 결과를 분리 기록했다.


## T. Engineering Academy Chapter 03 — RC/RL 과도응답
- [x] 원문 1~13절의 주요 개념, 유도, 계산 예제, 데이터시트 항목, AEL-002 연결, 실습, 문제와 답을 대조했다.
- [x] RC 충전/방전의 초기조건·전류 방향·KVL 부호와 RL 상승/감쇠의 수동 부호 규약을 확인했다.
- [x] Q=C×V_C, i_C=C×dV_C/dt, E_C, v_L=L×di_L/dt, E_L, τ_RC=RC, τ_RL=L/R 및 모터 R-L-역기전력 식의 차원과 의미를 검토했다.
- [x] 19개 핵심 수식에 Unicode 표기·독음·기호·단위·적용 조건·의미 검토·학습 이유·AEL-002 적용을 기록했다.
- [x] 커패시터 ESR/누설/DC bias, 인덕터 Isat/RMS/DCR/core loss, 저항 펄스·열 조건을 구분했다.
- [x] OpenStax University Physics Vol. 2 §10.5 및 §14.4와 핵심 RC/RL 응답을 교차 대조했다.
- [x] GitHub 재조회에서 잔존 역슬래시/LaTeX 0개를 확인했다.
- [x] GitHub Actions Push CI run #1102, exact SHA `fff23401f2e904facbc44992a2f49ebc9b493854`: unittest 70개 실행/통과, Chapter 03 신규 검사 4개 모두 `ok`. scaffold + KiCad jobs success. KiCad: schematic↔PCB 43/43 net assignment match, ERC 0/0, DRC 0 geometry violations / 37 expected unrouted pads / 0 footprint errors. PR-triggered CI was not observed.
- [x] AEL-002 실물 연결·전원 인가·모터 구동을 지시하지 않고 NO STACK / NO POWER를 유지했다.


## U. Engineering Academy Chapter 04 — AC 회로·삼상 전력 및 AEL-002 제품 경계
- [x] 주기·주파수·각주파수·위상과 ABC 상순서의 부호/기준을 정의했다.
- [x] RMS 정의와 순수 사인파의 1/√2 관계를 유도하고, 비정현파에 단순 사인파 계수를 적용하지 않는다.
- [x] 페이저는 단일 주파수 정현파 정상상태라는 적용 조건을 명시했다.
- [x] R/L/C 임피던스의 부호와 전류 선행/지상 관계, 직렬 RLC 공진 조건을 검산했다.
- [x] Y/Δ 관계는 벡터 차에서 유도하고 평형 조건을 명시했다.
- [x] 단상·평형 삼상 P/Q/S 및 DPF/진역률의 가정과 단위를 구분했다.
- [x] 전류 THD와 고조파 차수/RMS 정의, 전압 왜곡이 있을 때 근사식의 한계를 명시했다.
- [x] LS메카피온 iX7 series를 AEL-002 제품 참조로 사용하고, 단상 220 VAC와 삼상 380 VAC를 별도 입력 변형으로 추적했다.
- [x] iX700M/iX7M/iX7NH의 공개 전압 범위를 모델별로 구분하고, 공개 목록만으로 상수/단상 지원 여부를 단정하지 않았다.
- [x] BOOSTXL 24~48 VDC 평가 범위를 AEL-002 제품 입력 정격과 혼동하지 않았다.
- [x] 정확한 SKU, 입력 결선, 정격, DC 링크, 보호·회생·열 조건을 공식 모델 매뉴얼 확인 전까지 TBD로 유지했다.
- [x] 실습은 계산/시뮬레이션 범위이며 상용전원 배선·측정·전원 인가를 지시하지 않는다. **NO STACK / NO POWER** 유지.

- [x] 표시 수식 81개와 인라인 수식 107개를 평문/Unicode로 바꾸고 GitHub 재조회에서 LaTeX 잔존 0개를 확인했다.
- [x] 21개 핵심 수식 카드마다 한국어 독음, 기호·단위, 적용 조건, 의미/차원 검토, 학습 이유, AEL-002 적용을 기록했다.
- [x] 예제·연습문제의 주요 수치를 독립 재계산하고 반올림 오차를 반영했다.
- [x] exact-head Push CI #1112에서 기존 iX7 입력 경계 회귀 테스트를 포함한 71개 테스트와 KiCad 검증 작업이 통과했다. 이 실행은 이후 추가한 04장 전체 수식 변환/4개 신규 회귀 테스트 이전 SHA이므로 해당 신규 테스트를 검증한 것으로 계산하지 않는다.
- [x] Chapter 04 수식 변환 후 GitHub 재조회에서 역슬래시/LaTeX 0개, 표시 수식 81개, 핵심 수식 읽기 카드 21개를 확인했다.
- [x] 변환·수치 검산·iX7 불확실성에 관한 신규 회귀 테스트 4개를 추가했다.
- [x] **현재 변환본의 정확한 HEAD CI에서 Chapter 04 신규 회귀 테스트 4개를 실제 실행·통과 확인했다.** Push CI #1129, exact SHA `32cb9778a6472fcd97c8b0a8196586ed8fa0c8e2`; 전체 75 tests OK, Chapter 04 전용 5개 모두 ok.
- [ ] iX700M/iX7M/iX7NH 공식 매뉴얼 PDF 본문에서 정확한 SKU별 입력 상수·결선·정격을 표/페이지 단위로 검토했다. (제조사 다운로드 엔드포인트 접근 오류로 미완료; TBD 유지.)


## V. Engineering Academy Chapter 05 — 자기장·전자기 유도·모터 기초

- [x] H [A/m], B [T], Φ [Wb], μ [H/m]를 구분하고 자속 각도 θ를 면 법선 기준으로 정의했다.
- [x] 비균일 자속 적분, 자기저항 근사, 긴 직선 도선 및 솔레노이드 식의 기하·재료 가정을 기록했다.
- [x] 앙페르 법칙의 정자기/준정적 조건과 변위전류가 중요한 경우의 앙페르-맥스웰 확장을 구분했다.
- [x] μ₀의 CODATA 2022 권고값과 4π×10^(-7) H/m 공학 근사를 구분했다.
- [x] 패러데이 법칙, 자속쇄교수, 렌츠 법칙의 음수 부호 및 Wb/s=V 단위를 교차 확인했다.
- [x] 전체 로렌츠 힘 F=q(E+v×B)와 자기력 성분 F=q(v×B), 운동 기전력 BLv의 직각 조건을 구분했다.
- [x] 도체 힘·전류 루프 토크의 벡터 방향, 각도 정의 및 단위를 확인했다.
- [x] 역기전력·DC 모터 방정식, Ke/Kt 정의 조건, 기계각·전기각·극쌍수·전기 주파수·슬립을 검토했다.
- [x] 이상적인 삼상 회전 자계의 시간/공간 120° 및 정현파·평형 가정을 명시했다.
- [x] PMSM 토크식을 진폭 불변 Clarke/Park, 상전류 첨두값, d/q 부호 관례와 함께 기록하고 imperix TN111과 대조했다.
- [x] 모터 종류 비교에서 PMSM/BLDC 용어가 제조사·역기전력 파형·제어 방식에 따라 겹칠 수 있음을 명시했다.
- [x] AEL-002 iX7 series, 단상 220 VAC / 삼상 380 VAC 별도 입력 변형, 단일 SKU 미가정, BOOSTXL 저전압 평가 경로 분리를 반영했다.
- [x] 표시 수식 47개와 인라인 수식 38개를 일반 텍스트/Unicode로 변환하고 LaTeX 잔존 0개를 확인했다.
- [x] 20개 핵심 수식 카드에 한국어 읽기, 기호·단위, 조건, 의미/차원 검산, 학습 이유 및 AEL-002 적용을 기록했다.
- [x] iX7 제품 경계·전체 로렌츠 힘·μ₀ 상수 지위를 확인하는 Chapter 05 회귀 테스트를 추가했다.
- [ ] Chapter 05 변경을 포함한 최신 exact-head Push CI에서 신규 회귀 테스트와 전체 CI가 통과했다. (커밋 후 검증 필요.)
- [ ] 정확한 모터 SKU의 Ke/Kt·Ld/Lq·전류·토크·속도·엔코더·열 조건을 공식 데이터시트 표/페이지 단위로 검토했다. (모터 미선정; TBD.)
- [ ] 독립 기술 리뷰와 물리적 모터/드라이브 시험을 수행했다. (현재 NO STACK / NO POWER로 금지; 수행 주장 금지.)

- [x] 동기 회전자/회전 자계의 전기 주파수 f_e=p·n/60과 유도전동기 회전자 전류의 슬립 주파수 f_r=s·f_s를 구분하고, 계산 예제(3% slip, 60 Hz → 1.8 Hz)를 검산했다.

- [x] AEL-002의 프로젝트 정의 24–48 VDC 평가 후보 범위와 BOOSTXL-3PHGANINV EVM 제조사 입력 범위 12–60 VDC(공칭 48 V, SLUUBP1A Rev. A)를 구분했다. 어느 값도 실물 전원 인가 승인을 뜻하지 않는다.


## Chapter 06 — 모터 전기·기계·열 모델 검토 항목

- [ ] DC 전기자 등가식과 PMSM d/q축 전압·자속·토크식을 서로 다른 모델로 구분한다.
- [ ] 진폭 불변 변환, 상전류 첨두값, d/q축 부호 및 극쌍수 정의를 본문과 코드에서 일치시킨다.
- [ ] Ke/Kt의 상/선간, RMS/peak, 기계/전기 속도, 상별/전체 토크 계수 정의를 확인한다.
- [ ] PMSM 토크식의 영구자석 토크와 릴럭턴스 토크를 각각 검산한다.
- [ ] 기어비 제곱 관성 반사, 효율 방향, 볼스크루 선형 질량 환산의 가정을 기록한다.
- [ ] RMS 전류와 3상 동손 계산에서 상전류·상 저항·결선 관계를 확인한다.
- [ ] 단일 노드 열 모델을 교육용 근사로 한정하고, 권선 핫스팟·자석·베어링·냉각의 다중 노드 차이를 명시한다.
- [ ] 연속/피크 정격의 시간·주기·장착·냉각·주변 온도 조건을 확인한다.
- [ ] 모든 예제를 독립 재계산하고 단위·차원·반올림을 검증한다.
- [ ] AEL-002 iX7 series, 단상 220 VAC / 삼상 380 VAC 별도 입력 변형을 유지하고 BOOSTXL 저전압 평가를 제품 AC 입력과 혼동하지 않는다.
- [ ] 정확한 모터 SKU·데이터시트가 없으면 모터 상수와 정격을 TBD로 유지한다.
- [ ] NO STACK / NO POWER 및 실제 검증 미수행 경계를 유지한다.


## Chapter 07 — DC 링크·2레벨 삼상 인버터 검토 항목

- [ ] 단상 220 VAC와 삼상 380 VAC를 별도 입력 변형으로 다루고, 한 SKU의 공통 지원을 가정하지 않는다.
- [ ] 220 VAC 단상과 380 VAC 삼상 선간의 √2 피크, 6펄스 1.35×V_LL 연속전류 평균 근사를 구분한다.
- [ ] 단상 전파 2f 및 삼상 6펄스 6f 리플 주파수와 실제 충전 도통각을 구분한다.
- [ ] 다이오드 브리지·PFC·DC 초크·AFE의 입력전류, 고조파, 역률, 회생 가능성을 구분한다.
- [ ] 커패시터 전하·전류·에너지·전력 균형식과 C 추정식의 차원 및 부호를 검산한다.
- [ ] TIDUAR7A 단상 방전구간 예제와 삼상 6펄스 단순 hold-up 상한을 각각 독립 재계산하고 가정을 명시한다.
- [ ] DC 링크의 C, ESR/ESL, RMS ripple current, 핫스팟, 수명, 전압/서지 및 병렬·직렬 분담을 별도로 검토한다.
- [ ] SLVAFT0의 저전압 EVM 실험 보정계수를 고전압 AC/DC 링크에 무비판적으로 적용하지 않는다.
- [ ] 2레벨 VSI 8개 상태, pole/phase/line voltage와 floating-neutral 가정을 구분한다.
- [ ] SPWM/SVPWM 변조지수 정규화와 선형 기본파 전압 한계를 같은 기준으로 비교한다.
- [ ] SVPWM dwell time의 T₁+T₂+T₀=T_s와 T₀≥0을 확인한다.
- [ ] deadtime의 소자·드라이버 지연·전류방향·전압오차를 검토하고 임의의 ns 값을 추천하지 않는다.
- [ ] MOSFET/IGBT 도통·스위칭·게이트·다이오드 손실과 접합온도 조건을 분리한다.
- [ ] 프리차지 초기전류·RC 시간·펄스 에너지, 방전시간·초기전력·잔류전압 감시를 검토한다.
- [ ] 회생 운동에너지·DC 링크 headroom·양방향 전원/AFE·브레이크 초퍼/저항의 펄스 및 평균 열부하를 비교한다.
- [ ] TI DRV8302 8–60 V 한계를 명시하고 iX7 고전압 버스 부품 후보로 오인하지 않는다.
- [ ] 모든 핵심 수식에 한국어 독음·기호·단위·조건·차원 검산·AEL-002 적용을 포함한다.
- [ ] Chapter 07 회귀 테스트와 기존 전체 테스트를 삭제/약화 없이 실행하고 exact-head Push/PR CI를 각각 확인한다.
- [ ] iX7 제품 입력 요구, BOOSTXL 저전압 평가 경계, TBD 정격 및 **NO STACK / NO POWER**를 유지한다.

- [ ] 31개 핵심 수식 읽기 카드와 Chapter 07 유도 노트가 서로 일치하고, 6펄스 평균식의 60° 적분·조건·단위가 검산됐다.

- [ ] 삼상 6펄스 커패시터 입력 포락선 모델의 2 µs 시간 간격·정전력 부하·즉시 충전 가정을 재현하고, 157 µF / 5% ripple 수치를 독립 확인한다.
- [ ] 237 µF 무재충전 60° hold-up 상한과 157 µF ideal-envelope 모델의 가정 차이를 구분하고, 어느 값도 제품 부품 선정값으로 사용하지 않는다.
- [ ] 유한 소스 DC측 등가 R-L 모델의 2 µs 적분·기준 결과·소스 R/L 및 다이오드 강하 민감도를 회귀 테스트로 확인한다.
- [ ] 위상별 6다이오드 commutation overlap/reverse-recovery와 PWM 대역 커패시터 RMS/ESR/핫스팟/수명 모델은 별도 미검증 항목으로 남긴다.


### Chapter 07 — finite-source rectifier model review
- [ ] DC-side equivalent model uses R_eq=2R_s and L_eq=2L_s, two series diode drops, ideal six-pulse envelope and a constant-power load; verify the stated scope against a phase-resolved six-diode model.
- [ ] Reproduce the 380 V line-line / 50 Hz / 1 kW / 220 µF / R_s=0.20 Ω / L_s=0.50 mH / V_F=1.0 V example at 2 µs timestep and compare Vmax/Vmin, rectifier peak/RMS and capacitor RMS.
- [ ] Independently check diode RMS and phase RMS symmetry factors and explicitly mark diode peak as unvalidated without commutation overlap/reverse-recovery model.
- [ ] Verify source R/L and diode-drop sensitivity cases; do not treat illustrative R_s/L_s as measured iX7 input impedance.
- [ ] Verify ESR loss with assumed ESR, then state why frequency-dependent ESR, PWM ripple, hot spot, lifetime and thermal impedance require manufacturer data.
- [x] Compare the continuous-current 6-pulse overlap voltage-drop approximation with the capacitor-input pulsed-current case; do not use it to claim actual overlap angle.
- [x] DC 초크 연속전류 조건의 phase-resolved six-diode/source R-L/commutation overlap 모델과 삼각형 Q_rr 민감도 회귀를 추가하고 분석식과 대조했다.
- [ ] capacitor-input 펄스 정류기의 phase-resolved six-diode/source R-L/DC-link-capacitor 결합 모델과 실제 diode Q_rr 파형은 별도 구현·검증한다.

- [x] 연속 DC 전류 6펄스 브리지의 overlap 각도 μ와 평균전압 감소식을 적용 조건과 함께 검산하고, capacitor-input 펄스 전류와 혼동하지 않는다.

- [x] 커패시터 복합 주파수 리플을 P_ESR=Σ(I_k,rms²×ESR(f_k,T))로 분리하고, 제조사 시리즈별 K_f 보정과 코어 온도·수명 한계를 기호식으로 정리했다.
- [x] Nichicon/Chemi-Con의 주파수 보정·온도 상승·수명 식은 제조사/제품 시리즈의 적용 조건을 보존하고 다른 제품에 일반화하지 않는다.


- [ ] 정확한 capacitor series가 정해지면 해당 datasheet의 ESR(f,T), K_f, rated ripple, core/can thermal limits, life curve를 사용해 정량 검토를 완료한다.



### Chapter 07 — capacitor-input six-diode phase-current model

- [x] Keep legacy line-pair/one-group-at-a-time hybrid labelled as a bounded approximation.
- [x] Add three phase-current states with i_a+i_b+i_c=0 and expose six upper/lower diode branch currents individually.
- [x] Solve floating source neutral and integrate DC-link capacitor energy with phase currents.
- [x] Allow upper/lower diode-group active sets to change in the same time step.
- [x] Keep Q_rr as a decoupled triangular stress-only envelope; no bus/source/thermal feedback.
- [x] Add a separate RK4 integrator for the same RHS; label it as integration-method cross-check, not independent circuit validation.
- [x] Add a separate active-set MNA reference with six diode conduction states and algebraic floating-node KCL; compare aligned dynamic waveforms.
- [x] Three-level timestep refinement at 0.50 / 0.25 / 0.125 µs; coarse-to-fine key metrics <10%, medium-to-fine <6%. The 1.0 µs trial failed ripple convergence (17.68%) and is rejected.
- [ ] Reproduce a published/PLECS finite-R/L capacitor-input waveform using matching load/source/diode assumptions; Lian's equivalent-resistor load is not a direct match to constant-power results.
- [ ] Extend to longer periodic steady state beyond the tested one/two-cycle windows.
- [x] Verify six diode branch-current complementarity and sum(upper)=sum(lower), with no same-phase upper/lower simultaneous current, at every returned waveform sample.
- [ ] Validate current-zero event timing and transition-counter hysteresis sensitivity against an external waveform.
- [x] Exact code/test SHA faadc7bf56a89706b4a635e0dcc28613d6c105e8 Push CI run 46606322278 completed successfully (105 tests; KiCad success).
- [ ] Exact-SHA PR-triggered CI was not found; PR CI remains unverified.
- [x] Re-fetch code/test files and all 11 documentation files; inspect the complete 11-file documentation compare diff.
- [x] Documentation closeout SHA 45ce6bb76e2068f575eb1a479472d164644e030f Push CI run 46606987428 completed successfully (105 tests; KiCad success).
- [ ] Keep exact diode/capacitor series symbolic until selected-part datasheets exist.
- [x] Keep iX7 220 VAC single-phase / 380 VAC three-phase variants separate; AEL-002 24–48 VDC candidate separate from BOOSTXL 12–60 VDC EVM.
- [x] NO STACK / NO POWER.

- [ ] Exact-SHA PR-triggered CI for the final documentation HEAD; Push CI is not a substitute.

### 2026-12-01 — Lian 2008 equivalent-resistive-load benchmark

- [ ] Add a separate one-sixth-period DCM model with Lian et al. 2008's equivalent resistive DC load; do not change the existing constant-power case.
- [ ] Reproduce Table I γ, η and v_dc(γ) within explicit numerical tolerances.
- [ ] Compare 0.50 / 0.25 / 0.125 µs event-time convergence and verify the current-zero turn-off event.
- [ ] Iterate the one-sixth-period map from a transient initial bus voltage to a periodic fixed point and compare with the direct periodic solution.
- [ ] Report Vdc, rectifier-current and capacitor-current steady-state waveform summaries; do not claim pointwise Figure 9–11/harmonic agreement without digitized source data.
- [ ] Test that diagnostic transition hysteresis changes counter sensitivity but does not alter physical branch-current waveforms or interpolated zero-crossing times.
- [ ] Preserve the independent active-set MNA reference, six branch currents under three-phase KCL, and the 0.50 / 0.25 / 0.125 µs constant-power convergence regression.
- [ ] Re-fetch all changed files, inspect complete diff, and verify exact-head Push CI and PR CI separately.
- [ ] Preserve iX7 220 VAC single-phase / 380 VAC three-phase variants, AEL-002 24–48 VDC evaluation candidate vs BOOSTXL 12–60 VDC EVM, PR #3 Open/Draft/Unmerged, PR #4 Draft, NO STACK / NO POWER.

### 2026-12-01 — full-model resistive-load extension

- [ ] Add a selectable equivalent-resistive DC load to the full six-diode phase-current solver, with constant-power remaining the unchanged default.
- [ ] Extend the independent active-set MNA reference to the same resistive load law and compare full-model waveform/scalar results.
- [ ] Verify per-sample 3-phase KCL, six branch-current direction/complementarity and sum(upper)=sum(lower) for the resistive case.
- [ ] Keep the reduced Lian two-diode DCM periodic map distinct from the full six-diode MNA model.
- [ ] Inspect exact-head Push CI and PR CI separately; no PR run found is not a pass.

### Figure 10/11 DCM harmonic digitization

- [ ] Re-fetch the digitization source pages and record calibrated axes/uncertainties; the approximate bar reads are not exact tabulated values.
- [ ] Run regression for current space-vector harmonics h=−17,−11,−5,1,7,13,19 and DC-link voltage harmonics h=0,6,12,18.
- [ ] Confirm the six-sector phase-pair sequence and Clarke space-vector sign convention independently.
- [ ] Keep harmonic comparison to the reduced Lian DCM reference distinct from the full six-diode active-set MNA comparison.

### Event-grid waveform statistics and current-zero convergence

- [ ] Verify nonuniform DCM samples are time-weighted, not averaged by sample count.
- [ ] Validate exact piecewise-linear integral formulas for mean and RMS on a synthetic nonuniform waveform.
- [ ] Compare full six-diode current-zero event ordering at 0.50 / 0.25 / 0.125 µs for the matched resistor case.
- [ ] Confirm exact-zero endpoint detection does not double-count the following interval.
- [ ] Confirm diagnostic transition hysteresis changes only counters, not electrical waveforms or current-zero events.
- [ ] Preserve the independent active-set MNA comparison and separate reduced DCM / full six-diode model scopes.

### Closeout and source-review corrections

- [ ] Confirm the new Lian and six-diode test files parse and run in exact-head Push CI; escaped newline syntax issues were caught by diff review and corrected, but no local test run is claimed.
- [ ] Inspect exact-head PR CI independently; no run returned is not a pass.
- [ ] Obtain Push CI through an Actions run-list interface; if unavailable, retain explicit unverified status.
- [ ] Verify Fig. 11 zero-order DC digitization target uses approximately 290 V, not the earlier rough 285 V read.


### 2026-12-02 — Chapter 07 Lian 30k benchmark / exact-head CI closeout

- [x] Run isolated matched Lian regression at 30,000 samples per 60-Hz cycle without changing the 1% / 12% / 12% limits.
- [x] Record exact relative RMS errors: VDC 0.0009337089; rectifier current 0.0361232701; capacitor current 0.0474434970.
- [x] Preserve the prior 12,000-sample capacitor-current failure 0.1252814657 as historical evidence; do not rewrite it as a pass.
- [x] Verify exact-SHA KiCad netlist: 43/43 schematic pin-to-net assignments and 43/43 matching PCB pad-net assignments across 13 components/footprints.
- [x] Verify exact-SHA ERC 0 violations (0 errors / 0 warnings) and DRC 0 geometric violations / 0 footprint errors.
- [x] Explicitly classify 37 unconnected PCB pads as expected unrouted pads at the NO STACK / NO POWER placement-only checkpoint; no copper routing or physical board validation is claimed.
- [x] Identify stale CI contract failure: test_ci_preserves_running_jobs_and_isolates_lian_regression expected timeout-minutes: 15 while workflow declares 30; retain the test and update its expected timeout to 30.
- [ ] Complete the full scaffold unittest suite; run #1294 was cancelled at its 30-minute bound before a unittest summary.
- [ ] Profile the remaining full-suite runtime after the stale contract assertion is corrected; do not guess which test is slow or reduce test coverage.
- [ ] Verify exact-SHA PR-triggered CI independently; no PR run was found for SHA 71e8be158f4ac432f2b0efda4b17956512bc795c.
- [x] Preserve six-diode KCL/branch complementarity, Q_rr stress-only/no-feedback, reduced two-diode DCM vs full six-diode MNA boundaries, and NO STACK / NO POWER.


## 2026-12-02 — lesson review checklist: exact-head CI closeout

- [x] Record candidate SHA `4b248f6d550101f12405e1ed2648cddb82e7fc32` and Push run #46788590952 outcome: scaffold cancelled at 30-minute limit.
- [x] Lian regression passed: 30,000 samples / 60-Hz line cycle; relative RMS errors 0.0009337089330984141 / 0.0361232700602991 / 0.04744349699772158.
- [x] KiCad passed: 43/43 schematic pin-to-net and 43/43 PCB pad-net assignments; ERC 0 errors/0 warnings; DRC 0 geometry violations, 37 expected unconnected pads at placement-only checkpoint, 0 footprint errors; no copper routing.
- [ ] Full scaffold unittest suite: not completed. The Qrr stress-only/no-feedback test completed 'ok'; no final unittest summary. The resistive-load current-zero timing test is the next name-sorted diagnostic candidate, not a confirmed root cause.
- [ ] C syntax, AEL-002 schema/provenance, parameter-store host tests and payload-codec host tests: skipped, not passed.
- [ ] Diagnose Q_rr test runtime in isolation without weakening assertions or changing timeout.
- [ ] Verify exact-SHA PR-triggered CI independently; no PR run found for the candidate.
- [x] Preserve six-diode KCL/branch constraints, Q_rr stress-only/no-feedback, reduced two-diode DCM vs full six-diode MNA, PR #3/#4 Open/Draft/Unmerged and NO STACK / NO POWER.


## 2026-12-02 — Chapter 07 teaching deliverable review

- [x] Add a learner-oriented sequence connecting AC rectification, DC-link energy, VSI switching states, modulation, losses and regeneration.
- [x] Add six calculation exercises with worked answers: capacitor energy, 6-pulse hold-up estimate, VSI state 101, deadtime scale, precharge RC and regenerative kinetic energy.
- [x] Include units, assumptions, approximation boundaries and explicit statement that example values are not AEL-002 ratings.
- [ ] Independently review all Chapter 07 formulas and source references against current manufacturer/technical sources before marking the chapter complete.
- [ ] Run the full lesson review, language/equation readability audit and exact-head CI.
- [x] Preserve **NO STACK / NO POWER** and do not turn educational calculations into assembly/power-up instructions.


## 2026-12-02 — correction: Qrr test passed; next candidate is resistive event timing

Full scaffold logs for both cancelled runs #46788590952 (SHA 4b248f6d...) and #46792811794 (SHA 92552170...) show 'test_qrr_is_stress_only_and_does_not_change_electrical_waveforms ... ok'. Qrr completed; it was not the test left running. The earlier diagnosis naming Qrr as the stall was incorrect and is superseded by this note.

The next test in the name-sorted SixDiodeCapacitorInputTests order is 'test_resistive_load_current_zero_event_timing_converges', which calls the six-diode model at 0.50, 0.25 and 0.125 µs with the equivalent-resistive load. However, unittest progress output buffers the next test's start line until it completes; therefore the missing line does not prove that this exact method was active at cancellation. Treat it as the first candidate to isolate, not a confirmed root cause.

Corrective CI instrumentation: the full suite now runs as 'python -u -m unittest ...' to expose test starts immediately; a separate 5-minute 'resistive-zero-event-probe' repeats the exact three calls and event-time convergence assertions with per-run wall-time output. The separate 5-minute Qrr probe remains a no-feedback invariant check, not a stall diagnosis. No solver equations, test coverage, timesteps, tolerances or thresholds were weakened. Full-suite summary is still absent; later C syntax/schema/host-test stages remain unverified on the cancelled runs.
