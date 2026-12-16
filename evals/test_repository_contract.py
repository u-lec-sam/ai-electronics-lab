"""Guard critical AI Electronics Lab repository and operating contracts."""
from pathlib import Path
import importlib.util
import csv

import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryContractTests(unittest.TestCase):
    def test_canonical_operating_documents_exist(self):
        required = [
            "README.md",
            "docs/ARCHITECTURE.md",
            "docs/ENGINEERING_RULES.md",
            "docs/RECURSIVE_IMPROVEMENT.md",
            "docs/RESEARCH_NOTES.md",
            "docs/ONE_BUTTON_OPERATOR_LOOP.md",
            "memory/README.md",
            "memory/PROJECT_STATE.md",
            "evals/README.md",
            "docs/LANGUAGE_POLICY.md",
            "docs/LANGUAGE_AUDIT.md",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_user_facing_progress_summary_contract_is_explicit(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        )
        for required in (
            "작업 요약:",
            "이어가기 버튼 바로 위",
            "이번 응답에서 실제로 수행",
            "pending",
            "조회 불가",
            "GitHub 기록 완료",
        ):
            with self.subTest(required=required):
                self.assertIn(required, operator)

    def test_recursive_loop_and_evidence_gates_are_documented(self):
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        for stage in (
            "read", "baseline", "diagnose", "propose",
            "test", "review", "integrate", "record",
        ):
            with self.subTest(stage=stage):
                self.assertIn(stage, protocol)
        self.assertTrue(
            "must not be self-approved" in protocol
            or "자기 승인할 수 없는 변경" in protocol
        )
        self.assertTrue("model weights" in protocol or "모델 가중치" in protocol)

    def test_one_button_contract_has_single_active_next_task(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        bilingual_requirements = (
            ("run next task", "다음 작업 실행"),
            ("active next task", "활성 다음 작업"),
            ("acceptance criteria", "완료 기준"),
            ("refresh github", "최신 github"),
            ("not a background daemon", "백그라운드 데몬이 아닙니다"),
            ("do not access my local device", "로컬 장치"),
        )
        for english, korean in bilingual_requirements:
            with self.subTest(english=english, korean=korean):
                self.assertTrue(
                    english in operator or korean in operator,
                    f"missing both language forms: {english} / {korean}",
                )
        self.assertIn("접근하지 않습니다", operator)
        self.assertIn("docs/language_policy.md", operator)
        active_section = operator.split("## 활성 다음 작업", 1)[1].split(
            "## canonical continuation prompt", 1
        )[0]
        self.assertEqual(
            sum(line.startswith("### ") for line in active_section.splitlines()),
            1,
            "operator loop must expose exactly one active task heading",
        )

    def test_korean_first_language_policy_is_canonical(self):
        policy_path = ROOT / "docs/LANGUAGE_POLICY.md"
        self.assertTrue(policy_path.is_file())
        policy = policy_path.read_text(encoding="utf-8")
        self.assertIn("기본 언어:** 한국어", policy)
        self.assertIn("영어 원문을 유지", policy)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("한국어가 기본 언어", readme)
        self.assertIn("저장소 지도", readme)
        self.assertIn("docs/LANGUAGE_AUDIT.md", readme)
        self.assertIn("projects/002-modular-servo-drive/README.md", readme)
        chapter19 = (
            ROOT / "docs/academy/19-parameter-store-schema-integrity-and-rollback-verification.md"
        ).read_text(encoding="utf-8")
        self.assertIn("# 19장 —", chapter19)
        self.assertIn("62바이트", chapter19)

    def test_chapter13_korean_first_contract_preserves_engineering_invariants(self):
        chapter = (
            ROOT / "docs/academy/13-system-integration-and-verification-architecture.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## 4. 종단 간 제어 타이밍 예산", chapter)
        self.assertIn("## 5. 인터페이스 계약", chapter)
        self.assertIn("## 6. 고장에서 안전 상태까지의 추적", chapter)
        self.assertIn("## 7. 시험 아키텍처", chapter)
        self.assertIn("## 13. 출처 교차검증", chapter)
        self.assertIn("T_{sample\\to active}=t_u-t_s", chapter)
        self.assertIn("Fault_{next}=Fault_{set}", chapter)
        self.assertIn("NO STACK / NO POWER", chapter)
        self.assertIn("TIM-001", chapter)
        self.assertIn("INT-16", chapter)
        self.assertIn("IEEE 1012-2024", chapter)
        self.assertIn("977056cc0a5562ced3308bf2225f7df6ecae69ac", (
            ROOT / "memory/PROJECT_STATE.md"
        ).read_text(encoding="utf-8"))

    def test_chapter16_korean_first_current_loop_contract(self):
        chapter = (
            ROOT / "docs/academy/16-pmsm-foc-current-loop-design-and-tuning.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## 2. 축간 결합 보상(Decoupling)", chapter)
        self.assertIn("## 4. PI 이산화:", chapter)
        self.assertIn("## 7. ADC-to-PWM 지연과 위상 여유", chapter)
        self.assertIn("## 12. Host/SIL 검증 전략", chapter)
        self.assertIn("## 13. 고장 주입 행렬", chapter)
        self.assertIn("K_p=\\frac{L}{2T_d}", chapter)
        self.assertIn("K_i=\\frac{R}{2T_d}", chapter)
        self.assertIn("V_{lim,ideal}=\\frac{V_{dc}}{\\sqrt3}", chapter)
        self.assertIn("FI16-20", chapter)
        self.assertIn("FOC-IL-008", chapter)
        self.assertIn("IEC 61800-5-1:2022", chapter)
        self.assertIn("IEC 61800-5-2:2016+AMD1:2026 CSV", chapter)
        self.assertIn("https://imperix.com/doc/implementation/pi-controller", chapter)
        self.assertIn("TBD", chapter)
        self.assertIn("NO STACK / NO POWER", chapter)
        self.assertIn("실제 AEL-002 모터 파라미터", chapter)
        self.assertNotIn("rotor-frame stator current", chapter)
        self.assertNotIn("SIL plant should include:", chapter)
        self.assertNotIn("voltage command never exceeds", chapter)


    def test_chapter16_delay_and_cross_domain_contract(self):
        chapter = (
            ROOT / "docs/academy/16-pmsm-foc-current-loop-design-and-tuning.md"
        ).read_text(encoding="utf-8")
        for invariant in (
            "지연 예산의 경계와 중복 계상 방지",
            "T_{d,event}",
            "T_{d,eq}",
            "aperture 중심",
            "군지연",
            "대역폭 역수나 10–90% 정착 시간",
            "연속시간 근사에서 ZOH를",
            "전류 루프를 속도 루프보다 약 5~10배 빠르게",
            "FOC-IL-001", "FOC-IL-012", "FI16-01", "FI16-25",
            "3개의 INA240 인라인 채널", "GPIO23", "U16", "U12", "U4", "R79",
            "NO STACK / NO POWER", "TBD",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertIn("H_{ZOH}(j\\omega)", chapter)
        self.assertIn("10장", chapter)
        self.assertIn("15장", chapter)


    def test_chapter11_korean_first_embedded_c_contract(self):
        chapter = (
            ROOT / "docs/academy/11-embedded-c-architecture-and-robust-firmware.md"
        ).read_text(encoding="utf-8")
        for required in (
            "## 2. 정수형·범위·signedness",
            "## 4. 고정소수점(fixed-point)과 Q 형식",
            "## 6. 메모리 모델(memory model)",
            "## 7. const, volatile, atomic",
            "### 12.0 C 표준·구현 정의 동작·ABI 계약",
            "## 11. 단위 시험 경계(test seam)와 호스트 시험",
            "## 17. 검증 서식",
            "## 19. 장 완료 기준",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        for invariant in (
            "INT32_MAX", "INT32_MIN", "UINT32_MAX", "_Atomic",
            "<stdatomic.h>", "atomic_load_explicit", "memory_order_release",
            "memory_order_acquire", "atomic_is_lock_free", "RB_SIZE 8U",
            "FAULT_ADC_OVERRUN", "PAR-10", "FW-12", "NO STACK / NO POWER",
            "https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/integers-int/int32-c/",
            "https://en.cppreference.com/w/c/atomic/memory_order",
            "https://www.ti.com/tool/C2000-CGT",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertIn("정의되지 않은 동작(undefined behavior, UB)", chapter)
        self.assertIn("DMA는 C11 thread가 아니므로", chapter)
        self.assertIn("실제 AEL-002 fixed-point Q format과 scaling", chapter)
        self.assertIn("MCU 주문 코드·실리콘 리비전", chapter)

    def test_chapter12_korean_first_communications_contract(self):
        chapter = (
            ROOT / "docs/academy/12-embedded-communications-and-diagnostics.md"
        ).read_text(encoding="utf-8")
        for required in (
            "## 3. RS-485 차동 물리계층과 반이중 통신",
            "### 4.2 CAN 물리계층과 종단",
            "### 4.3 비파괴 중재",
            "## 5. CAN 오류 능동·수동 상태, bus-off와 복구",
            "## 6. 프레이밍·직렬화·바이트 순서·버전·길이·CRC",
            "## 7. 순번·타임스탬프·시간 초과·오래된/재전송 프레임 거부",
            "### 13.3 고장 주입 행렬",
            "### 13.6 호스트/SIL 시험 실행 절차",
            "COM-01", "COM-26", "NO STACK / NO POWER",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        for invariant in (
            "8-N-1", "115200 baud", "120 Ω", "60 Ω", "0.211",
            "11-bit", "29-bit", "64 byte", "17 bit", "21 bit",
            "TEC", "REC", "0x1021", "0x29B1", "uint16_t",
            "312000", "62.4", "30,000 µs", "DISARMED",
            "ISO 11898-1:2024", "ISO 11898-2:2026",
            "SLLA272D", "SLLA486C", "tQ = BRP_divisor / f_CANCLK",
            "4-wire full-duplex", "한 지점에서만 구성",
            "Transmitter Delay Compensation(TDC)", "AM64x MCU+ SDK 11.00.00.15",
            "TBD", "TBD / NOT MEASURED",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertNotIn("260000", chapter)
        self.assertNotIn("52\\%", chapter)
        self.assertNotIn("평균 52%", chapter)
        self.assertIn("CAN ACK는 최소 한 node가 frame을 정상 수신했다는 link-level 확인", chapter)
        self.assertIn("통신 명령은 FAULT_LATCH를 직접 clear하거나 PWM enable을 set할 수 없다.", chapter)
        self.assertIn("실제 AEL-002 통신 하드웨어/배선/SDK 구현", chapter)

    def test_chapter14_korean_first_power_semiconductor_contract(self):
        chapter = (
            ROOT / "docs/academy/14-power-semiconductors-and-gate-driver-architecture.md"
        ).read_text(encoding="utf-8")
        for required in (
            "## 3. 게이트 전하(gate charge)와 Miller plateau",
            "## 5. 데드타임(deadtime)과 직류단 단락(shoot-through)",
            "## 6. 게이트 드라이버 토폴로지와 바이어스 전원",
            "## 7. UVLO·Miller 클램프·OCP·DESAT·완만한 턴오프",
            "## 11. AEL-002 게이트 구동 요구사항 서식",
            "## 12. 검증 행렬(verification matrix)",
            "## 13. 공식·전문 출처 교차검증",
            "GD-01", "GD-15", "NO STACK / NO POWER",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        for invariant in (
            "I_{G,avg}",
            "Q_{GD}",
            "C_{GD,eff}",
            "t_{dead,min}",
            "Q_{total}=Q_G+I_{QBS}t_{ON}+Q_{LS}+Q_{leak}+Q_{other}",
            "C_{BOOT}",
            "V_L=L_{stray}",
            "P_{sw}=(E_{on}+E_{off})f_{sw}",
            "P_{gate}",
            "100 ns",
            "280nF",
            "7.768 W",
            "72 mW",
            "SLUA618A",
            "SLUAAM3",
            "STGAP4S",
            "IEC 61800-5-1:2022",
            "TBD / NOT MEASURED",
            "NOT AUTHORIZED",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertIn("실제 부품을 선택할 때는 정확한 부품 번호의 데이터시트", chapter)
        self.assertIn("이 장은 해당 시험을 승인하거나 수행하지 않는다.", chapter)
        self.assertNotIn("undefined\n", chapter)
        self.assertNotIn("현재 확정된 실측 사실", chapter)

    def test_chapter15_korean_first_current_sensing_contract(self):
        chapter = (
            ROOT / "docs/academy/15-current-sensing-and-analog-front-end.md"
        ).read_text(encoding="utf-8")
        for required in (
            "## 2. 전류 측정 위치와 션트 구성",
            "### 2.1 저측 션트(low-side shunt)",
            "### 2.2 상 직렬 션트(inline phase shunt)",
            "### 2.3 DC 링크 션트(DC-link shunt)",
            "### 2.4 절연형 전류 측정(isolated current sensing)",
            "### 3.1 저항값과 부담 전압의 선택",
            "### 3.3 켈빈 감지와 전류·전압 단자 분리",
            "## 5. 증폭 이득·오프셋·ADC 입력 범위와 포화",
            "## 6. 에일리어싱 방지 필터와 잡음",
            "## 7. ADC 획득 구간 정착과 킥백",
            "## 8. PWM 동기 표본화와 Chapter 10 실시간 타이밍",
            "## 9. 영점·이득 보정, 상간 정합과 불확도",
            "## 10. 비교기 고속 과전류 보호와 진단 계층",
            "## 13. 고장 주입과 검증 서식",
            "## 14. AEL-002 적용 범위와 미확인 사항",
            "CS-01", "CS-16", "NO STACK / NO POWER",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        for invariant in (
            "V_{sh,pk}=I_{pk}R_{sh}",
            "P_{sh,avg}=I_{rms}^{2}R_{sh}",
            r"R(T)=R_0[1+\alpha(T-T_0)]",
            r"V_L=L_{par}\frac{di}{dt}",
            "V_{burden}=I R_{sh}",
            "V_{IN+}-V_{IN-}=I R_{sh}",
            "V_{CM,error}",
            "V_{out}=V_{ref}+G(I R_{sh}+V_{os,in})+V_{os,out}",
            r"I=\frac{V_{out}-V_{zero}}{G R_{sh}}",
            r"f_c=\frac{1}{2\pi RC}",
            r"e_n=\sqrt{4kTR}",
            r"t_{acq}\geq (N+1)\ln 2\,\tau",
            r"t_{active}\ge t_{blank}+t_{recovery}+t_{acq}+t_{guard}",
            r"u_c=\sqrt{u_1^2+u_2^2+\cdots+u_n^2}",
            "I_{trip}=V_{th}/R_{sh}",
            "SLUUBP1A",
            "SLURAY0A",
            "INA240",
            "5 mΩ",
            "20 V/V",
            "1.65 V",
            "12 A",
            "1 A hysteresis",
            "2 µs",
            "132 dB", "93 dB", "400 kHz", "9.6 µs", "9.8 µs",
            "0.20%", "250 nV/°C", "2.5 ppm/°C",
            "SPRACT6A",
            "SPRZ496E Rev. E",
            "Understanding and Using SAR ADC SPICE Micromodel",
            "TBD / NOT MEASURED",
            "https://www.ti.com/lit/ds/symlink/ina240.pdf",
            "https://www.ti.com/lit/an/spract6a/spract6a.pdf",
            "https://www.ti.com/lit/er/sprz496e/sprz496e.pdf",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertIn("이 값은 해당 EVM 회로의 문서값이며 AEL-002", chapter)
        self.assertIn("실제 trip time, CMTI, EMI", chapter)
        self.assertIn("모든 수치는 교육용 예시", chapter)

    def test_chapter10_korean_first_realtime_timing_contract(self):
        chapter = (
            ROOT / "docs/academy/10-mcu-real-time-timing-and-scheduling.md"
        ).read_text(encoding="utf-8")
        for required in (
            "## 2. 타이머 카운터와 분주기",
            "### 3.1 입력 캡처(input capture)",
            "## 4. QEP와 직교 위상 디코딩(quadrature decoding)",
            "## 5. 입력 동기화와 디지털 필터",
            "## 6. 인터럽트 구조·우선순위·지연·지터",
            "## 7. 임계 구역·원자적 스냅샷과 경쟁 조건",
            "## 8. DMA와 이중 버퍼링(double buffering)",
            "## 9. PWM 시간 기준(time-base)과 ADC 트리거",
            "## 10. 09장 센서 timestamp와 08장 Park 전기각을 하나의 시간축으로 연결하기",
            "## 11. 결정론적 스케줄링, 최악 실행 시간(WCET)과 마감 시간(deadline)",
            "## 12. 감시 타이머(watchdog)와 실행 초과 대응",
            "### F28003x Silicon Errata 적용 검토",
            "### 추가 타이밍 요구사항 행렬",
            "### 추가 소프트웨어 고장 주입 행렬",
            "## 21. 장 완료 기준",
            "NO STACK / NO POWER",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        for invariant in (
            r"f_{\mathrm{PLL}}=f_{\mathrm{ref}}\frac{N}{M}",
            r"f_{\mathrm{tick}}=\frac{f_{\mathrm{timer}}}{P}",
            r"T_{\mathrm{period}}=(R+1)T_{\mathrm{tick}}",
            r"T_{\mathrm{period}}\approx2R T_{\mathrm{tick}}",
            r"\Delta C=(C_{\mathrm{new}}-C_{\mathrm{old}})\bmod 2^N",
            r"\theta_m=2\pi\frac{C}{N_c}",
            r"\theta_e=\operatorname{wrap}_{2\pi}(p\theta_m+\theta_0)",
            r"n_{\mathrm{rpm}}=60\frac{\Delta C}{N_c\Delta t}",
            r"n_{\mathrm{rps}}=\frac{K f_t}{N_c\Delta T}",
            r"t_{\mathrm{acq}}\ge(N+1)\ln(2)\tau",
            r"f_{\mathrm{PWM}}\approx\frac{f_{\mathrm{TBCLK}}}{2R}",
            r"\hat\theta_e(t_s)=",
            r"L_{\max}=",
            r"U=\sum_i\frac{C_i}{T_i}",
            r"R_i=C_i+B_i+\sum_{j\in hp(i)}",
            "120 MHz",
            "6-channel DMA",
            "3개의 12-bit 4-MSPS ADC",
            "16 ePWM channel",
            "3 eCAP",
            "2 eQEP",
            "SPRU566V Rev. V",
            "SPRUIW9C Rev. C",
            "SPRSP61C Rev. C",
            "SPRAD12A Rev. A",
            "SPRZ496E Rev. E",
            "silicon revision 0",
            "INTxCONT",
            "ADCCLK PRESCALE > 2",
            "ADCRESULT",
            "PIEACK",
            "DCxEVTy.force",
            "PCRM=0",
            "Fast Integer Division(FID)",
            "TBD",
            "F280039C",
            "https://www.ti.com/lit/ug/spruiw9c/spruiw9c.pdf",
            "https://www.ti.com/lit/er/sprz496e/sprz496e.pdf",
            "https://www.ti.com/lit/an/sprad12a/sprad12a.pdf",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, chapter)
        self.assertIn("AEL-002 설정값이 아니다", chapter)
        self.assertIn("빌드 가능한 펌웨어가 아니다", chapter)
        self.assertIn("실제 AEL-002의 MCU", chapter)

    def test_boostxl_sens007_documentary_interface_contract(self):
        boostxl = (
            ROOT / "projects/002-modular-servo-drive/"
            "BOOSTXL_3PHGANINV_INTERFACE_AND_TEST_PLAN.md"
        ).read_text(encoding="utf-8")
        sens007 = (
            ROOT / "projects/002-modular-servo-drive/"
            "SENS007_ENABLE_AND_POWER_JUMPER_AUDIT.md"
        ).read_text(encoding="utf-8")
        for required in (
            "SPRUJ26A Rev. A",
            "5.02 release notes",
            "6.00.00.00",
            "does not list F280039C",
            "GPIO23",
            "nEn_uC",
            "nEnable",
            "3.5 A",
            "7 A RMS",
            "12-A",
            "1-A hysteresis",
            "NO POWER / NO STACK",
            "J5",
            "J6",
            "JP1",
            "JP2A/JP2B",
            "NO STACK / NO POWER",
        ):
            with self.subTest(boostxl=required):
                self.assertIn(required, boostxl)
        for required in (
            "SENS007 Rev A",
            "SPRR444A Rev A",
            "GPIO23",
            "GPIO22",
            "nEn_uC",
            "nEnable",
            "SN74LVC1G332 three-input positive-OR gate",
            "SN74LVC1G32 two-input positive-OR gate",
            "SN74AVC8T245",
            "TMP302-Q1 datasheet SLOS889C",
            "R79",
            "JP1",
            "JP2A/JP2B",
            "J101",
            "NO POWER / NO STACK",
            "NO STACK / NO POWER",
        ):
            with self.subTest(sens007=required):
                self.assertIn(required, sens007)
        self.assertNotIn("four-input OR gate", sens007)
        self.assertNotIn("SBOS488E", sens007)
        self.assertIn("No board was physically inspected", boostxl)
        self.assertIn("no physical sample inspected", sens007.lower())

    def test_public_repo_secret_boundary_is_documented(self):
        rules = (ROOT / "docs/ENGINEERING_RULES.md").read_text(
            encoding="utf-8"
        ).lower()
        self.assertIn("secrets", rules)
        self.assertIn("public", rules)

    def test_active_project_tables_have_headers_and_data(self):
        csv_paths = [
            "projects/001-stm32g0b1-sensor-io/hardware/BOM_DRAFT.csv",
            "projects/001-stm32g0b1-sensor-io/hardware/INTERFACE_PLAN.csv",
        ]
        for relative in csv_paths:
            with self.subTest(path=relative):
                with (ROOT / relative).open(
                    newline="", encoding="utf-8"
                ) as stream:
                    rows = list(csv.reader(stream))
                self.assertGreaterEqual(len(rows), 2)
                self.assertGreaterEqual(len(rows[0]), 4)
                self.assertTrue(all(cell.strip() for cell in rows[0]))

    def test_preliminary_hardware_status_is_not_misrepresented(self):
        project = (ROOT / "projects/001-stm32g0b1-sensor-io/README.md").read_text(
            encoding="utf-8"
        ).lower()
        self.assertTrue("preliminary" in project or "예비 설계" in project)
        self.assertTrue(
            "no native kicad schematic/pcb" in project
            or "네이티브 kicad 회로도/pcb" in project
        )


    def test_chapter16_cross_domain_current_loop_contract(self):
        chapter = (
            ROOT / "docs/academy/16-pmsm-foc-current-loop-design-and-tuning.md"
        ).read_text(encoding="utf-8")
        for required in (
            "### 5.5 PWM 비이상 전압 오차와 데드타임 보상",
            "### 5.6 전류 지령의 크기·변화율·운전영역 제한",
            "### 6.4 전류 샘플 유효성과 전류 재구성 관측 가능성",
            "### 6.5 독립 하드웨어 차단·고장 래치·재무장 경로",
            "### 7.3 PWM 영차 유지(ZOH)와 이산시간 주파수 응답",
            "### 7.4 전류 루프 대역폭과 외부 루프 분리",
            "H_{ZOH}(j\\omega)", "I_{dq,pk,max}",
            "FOC-IL-009", "FOC-IL-010", "FOC-IL-011", "FOC-IL-012",
            "FI16-21", "FI16-22", "FI16-23", "FI16-24", "FI16-25",
            "SPRACT7", "TIDA-00778", "SPRAD12A",
            "U16 OR", "U12 OR", "U4 active-low OE",
            "NO STACK / NO POWER", "TBD",
        ):
            with self.subTest(required=required):
                self.assertIn(required, chapter)
        self.assertIn("GPIO23", chapter)
        self.assertIn("R79", chapter)



    def test_ael002_industrial_ac_input_contract(self):
        project = (
            ROOT / "projects/002-modular-servo-drive/README.md"
        ).read_text(encoding="utf-8")
        state = (ROOT / "memory/PROJECT_STATE.md").read_text(encoding="utf-8")
        for invariant in (
            "3상 380 VAC", "단상 220 VAC", "AEL2-IN-3P380",
            "AEL2-IN-1P220", "24–48 VDC", "저전압 제어",
            "단일 SKU", "프리차지", "회생", "NO STACK / NO POWER",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, project)
        self.assertIn("3상 380 VAC", state)
        self.assertIn("단상 220 VAC", state)
        self.assertIn("BOOSTXL", state)


    def test_ael002_product_design_artifact_contract(self):
        root = (ROOT / "README.md").read_text(encoding="utf-8")
        project = (ROOT / "projects/002-modular-servo-drive/README.md").read_text(encoding="utf-8")
        architecture = (ROOT / "projects/002-modular-servo-drive/design/AEL-002_SYSTEM_AND_AC_FRONT_END_ARCHITECTURE.md").read_text(encoding="utf-8")
        controller = (ROOT / "projects/002-modular-servo-drive/design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md").read_text(encoding="utf-8")
        adr = (ROOT / "projects/002-modular-servo-drive/design/ADR-002-001-INPUT-MODULE-BOUNDARY.md").read_text(encoding="utf-8")
        pinmap_path = ROOT / "projects/002-modular-servo-drive/design/TMS320F280039C_PZ_100PIN_PINMAP.csv"
        pinmap = list(csv.DictReader(pinmap_path.read_text(encoding="utf-8").splitlines()))
        for invariant in ("3상 380 VAC", "단상 220 VAC", "네이티브 KiCad", "BOOSTXL"):
            with self.subTest(root=invariant):
                self.assertIn(invariant, root)
        self.assertNotIn("외부 24–48 VDC 버스, 3상 PMSM/BLDC 개념 설계", root)
        for invariant in ("3상 380 VAC", "단상 220 VAC", "AEL2-IN-3P380", "AEL2-IN-1P220", "design/AEL-002_SYSTEM_AND_AC_FRONT_END_ARCHITECTURE.md"):
            with self.subTest(project=invariant):
                self.assertIn(invariant, project)
        for invariant in ("P3", "P1", "650 VDC급", "프리차지", "회생", "TIDA-010025", "NO STACK / NO POWER"):
            with self.subTest(architecture=invariant):
                self.assertIn(invariant, architecture)
        for invariant in ("TMS320F280039C", "PZ 100-pin LQFP", "VREGENZ", "0.1 μF", "2.2 μF", "10 μF", "핀 번호", "GPIO0 / GPIO1", "ADCINA0", "MCAN_TX", "KiCad"):
            with self.subTest(controller=invariant):
                self.assertIn(invariant, controller)
        self.assertEqual(len(pinmap), 100)
        self.assertEqual([int(row["pin"]) for row in pinmap], list(range(1, 101)))
        by_pin = {row["pin"]: row["signal"] for row in pinmap}
        self.assertEqual(by_pin["2"], "XRSn")
        self.assertEqual(by_pin["23"], "A0,B15,C15,DACA_OUT")
        self.assertEqual(by_pin["73"], "VREGENZ")
        self.assertEqual(by_pin["79"], "GPIO0")
        self.assertEqual(by_pin["89"], "GPIO5")
        self.assertIn("Proposed", adr)
        self.assertIn("단상 220 VAC", adr)
        self.assertIn("3상 380 VAC", adr)
        self.assertNotIn("KiCad 회로도/PCB 완료", project)

    def test_ael002_native_kicad_pinmap_checkpoint(self):
        base = ROOT / "projects/002-modular-servo-drive/hardware"
        sch = base / "AEL-002_CONTROL_BOARD.kicad_sch"
        pcb = base / "AEL-002_CONTROL_BOARD.kicad_pcb"
        sym = base / "AEL_F28003x.pretty/TMS320F280039C_PZ.kicad_sym"
        fp = base / "AEL_F28003x.pretty/TMS320F280039C_PZ_LQFP100_PROVISIONAL.kicad_mod"
        for path in (sch, pcb, sym, fp):
            self.assertTrue(path.is_file(), str(path))
        symbol = sym.read_text(encoding="utf-8")
        footprint = fp.read_text(encoding="utf-8")
        mcu_symbol = symbol[symbol.index('(symbol "TMS320F280039C_PZ_1_1"'):symbol.index('(symbol "AEL_MCU:C"')]
        self.assertEqual(mcu_symbol.count('(number "'), 100)
        self.assertEqual(footprint.count('(pad "'), 100)
        board = pcb.read_text(encoding="utf-8")
        self.assertEqual(board.count('(pad "'), 126)
        self.assertIn("NO COPPER / PLACEMENT CHECKPOINT ONLY", board)
        drc_gate = (ROOT / "scripts/validate_ael002_placement_drc.py").read_text(encoding="utf-8")
        self.assertIn('"unconnected_items", "lib_footprint_mismatch"', drc_gate)
        self.assertIn("!= 40", drc_gate)
        self.assertTrue((base / "fp-lib-table").is_file())
        self.assertTrue((base / "sym-lib-table").is_file())
        self.assertIn("NO STACK / NO POWER", sch.read_text(encoding="utf-8"))
        pinmap = list(csv.DictReader((ROOT / "projects/002-modular-servo-drive/design/TMS320F280039C_PZ_100PIN_PINMAP.csv").read_text(encoding="utf-8").splitlines()))
        self.assertEqual(len(pinmap), 100)
        symbol_pin_lines = mcu_symbol.split("(pin ")[1:]
        self.assertEqual(len(symbol_pin_lines), 100)
        for row in pinmap:
            pin_line = next((line for line in symbol_pin_lines if f'(number "{row["pin"]}"' in line), None)
            self.assertIsNotNone(pin_line, row["pin"])
            self.assertIn(f'(name "{row["signal"]}"', pin_line)
            self.assertIn(f'(pad "{row["pin"]}"', footprint)
            self.assertIn(f'(pad "{row["pin"]}"', board)

        audit_rows = list(csv.DictReader((base / "F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv").open(encoding="utf-8")))
        self.assertEqual(len(audit_rows), 100)
        self.assertEqual([int(r["pin"]) for r in audit_rows], list(range(1, 101)))
        by_signal = {r["signal"]: r for r in audit_rows}
        self.assertEqual(by_signal["XRSn"]["ti_pin_type_or_default"], "I/OD")
        self.assertEqual(by_signal["VREGENZ"]["ti_pin_type_or_default"], "I")
        self.assertEqual(by_signal["TCK"]["ti_pin_type_or_default"], "I")
        self.assertEqual(by_signal["TMS"]["ti_pin_type_or_default"], "I/O")
        self.assertTrue((base / "F280039C_POWER_RESET_BOOT_DEBUG_DESIGN.md").is_file())
        self.assertTrue((base / "F280039C_CONNECTOR_CONTRACTS.md").is_file())
        prelim = (base.parent / "design/AEL-002_CONTROL_BOARD_PRELIMINARY_DESIGN.md").read_text(encoding="utf-8")
        self.assertIn("GPIO60/61", prelim)
        self.assertIn("GPIO6/7/9", prelim)

    def test_ael002_pcb_placement_netlist_checkpoint(self):
        board = (ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb").read_text(encoding="utf-8")
        for ref in ("C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11", "R1", "R2"):
            with self.subTest(reference=ref):
                self.assertIn(f'"{ref}"', board)
        self.assertIn('(net 2 "+3V3_MCU")', board)
        self.assertIn('(net 1 "+1V2_CORE")', board)
        self.assertIn("AEL_Passives:C_0805_2012Metric", board)
        self.assertNotIn("(segment ", board)
        self.assertNotIn("(zone ", board)
        vref_footprint = ROOT / "projects/002-modular-servo-drive/hardware/AEL_Passives.pretty/C_0805_2012Metric.kicad_mod"
        schematic = (ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_sch").read_text(encoding="utf-8")
        self.assertTrue(vref_footprint.is_file())
        self.assertIn('"Value" "4.7uF"', schematic)
        self.assertIn('"Footprint" "AEL_Passives:C_0805_2012Metric"', schematic)
        self.assertIn("TDK C2012X7R1A475K125AC", schematic)
        self.assertIn("MPN_STATUS", schematic)
        self.assertIn('(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05)', vref_footprint.read_text(encoding="utf-8"))
    def test_ael002_symbol_pin_type_audit_is_ci_enforced(self):
        validator = ROOT / "scripts/validate_ael002_symbol_pin_types.py"
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(
            encoding="utf-8"
        )
        self.assertTrue(validator.is_file())
        self.assertIn("python scripts/validate_ael002_symbol_pin_types.py", workflow)


    def test_rip_requires_dual_controls_and_verified_github_closeout(self):
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        )
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        )
        for invariant in (
            "Run next task",
            "Copy for new chat",
            "영속 기록은 완료 관문이다",
            "파일을 다시 읽어",
            "정확한 후보 HEAD의 CI",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, protocol)
        self.assertIn("Run next task", operator)
        self.assertIn("Copy for new chat", operator)
        self.assertIn("Do not assume 24 V, 48 V", operator)
        self.assertNotIn("separate 24-V or 48-V DC auxiliary source", operator)

    def test_operator_loop_exposes_conditional_improvement_notice_and_action(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        )
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        )
        for required in (
            "개선 가시성 및 개선 버튼 계약",
            "개선 필요:",
            "개선 효과:",
            "영향 범위:",
            "개선하기",
            "개선 사항이 없으면",
            "Run next task",
            "Copy for new chat",
            "실제 동작하는 별도 대화형 컨트롤",
            "일반 텍스트, 마크다운 링크로 대체하지 않는다",
        ):
            with self.subTest(required=required):
                self.assertIn(required, operator)
                self.assertIn(required, protocol)

    def test_ael002_auxiliary_power_architecture_is_source_neutral(self):
        design = (
            ROOT
            / "projects/002-modular-servo-drive/design/AEL-002_AUX_POWER_ARCHITECTURE_COMPARISON.md"
        ).read_text(encoding="utf-8")
        experiment = (
            ROOT
            / "docs/experiments/0006-ael002-aux-power-architecture-comparison.md"
        ).read_text(encoding="utf-8")
        topology = (
            ROOT
            / "projects/002-modular-servo-drive/design/AEL-002_LOW_VOLTAGE_POWER_TOPOLOGY_OPTIONS.md"
        ).read_text(encoding="utf-8")
        for invariant in (
            "외부 규정 3.3 V",
            "외부 규정 5 V",
            "별도 저전압 DC 보조 레일",
            "주전력 모듈의 절연 보조 출력",
            "주전원/DC-link 파생 오프라인 절연 전원",
            "+3V3_MCU",
            "+5V_IF",
            "+5V_BUS_ISO",
            "+1V2_CORE",
            "현재 정보로 A–E 중 하나를 고를 수 없다",
            "NO STACK / NO POWER",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, design)
        self.assertIn("No 24-V, 48-V or mains-derived source is assumed", experiment)
        self.assertIn("upstream source", experiment)
        self.assertIn("isolation", experiment.lower())
        self.assertIn("+5V_BUS_ISO -> ISO1042 VCC2", topology)
        self.assertNotIn("+5V_BUS -> ISO1042 VCC2", topology)
        for variant_scoped_fact in (
            "iX7NH Korean manual Ver.1.1",
            "C1/C2",
            "200–240 Vac",
            "does **not** establish that C1/C2 is a SELV/PELV",
            "Do not transfer iX7NH values to iX7M or iX700M",
            "Derating iX7M with Single Phase 230 VAC",
            "L/N to L1/L3 for main power",
            "L/N to C1/C2 for control power",
            "iX700M DRIVE 400[V] Manual Ver.1.4",
            "C1/C2 input specifications",
        ):
            with self.subTest(variant_scoped_fact=variant_scoped_fact):
                self.assertIn(variant_scoped_fact, design)

        for ix700m_evidence_boundary in (
            "DC24V/DC24G",
            "535–675 V",
            "does not establish the permitted DC input range/tolerance, input current or continuous/peak power",
            "does not label this interface C1/C2 in the shown connection diagram",
            "do not transfer the iX700M presentation's DC24V architecture to iX7NH, iX7M, or AEL-002 without exact product evidence",
        ):
            with self.subTest(ix700m_evidence_boundary=ix700m_evidence_boundary):
                self.assertIn(ix700m_evidence_boundary, design)
        self.assertIn("AEL-002 upstream source contract remains TBD", design)

    def test_ael002_c11_0805_placement_and_reference_clear_u1_courtyard(self):
        pcb = (
            ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb"
        ).read_text(encoding="utf-8")
        footprint_library = (
            ROOT / "projects/002-modular-servo-drive/hardware/AEL_Passives.pretty/C_0805_2012Metric.kicad_mod"
        ).read_text(encoding="utf-8")
        marker = '(footprint "AEL_Passives:C_0805_2012Metric"'
        start = pcb.index(marker)
        end = pcb.index("(footprint ", start + len(marker))
        c11 = pcb[start:end]
        self.assertIn('(property "Reference" "C11"', c11)
        self.assertIn("(at 90.5 107 90)", c11)
        candidate_descr = (
            'TDK C2012X7R1A475K125AC provisional candidate: '
            '4.7uF 10V X7R 0805; body 2.00 x 1.25 x 1.25 mm'
        )
        self.assertIn(candidate_descr, c11)
        self.assertIn(candidate_descr, footprint_library)
        self.assertIn('(tags "capacitor 0805 2012")', c11)
        self.assertIn('(tags "capacitor 0805 2012")', footprint_library)
        u1_left = 100.0 - 8.3
        # KiCad's +90 degree footprint rotation maps local -Y to global -X.
        # Keep the reference field left of the C11 pads and U1 copper.
        self.assertIn('(property "Reference" "C11" (at 0 -3.0 0)', c11)
        self.assertIn('(property "Reference" "REF**" (at 0 -3.0 0)', footprint_library)
        c11_reference_global_x = 90.5 - 3.0
        self.assertLess(c11_reference_global_x + 1.5, u1_left)
        expected_3d_model = "C_0805_2012Metric.wrl"
        self.assertIn(expected_3d_model, c11)
        self.assertIn(expected_3d_model, footprint_library)
        self.assertNotIn("C_0603_1608Metric.wrl", c11)
        self.assertIn('(property "Value" "4.7uF" (at 0 1.65 0)', footprint_library)

        # Provisional U1 courtyard is +/-8.3 mm around (100,100).
        # C11's 3.0 x 1.9 mm courtyard rotated 90 degrees has 0.95 mm
        # horizontal half-span; the 0.25 mm horizontal gap avoids overlap.
        c11_right = 90.5 + 0.95
        self.assertLess(c11_right, u1_left)

    def test_ci_cancels_superseded_runs_and_isolates_lian_regression(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("cancel-in-progress: true", workflow)
        self.assertIn("github.event_name", workflow)
        self.assertIn("github.event.pull_request.head.ref || github.ref", workflow)
        self.assertIn("lian-regression:", workflow)
        self.assertIn(
            "test_lian_matched_full_six_diode_waveforms_and_harmonics",
            workflow,
        )
        self.assertIn("timeout-minutes: 5", workflow)
        self.assertIn("timeout-minutes: 15", workflow)
        self.assertIn("timeout-minutes: 20", workflow)

    def test_free_first_no_charge_policy_is_explicit(self):
        required_files = (
            "docs/ENGINEERING_RULES.md",
            "docs/RECURSIVE_IMPROVEMENT.md",
            "docs/ONE_BUTTON_OPERATOR_LOOP.md",
        )
        for relative in required_files:
            with self.subTest(path=relative):
                text = (ROOT / relative).read_text(encoding="utf-8").lower()
                self.assertTrue("no-charge" in text or "과금 금지" in text)
                self.assertTrue("명시" in text and "승인" in text)
                self.assertTrue("무료" in text)

    def test_operator_response_validator_accepts_only_wired_dual_controls(self):
        validator_path = ROOT / "scripts/validate_operator_response.py"
        self.assertTrue(validator_path.is_file())
        spec = importlib.util.spec_from_file_location(
            "validate_operator_response", validator_path
        )
        validator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(validator)

        valid = """{@body const nextPrompt = "continue";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
"""
        self.assertEqual(validator.validate_response(valid), [])

        valid_with_improvement = """{@body const nextPrompt = "continue"; const improvementPrompt = "improve only the stated gap";}
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
개선 필요: improvement contract coverage
개선 효과: missing action is detected before sending
영향 범위: response validator and repository tests
<button onClick={() => GenUI.issueNewTurn(improvementPrompt)}>개선하기</button>
"""
        self.assertEqual(validator.validate_response(valid_with_improvement), [])
        valid_in_layout = """{@body const nextPrompt = "continue";}
<box>
<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>
<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>
</box>
"""
        self.assertEqual(validator.validate_response(valid_in_layout), [])

        invalid_cases = {
            "missing copy control": valid.replace(
                '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>', ""
            ),
            "wrong host action": valid.replace(
                "GenUI.copy(nextPrompt)", "GenUI.openUrl(nextPrompt)"
            ),
            "different prompt variable": valid.replace(
                "GenUI.copy(nextPrompt)", "GenUI.copy(otherPrompt)"
            ),
            "undeclared prompt": valid.replace(
                '{@body const nextPrompt = "continue";}', ""
            ),
            "duplicate run control": valid + (
                '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>'
            ),
            "prompt declared only in a different body": (
                '{@body const unrelated = "first";}\n'
                '{@body const nextPrompt = "second";}\n'
                '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>\n'
                '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>'
            ),
            "improvement explanation without button": valid_with_improvement.replace(
                '<button onClick={() => GenUI.issueNewTurn(improvementPrompt)}>개선하기</button>', ""
            ),
            "improvement button without explanation": valid_with_improvement.replace(
                "개선 필요:", "요청:", 1
            ),
            "undeclared improvement prompt": valid_with_improvement.replace(
                ' const improvementPrompt = "improve only the stated gap";', ""
            ),
            "wrong improvement action": valid_with_improvement.replace(
                "GenUI.issueNewTurn(improvementPrompt)", "GenUI.copy(improvementPrompt)"
            ),
            "controls reversed": (
                '{@body const nextPrompt = "continue";}\n'
                '<button onClick={() => GenUI.copy(nextPrompt)}>Copy for new chat</button>\n'
                '<button onClick={() => GenUI.issueNewTurn(nextPrompt)}>Run next task</button>'
            ),
            "controls separated by content": valid.replace(
                "</button>\n<button onClick={() => GenUI.copy",
                "</button>\nintervening text\n<button onClick={() => GenUI.copy",
            ),
            "trailing content after copy": valid + "trailing prose\n",
            "improvement button not terminal": valid_with_improvement + "trailing prose\n",
        }
        for case, source in invalid_cases.items():
            with self.subTest(case=case):
                self.assertTrue(validator.validate_response(source))

    def test_host_ui_evidence_levels_are_separate_from_ci(self):
        protocol = (ROOT / "docs/HOST_UI_INTERACTION_EVIDENCE.md").read_text(
            encoding="utf-8"
        )
        preflight = (ROOT / "docs/OPERATOR_RESPONSE_PREFLIGHT.md").read_text(
            encoding="utf-8"
        )
        for level in ("L1", "L2", "L3", "L4"):
            with self.subTest(level=level):
                self.assertIn(level, protocol)
                self.assertIn(level, preflight)
        self.assertIn("NOT VERIFIED", protocol)
        self.assertIn("Android app", protocol)
        self.assertIn("mobile browser", protocol)
        self.assertIn("screen recording", protocol)
        self.assertIn("호스트 action telemetry", preflight)

    def test_operator_response_validator_is_in_ci(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("python scripts/validate_operator_response.py --self-test", workflow)


    def test_academy_math_delimiter_regression_is_in_scaffold_discovery(self):
        test_file = ROOT / "evals/test_academy_math_delimiters.py"
        runner = (ROOT / "scripts/run_unittest_with_heartbeat.py").read_text(
            encoding="utf-8"
        )
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(
            encoding="utf-8"
        )
        self.assertTrue(test_file.is_file())
        self.assertIn('discover("evals", pattern="test_*.py")', runner)
        self.assertIn("run_unittest_with_heartbeat.py", workflow)


    def test_closeout_gate_requires_exact_sha_and_nonpolling_evidence(self):
        closeout = (ROOT / "docs/SESSION_CLOSEOUT.md").read_text(
            encoding="utf-8"
        )
        for invariant in (
            "Canonical GitHub closeout gate",
            "explicitly name",
            "Immediately after each write",
            "exact final commit",
            "pull_request",
            "combined commit status",
            "exactly once",
            "Do not poll",
            "no run returned",
            "Blob SHA",
            "L3 host rendering",
            "L4 host interaction",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, closeout)

    def test_adc_trm_provenance_and_candidate_gates_remain_explicit(self):
        status = (ROOT / "docs/TI_SPRUIW9C_CH16_RETRIEVAL_STATUS.md").read_text(
            encoding="utf-8"
        )
        proposal = (
            ROOT / "projects/002-modular-servo-drive/design/AEL-002_CTRL03_ADC_SOC_SCHEDULING_PROPOSAL.md"
        ).read_text(encoding="utf-8")
        source_register = (
            ROOT / "docs/academy/SOURCE_REVIEW_REGISTER.md"
        ).read_text(encoding="utf-8")
        for invariant in (
            "OPEN / NOT SIGNED OFF",
            "NOT RETRIEVED",
            "candidate-only",
            "Every other ADC configuration/timing item remains TBD",
            "SPRSP61C Rev.C Figure 6-45 preconditions",
            "OPAx320 SBOM437G Rev.G remains **BLOCKED / NOT RUN**",
        ):
            with self.subTest(status_invariant=invariant):
                self.assertIn(invariant, status)
        for invariant in (
            "Earlier historical paragraphs",
            "TOC/index metadata only",
            "IA=A0, IB=B0, IC=C0, VBUS=A1",
            "No register semantics, reset/access values, ADC settings or timing may be inferred",
            "TRM remains OPEN / NOT SIGNED OFF",
        ):
            with self.subTest(proposal_invariant=invariant):
                self.assertIn(invariant, proposal)
        self.assertIn("Academy 15C §12", source_register)
        self.assertIn("MODEL_DERIVED", source_register)
        self.assertIn("Educational approximation only", source_register)


if __name__ == "__main__":
    unittest.main()
