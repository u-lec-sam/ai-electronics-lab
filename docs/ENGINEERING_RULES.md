# 공학 설계 규칙

1. 모든 설계의 성숙도를 개념(concept), 예비(preliminary), 검증(verified), 출시(released) 중 하나로 표시한다.
2. 핀 번호, 패키지 풋프린트, 정격 또는 대체 기능 매핑을 추측하지 않는다.
3. 정확한 주문 가능 부품, 패키지, 데이터시트 개정, 레퍼런스 매뉴얼 및 정오표를 확인한다.
4. 전원 트리, 최악 조건 전류, 레귤레이터 손실, 커패시터 요구사항과 보호 전략을 기록한다.
5. 리셋, 부트 설정, 프로그래밍/디버그 접근, 디커플링 및 미사용 핀을 확인한다.
6. 인터페이스 전압, 풀업, 종단, ESD 및 커넥터 핀 배열을 검증한다.
7. 실제 커밋된 네이티브 파일에서 KiCad ERC/DRC를 실행하기 전에는 통과했다고 주장하지 않는다.
8. 정확한 startup 파일, 링커 스크립트, SDK/HAL 및 컴파일러 설정 없이 펌웨어 빌드를 완료했다고 주장하지 않는다.
9. 저장소의 공개 파일과 이력은 누구나 볼 수 있다. **public repository**에 **secrets** 또는 재배포 권한이 없는 파일을 커밋하지 않는다.
10. AI가 생성한 하드웨어·펌웨어는 독립 검토와 시험 전까지 초안으로 취급한다.
11. 회로도, 레이아웃, BOM, 풋프린트, 열 및 제조 검토가 끝나기 전에는 보드를 제작하지 않는다.
12. 실제 측정이 필요한 값은 만들어내지 않는다. DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED, MEASURED를 분리한다.
13. CI에서 건너뛴 검사는 통과로 보고하지 않는다. 모든 결과는 정확한 커밋 SHA와 연결한다.
14. 현재 AEL-002 NO STACK / NO POWER 제한을 준수한다.

15. 제품 설계 요청은 교육 자료보다 요구사항 추적, 시스템 블록도, 계산서, 회로도, PCB, BOM 및 검증 증거를 우선 산출한다.
16. 제조사 reference design/EVM 회로는 근거·벤치마크로만 사용한다. 해당 파일을 AEL 자체 회로도나 검증된 제품 회로로 오인하지 않는다.
17. native KiCad schematic/PCB가 실제 존재하고 CLI 검사 결과가 정확한 SHA에 연결되기 전에는 ERC/DRC 완료를 주장하지 않는다.
18. 입력 전압, 출력 전력, 모터/부하, 냉각, isolation category, EMC/safety requirements가 미정이면 전력 소자·퓨즈·DC-link·절연 부품 정격을 임의로 확정하지 않는다.

19. PCB connectivity validation must compare every connected native PCB pad directly with the netlist exported from the native schematic in the same CI run; a duplicated hard-coded expected map alone is not evidence that the schematic and PCB agree.


20. **수식 가독성 규칙:** 사용자용 한국어 문서와 채팅에서는 raw LaTeX 명령어만 제시하지 않는다. Unicode/일반 텍스트 수식을 기본으로 쓰고, 각 수식에 한국어 읽기·기호 정의·단위·적용 조건을 제공한다. 복잡한 LaTeX는 보조 렌더링으로만 사용하고 동일한 일반 텍스트 수식을 병기한다. 기존 수식을 바꿀 때는 첨자·부호·괄호·단위·조건을 보존하며 의미 검토 없이 일괄 치환하지 않는다.

21. **GitHub 문서 가독성:** 한국어 우선, 모바일에서 읽기 쉬운 짧은 문단과 최소 열 표를 사용한다. 모든 주요 이론·법칙·부품 특성에는 학습 이유, 실제 설계 적용, 확인 방법과 적용 한계를 설명한다. 세부 기준은 docs/GITHUB_DOCUMENTATION_STANDARD.md를 따른다.
22. **상시/상황별 운영 확인:** 매 작업마다 기본 브랜치·작업 HEAD·PR #3·exact-head CI·공통 운영 문서·안전 제한·최근 미완료 상태를 확인한다. 작업 유형별 기술 자료는 운영 확인 매트릭스에 따라 추가 확인한다. 조회 실패/빈 결과는 미확인으로 보고한다.

23. GitHub Actions 검증은 exact SHA와 event type을 확인한다. commit check-runs에서 run ID를 찾고 workflow run의 head_sha·event·status·conclusion 및 모든 job을 검사한다. PR-triggered run 조회가 비었다고 Push CI가 없다고 판단하지 않는다.


