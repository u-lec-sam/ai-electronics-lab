#!/usr/bin/env python3
"""Read-only KiCad 9.0.8 pcbnew diagnosis of C11 on disposable board/library copies."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

HW = Path("projects/002-modular-servo-drive/hardware")
BOARD = HW / "AEL-002_CONTROL_BOARD.kicad_pcb"
LIB_DIR = HW / "AEL_Passives.pretty"
LIB_FILE = LIB_DIR / "C_0805_2012Metric.kicad_mod"
REPORT = Path("C11_PCBNEW_FOOTPRINT_NEEDS_UPDATE.md")
DRC_COMPARE_FLAG = 0x01


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_call(obj, name, *args):
    if obj is None:
        return {"unavailable": name}
    fn = getattr(obj, name, None)
    if fn is None:
        return {"unavailable": name}
    try:
        return fn(*args)
    except Exception as exc:
        return {"error": f"{name}: {type(exc).__name__}: {exc}"}


def serializable(value):
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if hasattr(value, "AsDegrees"):
        try:
            return float(value.AsDegrees())
        except Exception:
            pass
    if hasattr(value, "x") and hasattr(value, "y"):
        try:
            return [int(value.x), int(value.y)]
        except Exception:
            pass
    if isinstance(value, (list, tuple)):
        return [serializable(x) for x in value]
    try:
        return str(value)
    except Exception:
        return repr(value)


def capture_methods(obj, methods):
    return {name: serializable(safe_call(obj, name)) for name in methods}


def iter_call(obj, name):
    value = safe_call(obj, name)
    return [] if isinstance(value, dict) else list(value)


def differences(left, right):
    return {
        key: {"board": left.get(key), "library": right.get(key)}
        for key in sorted(set(left) | set(right))
        if left.get(key) != right.get(key)
    }


def indexed_differences(left, right):
    out = {}
    for index in range(max(len(left), len(right))):
        a = left[index] if index < len(left) else None
        b = right[index] if index < len(right) else None
        if a != b:
            out[str(index)] = {"board": a, "library": b}
    return out


FOOTPRINT_METHODS = (
    "GetAttributes", "GetLocalClearance", "GetLocalSolderMaskMargin",
    "GetLocalSolderPasteMargin", "GetLocalSolderPasteMarginRatio",
    "GetLocalZoneConnection", "GetNetTiePadGroups", "GetOrientation",
    "IsFlipped", "GetStackupLayers", "GetStackupMode",
    "AllowSolderMaskBridges", "AllowMissingCourtyard",
    "GetFileFormatVersionAtLoad", "GetDescription", "GetKeywords",
)

PAD_METHODS = (
    "GetNumber", "GetPadToDieLength", "GetFPRelativePosition",
    "GetAttribute", "GetProperty", "GetShape", "GetDrillShape",
    "GetDrillSize", "GetSize", "GetDelta", "GetFPRelativeOrientation",
    "GetRemoveUnconnected", "GetKeepTopBottom", "GetOffset",
    "GetChamferPositions", "GetChamferRectRatio",
    "GetRoundRectRadiusRatio", "GetCustomShapeInZoneOpt",
    "GetThermalSpokeAngle", "GetZoneConnectionOverrides",
    "GetClearanceOverrides", "GetSolderMaskExpansion",
    "GetSolderPasteMargin", "GetLocalClearance",
    "GetLocalSolderMaskMargin", "GetLocalSolderPasteMargin",
    "GetLocalSolderPasteMarginRatio", "GetLayerSet", "GetPrimitives",
)

GRAPHIC_METHODS = (
    "GetClass", "GetLayer", "GetShape", "GetWidth", "GetText",
    "GetStart", "GetEnd", "GetCenter", "GetArcMid",
    "GetBezierC1", "GetBezierC2", "GetRadius", "GetPolyPoints",
    "GetTextAngle", "GetTextSize", "GetTextThickness",
    "GetItalic", "GetBold", "GetHorizJustify", "GetVertJustify",
    "GetKeepUpright", "GetKnockout", "GetMirrored",
)

ZONE_METHODS = (
    "GetClass", "GetLayerSet", "GetNetCode", "GetLocalClearance",
    "GetThermalReliefGap", "GetThermalReliefSpokeWidth",
    "GetPadConnection", "GetPriority", "GetIsRuleArea",
)


def compare_board(board_path: Path, library_dir: Path):
    import pcbnew

    board = pcbnew.LoadBoard(str(board_path))
    if board is None:
        raise RuntimeError(f"pcbnew.LoadBoard failed: {board_path}")
    placed = next((fp for fp in board.GetFootprints()
                   if str(fp.GetReference()) == "C11"), None)
    if placed is None:
        raise RuntimeError("C11 was not found on the disposable board")
    library = pcbnew.FootprintLoad(str(library_dir), "C_0805_2012Metric")
    if library is None:
        raise RuntimeError(f"pcbnew.FootprintLoad failed: {library_dir}")

    reporter_available = callable(getattr(pcbnew, "WX_STRING_REPORTER", None))
    reporter_messages = None
    reporter_api_error = None
    if reporter_available:
        try:
            reporter = pcbnew.WX_STRING_REPORTER()
            needs_update = bool(
                placed.FootprintNeedsUpdate(
                    library, DRC_COMPARE_FLAG, reporter
                )
            )
            reporter_messages = str(reporter.GetMessages())
        except Exception as exc:
            reporter_api_error = f"{type(exc).__name__}: {exc}"
            needs_update = bool(
                placed.FootprintNeedsUpdate(library, DRC_COMPARE_FLAG)
            )
    else:
        needs_update = bool(
            placed.FootprintNeedsUpdate(library, DRC_COMPARE_FLAG)
        )

    result = {
        "pcbnew_version": str(pcbnew.GetBuildVersion()),
        "board_reference": str(placed.GetReference()),
        "board_value": str(placed.GetValue()),
        "board_fpid": str(placed.GetFPIDAsString()),
        "library_fpid": str(library.GetFPIDAsString()),
        "footprint_needs_update_drc_mode": needs_update,
        "footprint_needs_update_reporter_available": reporter_available,
        "footprint_needs_update_reporter_messages": reporter_messages,
        "footprint_needs_update_reporter_api_error": reporter_api_error,
        "compare_flag": DRC_COMPARE_FLAG,
        "footprint_properties": {
            "board": capture_methods(placed, FOOTPRINT_METHODS),
            "library": capture_methods(library, FOOTPRINT_METHODS),
        },
    }
    result["footprint_property_differences"] = differences(
        result["footprint_properties"]["board"],
        result["footprint_properties"]["library"],
    )

    board_pads = {
        str(p.GetNumber()): p for p in iter_call(placed, "Pads")
    }
    library_pads = {
        str(p.GetNumber()): p for p in iter_call(library, "Pads")
    }
    result["pad_numbers"] = {
        "board": sorted(board_pads), "library": sorted(library_pads)
    }
    result["pad_differences"] = {}
    for number in sorted(set(board_pads) | set(library_pads)):
        if number not in board_pads or number not in library_pads:
            result["pad_differences"][number] = {
                "board_present": number in board_pads,
                "library_present": number in library_pads,
            }
            continue
        left = capture_methods(board_pads[number], PAD_METHODS)
        right = capture_methods(library_pads[number], PAD_METHODS)
        diff = differences(left, right)
        if diff:
            result["pad_differences"][number] = diff

    board_graphics = [
        capture_methods(x, GRAPHIC_METHODS)
        for x in iter_call(placed, "GraphicalItems")
    ]
    library_graphics = [
        capture_methods(x, GRAPHIC_METHODS)
        for x in iter_call(library, "GraphicalItems")
    ]
    result["graphics"] = {
        "board_count": len(board_graphics),
        "library_count": len(library_graphics),
        "differences_by_index": indexed_differences(
            board_graphics, library_graphics
        ),
        "board_signatures": board_graphics,
        "library_signatures": library_graphics,
    }

    board_zones = [
        capture_methods(x, ZONE_METHODS)
        for x in iter_call(placed, "Zones")
    ]
    library_zones = [
        capture_methods(x, ZONE_METHODS)
        for x in iter_call(library, "Zones")
    ]
    result["zones"] = {
        "board_count": len(board_zones),
        "library_count": len(library_zones),
        "differences_by_index": indexed_differences(
            board_zones, library_zones
        ),
        "board_signatures": board_zones,
        "library_signatures": library_zones,
    }
    result["getter_coverage"] = {
        "footprint": result["footprint_properties"],
        "pad_getters": list(PAD_METHODS),
        "graphic_getters": list(GRAPHIC_METHODS),
        "zone_getters": list(ZONE_METHODS),
    }
    return result


def main():
    version = subprocess.check_output(
        ["kicad-cli", "version"], text=True
    ).strip()
    if version != "9.0.8":
        raise RuntimeError(f"expected KiCad 9.0.8, got {version}")

    originals = {
        str(path): sha256(path) for path in (BOARD, LIB_FILE)
    }
    diagnosis = None
    try:
        with tempfile.TemporaryDirectory(
            prefix="ael-c11-pcbnew-readonly-"
        ) as temp:
            root = Path(temp)
            board_copy = root / BOARD.name
            library_copy = root / LIB_DIR.name
            shutil.copy2(BOARD, board_copy)
            shutil.copytree(LIB_DIR, library_copy)
            shutil.copy2(HW / "fp-lib-table", root / "fp-lib-table")
            diagnosis = compare_board(board_copy, library_copy)
            diagnosis["kicad_cli_version"] = version
            diagnosis["source_board_sha256_before"] = originals[str(BOARD)]
            diagnosis["source_library_sha256_before"] = originals[str(LIB_FILE)]
            diagnosis["comparison_scope"] = (
                "pcbnew read-only comparison on temporary copies; "
                "FootprintNeedsUpdate called with DRC compare flag 0x01 and WX_STRING_REPORTER when exposed"
            )
    finally:
        after = {str(path): sha256(path) for path in (BOARD, LIB_FILE)}
        changed = [
            str(path) for path in (BOARD, LIB_FILE)
            if after[str(path)] != originals[str(path)]
        ]
        if changed:
            raise RuntimeError(
                "original source files changed unexpectedly: "
                + ", ".join(changed)
            )

    diagnosis["source_board_sha256_after"] = after[str(BOARD)]
    diagnosis["source_library_sha256_after"] = after[str(LIB_FILE)]
    diagnosis["original_source_hashes_unchanged"] = True
    report = [
        "# C11 pcbnew FootprintNeedsUpdate diagnosis",
        "",
        "All KiCad objects were loaded from temporary copies. "
        "No source file was opened for writing.",
        "",
        "JSON diagnostic follows:",
        json.dumps(diagnosis, indent=2, sort_keys=True, default=str),
        "",
        "A true FootprintNeedsUpdate result means a mismatch remains. "
        "When WX_STRING_REPORTER is exposed, the KiCad parity checker is "
        "asked to report every exact differing property/item. The reporter "
        "API is optional because KiCad SWIG exports vary by version. Raw "
        "getter snapshots are supplementary and may use different coordinate "
        "frames; do not treat an empty raw getter diff as proof of parity.",
        "",
    ]
    REPORT.write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))
    print("Original PCB and footprint library SHA-256 unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
