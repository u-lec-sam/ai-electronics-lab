#!/usr/bin/env python3
"""Staged hierarchical ERC gate: allow only documented unresolved AEL-002 interfaces."""
import re
import sys
from pathlib import Path

ALLOWED = {
    # CTRL-01 external temperature input has no selected sensor source.
    ("pin_not_driven", "U1", "17"),
    # CTRL-02 external gate-fault inputs and unimplemented isolated supplies.
    ("pin_not_driven", "U201", "11"),
    ("pin_not_driven", "U202", "11"),
    ("power_pin_not_driven", "U201", "2"),
    ("power_pin_not_driven", "U201", "9"),
    ("power_pin_not_driven", "U201", "16"),
    # CTRL-03 field-side supply/return and MCU-side analog return are not sourced.
    ("power_pin_not_driven", "U3U", "1"),
    ("power_pin_not_driven", "U3U", "4"),
    ("power_pin_not_driven", "U3U", "5"),
    # DC-link divider source remains intentionally TBD.
    ("pin_not_driven", "U3VBUS", "2"),
}

def main():
    report = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    lines = report.splitlines()
    errors = set()
    for i, line in enumerate(lines):
        if "; error" not in line:
            continue
        issue = re.search(r"\[([^\]]+)\]", lines[i - 1]) if i else None
        symbol = re.search(r"Symbol (\S+) Pin (\d+)", lines[i + 1]) if i + 1 < len(lines) else None
        if not issue or not symbol:
            print("ERROR could not classify ERC error:", line)
            return 1
        errors.add((issue.group(1), symbol.group(1), symbol.group(2)))

    unexpected = errors - ALLOWED
    if unexpected:
        print("ERROR unexpected ERC errors:")
        for item in sorted(unexpected):
            print(" ", item)
        return 1

    critical_warnings = [name for name in ("multiple_net_names", "lib_symbol_issues") if f"[{name}]" in report]
    if critical_warnings:
        print("ERROR unresolved critical ERC warnings:", ", ".join(critical_warnings))
        return 1

    dangling = len(re.findall(r"\[global_label_dangling\]", report))
    off_grid = len(re.findall(r"\[endpoint_off_grid\]", report))
    print(f"PASS: no unexpected hierarchical ERC errors; {len(errors)} documented open-interface/power errors remain; {dangling} dangling external labels and {off_grid} off-grid warnings remain")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
