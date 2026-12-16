# 12장 — 임베디드 통신과 진단 서비스

## 핵심 질문과 학습 목표

통신으로 수신한 데이터는 곧바로 실행 가능한 제어 명령이 아니다. 물리 신호, frame, serialization, 무결성, 신선도, 운전 상태, 안전 권한을 각각 확인해야 한다. 통신은 fault를 임의 해제하거나 PWM을 직접 허가할 수 없다.

이 장을 마치면 UART/RS-485, CAN/CAN-FD, framing/serialization, endian/version/length/CRC, sequence/timestamp/timeout, command·telemetry·diagnostic·parameter 서비스 분리, explicit arm과 fault latch/re-arm을 설명하고 검증할 수 있다.

## 1. 통신 계층과 권한 경계

택배에 비유하면 물리계층은 도로와 차량, link는 상자와 배송 규칙, 응용 프로토콜은 문서 형식과 업무 규칙, safety policy는 현재 이 요청을 실행해도 되는지 판단하는 승인 절차다. 도로가 정상이고 상자 CRC가 맞아도 내용이 안전하다는 뜻은 아니다.

| 계층 | 책임 | 책임지지 않는 것 |
|---|---|---|
| PHY | 전기 신호, 전압, 차동, 케이블, 종단, 절연 | 명령 의미 |
| Link/controller | bit/frame, arbitration, link CRC, ACK, error confinement | 모터 운전 허가 |
| Transport | framing, sequence, timeout, 재조립 | fault 해제 |
| Application protocol | message ID, version, length, unit, range | 하드웨어 차단 보장 |
| Service/state policy | arm, command acceptance, parameter transaction, 진단 | 독립 하드웨어 보호 대체 |

**경계 규칙:** ISR/driver는 수신 frame을 bounded buffer에 전달한다. 통신 task는 parse·검증 후 mailbox에 게시한다. 제어 task는 정해진 control-cycle 경계에서 현재 state, 센서 validity, command limits, fault latch를 다시 확인한다. 통신 ISR은 FOC를 실행하거나 PWM register를 직접 쓰지 않는다.

## 2. UART 비동기 직렬 통신

### 2.1 8-N-1 프레임

UART(Universal Asynchronous Receiver/Transmitter)는 별도 clock 선 없이 송수신기가 약속한 baud rate와 frame 형식으로 bit를 주고받는다.

8-N-1은 idle logic 1, start bit 0 1개, data 8개(흔히 LSB first), parity 없음, stop bit 1개다. payload 8 bit를 보내기 위해 총 10 bit가 필요하므로 payload 효율은 8/10=80%다. parity를 추가하면 8/11≈72.7%다. header, CRC, delimiter, escaping, inter-frame gap과 응답 대기는 별도 overhead다.

Baud는 symbol/s다. 일반적인 UART NRZ에서는 1 symbol=1 bit이므로 bit/s와 수치가 같지만, 다른 변조 방식까지 항상 같다고 일반화하면 안 된다. 수신기는 start edge를 기준으로 정해진 sample point에서 data/parity/stop을 읽는다. clock 오차, jitter, noise, rise/fall time, sampling 설정이 framing error를 만든다.

UART peripheral은 byte stream을 제공할 뿐 응용 message 경계를 자동으로 정의하지 않는다. 고정 길이, length prefix, delimiter+escaping, COBS 등으로 frame을 정의해야 한다. parity/framing/overrun error와 application CRC error는 각각 별도 카운터로 관리한다. overrun은 byte 손실 가능성이 있으므로 현재 frame을 이어 붙이지 말고 parser를 재동기화한다.

## 3. RS-485 차동 물리계층과 반이중 통신

### 3.1 차동 전송

RS-485는 차동 전기 인터페이스다. 수신기는 두 선 사이의 차동 전압을 판정한다. 두 선에 비슷하게 결합되는 공통모드 잡음에 강하지만, 허용 common-mode 범위, 절연, 접지·shield 설계가 필요하다. UART는 논리 데이터/주변장치이고 RS-485는 케이블의 물리계층이다. 둘은 함께 쓰일 수 있지만 같은 프로토콜이 아니다.

트랜시버는 MCU TX/RX 논리 신호와 차동 버스 신호를 변환한다. A/B 이름의 극성은 자료마다 혼동될 수 있으므로 정확한 부품의 진리표와 회로 net name을 확인한다.

### 3.2 반이중 방향 제어

2-wire half-duplex는 하나의 차동 pair를 송신과 수신이 시간 분할해 공유한다. 4-wire full-duplex는 송신 pair와 수신 pair를 분리하지만, 각 pair의 driver 충돌과 종단은 별도로 검토해야 한다. 일반적인 제어 신호는 DE(Driver Enable), /RE(Receiver Enable; active-low 표기가 흔함)다. 실제 polarity는 선택한 transceiver datasheet로 확인한다.

송신 순서:
1. bus가 idle이고 프로토콜이 송신 권한을 허용하는지 확인한다.
2. DE를 켜고 transceiver enable propagation time을 기다린다.
3. UART byte를 전송한다.
4. TX FIFO empty가 아니라 shift register의 마지막 stop bit까지 완료된 transmission-complete(TC)를 확인한다.
5. transceiver disable timing을 만족한 뒤 DE를 끈다.
6. 수신 모드로 전환하고 응답을 기다린다.

FIFO empty만 보고 DE를 내리면 마지막 byte가 잘릴 수 있다. 반대로 DE를 오래 유지하면 peer 응답을 막는다. 둘 이상의 driver가 동시에 활성화되면 contention이 발생한다.

### 3.3 종단·유휴 바이어스·분기선

- 케이블 특성 임피던스에 맞춘 종단으로 반사를 줄인다. 일반적인 trunk는 양 끝 종단을 검토한다. 모든 node에 종단을 달면 부하가 과도해진다.
- stub를 짧게 유지한다. 허용 길이는 edge rise time과 cable propagation에 좌우된다.
- idle/open/short에서 수신 출력이 불확정이 되지 않도록 receiver fail-safe 또는 bias network를 검토한다. 외부 bias를 사용한다면 보통 한 지점에서만 구성하고, 여러 bias network의 병렬 부하와 내장 fail-safe 동작을 함께 계산한다.
- bias 저항은 종단, receiver load, driver load, idle differential margin과 저항 공차를 함께 계산한다.
- shield, signal reference, chassis/earth 결선은 EMC·절연 설계의 일부다. 접지 방식은 보편 규칙 하나로 단정하지 않는다.

TI RS-485 Design Guide는 120 Ω 케이블의 양 끝 종단, 짧은 stub, half-duplex에서 한 번에 한 driver만 활성화해야 하는 점을 설명한다. 실제 값은 케이블·트랜시버·토폴로지에 맞춰 확정한다.

