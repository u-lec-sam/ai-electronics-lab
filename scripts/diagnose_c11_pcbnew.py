#!/usr/bin/env python3
"""Read-only KiCad 9.0.8 pcbnew diagnosis of C11 on disposable board/library copies."""
from __future__ import annotations
import hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
HW=Path("projects/002-modular-servo-drive/hardware")
BOARD=HW/"AEL-002_CONTROL_BOARD.kicad_pcb"
LIB_DIR=HW/"AEL_Passives.pretty"
LIB_FILE=LIB_DIR/"C_0805_2012Metric.kicad_mod"
REPORT=Path("C11_PCBNEW_FOOTPRINT_NEEDS_UPDATE.md")

def sha256(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def vec(value): return [int(value.x),int(value.y)]
def enum_value(value):
    try: return int(value)
    except (TypeError,ValueError): return str(value)
def safe_call(obj,name,*args):
    fn=getattr(obj,name,None)
    if fn is None: return {"unavailable":name}
    try: return fn(*args)
    except Exception as exc: return {"error":f"{name}: {type(exc).__name__}: {exc}"}
def pad_signature(pad):
    out={}
    for key,method in (("number","GetNumber"),("pad_to_die_length_iu","GetPadToDieLength"),("attribute","GetAttribute"),("property","GetProperty"),("shape","GetShape"),("drill_shape","GetDrillShape"),("remove_unconnected","GetRemoveUnconnected"),("keep_top_bottom","GetKeepTopBottom")):
        value=safe_call(pad,method); out[key]=enum_value(value) if not isinstance(value,dict) else value
    for key,method in (("relative_position_iu","GetFPRelativePosition"),("size_iu","GetSize"),("delta_iu","GetDelta"),("drill_size_iu","GetDrillSize")):
        value=safe_call(pad,method); out[key]=vec(value) if hasattr(value,"x") else value
    angle=safe_call(pad,"GetFPRelativeOrientation")
    out["relative_orientation"]=float(angle.AsDegrees()) if hasattr(angle,"AsDegrees") else str(angle)
    layers=safe_call(pad,"GetLayerSet")
    out["layer_set_hex"]=safe_call(layers,"FmtHex") if not isinstance(layers,dict) else layers
    return out
def item_signature(item):
    out={"class":str(safe_call(item,"GetClass"))}
    for key,method in (("layer","GetLayer"),("shape","GetShape"),("width_iu","GetWidth"),("text","GetText")):
        value=safe_call(item,method); out[key]=enum_value(value) if not isinstance(value,dict) else value
    for key,method in (("start_iu","GetStart"),("end_iu","GetEnd"),("center_iu","GetCenter"),("arc_mid_iu","GetArcMid")):
        value=safe_call(item,method); out[key]=vec(value) if hasattr(value,"x") else value
    return out
def iter_call(obj,name):
    value=safe_call(obj,name)
    return [] if isinstance(value,dict) else list(value)
def compare_board(board_path,library_dir):
    import pcbnew
    board=pcbnew.LoadBoard(str(board_path))
    if board is None: raise RuntimeError(f"pcbnew.LoadBoard failed: {board_path}")
    placed=next((fp for fp in board.GetFootprints() if str(fp.GetReference())=="C11"),None)
    if placed is None: raise RuntimeError("C11 was not found by pcbnew in the disposable board")
    library=pcbnew.FootprintLoad(str(library_dir),"C_0805_2012Metric")
    if library is None: raise RuntimeError(f"pcbnew.FootprintLoad failed: {library_dir}")
    # KiCad DRC provider passes BOARD_ITEM::COMPARE_FLAGS::DRC (0x01).
    result={
      "pcbnew_version":str(pcbnew.GetBuildVersion()),"board_reference":str(placed.GetReference()),"board_value":str(placed.GetValue()),
      "board_fpid":str(placed.GetFPIDAsString()),"library_fpid":str(library.GetFPIDAsString()),
      "footprint_needs_update_drc_mode":bool(placed.FootprintNeedsUpdate(library,1)),
      "footprint_attributes":{"board":enum_value(placed.GetAttributes()),"library":enum_value(library.GetAttributes())},
      "stackup_mode":{"board":safe_call(placed,"GetStackupMode"),"library":safe_call(library,"GetStackupMode")},
      "footprint_layer_set_hex":{"board":safe_call(safe_call(placed,"GetLayerSet"),"FmtHex"),"library":safe_call(safe_call(library,"GetLayerSet"),"FmtHex")},
      "allow_solder_mask_bridges":{"board":safe_call(placed,"AllowSolderMaskBridges"),"library":safe_call(library,"AllowSolderMaskBridges")}}
    bp={str(p.GetNumber()):p for p in iter_call(placed,"Pads")}; lp={str(p.GetNumber()):p for p in iter_call(library,"Pads")}
    result["pad_numbers"]={"board":sorted(bp),"library":sorted(lp)}; result["pad_differences"]={}
    for number in sorted(set(bp)|set(lp)):
        if number not in bp or number not in lp:
            result["pad_differences"][number]={"board_present":number in bp,"library_present":number in lp}; continue
        left,right=pad_signature(bp[number]),pad_signature(lp[number])
        diff={k:{"board":left.get(k),"library":right.get(k)} for k in sorted(set(left)|set(right)) if left.get(k)!=right.get(k)}
        if diff: result["pad_differences"][number]=diff
    bg=[item_signature(x) for x in iter_call(placed,"GraphicalItems")]; lg=[item_signature(x) for x in iter_call(library,"GraphicalItems")]
    result["graphics"]={"board_count":len(bg),"library_count":len(lg),"board_signatures":bg,"library_signatures":lg}
    bz=[item_signature(x) for x in iter_call(placed,"Zones")]; lz=[item_signature(x) for x in iter_call(library,"Zones")]
    result["zones"]={"board_count":len(bz),"library_count":len(lz),"board_signatures":bz,"library_signatures":lz}
    return result
def main():
    version=subprocess.check_output(["kicad-cli","version"],text=True).strip()
    if version!="9.0.8": raise RuntimeError(f"expected KiCad 9.0.8, got {version}")
    originals={str(p):sha256(p) for p in (BOARD,LIB_FILE)}
    with tempfile.TemporaryDirectory(prefix="ael-c11-pcbnew-readonly-") as temp:
        root=Path(temp); board_copy=root/BOARD.name; library_copy=root/LIB_DIR.name
        shutil.copy2(BOARD,board_copy); shutil.copytree(LIB_DIR,library_copy); shutil.copy2(HW/"fp-lib-table",root/"fp-lib-table")
        diagnosis=compare_board(board_copy,library_copy)
        diagnosis["kicad_cli_version"]=version; diagnosis["source_board_sha256"]=originals[str(BOARD)]; diagnosis["source_library_sha256"]=originals[str(LIB_FILE)]
        diagnosis["comparison_scope"]="pcbnew read-only comparison on temporary copies; FootprintNeedsUpdate called with DRC compare flag 0x01"
        report=["# C11 pcbnew FootprintNeedsUpdate diagnosis","","All KiCad objects were loaded from temporary copies. No source file was opened for writing.","","JSON diagnostic follows:",json.dumps(diagnosis,indent=2,sort_keys=True,default=str),"","False means pcbnew reports parity in DRC mode. True means a mismatch remains. Getter-level differences identify exposed property groups. An empty getter diff does not prove parity; the remaining comparison may be in geometry or a KiCad internal property not exposed by this diagnostic.",""]
        REPORT.write_text("\n".join(report),encoding="utf-8"); print("\n".join(report))
    changed=[str(p) for p in (BOARD,LIB_FILE) if sha256(p)!=originals[str(p)]]
    if changed: raise RuntimeError("original source files changed unexpectedly: "+", ".join(changed))
    print("Original PCB and footprint library SHA-256 unchanged."); return 0
if __name__=="__main__": raise SystemExit(main())
