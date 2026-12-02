#!/usr/bin/env python3
"""Stage-aware DRC gate for the AEL-002 placement-only, no-copper checkpoint."""
import re,sys
from pathlib import Path

def main():
    report=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
    cats=set(re.findall(r"^\[([^\]]+)\]",report,re.M))
    unexpected=cats-{"unconnected_items"}
    if unexpected:
        print("ERROR unexpected DRC categories:",", ".join(sorted(unexpected)));return 1
    violations=re.search(r"Found (\d+) DRC violations",report)
    unconnected=re.search(r"Found (\d+) unconnected pads",report)
    footprint=re.search(r"Found (\d+) Footprint errors",report)
    if not violations or int(violations.group(1))!=0:
        print("ERROR placement checkpoint must have zero non-connectivity DRC violations");return 1
    if not unconnected or int(unconnected.group(1))!=40:
        print("ERROR expected exactly 40 unconnected pads before approved routing");return 1
    if not footprint or int(footprint.group(1))!=0:
        print("ERROR footprint geometry errors remain");return 1
    print("PASS: zero geometry/clearance/silkscreen DRC violations; 40 unrouted pads explicitly expected at NO STACK / NO POWER placement checkpoint")
    return 0
if __name__=="__main__": raise SystemExit(main())
