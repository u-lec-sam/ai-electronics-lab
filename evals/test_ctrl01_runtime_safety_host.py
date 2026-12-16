from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "projects/002-modular-servo-drive/firmware/src/ael_ctrl01_runtime_safety.c"
INCLUDE = ROOT / "projects/002-modular-servo-drive/firmware/include"
HARNESS = ROOT / "evals/ctrl01_runtime_safety_host_test.c"


class Ctrl01RuntimeSafetyHostTests(unittest.TestCase):
    def test_portable_safety_core_with_host_hardware_adapters(self):
        with tempfile.TemporaryDirectory(prefix="ael-ctrl01-safety-") as tmp:
            executable = Path(tmp) / "ctrl01_runtime_safety_test"
            build = subprocess.run(
                [
                    "cc", "-std=c99", "-Wall", "-Wextra", "-Werror",
                    "-pedantic", "-I", str(INCLUDE), str(SOURCE),
                    str(HARNESS), "-o", str(executable),
                ],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )
            self.assertEqual(build.returncode, 0, build.stdout + build.stderr)
            run = subprocess.run(
                [str(executable)], cwd=ROOT,
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertIn("CTRL-01 runtime safety host tests: PASS", run.stdout)


if __name__ == "__main__":
    unittest.main()
