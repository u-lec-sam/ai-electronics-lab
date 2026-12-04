#!/usr/bin/env python3
"""Compare TI SysConfig's generated 100PZ Pinmux CSV with the AEL package CSV."""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path


EXPECTED_ALLOCATIONS = {
    79: ("EPWM1_A", "aelEPWM1"),
    78: ("EPWM1_B", "aelEPWM1"),
    77: ("EPWM2_A", "aelEPWM2"),
    76: ("EPWM2_B", "aelEPWM2"),
    75: ("EPWM3_A", "aelEPWM3"),
    89: ("EPWM3_B", "aelEPWM3"),
    97: ("EQEP1_A", "aelEQEP1"),
    84: ("EQEP1_B", "aelEQEP1"),
    90: ("EQEP1_INDEX", "aelEQEP1"),
    44: ("MCAN_TX", "aelMCAN"),
    91: ("MCAN_RX", "aelMCAN"),
    93: ("GPIO10", "aelGateEnable"),
    52: ("GPIO11", "aelGateFaultB"),
    51: ("GPIO12", "aelGateFaultA"),
    50: ("GPIO13", "aelTripLatchClear"),
}


def tokens(value: str) -> set[str]:
    return set(re.findall(r"[A-Z0-9_]+", (value or "").upper()))


def read_package(path: Path) -> dict[int, set[str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    package: dict[int, set[str]] = {}
    for row in rows:
        pin = int(row["pin"])
        if pin in package:
            raise AssertionError(f"duplicate package CSV pin {pin}")
        package[pin] = tokens(row["signal"])
    if set(package) != set(range(1, 101)):
        raise AssertionError(
            f"package CSV must contain pins 1..100 exactly; got {len(package)} rows"
        )
    return package


def read_generated(path: Path) -> dict[int, dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        # TI Pinmux.csv starts with a one-cell title line before its real header.
        title = next(stream, "")
        if not title.strip():
            raise AssertionError("generated Pinmux CSV is empty")
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise AssertionError("generated Pinmux CSV has no header")
        normalized_headers = {name.strip(): name for name in reader.fieldnames}
        required = {"Pin", "Name", "Selected Mode", "Used By"}
        missing = required - set(normalized_headers)
        if missing:
            raise AssertionError(f"generated Pinmux CSV missing columns: {sorted(missing)}")
        result: dict[int, dict[str, str]] = {}
        for row in reader:
            raw_pin = (row.get(normalized_headers["Pin"]) or "").strip()
            if not raw_pin:
                continue
            pin = int(raw_pin)
            if pin in result:
                raise AssertionError(f"duplicate generated package pin {pin}")
            result[pin] = {
                key: (row.get(column) or "").strip()
                for key, column in normalized_headers.items()
                if key in required
            }
    if set(result) != set(range(1, 101)):
        raise AssertionError(
            f"generated Pinmux CSV must contain pins 1..100 exactly; got {len(result)} rows"
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--package-csv", required=True, type=Path)
    parser.add_argument("--generated-pinmux", required=True, type=Path)
    args = parser.parse_args()

    package = read_package(args.package_csv)
    generated = read_generated(args.generated_pinmux)

    # Compare the device/package signal name on every one of the 100 physical pins.
    for pin in range(1, 101):
        expected_names = package[pin]
        actual_names = tokens(generated[pin]["Name"])
        if actual_names != expected_names:
            raise AssertionError(
                f"PZ pin {pin} name mismatch: package CSV={sorted(expected_names)}, "
                f"SysConfig={sorted(actual_names)}"
            )

    # Every selected peripheral/GPIO allocation must match both the package pin
    # and the CTRL-01 net contract; no unplanned configurable allocation is allowed.
    for pin, (expected_mode, expected_owner) in EXPECTED_ALLOCATIONS.items():
        actual_mode = generated[pin]["Selected Mode"].upper()
        actual_owner = generated[pin]["Used By"]
        if actual_mode != expected_mode:
            raise AssertionError(
                f"PZ pin {pin}: expected {expected_mode}, got {actual_mode!r}"
            )
        if actual_owner != expected_owner:
            raise AssertionError(
                f"PZ pin {pin}: expected owner {expected_owner}, got {actual_owner!r}"
            )

    for pin in range(1, 101):
        selected = generated[pin]["Selected Mode"].upper()
        if pin in EXPECTED_ALLOCATIONS:
            continue
        if selected and selected not in package[pin]:
            raise AssertionError(
                f"unexpected selected function {selected!r} on PZ pin {pin}"
            )

    print(
        "AEL-002 SysConfig pinmux PASS: all 100 package pin names match; "
        f"{len(EXPECTED_ALLOCATIONS)} CTRL-01 allocations match selected mode and owner."
    )
    print("GPIO10–GPIO13 are generated as candidate GPIO functions only; board roles remain AEL_ASSUMPTION.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
