#!/usr/bin/env python3
"""Check KiCad PCB pad nets against the exported AEL-002 schematic netlist contract."""
import re,sys
from pathlib import Path

def blocks(text, token):
    pos=0
    while True:
        start=text.find(token,pos)
        if start<0: return
        depth=0; quoted=False; esc=False
        for i in range(start,len(text)):
            c=text[i]
            if quoted:
                if esc: esc=False
                elif c=="\\": esc=True
                elif c=='"': quoted=False
                continue
            if c=='"': quoted=True
            elif c=="(": depth+=1
            elif c==")":
                depth-=1
                if depth==0:
                    yield text[start:i+1];pos=i+1;break
        else: raise ValueError("unbalanced PCB expression")

def main():
    board=Path(sys.argv[1] if len(sys.argv)>1 else "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb").read_text()
    actual={}
    refs=set()
    for fp in blocks(board,'(footprint '):
        m=re.search(r'\(property "Reference" "([^"]+)"',fp)
        if not m: continue
        ref=m.group(1);refs.add(ref)
        for line in fp.splitlines():
            p=re.search(r'\(pad "([0-9]+)" .*?\(net [0-9]+ "([^"]+)"\)',line)
            if p: actual[(ref,p.group(1))]=p.group(2)
    expected={}
    def add(ref,pins,net):
        for pin in pins: expected[(ref,str(pin))]=net
    add("U1",[2],"MCU_XRSN");add("U1",[3,34,47,70,88],"+3V3_MCU")
    add("U1",[4,46,71,87],"+1V2_CORE");add("U1",[5,45,72,73,86],"GND")
    add("U1",[26,27,33],"AGND");add("U1",[62],"JTAG_TMS")
    for ref in ("C1","C2","C3","C4"): add(ref,[1],"+3V3_MCU");add(ref,[2],"GND")
    add("C5",[1],"+3V3_MCU");add("C5",[2],"AGND")
    for ref in ("C6","C7","C8","C9"): add(ref,[1],"+1V2_CORE");add(ref,[2],"GND")
    add("C10",[1],"MCU_XRSN");add("C10",[2],"GND")
    add("R1",[1],"+3V3_MCU");add("R1",[2],"MCU_XRSN")
    add("R2",[1],"+3V3_MCU");add("R2",[2],"JTAG_TMS")
    errors=[(k,want,actual.get(k)) for k,want in expected.items() if actual.get(k)!=want]
    unexpected=sorted(set(actual)-set(expected))
    if errors:
        for (ref,pad),want,got in errors: print(f"ERROR {ref}.{pad}: expected {want}, got {got}")
    if unexpected:
        for ref,pad in unexpected: print(f"ERROR unexpected connected PCB pad: {ref}.{pad} -> {actual[(ref,pad)]}")
    if errors or unexpected:
        return 1
    expected_refs={"U1","C1","C2","C3","C4","C5","C6","C7","C8","C9","C10","R1","R2"}
    missing=sorted(expected_refs-refs)
    extra=sorted(refs-expected_refs)
    if missing or extra:
        print("ERROR PCB footprint reference mismatch; missing:",", ".join(missing),"extra:",", ".join(extra));return 1
    if "(segment " in board or "(zone " in board: print("ERROR copper routing is not permitted at this placement checkpoint");return 1
    print(f"PASS: {len(expected)} PCB pad-net assignments verified; {len(refs)} footprints placed; no copper routing")
    return 0
if __name__=="__main__": raise SystemExit(main())
