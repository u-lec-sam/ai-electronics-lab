# F280039C VREFHI / VREFLO 기준전압 설계 검토

상태: TI 원문으로 확인한 회로 캡처 요구사항. 기준전압 모드와 외부 기준전압 소자는 미확정.

## 대상 MCU와 PZ 패키지 핀

대상은 TMS320F280039C PZ 100-pin 패키지다. TI 데이터시트 SPRSP61C Rev. C Table 5-1에서 VREFHI는 PZ 핀 24와 25, VREFLO는 핀 26과 27로 확인된다. TI는 내부/외부 기준전압 모드 모두에서 VREFHI와 VREFLO 사이에 최소 2.2 µF를 연결하고 MCU에 최대한 가깝게 배치하도록 요구한다.

현재 native schematic은 두 VREFHI 핀을 `ADC_VREFHI_TBD`로 연결하고 VREFLO는 AGND/VSSA로 반환한다. C11은 `ADC_VREFHI_TBD`와 `AGND` 사이의 2.2 µF 최소 용량 후보로 캡처했고 PCB에도 placement-only footprint와 pad-net을 반영했다. 다만 0603 footprint는 임시 CAD 후보일 뿐이다. 실제 부품 데이터시트에서 DC bias, 정격전압, 유전체, 허용오차, ESR/ESL, 온도 및 패키지를 확인해 유효 용량이 최소 2.2 µF인지 검증해야 한다. MPN은 아직 선정하지 않았다.

## 기준전압 모드 선택지

| 모드 | VREFHI 동작 / 대표 전압 | ADC 변환 범위 | 설계 주의점 |
|---|---|---|---|
| 내부 2.5 V 범위 | MCU가 VREFHI를 약 2.5 V로 구동 | 0~2.5 V | VREFHI에 외부 전압원을 구동하지 않는다 |
| 내부 3.3 V 범위 | MCU가 VREFHI를 약 1.65 V로 구동 | 0~3.3 V | ADC 변환 범위가 3.3 V라고 VREFHI 핀이 3.3 V인 것은 아니다 |
| 외부 기준전압 | VREFHI를 외부에서 구동. 데이터시트 동작 조건은 2.4 V 최소, VDDA 이하이며 2.5 V 또는 3.0 V 대표값을 제시 | VREFLO~VREFHI | 기준전압 IC 선정, 노이즈/정확도/온도/기동 시퀀스 검토 필요 |

TI F2800x Hardware Design Guide SPRACZ9A Rev. A §3.3.3은 내부 기준전압의 경우 0~3.3 V 변환 범위에서 VREFHI 출력이 약 1.65 V, 0~2.5 V 범위에서는 약 2.5 V임을 설명한다. 외부 모드에서는 VREFHI에 외부 기준전압을 공급하며 VREFHI/VREFLO 사이의 2.2 µF 커패시터가 필요하다. 세부 전압 제한은 대상 MCU 데이터시트를 최종 기준으로 삼는다.

## 펌웨어와 아날로그 프런트엔드 계약

- DriverLib의 `ADC_setVREF()`가 내부/외부 모드와 2.5 V / 3.3 V 변환 범위를 설정한다. 외부 모드에서는 range 인자가 무시된다.
- TI DriverLib 문서는 이 MCU의 ADC 기준전압 설정이 모든 ADC 인스턴스에 공통으로 적용됨을 명시한다. ADC 모듈마다 서로 다른 기준전압 모드를 설정하지 않는다.
- 기준전압 모드를 고르기 전에 센서 full-scale, 전류/전압 분압비, ADC 채널, acquisition window, 소스 임피던스, 증폭기 settling, clamp leakage, anti-alias filter와 calibration 요구를 확정해야 한다.
- VREFHI는 VDDA + 0.3 V보다 낮게 유지해야 한다. 이는 절대 동작 경계이지 설계 목표 전압이 아니다.
- VREFLO는 VSSA/AGND로 반환한다. AGND와 GND를 PCB에서 연결할지는 별도 귀환전류/레이아웃 검토 사항이며 현재 임의로 연결하지 않았다.

## 출시 전 남은 검증 항목

1. 센서 전압 범위, 필요한 정확도, calibration 구조를 확정한 후 내부/외부 기준전압 모드를 선택한다.
2. 외부 모드라면 기준전압 IC의 초기 정확도, 온도 드리프트, 출력 노이즈, 부하 안정성, 소스 임피던스, 기동 및 고장 동작을 확인한다.
3. C11의 실제 MPN/패키지를 선정해 관련 DC bias와 온도에서 유효 용량이 최소 2.2 µF인지 확인하고 정격전압/수명 조건을 검증한다.
4. 정확한 commit에서 schematic netlist, pin-to-net, PCB pad-net, ERC 및 placement DRC를 다시 실행한다.
5. C2000Ware 26.02.00.00.LTS 설치 및 export 권한이 확인되면 정확한 TMS320F280039C / F28003x_100PZ SysConfig 프로젝트를 생성하고 검토한다. 현재 SysConfig 생성이나 target build를 완료했다고 주장하지 않는다.

## 정확한 KiCad 캡처 검증 결과

PR CI #46808670972, SHA `0dd9c49f46c0244023503c7f8b80c5c7482904b9`에서 schematic pin-net 47/47, PCB pad-net 47/47, ERC 오류 0/경고 0, DRC 기하 위반 0, 배치 단계 미배선 pad island 40개, footprint 오류 0을 확인했다. 보고서 artifact ID는 15570271887이다. 이 검증은 회로도/netlist 및 무동박 배치 PCB의 기하 검증에 한정되며 C11의 유효 용량, 실제 MPN, 배선, EMC, 전기적 동작 또는 전원 인가를 검증하지 않는다.

**NO STACK / NO POWER.** 문서와 schematic/placement 단계만 진행했다. 실물 조립, 전원 인가, 모터 구동 및 로컬 장치 접근은 하지 않는다.

## 공식 근거 자료

- TI SPRSP61C Rev. C, *TMS320F28003x Real-Time Microcontrollers*, Table 5-1 및 §6.13.3.2.1: https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf
- TI SPRACZ9A Rev. A, *F2800x C2000 Real-Time MCU Series Hardware Design Guide*, §3.3.3: https://www.ti.com/lit/an/spracz9a/spracz9a.pdf
- TI C2000 DriverLib F28003x ADC API, `ADC_setVREF`, `ADC_ReferenceMode`, `ADC_ReferenceVoltage`: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/adc.html


## 배치 개선 상태

앞선 netlist 검증 이후 C11을 PCB 좌표 (91,108)에 배치하고 180° 회전해 VREFHI 네트 pad 1이 U1의 VREFHI 핀 24/25를 향하도록 변경했다. 이는 로컬 bypass 경로를 짧게 만들기 위한 배치 개선이다. PCB blob이 이전 KiCad 검증 이후 변경됐으므로 새 위치의 ERC/DRC 기하 검증은 새 정확한 HEAD에서 다시 확인해야 한다. 동박/배선은 추가하지 않았다.