### 3.4 가상 bias 계산

교육용으로 케이블 특성 임피던스 120 Ω, 양 끝 종단 각각 120 Ω이라 가정하면 단순 DC 등가 종단은

\[
R_{eq}=120\parallel120=60\ \Omega
\]

bias network가 5 V—680 Ω—차동 60 Ω 부하—680 Ω—GND의 단순 직렬 등가라고 가정하면

\[
I=5/(680+60+680)=3.52\ mA
\]
\[
V_{diff}=I\times60=0.211\ V
\]

약 211 mV다. 일반적인 ±200 mV 수신기 판정 경계를 단순 비교하면 명목 여유는 약 11 mV뿐이다. 이는 전원 최소값, 저항 공차, receiver loading, 케이블 잡음 및 transceiver 입력 조건을 반영하기 전 값이므로 실무 bias 설계로 채택할 수 없다. 제조사 설계 가이드는 최악 조건 차동 전압과 잡음 여유를 함께 계산하도록 한다. 이 예제는 교육용 단순 모델이며 실제 bias 저항 선정값이 아니다.

## 4. CAN 프레임, 식별자와 중재

### 4.1 기본 개념

CAN(Controller Area Network)은 multi-master broadcast bus다. identifier는 주로 메시지 의미와 우선순위를 표현한다. 수신 node는 acceptance filter 등으로 관심 frame을 선택한다.

Classical CAN은 최대 8 byte payload, 11-bit base identifier 또는 29-bit extended identifier를 지원한다. frame은 SOF, arbitration, control, data, CRC, ACK, EOF 등의 field로 구성된다. 실제 길이는 ID format, DLC, bit stuffing에 따라 달라진다.

### 4.2 CAN 물리계층과 종단

고속 CAN 물리계층(ISO 11898-2 계열)은 일반적으로 특성 임피던스가 약 120 Ω인 꼬임쌍선(CAN_H/CAN_L)을 사용한다. 전송선 반사를 줄이기 위해 버스의 **물리적 양 끝**에 케이블 특성 임피던스에 맞는 종단을 둔다. 일반적인 120 Ω 케이블 예에서는 양 끝에 각각 120 Ω을 연결하며, 두 종단의 단순 병렬 등가 저항은 60 Ω이다. 이는 RS-485의 종단·유휴 바이어스 설계와 구분해야 한다.

분기선(stub)은 가능한 짧게 유지한다. 노드 수, 케이블 길이, 분기 길이, transceiver 지연·비대칭, 신호 상승/하강 시간, 공통모드 범위와 접지 기준이 신호 품질에 영향을 준다. 분할 종단(split termination)은 각 끝의 저항을 나누고 중간점을 커패시터로 결합하는 EMC 선택지지만, 값과 접지 연결은 실제 네트워크·제조사 지침으로 검토한다. 종단이 이미 내장된 케이블·보드가 중복되지 않도록 네트워크 전체에서 종단 위치를 관리한다.

CAN의 recessive idle은 RS-485 외부 fail-safe bias 저항을 그대로 복사해 구현하는 항목이 아니다. CAN transceiver의 입력 fail-safe, 공통모드·절연·접지 요건과 네트워크 종단을 해당 부품 데이터시트 및 ISO 11898-2 적용 판본으로 검토한다. CAN FD의 빠른 data phase는 nominal phase보다 전파 지연·stub·ringing·clock tolerance 여유가 더 민감하므로 bit timing만 독립적으로 확정하지 않는다.

### 4.3 비파괴 중재

CAN bus에서 dominant bit는 recessive bit를 덮는다. 여러 node가 동시에 전송하면 각 node가 송신 bit와 bus bit를 비교한다. arbitration field에서 recessive를 보냈는데 dominant를 읽은 node는 전송을 멈추고 수신자로 남는다. 우선순위가 높은 frame은 중단 없이 계속된다.

동일한 frame format과 arbitration 조건에서는 숫자가 작은 identifier가 보통 더 높은 우선순위를 갖는다. 그러나 base/extended format의 IDE/SRR/RTR 위치도 arbitration에 관여하므로 서로 다른 format을 단순 정수 ID 비교로만 정렬하면 안 된다.

ID 설계에서는 시간 민감 제어/보호 상태 메시지를 높은 우선순위로, 대량 진단 dump와 parameter transfer를 낮은 우선순위로 배치하고 낮은 우선순위의 worst-case delay도 계산한다. CAN ACK는 최소 한 node가 frame을 정상 수신했다는 link-level 확인이다. 의도한 application peer가 명령을 실행했다는 확인이 아니므로 application ACK를 별도 정의한다.

### 4.4 비트 타이밍

Nominal bit time은 개념적으로 다음 구간의 합이다.

\[
t_{bit}=t_{SYNC}+t_{PROP}+t_{PH1}+t_{PH2}
\]

SYNC_SEG는 edge 동기화, PROP_SEG는 cable/transceiver propagation 보상, PHASE_SEG1/2는 sample point 전후의 위상 보정에 쓰인다. 디코딩된 분주비와 segment 수를 기준으로 time quantum은 `tQ = BRP_divisor / f_CANCLK`, bit time은 `tbit = (1 + N_PROP + N_PH1 + N_PH2) × tQ`, sample point는 `(1 + N_PROP + N_PH1) / (1 + N_PROP + N_PH1 + N_PH2)`로 계산한다. 여기서 `N_*`는 실제 time quantum 개수이며, 레지스터 필드가 0-based 또는 N−1로 인코딩되는 방식은 MCU마다 다르다. 실제 prescaler, time quantum, SJW, sample point, oscillator tolerance, transceiver delay, cable topology를 MCU reference manual과 network design으로 확인한다. bitrate 숫자만 맞춘다고 통신이 안정적이지 않다.

### 4.5 CAN FD

CAN FD(Flexible Data-rate)는 최대 64 byte payload를 지원한다. 이 장의 범위는 Classical CAN과 CAN FD이며, ISO 11898-1:2024에 추가된 CAN XL(최대 2048 byte data field)은 다루지 않는다. BRS(Bit Rate Switch)를 사용하면 arbitration phase의 nominal bit rate와 data phase의 faster bit rate를 분리할 수 있다. FDF, BRS, ESI 등 확장 control field가 있으며 CAN FD는 remote frame을 지원하지 않는다.

ISO CAN FD의 CRC는 payload 길이 0~16 byte에서 17 bit, 20~64 byte에서 21 bit를 사용한다. FD CRC 영역에는 고정 stuff bit count 및 고정 stuff bit 등 추가 보호가 있다. 따라서 CAN-FD는 단순히 Classical CAN payload 길이만 늘린 형식이 아니다. Controller와 transceiver의 ISO CAN-FD 지원, topology, cable, sample point margin을 확인한다. Classical-only node와 FD node의 혼합 운용은 상호운용성을 검토하지 않고 가정하지 않는다.

