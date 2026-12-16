#!/usr/bin/env python3
"""Check the MCU library symbol, embedded schematic copy, and reviewed 100-pin audit."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYMBOL = ROOT / "projects/002-modular-servo-drive/hardware/AEL_F28003x.pretty/TMS320F280039C_PZ.kicad_sym"
SCHEMATIC = ROOT / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_sch"
AUDIT = ROOT / "projects/002-modular-servo-drive/hardware/F280039C_PZ_PIN_ELECTRICAL_AUDIT.csv"


def extract_symbol_unit(text: str, marker: str) -> str:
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
            elif char == chr(92):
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


def extract_pins(unit: str) -> dict[str, tuple[str, str]]:
    actual = {}
    for line in unit.splitlines():
        if "(pin " not in line:
            continue
        pin_type = line.split("(pin ", 1)[1].split(" ", 1)[0]
        name = line.split('(name "', 1)[1].split('"', 1)[0]
        number = line.split('(number "', 1)[1].split('"', 1)[0]
        actual[number] = (pin_type, name)
    return actual


def main() -> int:
    library_text = SYMBOL.read_text(encoding="utf-8")
    schematic_text = SCHEMATIC.read_text(encoding="utf-8")
    library_unit = extract_symbol_unit(
        library_text, '(symbol "TMS320F280039C_PZ_1_1"'
    )
    embedded_unit = extract_symbol_unit(
        schematic_text, '(symbol "AEL_MCU:TMS320F280039C_PZ"'
    )
    actual = extract_pins(library_unit)
    embedded = extract_pins(embedded_unit)

    with AUDIT.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    expected = {row["pin"]: row["kicad_type_recommendation"] for row in rows}
    errors = []
    required_pins = {str(pin) for pin in range(1, 101)}
    if len(actual) != 100 or set(actual) != required_pins:
        errors.append(f"MCU library symbol must have exactly pins 1..100; found {len(actual)} unique pins")
    if len(expected) != 100 or set(expected) != required_pins:
        errors.append(f"Pin audit must have exactly rows 1..100; found {len(expected)} rows")
    if embedded != actual:
        mismatches = sorted(
            (
                number for number in set(actual) | set(embedded)
                if actual.get(number) != embedded.get(number)
            ),
            key=int,
        )
        errors.append(f"Embedded schematic symbol differs from library at pins: {', '.join(mismatches)}")
    for number in sorted(set(actual) & set(expected), key=int):
        actual_type, name = actual[number]
        expected_type = expected[number]
        if actual_type != expected_type:
            errors.append(f"Pin {number} ({name}): symbol={actual_type}, audit={expected_type}")
    if errors:
        print("\\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("PASS: library and embedded schematic symbols match all 100 audited MCU pin types")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
