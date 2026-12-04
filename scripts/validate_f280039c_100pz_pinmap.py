#!/usr/bin/env python3
"""Validate the F280039C 100-PZ package CSV and every currently allocated MCU pin."""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINMAP = ROOT / "projects/002-modular-servo-drive/design/TMS320F280039C_PZ_100PIN_PINMAP.csv"
SYMBOL = ROOT / "projects/002-modular-servo-drive/hardware/AEL_F28003x.pretty/TMS320F280039C_PZ.kicad_sym"

EXPECTED = {
    2: "XRSn",
    3: "VDDIO", 47: "VDDIO", 70: "VDDIO", 88: "VDDIO",
    4: "VDD", 46: "VDD", 71: "VDD", 87: "VDD",
    5: "VSS", 45: "VSS", 72: "VSS", 86: "VSS",
    33: "VSSA", 34: "VDDA",
    24: "VREFHI", 25: "VREFHI", 26: "VREFLO", 27: "VREFLO",
    73: "VREGENZ",
    79: "GPIO0", 78: "GPIO1", 77: "GPIO2", 76: "GPIO3",
    75: "GPIO4", 89: "GPIO5", 97: "GPIO6", 84: "GPIO7",
    90: "GPIO9", 44: "GPIO60", 91: "GPIO61",
    60: "TCK", 62: "TMS", 63: "GPIO35/TDI", 61: "GPIO37/TDO",
}

# ADC channel identity is part of the signal string; package pin order is fixed by SPRSP61C.
ADC_EXPECTED = {
    23: "A0",   # ADCINA0
    41: "B0",   # ADCINB0
    20: "C0",   # ADCINC0
    22: "A1",   # ADCINA1 / DC bus
    17: "A2",   # ADCINA2 / temperature
}

GPIO_ASSUMPTIONS = {
    93: "GPIO10",
    52: "GPIO11",
    51: "GPIO12",
    50: "GPIO13",
}

GPIO_ASSUMPTION_MUX = {
    93: ("Table 5-6: GPIO mux 0", "mux 1 EPWM6_A", "mux 3 ADCSOCB0", "mux 5 EQEP1_A", "mux 6 SCIB_TX"),
    52: ("Table 5-6: GPIO mux 0", "mux 1 EPWM6_B", "mux 3 OUTPUTXBAR7", "mux 5 EQEP1_B", "mux 6 SCIB_RX"),
    51: ("Table 5-6: GPIO mux 0", "mux 1 EPWM7_A", "mux 3 MCAN_RX", "mux 5 EQEP1_STROBE", "mux 6 SCIB_TX"),
    50: ("Table 5-6: GPIO mux 0", "mux 1 EPWM7_B", "mux 3 MCAN_TX", "mux 5 EQEP1_INDEX", "mux 6 SCIB_RX"),
}

MUX_EXPECTED = {
    79: "Table 5-6 mux 1 = EPWM1_A",
    78: "Table 5-6 mux 1 = EPWM1_B",
    77: "Table 5-6 mux 1 = EPWM2_A",
    76: "Table 5-6 mux 1 = EPWM2_B",
    75: "Table 5-6 mux 1 = EPWM3_A",
    89: "Table 5-6 mux 1 = EPWM3_B",
    97: "Table 5-6 mux 5 = EQEP1_A",
    84: "Table 5-6 mux 5 = EQEP1_B",
    90: "Table 5-6 mux 5 = EQEP1_INDEX",
    44: "Table 5-6 mux 3 = MCAN_TX",
    91: "Table 5-6 mux 3 = MCAN_RX",
}



def symbol_block(source: str, name: str) -> str:
    marker = f'(symbol "{name}"'
    start = source.find(marker)
    assert start >= 0, f"missing KiCad symbol block {name}"
    depth = 0
    quoted = False
    escaped = False
    for index in range(start, len(source)):
        char = source[index]
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return source[start:index + 1]
    raise AssertionError(f"unterminated KiCad symbol block {name}")


def validate_symbol_pin_names(by_pin: dict[int, dict[str, str]]) -> None:
    source = SYMBOL.read_text(encoding="utf-8")
    block = symbol_block(source, "TMS320F280039C_PZ_1_1")
    entries = re.findall(
        r'\(pin [^\\n]*\(name "([^"]+)"[^\\n]*\(number "(\\d+)"',
        block,
    )
    assert len(entries) == 100, f"expected 100 symbol pins, got {len(entries)}"
    symbol_pins = {int(number): name for name, number in entries}
    assert len(symbol_pins) == 100, "symbol package pin numbers must be unique"
    assert sorted(symbol_pins) == list(range(1, 101)), "symbol package pins must cover 1..100"
    mismatches = [
        (pin, by_pin[pin]["signal"], symbol_pins[pin])
        for pin in range(1, 101)
        if by_pin[pin]["signal"] != symbol_pins[pin]
    ]
    assert not mismatches, f"symbol pin names differ from datasheet CSV: {mismatches}"


def main() -> None:
    with PINMAP.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 100, f"expected 100 package rows, got {len(rows)}"
    pins = [int(row["pin"]) for row in rows]
    assert sorted(pins) == list(range(1, 101)), "package pins must be unique and cover 1..100"
    by_pin = {int(row["pin"]): row for row in rows}
    validate_symbol_pin_names(by_pin)

    for pin, expected_signal in EXPECTED.items():
        actual = by_pin[pin]["signal"]
        assert actual == expected_signal, (
            f"PZ pin {pin}: expected {expected_signal!r}, got {actual!r}"
        )

    for pin, expected_mux in MUX_EXPECTED.items():
        notes = by_pin[pin]["notes"]
        assert expected_mux in notes, (
            f"PZ pin {pin}: expected Table 5-6 allocation {expected_mux!r}, got {notes!r}"
        )

    for pin, channel_token in ADC_EXPECTED.items():
        actual = by_pin[pin]["signal"]
        assert channel_token in actual, (
            f"PZ pin {pin}: expected ADC channel token {channel_token!r}, got {actual!r}"
        )

    for pin, gpio in GPIO_ASSUMPTIONS.items():
        row = by_pin[pin]
        assert row["signal"] == gpio, f"PZ pin {pin}: expected {gpio}"
        assert "AEL_ASSUMPTION" in row["notes"], (
            f"{gpio} allocation must remain AEL_ASSUMPTION until exact SysConfig generation"
        )

    for pin, expected_mux_tokens in GPIO_ASSUMPTION_MUX.items():
        notes = by_pin[pin]["notes"]
        for token in expected_mux_tokens:
            assert token in notes, (
                f"PZ pin {pin}: missing documented alternate function {token!r}"
            )

    print(
        "PASS F280039C PZ package contract: 100 unique pins; "
        f"{len(EXPECTED)} power/reset/debug/PWM/eQEP/MCAN assignments; "
        f"{len(ADC_EXPECTED)} ADC assignments; GPIO10-13 remain assumptions; "
        "100 symbol pin names match the package CSV"
    )


if __name__ == "__main__":
    main()