CAN FD data phase 속도는 controller뿐 아니라 모든 node transceiver, cable, topology, ringing과 clock tolerance가 지원해야 한다. controller가 지원한다면 송신기 TX-to-RX loop delay를 보상하는 Transmitter Delay Compensation(TDC)과 Secondary Sample Point(SSP) 설정도 검토한다. TDC 지원 여부·측정/설정 방식·허용 범위는 controller reference manual과 SDK 버전에 종속되므로 임의의 공통 레지스터 값으로 가정하지 않는다. CiA의 CAN FD system design 자료는 bit timing과 clock tolerance를 별도 설계 항목으로 다룬다.

### 4.6 버스 부하 근사

\[
L=\frac{\sum_i N_i f_i}{R}
\]

N_i는 stuffing 등을 반영한 frame wire bit 수, f_i는 초당 전송 frame 수, R은 bus bit/s다.

교육용으로 Classical CAN frame 한 개를 stuffing 포함 130 bit라 가정한다. 500 kbit/s bus에서 1 kHz 메시지 2개와 100 Hz 메시지 4개가 있다면 초당 전송량은 2×1,000+4×100=2,400 frame/s다.

\[
B=130(2\times1000+4\times100)=312000\ bit/s
\]
\[
L=312000/500000=0.624=62.4\%
\]

이 값은 평균 부하 근사다. 실제 worst-case response time에는 arbitration, release jitter, burst, stuffing worst case, retransmission, error frame, intermission과 priority blocking을 반영한다. 평균 62.4%만으로 deadline 충족을 증명할 수 없다. CAN FD는 nominal/data phase bit 수를 각 bitrate로 나눠 전송시간을 계산한다.

## 5. CAN 오류 능동·수동 상태, bus-off와 복구

CAN controller는 TEC(Transmit Error Counter), REC(Receive Error Counter)로 error confinement을 관리한다. 대표 상태는:
- Error-active: 정상 오류 신호를 낼 수 있는 상태.
- Error-passive: TEC 또는 REC가 128 이상인 상태.
- Bus-off: TEC가 256 이상이 되어 node 송신이 차단되는 상태.

세부 counter update 예외와 recovery timing은 적용 ISO 11898-1 edition 및 controller reference manual을 따른다. 애플리케이션이 counter를 임의 초기화할 수 있다고 가정하지 않는다.

주요 원인은 잘못된 bit timing, 종단/배선/극성 오류, 긴 stub, oscillator tolerance, common-mode 초과, EMI, connector 단선/단락, FD/non-FD 설정 불일치다. 진단에는 TEC/REC, controller status, last error code, bus state, restart count, timeout, peer, sequence를 fault record에 남긴다.

Bus-off recovery 정책:
1. bus-off event를 감지하고 통신 상태를 BUS_OFF로 전환한다.
2. 송신 요청과 application command를 중지/무효화한다.
3. command freshness 상실 시 사전 정의된 controlled stop 또는 inhibit policy를 실행한다.
4. TEC/REC와 error code를 fault record에 보존한다.
5. controller가 요구하는 bus idle/recovery 조건과 대기시간을 만족한 뒤 bounded retry로 통신 controller만 재초기화한다.
6. peer, protocol version, heartbeat, session과 sequence baseline을 재검증한다.
7. 통신 복구 후에도 drive는 DISARMED를 유지한다. 새 explicit arm과 interlock 확인이 있어야 한다.
8. 반복 bus-off는 lockout/latched communication fault로 올리고 무한 자동 재시작을 금지한다.

통신 controller의 bus-off 해제는 motor safety fault clear가 아니다.

## 6. 프레이밍·직렬화·바이트 순서·버전·길이·CRC

### 6.1 Frame 경계

UART/RS-485는 byte stream이므로 parser가 frame 경계를 복원해야 한다. 방법은 fixed length, length prefix, delimiter+escaping, COBS 등이다. 각 방식은 최대 frame 크기, timeout, 손상 후 재동기화 특성이 다르다.

교육용 frame은 delimiter 0x7E, escape 0x7D, escape 다음 byte XOR 0x20으로 정의한다. parser는 최대 길이와 inter-byte timeout을 가진다.

### 6.2 교육용 wire schema

모든 multi-byte integer는 little-endian이라고 가정한다. `payload_length`는 escape 처리 전 payload byte 수로 정의한다. 이 교육용 예제의 CRC-16은 `protocol_version`부터 payload 마지막 byte까지 계산하며 SOF/EOF와 전송용 escape byte는 포함하지 않는다. CRC를 계산한 뒤 delimiter escaping을 적용하고, 수신 측은 unescape한 원본 byte열로 동일한 CRC를 검증한다. C struct를 그대로 memcpy하여 wire format으로 사용하지 않는다. padding, alignment, compiler ABI, enum width, endian이 달라질 수 있기 때문이다.

| 순서 | 필드 | 크기 | 설명 |
|---|---|---:|---|
| 1 | SOF | 1 B | 0x7E |
| 2 | protocol_version | 1 B | 예: 1 |
| 3 | message_type | 1 B | command/telemetry/diag/parameter |
| 4 | flags | 1 B | 예약 bit는 0 |
| 5 | sequence | 2 B | 송신자별 modulo-65536 |
| 6 | sender_time | 4 B | sender monotonic tick |
| 7 | payload_length | 2 B | message별 상한 적용 |
| 8 | payload | 0…N B | message별 schema |
| 9 | CRC16 | 2 B | header+payload |
| 10 | EOF | 1 B | 0x7E, 내부 delimiter escape |

CRC 교육용 선택은 CRC-16/CCITT-FALSE: polynomial 0x1021, init 0xFFFF, refin/refout=false, xorout=0x0000. ASCII "123456789"의 check value는 0x29B1이다. CRC byte wire order도 명시해야 하며 이 예제에서는 high byte first로 전송한다. 실제 구현은 test vector를 코드와 문서에서 고정한다.

CRC는 우발적 손상 검출용이며 송신자 인증이 아니다. 공격자는 payload와 CRC를 함께 다시 계산할 수 있다. 위협 모델에 따라 송신자 인증(MAC/서명), key lifecycle, session binding, replay protection, secure boot와 signed update를 별도로 설계한다. CRC 또는 sequence counter만으로 악의적 명령의 출처를 인증할 수 없다.

### 6.3 Parser 검증 순서