24. **실제 회로 우선 / 문서-산출물 분리:** AEL 프로젝트에서 문서·조사·아키텍처·CI 테스트의 완료를 실제 회로 구현 완료로 계산하지 않는다. KiCad 회로 블록은 네이티브 심볼/부품, 전기 핀, 와이어/네트, 값, 계층 통합이 존재할 때만 “캡처”로 인정한다. 상태를 계획/심볼 배치/배선·넷리스트/ERC/DRC/PCB 배선으로 분리한다.
25. **대화 약속의 GitHub 지속성:** 사용자 지시·개선점·기술 결정은 GitHub 커밋과 변경 파일 재조회가 확인되기 전까지 기록 완료로 말하지 않는다. 버튼이나 후속 프롬프트 제시는 저장소 반영을 대체하지 않는다.
26. **제품 설계 우선순위:** AEL-002의 활성 우선순위는 실제 CTRL-01 제어보드 회로 완성 및 CTRL-02 PWM/Trip, CTRL-03 Current/Voltage AFE의 네이티브 계층형 KiCad 구현이다. 문서와 CI 유지보수는 회로 구현을 대체하거나 장시간 지연시켜서는 안 된다.


## 무료 운영 원칙 — 2026-12-04

- 기본 비용 정책은 **NO-CHARGE**다. 사용자의 명시적인 사전 승인 없이 유료 API, 유료 플랜/구독, 크레딧 구매, 유료 SaaS, 결제 수단 등록, 유료 업그레이드 또는 자동 갱신이 가능한 무료 체험을 시작하지 않는다.
- GitHub 저장소와 Actions는 현재 계정의 무료 사용량·보관·동시성 한도 안에서 우선 사용한다. 한도 초과가 예상되거나 확인되면 유료 전환 대신 작업 분할, 실행 빈도/중복 최적화, 캐시 및 무료 대안을 검토하고 필요 시 작업을 보류한다.
- 공식 데이터시트, 공개 표준 요약, 무료 문서, 오픈소스 도구와 무료 실행 환경을 우선한다. 라이선스·사용량·제한 조건을 확인하지 못한 서비스는 무료라고 가정하지 않는다.
- 비용이 발생할 수 있는 외부 서비스 연결, 플랜 변경, 결제·크레딧 사용, 유료 리소스 생성은 사용자의 별도 명시 승인 전에는 수행하지 않는다. 기존 무료 계정의 정상 범위를 넘어서는 권한·과금 설정도 변경하지 않는다.
- 무료 환경에서 검증이 불가능하거나 한도에 걸린 경우 정확한 제한과 미완료 검증을 기록한다. 유료 전환을 완료 조건이나 기본 해결책으로 제시하지 않는다.
- 이 정책은 설계·강의·CI·자동화·조사·도구 선택 전체에 적용하며, 안전·보안·라이선스 정책과 함께 준수한다.


27. **CAD 변경의 증거 게이트:** disposable-copy 실험이 사전에 정의한 모든 수용 기준을 통과하기 전에는 추적 KiCad 파일을 수정하지 않는다. 통과 후에도 입증된 최소 속성만 변경하고, native 파일을 직접 읽는 회귀 테스트로 pad number/net/UUID/position/size/shape/drill/layers 및 기타 보존 계약을 검사한다. 변경 커밋 diff와 exact-head KiCad 결과를 별도로 확인한다. disposable 결과를 tracked-board DRC 성공으로 대체하지 않는다.



28. **네이티브 CAD 증거 계층 분리:** 논리 블록, 물리 패키지 핀맵 심볼, footprint/land-pattern 승인, PCB 배치·배선, 실물 검증을 별도 단계로 기록한다. 물리 핀맵 심볼이 존재해도 footprint/BOM/절연 안전성이 승인된 것은 아니다. 오래된 ERC/DRC 수치는 exact SHA와 run을 붙여 역사 기록으로 보존하되 현재 대시보드·허용 목록은 최신 exact artifact에 맞춘다. ERC 허용 핀과 경고 클래스는 artifact에서 재검증하고, 임의의 전원원·PWR_FLAG·pull-up·divider·ground tie로 오류를 숨기지 않는다.


29. **Isolator enable is not system safe-off:** inspect exact-head netlist pin-to-net mapping for each EN pin and local reference. EN LOW means Hi-Z, not logic LOW; an unpowered/undetermined output domain and a Hi-Z gate-driver input require separate analysis. Never infer gate-safe state from an EN=LOW net label or an F-suffix default alone. Record exact run/artifact SHA and keep gate-driver MPN, independent disable, supplies/returns, fault polarity and shutdown latency TBD until source-backed.


30. **일반 ADC 이론과 MCU별 사실의 분리:** 샘플링·양자화·RC 정착·Nyquist 식 등 일반 원리를 설명할 때는 이상 모델과 가정을 명시한다. 이를 특정 MCU의 ADC 레지스터 의미, acquisition 설정, trigger timing 또는 성능으로 전용하지 않는다. 해당 제품군·문서 개정의 공식 TRM 필드 표와 데이터시트 조건을 확보하지 못하면 관련 설계값은 TBD / NOT VERIFIED로 유지한다.
