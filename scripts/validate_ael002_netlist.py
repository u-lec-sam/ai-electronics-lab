#!/usr/bin/env python3
"""Validate exported KiCad XML netlist against the F280039C PZ power/debug contract."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main():
    root=ET.parse(Path(sys.argv[1] if len(sys.argv)>1 else "ael002-control-board.net")).getroot()
    actual={}
    for net in root.findall("./nets/net"):
        for node in net.findall("node"):
            actual[(node.attrib["ref"],node.attrib["pin"])]=net.attrib["name"]
    expected={}
    def pins(ref,numbers,net):
        for number in numbers: expected[(ref,str(number))]=net
    pins("U1",[3,47,70,88,34],"+3V3_MCU");pins("U1",[4,46,71,87],"+1V2_CORE")
    pins("U1",[5,45,72,86],"GND");pins("U1",[33,26,27],"AGND")
    pins("U1",[24,25],"ADC_VREFHI_TBD");pins("U1",[2],"MCU_XRSN");pins("U1",[73],"GND")
    pins("U1",[60],"JTAG_TCK");pins("U1",[62],"JTAG_TMS");pins("U1",[61],"JTAG_TDO");pins("U1",[63],"JTAG_TDI")
    for ref in ("C1","C2","C3","C4"): pins(ref,[1],"+3V3_MCU");pins(ref,[2],"GND")
    pins("C5",[1],"+3V3_MCU");pins("C5",[2],"AGND")
    for ref in ("C6","C7","C8","C9"): pins(ref,[1],"+1V2_CORE");pins(ref,[2],"GND")
    pins("C10",[1],"MCU_XRSN");pins("C10",[2],"GND")
    pins("R1",[1],"+3V3_MCU");pins("R1",[2],"MCU_XRSN")
    pins("R2",[1],"+3V3_MCU");pins("R2",[2],"JTAG_TMS")
    errors=[(k,want,actual.get(k)) for k,want in expected.items() if actual.get(k)!=want]
    if errors:
        for (ref,pin),want,got in errors: print(f"ERROR {ref}.{pin}: expected {want}, got {got}")
        print("Observed netlist nets:", sorted(set(actual.values())))
        return 1
    refs={c.attrib["ref"] for c in root.findall("./components/comp")}
    missing=sorted(set(["U1","C1","C2","C3","C4","C5","C6","C7","C8","C9","C10","R1","R2"])-refs)
    if missing: print("ERROR missing components:",", ".join(missing));return 1
    print(f"PASS: {len(expected)} pin-to-net assignments verified across {len(refs)} components")
    return 0
if __name__=="__main__": raise SystemExit(main())
