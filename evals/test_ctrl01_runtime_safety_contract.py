from pathlib import Path
import unittest
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SAFETY = ROOT / "projects/002-modular-servo-drive/firmware/design/CTRL01_RUNTIME_SAFETY_ARCHITECTURE.md"
LESSON = ROOT / "docs/academy/07-ctrl01-runtime-safety-companion.md"


class Ctrl01RuntimeSafetyContractTests(unittest.TestCase):
    def test_separate_fail_closed_runtime_layer_is_documented(self):
        text = SAFETY.read_text(encoding="utf-8")
        for phrase in (
            "BOOT_SAFE",
            "FAULT_LATCHED",
            "READY_DISABLED",
            "EPWM_setTripZoneAction",
            "EPWM_enableTripZoneSignals",
            "EPWM_forceTripZoneEvent",
            "monotonic deadline",
            "Disable CAN FD and BRS by default",
            "Disable external loopback",
            "No automatic restart",
            "NO STACK / NO POWER",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_generated_sources_are_preserved_and_not_claimed_as_safe(self):
        text = SAFETY.read_text(encoding="utf-8")
        self.assertIn("must remain byte-identical", text)
        self.assertIn("not a complete motor-control safety implementation", text)
        self.assertIn("GPIO11/GPIO12", text)
        self.assertIn("GPIO13", text)

    def test_chapter_07_companion_maps_safety_to_ctrl01(self):
        text = LESSON.read_text(encoding="utf-8")
        for phrase in (
            "ePWM Trip Zone",
            "MCAN 기본값은 제품 사양이 아니다",
            "AEL-002 설계 추적성",
            "fault flag를 지우는 것",
            "NO STACK / NO POWER",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)



    def test_run7_generated_sources_are_immutable_and_pinmux_validates(self):
        generated = ROOT / "projects/002-modular-servo-drive/firmware/sysconfig/generated"
        expected = {
            "board.c": (23998, "4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489"),
            "board.h": (8269, "55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02"),
            "pinmux.csv": (9256, "cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e"),
        }
        for name, (size, digest) in expected.items():
            payload = (generated / name).read_bytes()
            self.assertEqual(len(payload), size, name)
            self.assertEqual(hashlib.sha256(payload).hexdigest(), digest, name)

        validator = ROOT / "scripts/validate_ael002_sysconfig_pinmux.py"
        package_csv = ROOT / "projects/002-modular-servo-drive/design/TMS320F280039C_PZ_100PIN_PINMAP.csv"
        result = subprocess.run(
            [
                sys.executable,
                str(validator),
                "--package-csv", str(package_csv),
                "--generated-pinmux", str(generated / "pinmux.csv"),
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("all 100 package pin names match", result.stdout)
        self.assertIn("15 CTRL-01 allocations match selected mode and owner", result.stdout)


    def test_ctrl01_gpio11_gpio13_nets_match_run7_pinmux(self):
        schematic = (ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_sch").read_text(encoding="utf-8")
        self.assertIn('(global_label "GATE_FAULT_B_MCU" (shape input) (at 195.58 77.47 0)', schematic)
        self.assertIn('(global_label "GATE_FAULT_A_MCU" (shape input) (at 195.58 74.93 0)', schematic)
        self.assertIn('(global_label "TRIP_LATCH_CLEAR_MCU" (shape output) (at 180.34 59.69 90)', schematic)
        self.assertNotIn('(global_label "TRIP_LATCH_CLEAR_MCU" (shape output) (at 195.58 77.47 0)', schematic)
        self.assertNotIn('(global_label "GATE_FAULT_B_MCU" (shape input) (at 180.34 59.69 90)', schematic)


    def test_strict_netlist_validator_uses_run7_package_pin_roles(self):
        validator = (ROOT / "scripts/validate_ael002_netlist.py").read_text(encoding="utf-8")
        self.assertIn('pins("U1", [50], "TRIP_LATCH_CLEAR_MCU")', validator)
        self.assertIn('pins("U1", [51], "GATE_FAULT_A_MCU")', validator)
        self.assertIn('pins("U1", [52], "GATE_FAULT_B_MCU")', validator)
        self.assertNotIn('pins("U1", [50], "GATE_FAULT_B_MCU")', validator)
        self.assertNotIn('pins("U1", [52], "TRIP_LATCH_CLEAR_MCU")', validator)


    def test_pcb_u1_pad_nets_match_run7_gpio11_gpio13_schematic_contract(self):
        pcb = (ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb").read_text(encoding="utf-8")
        self.assertRegex(pcb, r'\(pad "50"[^\n]*\(net 16 "TRIP_LATCH_CLEAR_MCU"\)')
        self.assertRegex(pcb, r'\(pad "51"[^\n]*\(net 15 "GATE_FAULT_A_MCU"\)')
        self.assertRegex(pcb, r'\(pad "52"[^\n]*\(net 14 "GATE_FAULT_B_MCU"\)')
        self.assertNotRegex(pcb, r'\(pad "50"[^\n]*\(net 14 "GATE_FAULT_B_MCU"\)')
        self.assertNotRegex(pcb, r'\(pad "52"[^\n]*\(net 16 "TRIP_LATCH_CLEAR_MCU"\)')


    def test_generated_board_init_invokes_mcan_path_that_safe_startup_must_bypass(self):
        board = (ROOT / "projects/002-modular-servo-drive/firmware/sysconfig/generated/board.c").read_text(encoding="utf-8")
        start = board.index("void Board_init()")
        end = board.index("void PinMux_init()", start)
        board_init = board[start:end]
        self.assertIn("MCAN_SYSCFG_init();", board_init)
        self.assertIn("void MCAN_SYSCFG_init()", board)
        self.assertIn("MCAN_setOpMode(aelMCAN_BASE, MCAN_OPERATION_MODE_NORMAL);", board)
        self.assertIn("MCAN_LPBK_MODE_EXTERNAL, true", board)

    def test_generated_board_code_hazards_remain_explicitly_guarded(self):
        board = (ROOT / "projects/002-modular-servo-drive/firmware/sysconfig/generated/board.c").read_text(encoding="utf-8")
        self.assertIn("initParams_aelMCAN.fdMode            = true;", board)
        self.assertIn("initParams_aelMCAN.brsEnable         = true;", board)
        self.assertIn("MCAN_lpbkModeEnable(aelMCAN_BASE, MCAN_LPBK_MODE_EXTERNAL, true);", board)
        self.assertEqual(board.count("while"), 3)
        self.assertNotRegex(board, r"EPWM_(?:set|enable|force|clear)TripZone")

if __name__ == "__main__":
    unittest.main()
