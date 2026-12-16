#!/usr/bin/env python3
"""Prove C11 rotated-pad orientation normalization on disposable copies only."""
from __future__ import annotations
import copy, hashlib, json, re, shutil, subprocess, tempfile
from pathlib import Path

HW=Path("projects/002-modular-servo-drive/hardware")
BOARD=HW/"AEL-002_CONTROL_BOARD.kicad_pcb"
LIB_DIR=HW/"AEL_Passives.pretty"
LIB_FILE=LIB_DIR/"C_0805_2012Metric.kicad_mod"
REPORT=Path("C11_PAD_ORIENTATION_NORMALIZATION.md")
DRC_FLAG=0x01
GRAPHIC_TYPES={"fp_line","fp_arc","fp_circle","fp_poly","fp_rect","fp_text"}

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

def emit(x): return "("+ " ".join(emit(y) for y in x)+")" if isinstance(x,list) else x
def head(x): return x[0] if isinstance(x,list) and x else ""
def value(x): return x[1:-1] if isinstance(x,str) and x.startswith('"') and x.endswith('"') else str(x)
def children(x,n): return [v for v in x if isinstance(v,list) and head(v)==n]
def child(x,n): return next(iter(children(x,n)),None)
def angle_at(x):
    a=child(x,"at")
    return float(a[3]) if a is not None and len(a)>3 else 0.0
def set_angle(x,a):
    node=child(x,"at")
    if node is None or len(node)<4: raise ValueError("pad missing explicit at angle")
    node[3]=format(a%360.0,".12g")
def strip_identity(x):
    if not isinstance(x,list): return x
    return [strip_identity(v) for v in x if not(isinstance(v,list) and head(v) in {"uuid","tstamp","net"})]
def normalized_pad_signature(pad,fp_angle):
    out=copy.deepcopy(pad); set_angle(out,angle_at(out)-fp_angle); return strip_identity(out)
def pad_geometry_without_angle(pad):
    out=copy.deepcopy(pad); set_angle(out,0.0); return strip_identity(out)
def geometry_signature(x): return strip_identity(x)

def find_c11(board):
    found=[x for x in board if isinstance(x,list) and head(x)=="footprint"
           and value(x[1])=="AEL_Passives:C_0805_2012Metric"
           and any(isinstance(p,list) and head(p)=="property" and len(p)>2
                   and value(p[1])=="Reference" and value(p[2])=="C11" for p in x)]
    if len(found)!=1: raise RuntimeError(f"expected one C11, found {len(found)}")
    return found[0]
def pad_map(fp):
    pads={value(p[1]):p for p in children(fp,"pad")}
    if len(pads)!=len(children(fp,"pad")): raise RuntimeError("duplicate C11 pad numbers")
    return pads

def normalize_c11_pad_angles(board_tree,library_tree):
    placed=find_c11(board_tree); rotation=angle_at(placed)
    bp,lp=pad_map(placed),pad_map(library_tree)
    if not bp or set(bp)!=set(lp): raise RuntimeError("C11 board/library pad numbers differ or are empty")
    changes={}
    for number in sorted(bp):
        current,lib=angle_at(bp[number]),angle_at(lp[number])
        if pad_geometry_without_angle(bp[number])!=pad_geometry_without_angle(lp[number]):
            raise RuntimeError(f"pad {number}: local geometry other than orientation differs")
        expected=(lib+rotation)%360.0
        changes[number]={"board_angle_before_deg":current,"library_local_angle_deg":lib,
          "footprint_rotation_deg":rotation,"expected_board_angle_deg":expected,
          "relative_before_deg":(current-rotation)%360.0}
        set_angle(bp[number],expected)
        changes[number]["relative_after_deg"]=(angle_at(bp[number])-rotation)%360.0
    for number in sorted(bp):
        if normalized_pad_signature(bp[number],rotation)!=geometry_signature(lp[number]):
            raise RuntimeError(f"pad {number}: normalized local geometry mismatch")
    bg=sorted((geometry_signature(x) for x in placed if isinstance(x,list) and head(x) in GRAPHIC_TYPES),key=repr)
    lg=sorted((geometry_signature(x) for x in library_tree if isinstance(x,list) and head(x) in GRAPHIC_TYPES),key=repr)
    if bg!=lg: raise RuntimeError("C11 graphic geometry differs from library")
    return {"footprint_rotation_deg":rotation,"pad_changes":changes,
      "pad_local_geometry_equal":True,"graphic_count_board":len(bg),
      "graphic_count_library":len(lg),"graphic_geometry_equal":True}

