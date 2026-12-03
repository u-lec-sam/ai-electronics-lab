from pathlib import Path
import unittest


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


if __name__ == "__main__":
    unittest.main()
