"""Regression tests for schematic-netlist to PCB-pad connectivity validation."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts/validate_ael002_pcb_netlist.py"
SPEC = importlib.util.spec_from_file_location("ael002_pcb_netlist_validator", MODULE_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)

NETLIST = """<export>
  <components>
    <comp ref="U1"><footprint>Test:MCU</footprint></comp>
    <comp ref="C1"><footprint>Test:C</footprint></comp>
  </components>
  <nets>
    <net code="1" name="+3V3_MCU"><node ref="U1" pin="3"/><node ref="C1" pin="1"/></net>
    <net code="2" name="GND"><node ref="C1" pin="2"/></net>
  </nets>
</export>"""

BOARD = """(kicad_pcb
  (footprint "Test:MCU" (property "Reference" "U1")
    (pad "3" smd rect (net 1 "+3V3_MCU")))
  (footprint "Test:C" (property "Reference" "C1")
    (pad "1" smd rect (net 1 "+3V3_MCU"))
    (pad "2" smd rect (net 2 "GND")))
)"""


class AEL002NetlistToPCBTests(unittest.TestCase):
    def setUp(self):
        import xml.etree.ElementTree as ET
        self.netlist = ET.fromstring(NETLIST)

    def test_native_netlist_and_pcb_mapping_match(self):
        errors, schematic, pcb, refs = VALIDATOR.validate(self.netlist, BOARD)
        self.assertEqual(errors, [])
        self.assertEqual(len(schematic), 3)
        self.assertEqual(pcb, schematic)
        self.assertEqual(refs, {"U1", "C1"})

    def test_wrong_pcb_net_is_rejected(self):
        board = BOARD.replace('(net 1 "+3V3_MCU")', '(net 2 "GND")', 1)
        errors, _, _, _ = VALIDATOR.validate(self.netlist, board)
        self.assertTrue(any("U1.3" in error and "schematic net" in error for error in errors))

    def test_missing_connected_pcb_pad_is_rejected(self):
        board = BOARD.replace('(pad "3" smd rect (net 1 "+3V3_MCU"))', '(pad "3" smd rect)')
        errors, _, _, _ = VALIDATOR.validate(self.netlist, board)
        self.assertTrue(any("U1.3" in error for error in errors))

    def test_unexpected_connected_pcb_pad_is_rejected(self):
        board = BOARD.replace('(pad "2" smd rect (net 2 "GND"))',
                              '(pad "2" smd rect (net 2 "GND"))\n    (pad "9" smd rect (net 1 "+3V3_MCU"))')
        errors, _, _, _ = VALIDATOR.validate(self.netlist, board)
        self.assertTrue(any("C1.9" in error for error in errors))

    def test_footprint_reference_mismatch_is_rejected(self):
        board = BOARD.replace('(property "Reference" "C1")', '(property "Reference" "C2")')
        errors, _, _, _ = VALIDATOR.validate(self.netlist, board)
        self.assertTrue(any("footprint refs differ" in error for error in errors))


    def test_ci_uses_exported_schematic_netlist_for_pcb_check(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn(
            "python3 scripts/validate_ael002_pcb_netlist.py ael002-control-board.net "
            "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb",
            workflow,
        )


if __name__ == "__main__":
    unittest.main()