1. delimiter/escape 처리와 bounded frame 수집.
2. 최대 길이 초과, malformed escape, inter-byte timeout 검사.
3. 최소 header 길이 검사.
4. protocol version과 message type 허용 여부 검사.
5. payload_length가 message 최대값 및 실제 길이와 일치하는지 검사.
6. CRC 검사.
7. sequence/session/freshness 검사.
8. 명시적 endian decode, unit/range/cross-field 검사.
9. 현재 drive state와 safety policy 검사.
10. 검증된 immutable snapshot만 control mailbox에 게시.

length 확인 전에 payload를 읽거나 CRC 범위를 계산하지 않는다. unaligned byte buffer를 struct pointer로 cast하지 않는다. major version 불일치는 reject한다. unknown message type은 무시하고 카운터를 남긴다. reserved flags는 정의된 값만 허용한다. protocol version과 parameter schema version은 별개다.

## 7. 순번·타임스탬프·시간 초과·오래된/재전송 프레임 거부

### 7.1 Sequence wrap

16-bit sequence의 modular difference:

\[
\Delta=(new-old)\bmod 2^{16}
\]

0<Δ<32768이면 new가 앞선 것으로 판단한다. Δ=0은 duplicate, Δ=32768은 모호하므로 reject, Δ>32768은 old/replay로 취급한다. C 구현에서는 두 피연산자의 정수 승격과 signed modulo 동작에 기대지 말고, 차이를 `uint16_t`로 명시 변환해 16-bit 순환 결과를 만든다. 이 방식은 비교 사이 sequence gap이 half-range보다 작다는 가정이 필요하다. 장시간 단절 뒤에는 새 session/handshake로 baseline을 재설정한다.

가상 예: old=65530, new=4이면 Δ=10이므로 새 frame이다. old=100, new=99이면 Δ=65535이므로 old frame이다.

### 7.2 Timestamp clock domain

sender_time은 sender monotonic clock에서 만든다. receiver clock과 동기화되지 않았다면 두 timestamp를 직접 빼서 one-way latency라고 부르면 안 된다. 안전한 freshness는 receiver local monotonic arrival time을 기록해 마지막 유효 update 이후 경과시간으로 판단한다. 검증된 clock sync와 offset/error bound가 있을 때만 sender timestamp age를 사용한다.

Chapter 10의 timer wrap 규칙을 따른다. 32-bit microsecond tick은 약 71.6분마다 wrap한다. modular subtraction을 쓰고 timeout은 반주기보다 짧게 제한한다.

### 7.3 Timeout

message class마다 주기와 timeout을 정의한다. 예를 들어 교육용 command 주기 10 ms, timeout 30 ms는 3-period 정책이다. 실제 timeout은 control bandwidth, inertia, stop distance, network jitter, task scheduling, peer failure analysis로 정한다. timeout 이후 마지막 command를 무기한 유지하지 않는다. link가 복구되어도 이전 torque/speed command를 자동 재개하지 않는다.

가상 계산: 마지막 수신 local tick이 1,000,000 µs이고 timeout=30,000 µs라면 현재 tick 1,029,999 µs에서 age=29,999 µs다. 1,030,000 µs에서 age=30,000 µs다. 정책을 age >= timeout으로 정의하면 정확히 30 ms부터 stale다.

## 8. 서비스 분리

### 8.1 Command service

속도/토크/위치 setpoint, mode request, arm request를 처리한다. 단위, sign convention, range, rate/acceleration/jerk limit을 명시한다. 수신은 acceptance가 아니다. 제어 task가 현재 state와 safety conditions를 확인한 뒤 수락한다. received/validated/accepted/applied/rejected ACK 상태를 구분한다.

### 8.2 Telemetry service

상태, current/voltage, speed/position, temperature, DC bus, control mode, fault summary를 제공한다. 각 값에 timestamp, validity, unit, scale, source를 붙인다. Chapter 08 dq/FOC state, Chapter 09 rotor angle/sensor validity, Chapter 10 ADC aperture timestamp와 연계한다. DMA-owned buffer를 직접 읽지 않고 소유권이 명확한 snapshot을 전송한다. telemetry congestion은 control task를 block하지 않는다.

### 8.3 Diagnostics service

active/latched fault, warning, UART overrun/framing/CRC, CAN TEC/REC/bus-off, timeout, sequence reject, queue overflow, watchdog 상태를 제공한다. Chapter 11 fault record의 code, source, first/last timestamp, occurrence count, operating state, captured measurement를 재사용한다. ISR은 짧은 event만 bounded queue에 넣고 formatting/transmission은 낮은 우선순위 task에서 한다.

### 8.4 Parameter transfer service

Chapter 11의 magic, schema version, length, CRC, range, cross-field validation을 재사용한다. block transfer에는 transaction ID, block index, total length, integrity, timeout, retry limit을 둔다. 수신 중 parameter를 active control values에 덮어쓰지 않는다.

전체 수신 → schema/CRC/range/cross-field/hardware compatibility 검증 → inactive NVM slot 기록 → read-back/CRC 확인 → commit marker 순으로 처리한다. 적용은 DISARMED 또는 승인된 maintenance state에서만 한다. motor pole-pair, encoder direction, current scaling, FOC convention 간 모순도 검사한다.

### 8.5 Firmware update

Firmware update는 parameter transfer와 별도 subsystem이다. signed image, authenticated boot chain, anti-rollback, power-fail-safe slot, compatibility, recovery bootloader가 필요하다. CRC만으로 authenticity를 보장하지 않는다. update 중 drive는 DISARMED/PWM inhibit 상태여야 한다.

## 9. 안전한 명령 의미와 상태 기계

### 9.1 ACK의 세 단계

- Received: frame 수신/link integrity 확인.
- Accepted: schema, freshness, range, state policy를 통과.
- Applied/Completed: control cycle 또는 transaction에서 실제 적용/완료 확인.

CAN ACK bit만으로 application command 실행을 주장하면 안 된다.

### 9.2 Command pipeline

PHY → Frame parser → CRC/length → Sequence/freshness → Schema/range → State/safety policy → Control mailbox.

Control task가 mailbox snapshot을 읽을 때 drive state, fault latch, sensor validity, command limits, session과 deadline을 다시 확인한다.

### 9.3 Drive state

~~~text
BOOT/RESET
    |
    v
INIT_INHIBIT -- self-check/config valid --> DISARMED
                                            |
                              explicit arm + interlocks
                                            v
                                        ARM_PENDING
                                            |
                                   control task confirms
                                            v
                                        ARMED_IDLE
                                            |
                                  fresh bounded command
                                            v
                                         RUNNING
                                            |
                                  stop / command timeout
                                            v
                                         STOPPING
                                            |
                                         DISARMED

Any state -- safety fault / critical sensor invalid /
             hardware trip / watchdog failure --> FAULT_LATCH

