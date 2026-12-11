"""CTRL-01 symbol physical pin names must match the 100-PZ datasheet pin table."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts/validate_f280039c_100pz_pinmap.py"


class Ctrl01PhysicalSymbolPinMapTests(unittest.TestCase):
    def test_all_100_symbol_pin_names_match_datasheet_csv(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("100 symbol pin names match the package CSV", result.stdout)


if __name__ == "__main__":
    unittest.main()
