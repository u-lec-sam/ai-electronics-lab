#!/usr/bin/env python3
"""Check all 100 KiCad MCU pin electrical types against the reviewed pin audit CSV."""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYMBOL = ROOT / "projects/002-modular-servo-drive/hardware/AEL_F28003x.pretty/TMS320F280039C_PZ.kicad_sym"
AUDIT = ROOT / "projects/002-modular-servo-drive/hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv"


def extract_symbol_unit(text: str) -> str:
    marker = '(symbol "TMS320F280039C_PZ_1_1"'
    start = text.find(marker)
    if start < 0:
        raise ValueError(f"Missing MCU symbol unit: {marker}")
    depth = 0
    quoted = False
    escaped = False
    for index in range(start, len(text)):
        char = text[index]
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\\\":
                escaped = True
            elif char == '"':
                quoted = False
            continue
        if char == '"':
            quoted = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return text[start:index + 1]
    raise ValueError("Unbalanced MCU symbol expression")


def main() -> int:
    unit = extract_symbol_unit(SYMBOL.read_text(encoding="utf-8"))
    actual = {
        number: (pin_type, name)
        for pin_type, name, number in re.findall(
            r'\\(pin ([a-z_]+) line.*?\\(name "([^"]+)".*?\\(number "([0-9]+)"',
            unit,
        )
    }
    with AUDIT.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    expected = {row["pin"]: row["kicad_type_recommendation"] for row in rows}
    errors = []
    if len(actual) != 100 or set(actual) != {str(pin) for pin in range(1, 101)}:
        errors.append(f"MCU symbol must have exactly pins 1..100; found {len(actual)} unique pins")
    if len(expected) != 100 or set(expected) != {str(pin) for pin in range(1, 101)}:
        errors.append(f"Pin audit must have exactly rows 1..100; found {len(expected)} rows")
    for number in sorted(set(actual) & set(expected), key=int):
        actual_type, name = actual[number]
        expected_type = expected[number]
        if actual_type != expected_type:
            errors.append(
                f"Pin {number} ({name}): symbol={actual_type}, audit={expected_type}"
            )
    if errors:
        print("\\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("PASS: all 100 MCU symbol pin electrical types match the reviewed audit CSV")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