FAULT_LATCH -- supervised clear + cause absent + safe interlocks --> DISARMED
~~~

- INIT_INHIBIT: reset 직후 output inhibit, config/self-check.
- DISARMED: 출력 허가 없음.
- ARM_PENDING: explicit arm과 interlock 확인.
- ARMED_IDLE: 준비됐으나 유효 command 없음.
- RUNNING: fresh bounded command로 제어.
- STOPPING: 승인된 stop profile 또는 inhibit sequence.
- FAULT_LATCH: fault 원인을 보존하고 재무장 금지.

통신 단절 시 STOPPING 또는 FAULT_LATCH 선택은 load inertia, stop distance, regeneration, independent hardware inhibit를 포함한 위험 분석으로 정한다. 이 장은 실제 AEL-002 stop profile을 확정하지 않는다.

### 9.4 Fault latch 권한

통신은 fault를 조회하고 acknowledgement(읽음 확인)를 할 수 있다. 하지만 fault 원인 제거, hardware trip release, sensor/DC bus/temperature/current safe state를 증명할 수 없다. 따라서 통신 명령은 FAULT_LATCH를 직접 clear하거나 PWM enable을 set할 수 없다.

clear는 supervised maintenance/commissioning 권한, cause-absent 확인, hardware trip release, sensor validity, DC bus/thermal/current interlock과 operator action을 요구한다. clear 성공은 DISARMED로만 이동한다. RUNNING으로 직접 가지 않는다. Chapter 11처럼 fault set과 clear가 동시에 오면 set이 우선한다.

통신 복구 state:

~~~text
NORMAL -- timeout/bus-off --> COMM_DEGRADED
COMM_DEGRADED -- bounded retry --> LINK_RESTORED
LINK_RESTORED -- peer/version/session/heartbeat valid --> DISARMED
DISARMED -- new explicit arm + interlocks --> ARM_PENDING

Any safety fault -------------------------------> FAULT_LATCH
FAULT_LATCH -- supervised clear only ------------> DISARMED
~~~

이전 setpoint를 자동 재생하지 않는다.

## 10. 08~11장 실시간 통합

- **Chapter 08 FOC:** 통신 task는 PWM/ADC schedule과 독립이다. command를 current/voltage/thermal/speed limits와 sign convention에 맞춰 변환한다. 통신 ISR에서 PI integrator나 PWM compare를 수정하지 않는다.
- **Chapter 09 sensor:** telemetry는 angle/count와 함께 validity, timestamp, sensor mode, diagnostic flags를 제공한다. stale encoder, Hall invalid sector, Resolver amplitude fault를 정상값처럼 전송하지 않는다.
- **Chapter 10 timing/DMA:** DMA-owned RX/TX/telemetry buffer를 CPU가 읽거나 재사용하지 않는다. DMA 완료 후 ownership을 넘기고 필요 시 cache maintenance/alignment를 확인한다. ISR은 bounded queue에 event를 넣고 parse/CRC/formatting은 task에서 한다. queue full, DMA overrun, UART overrun, CAN FIFO overflow를 별도 계측한다.
- **Chapter 11 C/parameter/fault:** endian decode는 명시적 shift/mask, length는 overflow-safe arithmetic, volatile은 ownership/atomicity 대체물이 아니다. protocol schema와 NVM parameter schema는 별도 version이다. communication error counter와 application reject reason을 fault record에 구분해 남긴다.

## 11. 가상 계산 예제와 전체 풀이

### A — UART 전송 처리량

8-N-1, 115200 baud, payload 24 byte, header 10 byte, CRC 2 byte, delimiter 2 byte, escaping 없음으로 가정한다. 총 38 byte × 10 bit = 380 bit다.

\[
T=380/115200=0.0032986\ s\approx3.30\ ms
\]

이론상 최대 약 303 frame/s다. turnaround, task scheduling, gap, escaping, retry는 제외했다.

### B — RS-485 바이트 전송 시간과 보호 간격

115200 baud, 8-N-1이면 마지막 byte wire time은 10/115200=86.8 µs다. UART TC 이후 transceiver disable delay 1 µs, peer guard 20 µs라고 가정하면 다음 송신 전에 적어도 21 µs guard가 필요하다. 이 값들은 교육용 가정이며 실제 부품/peer timing으로 결정한다.

### C — CAN 버스 부하

frame=130 bit, 500 kbit/s, 1 kHz 메시지 2개, 100 Hz 메시지 4개(총 2,400 frame/s):

\[
B=130(2\times1000+4\times100)=312000\ bit/s
\]
\[
L=312000/500000=0.624=62.4\%
\]

남은 37.6%가 전부 가용한 것은 아니다. error/retry/burst와 response-time margin을 확보해야 한다.

### D — CAN FD 구간별 전송 시간

교육용으로 arbitration/control 40 bit @500 kbit/s, data+CRC 관련 600 bit @2 Mbit/s, ACK/EOF/intermission 20 bit @500 kbit/s라 가정한다. stuffing은 bit count에 이미 포함했다고 가정한다.

\[
T=40/500000+600/2000000+20/500000
\]
\[
T=80+300+40=420\ \mu s
\]

규격 frame의 실제 bit count가 아니라 서로 다른 bitrate 구간을 계산하는 예다. 실제 계산에는 ID, DLC, CRC, stuff bits, BRS, controller timing을 반영한다.

### E — 순번 순환(sequence wrap)

old=65530, new=4인 16-bit counter:

\[
\Delta=(4-65530)\bmod65536=10
\]

0<10<32768이므로 새 frame이다. old=100, new=99이면 Δ=65535이므로 old frame으로 reject한다.

### F — CRC 시험 벡터

CRC-16/CCITT-FALSE: poly=0x1021, init=0xFFFF, refin/refout=false, xorout=0. "123456789"의 기대값은 0x29B1이다. 다르면 polynomial, bit order, init, reflection, xorout을 확인한다. CRC wire byte order는 별도 규정한다.

## 12. 연습문제와 전체 풀이

1. UART 8-N-1에서 100 byte를 9600 baud로 보내는 최소 시간은?
2. RS-485 120 Ω 종단 2개의 병렬 등가값은?
3. TX FIFO empty만 확인하고 DE를 끄면 왜 위험한가?
4. Classical CAN과 CAN FD의 최대 payload는?
5. 동일 arbitration format에서 ID 0x080과 0x180 중 우선순위가 높은 것은?
6. 250 kbit/s bus에서 125 bit frame 4개가 각각 100 Hz면 단순 평균 load는?
7. TEC=130과 TEC=256의 상태는?
8. old=65534, new=1인 16-bit sequence의 delta는?
9. old=1000, new=500이면 새 frame인가?
10. clock sync 없이 sender/receiver timestamp를 빼면 안 되는 이유는?
11. CRC 정상 command를 그대로 실행하면 안 되는 이유 3가지는?
12. bus-off 해제 직후 이전 torque command를 재개하면 안 되는 이유는?
13. DMA-owned telemetry buffer를 읽을 때 문제는?
14. parameter block CRC 통과만으로 active parameter를 바꿔도 되는가?
15. 통신으로 FAULT_LATCH를 직접 clear하면 안 되는 이유는?

