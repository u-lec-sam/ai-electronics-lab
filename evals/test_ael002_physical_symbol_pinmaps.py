"""Strict package-pin regression checks for the AEL-002 KiCad symbol library."""
from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "projects/002-modular-servo-drive/hardware/kicad_lib/AEL-002_CTRL02_CTRL03.kicad_sym"


def _symbol_block(source: str, name: str) -> str:
    marker = f'(symbol "{name}"'
    start = source.find(marker)
    if start < 0:
        raise AssertionError(f"missing symbol {name}")
    depth = 0
    in_string = False
    escaped = False
    for index in range(start, len(source)):
        char = source[index]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return source[start:index + 1]
    raise AssertionError(f"unterminated symbol {name}")


def _pins(block: str) -> dict[int, tuple[str, str]]:
    matches = re.findall(
        r'\(pin\s+(\w+)\s+line[\s\S]*?\(name "([^"]+)"[\s\S]*?\(number "(\d+)"',
        block,
    )
    result = {int(number): (name, electrical_type) for electrical_type, name, number in matches}
    if len(result) != len(matches):
        raise AssertionError("duplicate physical pin number")
    return result


class PhysicalSymbolPinMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = LIBRARY.read_text(encoding="utf-8")

    def assert_pinmap(self, symbol: str, expected: dict[int, str]) -> dict[int, tuple[str, str]]:
        pins = _pins(_symbol_block(self.source, symbol))
        self.assertEqual(set(pins), set(expected), symbol)
        self.assertEqual({number: value[0] for number, value in pins.items()}, expected, symbol)
        return pins

    def test_iso7741f_dw16_exact_pinmap_and_enable_directions(self) -> None:
        pins = self.assert_pinmap("ISO7741F_DW16", {
            1: "VCC1", 2: "GND1", 3: "INA", 4: "INB",
            5: "INC", 6: "OUTD", 7: "EN1", 8: "GND1",
            9: "GND2", 10: "EN2", 11: "IND", 12: "OUTC",
            13: "OUTB", 14: "OUTA", 15: "GND2", 16: "VCC2",
        })
        self.assertEqual(pins[7][1], "input")
        self.assertEqual(pins[10][1], "input")
        self.assertEqual(pins[6][1], "output")
        self.assertEqual(pins[11][1], "input")

    def test_amc1300b_dwv8_exact_pinmap(self) -> None:
        self.assert_pinmap("AMC1300B_DWV8", {
            1: "VDD1", 2: "INP", 3: "INN", 4: "GND1",
            5: "GND2", 6: "OUTN", 7: "OUTP", 8: "VDD2",
        })

    def test_opa320_dbv5_exact_pinmap(self) -> None:
        self.assert_pinmap("OPA320_DBV5", {
            1: "OUT", 2: "V-", 3: "+IN", 4: "-IN", 5: "V+",
        })

    def test_amc1311b_dwv8_shutdown_is_explicit_input(self) -> None:
        pins = self.assert_pinmap("AMC1311B_DWV8", {
            1: "VDD1", 2: "IN", 3: "SHTDN", 4: "GND1",
            5: "GND2", 6: "OUTN", 7: "OUTP", 8: "VDD2",
        })
        self.assertEqual(pins[3][1], "input")


if __name__ == "__main__":
    unittest.main()
