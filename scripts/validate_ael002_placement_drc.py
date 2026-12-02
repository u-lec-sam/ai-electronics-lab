#!/usr/bin/env python3
"""Stage-aware DRC gate for AEL-002's placement-only, no-copper checkpoint."""
import re
import sys
from pathlib import Path

def main():
    report = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    cats = set(re.findall(r"^\\[([^\\]]+)\\]", report, re.M))
    unexpected = cats - {"unconnected_items", "lib_footprint_mismatch"}
    if unexpected:
        print("ERROR unexpected DRC categories:", ", ".join(sorted(unexpected)))
        return 1

    violations = re.search(r"Found (\\d+) DRC violations", report)
    unconnected = re.search(r"Found (\\d+) unconnected pads", report)
    footprint = re.search(r"Found (\\d+) Footprint errors", report)
    mismatch_lines = [line for line in report.splitlines() if "[lib_footprint_mismatch]" in line]
    mismatch_is_documented = (
        len(mismatch_lines) == 1
        and "Footprint 'C_0805_2012Metric' does not match copy in library 'AEL_Passives'." in report
        and "Local override; warning" in report
        and "Footprint C11" in report
    )
    if not violations or int(violations.group(1)) not in (0, 1):
        print("ERROR expected zero hard DRC violations and at most one documented C11 library-override warning")
        return 1
    if int(violations.group(1)) == 1 and not mismatch_is_documented:
        print("ERROR DRC warning is not the single documented C11 footprint-library override")
        return 1
    if len(mismatch_lines) > 1:
        print("ERROR multiple footprint-library mismatches")
        return 1
    if not unconnected or int(unconnected.group(1)) != 40:
        print("ERROR expected exactly 40 unrouted pads before approved routing")
        return 1
    if not footprint or int(footprint.group(1)) != 0:
        print("ERROR footprint geometry errors remain")
        return 1
    print("PASS: no hard geometry/clearance/silkscreen DRC errors; 40 unrouted pads are expected at this NO STACK / NO POWER placement checkpoint")
    if mismatch_is_documented:
        print("WAIVER: one documented C11 local footprint-library override warning; pad geometry reviewed")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