**전체 풀이**

1. byte당 10 bit이므로 100 byte=1000 bit. T=1000/9600=0.10417 s≈104.2 ms다.
2. 120 Ω ∥ 120 Ω=(120×120)/(120+120)=60 Ω다.
3. FIFO empty여도 shift register가 마지막 byte를 전송 중일 수 있다. stop bit 종료 전 DE를 끄면 frame이 잘린다. UART TC를 확인한다.
4. Classical CAN 8 byte, CAN FD 64 byte다.
5. 같은 format이면 숫자가 작은 0x080이 높은 우선순위다. base/extended 형식은 arbitration field 전체를 비교한다.
6. 125×4×100=50,000 bit/s. 50,000/250,000=20%다. stuffing/retry/error 제외.
7. TEC 130은 error-passive 기준 128 이상. TEC 256은 bus-off 조건이다. 실제 controller 상태와 counter update 규칙을 확인한다.
8. (1−65534) mod 65536=3. 0<3<32768이므로 새 frame.
9. (500−1000) mod 65536=65036. 32768보다 크므로 old/replay reject.
10. 두 clock은 origin/rate/offset이 다를 수 있다. sync 없이는 one-way latency/age가 아니다. receiver local arrival time을 사용하거나 검증된 clock sync가 필요하다.
11. stale/replay일 수 있고, 범위를 벗어날 수 있으며, 현재 drive state/interlock/fault에서 허용되지 않을 수 있다. CRC는 sender 인증도 아니다.
12. 통신 복구는 기계 상태, sensor validity, fault cause, command freshness를 복구하지 않는다. DISARMED에서 새 session/explicit arm을 요구한다.
13. DMA 갱신 중 torn snapshot, CRC/length 불일치, cache stale data, ownership race가 발생할 수 있다. DMA 완료 뒤 CPU ownership을 얻어 snapshot을 복사한다.
14. 아니다. 전체 length/version/schema/CRC/range/cross-field/hardware compatibility를 검사하고 inactive NVM slot write/read-back/commit 후 safe state에서 적용한다.
15. 통신 peer는 fault cause, hardware trip release, sensor/DC bus/thermal/current 안전을 보증할 수 없다. supervised clear만 허용하고 clear 후에도 DISARMED에 머문다.

## 13. 고장 주입 및 검증 서식

### 13.1 프로토콜 정의 기록

| 항목 | 정의/결정 | 현재 상태 |
|---|---|---|
| 물리계층(PHY) | UART/RS-485/CAN/CAN FD | TBD |
| 트랜시버·주문 코드 | 정확한 부품 번호와 개정 | TBD |
| 커넥터·핀 배열 | 핀, 극성, 실드·기준 접지 | TBD |
| UART baud/parity/stop | 정확한 설정과 허용 오차 | TBD |
| CAN 명목/데이터 bit rate | 정확한 비트 타이밍 | TBD |
| CAN ID 할당표 | ID 형식, 우선순위, 주기, DLC | TBD |
| 네트워크 토폴로지 | 노드 수, 케이블, 분기선 | TBD |
| 종단·바이어스 | 값, 위치, 부하 계산 | TBD |
| 절연·공통모드 | 절연 장벽, CMTI, 접지 | TBD |
| 프로토콜 버전·스키마 | 호환성, 메시지 배치 | TBD |
| CRC | algorithm, init, reflection, xorout, wire order | TBD |
| 순번·세션 | 비트 폭, 순환, 재전송 정책 | TBD |
| 타임스탬프 | clock, tick, 동기화, 순환 | TBD |
| 시간 초과·정지 정책 | 메시지별 deadline과 응답 | TBD |
| SDK/driver/compiler | 정확한 타깃과 버전 | TBD |
| 안전 권한 주체 | arm/clear/re-arm 승인 주체 | TBD |

### 13.2 메시지 계약

| 필드 | 필수 정의 |
|---|---|
| 메시지 ID/형식 | 고유하며 버전 관리 |
| 송신 주체·방향 | 노드/서비스 |
| 목적 | command/telemetry/diagnostic/parameter/update |
| 페이로드 길이 | 최소/최대/정확한 길이 |
| 스키마 | offset, width, endian, signedness |
| 단위·스케일 | SI 단위, 분해능, 유효 범위 |
| 순번 | 출처, 비트 폭, 중복·순서 역전 정책 |
| 타임스탬프 | clock domain, tick, age 의미 |
| 무결성 | link CRC + 필요 시 application CRC/MAC |
| 시간 초과 | deadline과 stale 응답 |
| 상태 권한 | 메시지를 수락할 수 있는 상태 |
| ACK | received/accepted/applied/rejected |
| 고장 응답 | counter, record, 안전 상태 |
| 검증 | 시험 ID, 증거, commit SHA |

### 13.3 고장 주입 행렬

| 시험 ID | 고장 주입 | 기대 동작 |
|---|---|---|
| COM-01 | 잘린 프레임/EOF 누락 | 폐기, 재동기화, 횟수 기록 |
| COM-02 | 잘못된 escape | 거부, parser 메모리 상한 유지 |
| COM-03 | payload length 초과 | 메모리 접근 전에 거부 |
| COM-04 | CRC bit 변조 | 거부, mailbox 불변 |
| COM-05 | 지원하지 않는 major version | 거부 |
| COM-06 | 예약 flag 설정 | 거부 |
| COM-07 | 중복 sequence | 중복 적용 금지 |
| COM-08 | 과거/재전송 sequence | 거부 및 횟수 기록 |
| COM-09 | sequence 순환 | modular 비교 정확성 |
| COM-10 | timeout/stale command | 무효화, 정의된 정지/inhibit |
| COM-11 | RX burst/queue full | 상한 내 폐기, FOC deadline miss 방지 |
| COM-12 | UART overrun/framing/parity | 해당 프레임 폐기, 재동기화 |
| COM-13 | RS-485 driver 2개 동시 활성 | 설계상 bus contention 방지 |
| COM-14 | UART TC 전 DE 해제 | 잘린 byte 검출 |
| COM-15 | CAN timing/termination 오류 | 오류 counter 확인 가능 |
| COM-16 | CAN bus-off | TX inhibit, 기록, 제한된 복구, disarmed |
| COM-17 | bus-off 반복 | 재시도 예산 소진, lockout |
| COM-18 | 고우선순위 CAN burst | 저우선순위 지연 측정 |
| COM-19 | DMA ownership 위반 | consumer가 snapshot 거부 |
| COM-20 | parameter block 손실/순서 변경 | 중단/재시도, active record 불변 |
| COM-21 | CRC 정상이나 범위 초과 command | application reject |
| COM-22 | fault latch 중 command | 거부, latch 유지 |
| COM-23 | 원격 fault-clear 요청 | 거부, 상태 전이 없음 |
| COM-24 | timeout 뒤 link 복구 | drive는 DISARMED 유지 |
| COM-25 | link ACK이나 command 미적용 | applied로 오표시 금지 |
| COM-26 | firmware update 중단 | recovery/rollback, arm 금지 |