def run_drc(board_path,workdir):
    proc=subprocess.run(["kicad-cli","pcb","drc",board_path.name],cwd=workdir,text=True,
      stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False)
    report=workdir/(board_path.stem+"-drc.rpt")
    if not report.exists(): raise RuntimeError(f"DRC report missing: {proc.stdout}")
    data=report.read_text(encoding="utf-8",errors="replace")
    mismatch=len(re.findall(r"^\[lib_footprint_mismatch\]:",data,re.M))
    unrouted=re.search(r"Found (\d+) unconnected pads",data)
    return {"exit_code":proc.returncode,"mismatch_count":mismatch,
      "unconnected_pad_count":int(unrouted.group(1)) if unrouted else None,"report":data}

def parity(board_path,library_dir):
    import pcbnew
    board=pcbnew.LoadBoard(str(board_path))
    placed=next((f for f in board.GetFootprints() if str(f.GetReference())=="C11"),None)
    lib=pcbnew.FootprintLoad(str(library_dir),"C_0805_2012Metric")
    if placed is None or lib is None: raise RuntimeError("pcbnew load failed")
    return {"needs_update":bool(placed.FootprintNeedsUpdate(lib,DRC_FLAG)),
      "relative_pad_angles_deg":{str(p.GetNumber()):float(p.GetFPRelativeOrientation().AsDegrees()) for p in placed.Pads()},
      "pcbnew_version":str(pcbnew.GetBuildVersion())}

def copy_fixture(dest):
    dest.mkdir(parents=True); shutil.copy2(BOARD,dest/BOARD.name)
    shutil.copytree(LIB_DIR,dest/LIB_DIR.name); shutil.copy2(HW/"fp-lib-table",dest/"fp-lib-table")
    return dest/BOARD.name

def main():
    version=subprocess.check_output(["kicad-cli","version"],text=True).strip()
    if version!="9.0.8": raise RuntimeError(f"expected KiCad 9.0.8, got {version}")
    originals={str(p):sha256(p) for p in (BOARD,LIB_FILE)}
    library=parse_sexpr(LIB_FILE.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="ael-c11-pad-angle-") as td:
        root=Path(td); bd=root/"baseline"; cd=root/"candidate"
        bb=copy_fixture(bd); cb=copy_fixture(cd)
        before_drc=run_drc(bb,bd); before_parity=parity(bb,bd/LIB_DIR.name)
        tree=parse_sexpr(cb.read_text(encoding="utf-8"))
        normalized=normalize_c11_pad_angles(tree,library)
        cb.write_text(emit(tree)+"\n",encoding="utf-8")
        after_drc=run_drc(cb,cd); after_parity=parity(cb,cd/LIB_DIR.name)
    after={str(p):sha256(p) for p in (BOARD,LIB_FILE)}
    if after!=originals: raise RuntimeError("original PCB/library hashes changed")
    result={"kicad_cli_version":version,"board_sha256_before":originals[str(BOARD)],
      "board_sha256_after":after[str(BOARD)],"library_sha256_before":originals[str(LIB_FILE)],
      "library_sha256_after":after[str(LIB_FILE)],"original_hashes_unchanged":True,
      "normalization":normalized,
      "baseline":{"drc":{k:v for k,v in before_drc.items() if k!="report"},"pcbnew":before_parity},
      "candidate":{"drc":{k:v for k,v in after_drc.items() if k!="report"},"pcbnew":after_parity},
      "source_mutated":False}
    lines=["# C11 pad-orientation normalization experiment","",
      "All edits and KiCad checks used disposable copies. Tracked inputs were read-only.","",
      json.dumps(result,indent=2,sort_keys=True),"",
      "Pass requires local pad geometry and all graphics to match, zero candidate library-mismatch DRC markers, and pcbnew FootprintNeedsUpdate=false.",""]
    REPORT.write_text("\n".join(lines),encoding="utf-8"); print("\n".join(lines))
    if before_drc["mismatch_count"] not in (0, 1):
        raise RuntimeError("baseline has unexpected C11 mismatch count")
    if bool(before_drc["mismatch_count"]) != bool(before_parity["needs_update"]):
        raise RuntimeError("baseline DRC mismatch and pcbnew FootprintNeedsUpdate disagree")
    # Accept either the historical one-mismatch state or the corrected clean state.
    # In both cases the disposable candidate must finish with zero mismatch and no update.
    if after_drc["mismatch_count"]!=0 or after_parity["needs_update"]:
        raise RuntimeError("pad-angle normalization did not clear C11 library parity")
    if after_drc["unconnected_pad_count"]!=before_drc["unconnected_pad_count"]:
        raise RuntimeError("pad-angle normalization changed expected unrouted-pad count")
    return 0

if __name__=="__main__": raise SystemExit(main())
