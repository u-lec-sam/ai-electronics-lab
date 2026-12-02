#!/usr/bin/env python3
"""Validate exported KiCad XML netlist against the F280039C PZ power/debug contract."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main():
    root=ET.parse(Path(sys.argv[1] if len(sys.argv)>1 else "ael002-control-board.net")).getroot()
    # Scope this contract to CTRL-01/root-sheet components. A hierarchical
    # export may also contain child-sheet refs; those are not root components.
    expected_refs={"U1","C1","C2","C3","C4","C5","C6","C7","C8","C9","C10","C11","R1","R2","R3","R4","R5","R6","R7","J201"}
    actual={}
    for net in root.findall("./nets/net"):
        net_name=net.attrib["name"].lstrip("/")
        if net_name.startswith("unconnected-"):
            continue
        for node in net.findall("node"):
            actual[(node.attrib["ref"],node.attrib["pin"])]=net_name
    expected={}
    def pins(ref,numbers,net):
        for number in numbers: expected[(ref,str(number))]=net
    pins("U1",[3,47,70,88,34],"+3V3_MCU");pins("U1",[4,46,71,87],"+1V2_CORE")
    pins("U1",[5,45,72,86],"GND");pins("U1",[33,26,27],"AGND")
    pins("U1",[2],"MCU_XRSN");pins("U1",[73],"GND")
    pins("U1",[60],"JTAG_TCK_MCU");pins("U1",[61],"JTAG_TDO_MCU");pins("U1",[62],"JTAG_TMS");pins("U1",[63],"JTAG_TDI_MCU");pins("U1",[24,25],"ADC_VREFHI_TBD")
    for ref in ("C1","C2","C3","C4"): pins(ref,[1],"+3V3_MCU");pins(ref,[2],"GND")
    pins("C5",[1],"+3V3_MCU");pins("C5",[2],"AGND")
    for ref in ("C6","C7","C8","C9"): pins(ref,[1],"+1V2_CORE");pins(ref,[2],"GND")
    pins("C10",[1],"MCU_XRSN");pins("C10",[2],"GND")
    pins("C11",[1],"ADC_VREFHI_TBD");pins("C11",[2],"AGND")
    pins("R1",[1],"+3V3_MCU");pins("R1",[2],"MCU_XRSN")
    pins("R2",[1],"+3V3_MCU");pins("R2",[2],"JTAG_TMS")
    # Schematic-only JTAG header and conditioning resistors; no PCB footprint approved.
    pins("R3",[1],"+3V3_MCU");pins("R3",[2],"JTAG_TDI_MCU")
    pins("R4",[1],"+3V3_MCU");pins("R4",[2],"JTAG_TDO_MCU")
    pins("R5",[1],"+3V3_MCU");pins("R5",[2],"JTAG_PD_HEADER")
    pins("R6",[1],"+3V3_MCU");pins("R6",[2],"JTAG_EMU0")
    pins("R7",[1],"+3V3_MCU");pins("R7",[2],"JTAG_EMU1")
    jtag_header = {
        1:"JTAG_TMS", 3:"JTAG_TDI_MCU", 4:"GND", 5:"JTAG_PD_HEADER",
        7:"JTAG_TDO_MCU", 8:"GND", 9:"JTAG_TCK_MCU", 10:"GND",
        11:"JTAG_TCK_MCU", 12:"GND", 13:"JTAG_EMU0", 14:"JTAG_EMU1",
        15:"MCU_XRSN", 16:"GND", 17:"GND", 18:"GND", 19:"GND", 20:"GND",
    }
    for number, net_name in jtag_header.items():
        pins("J201",[number],net_name)
    actual={key:value for key,value in actual.items() if key[0] in expected_refs}
    errors=[(k,want,actual.get(k)) for k,want in expected.items() if actual.get(k)!=want]
    unexpected=sorted(set(actual)-set(expected))
    if errors:
        for (ref,pin),want,got in errors: print(f"ERROR {ref}.{pin}: expected {want}, got {got}")
    if unexpected:
        for ref,pin in unexpected: print(f"ERROR unexpected connected pin: {ref}.{pin} -> {actual[(ref,pin)]}")
    if errors or unexpected:
        print("Observed connected netlist nets:", sorted(set(actual.values())))
        return 1
    refs={c.attrib["ref"] for c in root.findall("./components/comp") if c.attrib["ref"] in expected_refs}
    missing=sorted(expected_refs-refs)
    extra=sorted(refs-expected_refs)
    if missing or extra:
        print("ERROR component reference mismatch; missing:",", ".join(missing),"extra:",", ".join(extra));return 1
    print(f"PASS: {len(expected)} root-sheet pin-to-net assignments verified across {len(refs)} CTRL-01 components (including schematic-only JTAG parts)")
    return 0
if __name__=="__main__": raise SystemExit(main())