### 13.4 타이밍·부하 증거

| 항목 | 기록할 증거 |
|---|---|
| UART 처리량 | bytes/s, frame 길이, escaping, turnaround |
| RS-485 DE | UART TC 및 transceiver timing 대비 waveform |
| CAN bus load | message matrix, worst-case stuffing/retry 가정 |
| CAN 응답 시간 | priority, burst, jitter, blocking, deadline |
| CAN FD timing | nominal/data rate, sample point, clock/cable margin |
| ISR/DMA | 지연, 소유권, overrun |
| FOC 간섭 | 최대 통신 부하에서 WCET/deadline |
| 시간 초과 | 연결 끊김 주입과 검출/응답 시간 |
| 복구 | bus-off/restart 횟수/최종 상태 |
| 안전 | set/clear race, explicit arm, 자동 재개 금지 |

### 13.5 합격 확인표

- [ ] 물리계층(PHY), link framing, application protocol이 서로 분리되어 있다.
- [ ] parser는 최대 길이, timeout, escaping, 재동기화(resync)를 제한한다.
- [ ] RS-485는 UART transmission-complete(TC) 이후 DE를 해제한다.
- [ ] CAN ID, bit timing, bus load 및 최악 응답 시간(worst-case response time)을 분석했다.
- [ ] error-passive/bus-off와 제한된 복구(bounded recovery)를 검증한다.
- [ ] CAN ACK를 application 명령 완료로 오해하지 않는다.
- [ ] endian/version/length/CRC 시험 벡터(test vector)를 고정했다.
- [ ] duplicate/old/stale/replay/out-of-range command를 거부한다.
- [ ] telemetry snapshot과 DMA buffer 소유권(ownership)이 보장된다.
- [ ] 통신 부하가 10장 FOC deadline을 침범하지 않는다.
- [ ] parameter transfer는 active parameter를 부분 갱신하지 않는다.
- [ ] 통신에는 FAULT_LATCH clear/PWM enable 권한이 없다.
- [ ] link 복구 뒤 새 explicit arm 전까지 DISARMED 상태를 유지한다.
- [ ] 실제 설정은 근거가 확인되지 않으면 TBD로 유지한다.

### 13.6 호스트/SIL 시험 실행 절차

아래 절차는 byte-buffer parser, protocol service, command state policy를 대상으로 하는 **호스트 시험 또는 명시적 모델 기반 SIL 절차**다. 실물 버스 연결·보드 결합·전원 인가·모터 구동을 포함하지 않는다.

1. **기준선 고정:** protocol schema/version, frame 최대 길이, CRC test vector, sequence/session 규칙, message 주기·timeout, state transition과 COM-01~COM-26 기대 결과를 시험 입력으로 고정한다.
2. **정상 경로 확인:** 정상 frame의 serialize→escape→parse 왕복, 모든 필드 offset/width/endian, CRC-16/CCITT-FALSE `0x29B1`, sequence 증가·wrap, 각 ACK 상태를 확인한다.
3. **경계·손상 주입:** 최소/최대/초과 길이, 잘린 frame, malformed escape, CRC bit flip, 예약 flag, unknown type/version, duplicate·old·half-range sequence, timeout 경계 전후를 결정론적으로 주입한다.
4. **자원·스케줄 주입:** RX burst, bounded queue full, DMA ownership 위반, UART overrun, CAN FIFO overflow, 높은 우선순위 CAN burst를 모델로 주입하고 메모리 상한·drop counter·FOC deadline 보호를 확인한다.
5. **권한·복구 확인:** DISARMED/ARM_PENDING/ARMED_IDLE/RUNNING/FAULT_LATCH 각 상태에서 command·arm·clear 요청을 시험한다. bus-off/timeout 뒤 link가 복구되어도 이전 setpoint 자동 재개와 통신 요청에 의한 fault clear가 발생하지 않아야 한다.
6. **결과 보존:** 입력 seed, frame bytes, expected/actual, counter, state trace, 실행 도구·버전, commit SHA를 기록한다. 호스트/SIL 통과를 실제 UART 파형·CAN 신호 무결성·EMC·절연·안전 검증으로 확대 해석하지 않는다.

**합격 기준:** malformed/oversize/stale/replay frame은 control mailbox를 바꾸지 않고, 유효하지 않은 명령은 적용되지 않으며, 큐·버퍼 사용량은 상한을 넘지 않는다. 통신 오류·복구는 drive를 DISARMED 또는 분석된 safe state로 유지하고, 명시적 arm 전 자동 재개하지 않는다. 정확한 AEL-002 timeout·stop profile과 FOC deadline은 실제 요구사항·모델 검증 전까지 TBD다.

## 14. AEL-002 적용 상태 — TBD 유지

| 항목 | 상태 | 확정 근거 |
|---|---|---|
| UART 주변장치·인스턴스 | TBD | 정확한 MCU/pin mux/SDK |
| RS-485 트랜시버 | TBD | BOM/schematic/datasheet |
| RS-485 커넥터·A/B 극성 | TBD | schematic/실물 리비전 |
| DE/RE GPIO·극성 | TBD | pin map/transceiver truth table |
| UART baud·설정 | TBD | peer 요구사항/clock budget |
| CAN controller·transceiver | TBD | 선정 MCU/SDK/BOM |
| CAN 커넥터·핀 배열 | TBD | schematic/실물 검사 |
| 명목·데이터 bit rate | TBD | topology/cable/clock/peer |
| CAN ID 할당 | TBD | message matrix/priority analysis |
| 네트워크 토폴로지·노드 수 | TBD | 시스템 요구사항 |
| 절연·접지·실드 | TBD | safety/EMC architecture |
| 프로토콜 프로파일 | TBD | peer/product 요구사항 |
| 시간 초과·정지 프로파일 | TBD | motor/load/inertia/safety 분석 |
| 인증·키 관리 | TBD | threat model |
| SDK/driver/compiler | TBD | 정확한 타깃 source/build |

