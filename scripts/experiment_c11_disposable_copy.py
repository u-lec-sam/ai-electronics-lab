#!/usr/bin/env python3
"""Refresh C11 from its local library on disposable copies and compare KiCad 9 DRC."""
from __future__ import annotations
import copy, hashlib, re, shutil, subprocess, tempfile
from pathlib import Path

HW=Path("projects/002-modular-servo-drive/hardware")
BOARD=HW/"AEL-002_CONTROL_BOARD.kicad_pcb"
LIB_DIR=HW/"AEL_Passives.pretty"
LIB_FILE=LIB_DIR/"C_0805_2012Metric.kicad_mod"
REPORT=Path("C11_DISPOSABLE_COPY_COMPARISON.md")

def sha256(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def parse_sexpr(source):
    tokens=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+',source); i=0
    def one():
        nonlocal i
        if i>=len(tokens) or tokens[i]!="(": raise ValueError("expected (")
        i+=1; out=[]
        while i<len(tokens) and tokens[i]!=")":
            if tokens[i]=="(": out.append(one())
            else: out.append(tokens[i]); i+=1
        if i>=len(tokens): raise ValueError("unterminated S-expression")
        i+=1; return out
    root=one()
    if i!=len(tokens): raise ValueError("trailing S-expression")
    return root

def emit(x):
    return "("+ " ".join(emit(y) for y in x)+")" if isinstance(x,list) else x

def head(x): return x[0] if isinstance(x,list) and x else ""
def qv(x): return x[1][1:-1] if len(x)>1 and isinstance(x[1],str) and x[1].startswith('"') else ""
def allc(x,n): return [v for v in x if isinstance(v,list) and head(v)==n]
def child(x,n): return next(iter(allc(x,n)),None)
def setq(x,i,v): x[i]='"'+v.replace("\\","\\\\").replace('"','\\"')+'"'

def refresh(board,lib):
    old=next((x for x in board if isinstance(x,list) and head(x)=="footprint" and qv(x)=="AEL_Passives:C_0805_2012Metric"),None)
    if old is None: raise RuntimeError("C11 footprint not found")
    refp=next(x for x in allc(old,"property") if qv(x)=="Reference")
    valp=next(x for x in allc(old,"property") if qv(x)=="Value")
    ref,val=refp[2][1:-1],valp[2][1:-1]
    header=[copy.deepcopy(child(old,n)) for n in ("layer","uuid","at","path","sheetname","sheetfile") if child(old,n) is not None]
    oldpads={qv(x):x for x in allc(old,"pad")}
    libpads={qv(x):x for x in allc(lib,"pad")}
    if set(oldpads)!=set(libpads) or set(oldpads)!={"1","2"}: raise RuntimeError("C11 pad numbering differs")
    merged=["footprint",'"AEL_Passives:C_0805_2012Metric"']+header
    for name,value in (("Reference",ref),("Value",val)):
        p=copy.deepcopy(next(x for x in allc(lib,"property") if qv(x)==name))
        setq(p,2,value)
        oldp=next(x for x in allc(old,"property") if qv(x)==name)
        uid=child(oldp,"uuid")
        if uid is not None: p=[x for x in p if not(isinstance(x,list) and head(x)=="uuid")]+[copy.deepcopy(uid)]
        merged.append(p)
    for item in lib[2:]:
        if not isinstance(item,list): continue
        kind=head(item)
        if kind in {"version","generator","layer","property","pad"}: continue
        if kind=="fp_text":
            repl=copy.deepcopy(item); typ=repl[1]; txt=repl[2]
            prior=next((x for x in allc(old,"fp_text") if len(x)>2 and x[1]==typ and x[2]==txt),None)
            if prior is not None and child(prior,"uuid") is not None:
                repl=[x for x in repl if not(isinstance(x,list) and head(x)=="uuid")]+[copy.deepcopy(child(prior,"uuid"))]
            merged.append(repl)
        else: merged.append(copy.deepcopy(item))
    for num in sorted(libpads):
        pad=copy.deepcopy(libpads[num]); prior=oldpads[num]
        for meta in ("net","uuid"):
            m=child(prior,meta)
            pad=[x for x in pad if not(isinstance(x,list) and head(x)==meta)]
            if m is not None: pad.append(copy.deepcopy(m))
        merged.append(pad)
    board[board.index(old)]=merged
    check=next(x for x in board if isinstance(x,list) and head(x)=="footprint" and qv(x)=="AEL_Passives:C_0805_2012Metric")
    if child(check,"at")!=header[2]: raise RuntimeError("C11 placement changed")
    for num,pad in oldpads.items():
        new=next(x for x in allc(check,"pad") if qv(x)==num)
        if child(new,"net")!=child(pad,"net"): raise RuntimeError("C11 net assignment changed")
    return ref,val

def drc(path,cwd):
    proc=subprocess.run(["kicad-cli","pcb","drc",path.name],cwd=cwd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False)
    report=cwd/(path.stem+"-drc.rpt")
    if not report.exists(): raise RuntimeError("DRC report missing: "+proc.stdout)
    data=report.read_text(encoding="utf-8",errors="replace")
    return len(re.findall(r"\[lib_footprint_mismatch\]",data)),data

def main():
    version=subprocess.check_output(["kicad-cli","version"],text=True).strip()
    if version!="9.0.8": raise RuntimeError("expected KiCad 9.0.8, got "+version)
    original={str(p):sha256(p) for p in (BOARD,LIB_FILE)}
    lib=parse_sexpr(LIB_FILE.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="ael-c11-copy-") as td:
        work=Path(td); shutil.copy2(BOARD,work/BOARD.name); shutil.copytree(LIB_DIR,work/LIB_DIR.name); shutil.copy2(HW/"fp-lib-table",work/"fp-lib-table")
        bp=work/BOARD.name
        before,before_report=drc(bp,work)
        board=parse_sexpr(bp.read_text(encoding="utf-8")); ref,val=refresh(board,lib)
        bp.write_text(emit(board)+"\n",encoding="utf-8")
        after,after_report=drc(bp,work)
        status="RESOLVED ON DISPOSABLE COPY" if before>0 and after==0 else "WARNING REMAINS / INCONCLUSIVE" if after>=before else "WARNING COUNT REDUCED; REVIEW REQUIRED"
        lines=["# C11 disposable-copy library refresh comparison","",f"- KiCad: {version}",f"- Original board SHA-256: {original[str(BOARD)]}",f"- Original library SHA-256: {original[str(LIB_FILE)]}",f"- Preserved instance: {ref} / {val}","- Only a temporary board copy was refreshed from the local library.",f"- lib_footprint_mismatch before: {before}",f"- lib_footprint_mismatch after: {after}",f"- Result: {status}","- Pad numbers, pad nets, instance UUID, reference/value and placement were preserved.","- Original source files were never written.","- No routing, copper, stack-up, BOM or physical assembly changed.",""]
        REPORT.write_text("\n".join(lines),encoding="utf-8")
        print("\n".join(lines))
        print("BEFORE DRC:",*[x for x in before_report.splitlines() if "lib_footprint_mismatch" in x or "DRC violations" in x],sep="\n")
        print("AFTER DRC:",*[x for x in after_report.splitlines() if "lib_footprint_mismatch" in x or "DRC violations" in x],sep="\n")
    changed=[str(p) for p in (BOARD,LIB_FILE) if sha256(p)!=original[str(p)]]
    if changed: raise RuntimeError("tracked inputs changed: "+", ".join(changed))
    return 0

if __name__=="__main__": raise SystemExit(main())
