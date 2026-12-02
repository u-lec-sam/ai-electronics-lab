#!/usr/bin/env python3
"""Compare actual PCB pad nets with the netlist exported from the native schematic."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def sexpr_blocks(text, token):
    """Yield balanced KiCad S-expression blocks beginning with token."""
    pos = 0
    while True:
        start = text.find(token, pos)
        if start < 0:
            return
        depth = 0
        quoted = False
        escaped = False
        for index in range(start, len(text)):
            char = text[index]
            if quoted:
                if escaped:
                    escaped = False
                elif char == "\\":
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
                    yield text[start:index + 1]
                    pos = index + 1
                    break
        else:
            raise ValueError("unbalanced KiCad S-expression")


def parse_netlist(netlist):
    """Return {(reference, pin): net_name} and the netlist component refs."""
    root = ET.parse(netlist).getroot() if isinstance(netlist, (str, Path)) else netlist
    assignments = {}
    for net in root.findall("./nets/net"):
        name = net.attrib["name"].lstrip("/")
        if name.startswith("unconnected-"):
            continue
        for node in net.findall("node"):
            key = (node.attrib["ref"], node.attrib["pin"])
            if key in assignments:
                raise ValueError(f"duplicate schematic net assignment for {key}")
            assignments[key] = name
    # Only components with a non-empty footprint belong to the PCB comparison.
    # J201 and R3-R7 remain schematic-only pending connector/footprint approval.
    refs = set()
    for component in root.findall("./components/comp"):
        footprint = component.findtext("footprint", default="").strip()
        if footprint:
            refs.add(component.attrib["ref"])
    assignments = {key: value for key, value in assignments.items() if key[0] in refs}
    return assignments, refs


def parse_pcb(board_text):
    """Return {(reference, pad): net_name} and all placed footprint refs."""
    assignments = {}
    refs = set()
    for footprint in sexpr_blocks(board_text, "(footprint "):
        match = re.search(r'\(property "Reference" "([^"]+)"', footprint)
        if not match:
            continue
        ref = match.group(1)
        refs.add(ref)
        for pad in sexpr_blocks(footprint, "(pad "):
            pad_match = re.match(r'\(pad\s+"([^"]+)"', pad)
            net_match = re.search(r'\(net\s+\d+\s+"([^"]+)"\)', pad)
            if not pad_match or not net_match:
                continue
            key = (ref, pad_match.group(1))
            if key in assignments:
                raise ValueError(f"duplicate PCB pad assignment for {key}")
            assignments[key] = net_match.group(1).lstrip("/")
    return assignments, refs


def compare_netlist_to_pcb(netlist_assignments, netlist_refs, pcb_assignments, pcb_refs):
    """Return all connectivity and footprint-reference mismatches."""
    errors = []
    for key in sorted(set(netlist_assignments) | set(pcb_assignments)):
        schematic_net = netlist_assignments.get(key)
        pcb_net = pcb_assignments.get(key)
        if schematic_net != pcb_net:
            errors.append(
                f"{key[0]}.{key[1]}: schematic net={schematic_net!r}, PCB net={pcb_net!r}"
            )
    if netlist_refs != pcb_refs:
        missing = sorted(netlist_refs - pcb_refs)
        extra = sorted(pcb_refs - netlist_refs)
        errors.append(f"footprint refs differ; missing PCB={missing}, extra PCB={extra}")
    return errors


def validate(netlist, board_text):
    assignments, netlist_refs = parse_netlist(netlist)
    pcb_assignments, pcb_refs = parse_pcb(board_text)
    errors = compare_netlist_to_pcb(assignments, netlist_refs, pcb_assignments, pcb_refs)
    if "(segment " in board_text or "(zone " in board_text:
        errors.append("copper routing/fill is not permitted at this placement-only checkpoint")
    return errors, assignments, pcb_assignments, pcb_refs


def main():
    netlist_path = Path(
        sys.argv[1] if len(sys.argv) > 1 else "ael002-control-board.net"
    )
    board_path = Path(
        sys.argv[2]
        if len(sys.argv) > 2
        else "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb"
    )
    errors, schematic, pcb, refs = validate(netlist_path, board_path.read_text(encoding="utf-8"))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(
        f"PASS: {len(schematic)} exported schematic pin-to-net assignments "
        f"match the native PCB pad nets across {len(refs)} footprints; no copper routing"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