F280039C 또는 STM32G4가 후보라는 사실만으로 UART/CAN instance, pin mux, transceiver, driver, bit timing을 확정하지 않는다. 평가보드 후보가 실제 AEL-002 통신 인터페이스가 실장되었다는 증거도 아니다. 실제 AEL-002 통신 부품·배선·속도·종단·절연·timeout·stop profile은 모두 TBD / NOT MEASURED다.

**NO STACK / NO POWER.** 문서·계산·host test 계획은 보드 연결, jumper 조작, 전원 인가를 허가하지 않는다.

## 15. 출처와 추가 학습

1. Texas Instruments, [The RS-485 Design Guide (SLLA272D Rev. D)](https://www.ti.com/lit/an/slla272d/slla272d.pdf) — differential signaling, half/full duplex, driver direction, termination/stub, fail-safe.
2. Texas Instruments, [Fail-safe biasing design](https://www.ti.com/document-viewer/lit/html/SSZT656) — open/short/idle bus와 receiver bias.
3. CAN in Automation, [CAN FD — the basic idea](https://can-cia.org/can-knowledge/can-fd-the-basic-idea) — payload, BRS, arbitration/data phase, CRC.
4. CAN in Automation, [Technical documents](https://can-cia.org/cia-groups/technical-documents) — CiA 601 CAN-FD physical interface/controller/system design과 bit timing/clock tolerance.
5. ISO, [ISO 11898-1:2024 — Road vehicles — Controller area network (CAN) — Part 1: Data link layer and physical coding sublayer](https://www.iso.org/standard/86384.html) — 현재 확인된 Part 1 발행 판본이다. 이 판본은 CAN XL도 포함하므로 본 장의 Classical CAN/CAN FD 범위와 구분한다. 이전 ISO 11898-1:2015를 최신 판본으로 인용하지 않는다. 표준 원문은 정식 판본과 정오표를 확인한다.
6. Microchip, [MCP25xxFD Family Reference Manual](https://ww1.microchip.com/downloads/en/DeviceDoc/MCP251XXFD-CAN-FD-Controller-Module-Family-Reference-Manual-20005678B.pdf) — CAN FD controller의 TEC/REC와 error-active/error-passive/bus-off 구현 예. 2015 edition과 해당 controller family에 한정된 구현 참고자료다.
7. TI, [ISO15/ISO35 RS-485 transceiver datasheet](https://www.ti.com/lit/ds/symlink/iso15.pdf) — half/full-duplex topology, enable pins, termination application example. 해당 부품군의 예시이지 AEL-002 BOM 근거가 아니다.
8. TI, [RS-485 transceiver FAQ](https://www.ti.com/document-viewer/lit/html/SSZT500) — termination, cable impedance matching에 대한 보조 설명.
9. CAN in Automation, [CiA 601 series: CAN FD guidelines and recommendations](https://can-cia.org/can-knowledge/cia-601-series-can-fd-guidelines-and-recommendations) — physical interface, controller, system design, clock tolerance와 bit-timing evaluation. Technical report와 later drafts의 publication status를 구분한다.
10. ISO, [ISO 11898-2:2026 — Road vehicles — Controller area network (CAN) — Part 2: High-speed physical medium attachment (PMA) sublayer](https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/09/06/90697.html) — 2026년 5월 발행된 고속 CAN 물리 인터페이스 판본. ISO 11898-2:2024는 철회된 판본이므로 최신 규범 근거로 쓰지 않는다.
11. Texas Instruments, [Top Design Questions About Isolated CAN Bus Design (SLLA486C Rev. C)](https://www.ti.com/lit/an/slla486c/slla486c.pdf) — CAN 버스 종단, 물리적 양 끝 배치, 반사와 분할 종단의 설계 설명. 절연형 CAN 응용 문서이며 AEL-002 특정 부품 선정 근거는 아니다.
12. Texas Instruments, [TCAN1043xx-Q1 Automotive Low-Power Fault Protected CAN Transceiver with CAN FD and Wake datasheet (SLLSEV0G Rev. G)](https://www.ti.com/lit/ds/symlink/tcan1043-q1.pdf) — CAN 종단·stub 설명의 제조사 부품 예시. AEL-002에 해당 부품이 선정되었다는 뜻은 아니다.\n13. Texas Instruments, [AM64x MCU+ SDK 11.00.00.15 — CANFD (HLD)](https://software-dl.ti.com/mcu-plus-sdk/esd/AM64X/11_00_00_15/exports/docs/api_guide_am64x/DRIVERS_CANFD_HLD_PAGE.html) — bit-rate/sample-point 계산, termination, Transceiver Delay Compensation과 controller별 레지스터 인코딩 예시. AM64x 구현 문서이며 AEL-002 MCU/SDK의 기능이나 설정을 입증하지 않는다.

일반 원리 출처는 AEL-002의 실제 MCU peripheral, transceiver, pin mux, wiring, network bit rate, isolation, SDK integration을 입증하지 않는다.

## 16. 장 완료 기준

- [ ] UART 8-N-1 프레임의 전송 bit 수와 처리량을 계산한다.
- [ ] UART와 RS-485가 서로 다른 계층이라는 점을 설명한다.
- [ ] RS-485 DE/RE 방향 제어와 UART TC 순서를 설명한다.
- [ ] 종단·유휴 bias·stub를 네트워크 수준에서 검토한다.
- [ ] CAN 중재와 ACK의 의미를 설명한다.
- [ ] Classical CAN/CAN FD payload, BRS, bit timing을 설명한다.
- [ ] 평균 bus load와 최악 응답 시간 분석의 차이를 설명한다.
- [ ] error-passive/bus-off와 제한된 복구를 구분한다.
- [ ] endian/version/length/CRC wire schema를 정의한다.
- [ ] sequence wrap, timestamp clock domain, timeout을 처리한다.
- [ ] command/telemetry/diagnostic/parameter/update 서비스를 분리한다.
- [ ] received/accepted/applied ACK를 구분한다.
- [ ] 통신으로 fault latch를 clear하거나 PWM을 직접 허가하지 않는다.
- [ ] DMA buffer ownership과 FOC deadline을 보호한다.
- [ ] 실제 AEL-002 설정은 근거가 없으면 TBD / NOT MEASURED로 유지한다.

**현재 판정:** Chapter 12는 통신·진단 아키텍처, 가상 계산, 상태기계, fault injection 및 검증 템플릿을 정의한다. 실제 AEL-002 통신 하드웨어/배선/SDK 구현, target firmware build, bus timing measurement, SIL/HIL 또는 hardware validation을 수행했다고 주장하지 않는다.

**안전 상태: NO STACK / NO POWER.**
