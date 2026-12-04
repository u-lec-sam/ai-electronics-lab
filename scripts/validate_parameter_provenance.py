"""Validate provenance binding for canonical AEL-002 payload v1."""
from __future__ import annotations
import hashlib
import re
import struct
from typing import Any

FIELD_BITS = {
    "pole_pairs": (0, "pair"),
    "encoder_counts_per_rev": (1, "decoded count / mechanical revolution"),
    "rs_uohm": (2, "micro-ohm / phase"),
    "ld_nh": (3, "nH"),
    "lq_nh": (4, "nH"),
    "psi_f_nwb": (5, "nWb"),
    "kt_nnm_per_apeak": (6, "nN.m / A_peak"),
    "j_nkg_m2": (7, "nkg.m^2"),
    "b_nnms_per_rad": (8, "nN.m.s / rad"),
    "tc_unm": (9, "micro-N.m"),
    "tl_unm": (10, "micro-N.m"),
    "phase_current_peak_ma": (11, "mA_peak"),
    "speed_limit_rpm": (12, "mechanical rpm"),
    "reference_winding_temp_mc": (13, "milli-degC"),
}
GRADES = {"DATASHEET_NOMINAL", "MODEL_DERIVED", "SIMULATED", "MEASURED"}
HEX_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def decode_payload_v1(payload: bytes) -> tuple[int, dict[str, int]]:
    if len(payload) != 62:
        raise ValueError("canonical AEL-002 payload v1 must be exactly 62 bytes")
    fields = {
        "pole_pairs": (4, "<H"),
        "encoder_counts_per_rev": (6, "<I"),
        "rs_uohm": (10, "<I"),
        "ld_nh": (14, "<I"),
        "lq_nh": (18, "<I"),
        "psi_f_nwb": (22, "<I"),
        "kt_nnm_per_apeak": (26, "<I"),
        "j_nkg_m2": (30, "<Q"),
        "b_nnms_per_rad": (38, "<I"),
        "tc_unm": (42, "<i"),
        "tl_unm": (46, "<i"),
        "phase_current_peak_ma": (50, "<I"),
        "speed_limit_rpm": (54, "<I"),
        "reference_winding_temp_mc": (58, "<i"),
    }
    valid_mask = struct.unpack_from("<I", payload, 0)[0]
    values = {name: struct.unpack_from(fmt, payload, offset)[0]
              for name, (offset, fmt) in fields.items()}
    return valid_mask, values


def validate_manifest(manifest: dict[str, Any], payload_valid_mask: int,
                      payload_sha256: str | None = None,
                      payload_values: dict[str, int] | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be an object"]
    if manifest.get("manifest_version") != 1:
        errors.append("manifest_version must be 1")
    if manifest.get("payload_schema_version") != 1:
        errors.append("payload_schema_version must be 1")
    if manifest.get("valid_mask") != payload_valid_mask:
        errors.append("manifest valid_mask does not match payload valid_mask")
    if payload_valid_mask < 0 or payload_valid_mask & ~0x3FFF:
        errors.append("payload valid_mask has unknown bits")
    digest = manifest.get("payload_sha256")
    if payload_valid_mask:
        if not isinstance(digest, str) or not HEX_SHA256.fullmatch(digest):
            errors.append("non-empty payload requires a lowercase SHA-256 digest")
        elif payload_sha256 is not None and digest != payload_sha256:
            errors.append("manifest digest does not match canonical payload bytes")
    elif digest not in (None, ""):
        if not isinstance(digest, str) or not HEX_SHA256.fullmatch(digest):
            errors.append("payload_sha256 must be null or a lowercase SHA-256 digest")

    records = manifest.get("parameters")
    if not isinstance(records, list):
        return errors + ["parameters must be an array"]
    by_name: dict[str, dict[str, Any]] = {}
    for record in records:
        if not isinstance(record, dict):
            errors.append("each parameter record must be an object")
            continue
        name = record.get("name")
        if name not in FIELD_BITS:
            errors.append(f"unknown parameter record: {name!r}")
            continue
        if name in by_name:
            errors.append(f"duplicate parameter record: {name}")
            continue
        by_name[name] = record
    if set(by_name) != set(FIELD_BITS):
        errors.append("manifest must contain exactly one record for every v1 field")

    for name, (bit, unit) in FIELD_BITS.items():
        record = by_name.get(name)
        if record is None:
            continue
        if record.get("valid_bit") != bit:
            errors.append(f"{name}: valid_bit must be {bit}")
        if record.get("unit") != unit:
            errors.append(f"{name}: unit must be {unit!r}")
        is_valid = bool(payload_valid_mask & (1 << bit))
        status, grade = record.get("status"), record.get("evidence_grade")
        value, evidence = record.get("value_scaled"), record.get("evidence")
        if not is_valid:
            if status != "UNPOPULATED" or grade is not None or value is not None or evidence is not None:
                errors.append(f"{name}: unset payload field must remain UNPOPULATED with null evidence")
            continue
        if status != "VALID":
            errors.append(f"{name}: valid payload bit requires status VALID")
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"{name}: valid payload bit requires integer value_scaled")
        elif payload_values is not None and value != payload_values.get(name):
            errors.append(f"{name}: evidence value_scaled does not match canonical payload")
        if grade not in GRADES:
            errors.append(f"{name}: evidence_grade must be one of {sorted(GRADES)}")
        if not isinstance(evidence, dict):
            errors.append(f"{name}: valid field requires an evidence object")
            continue
        for key in ("record_id", "method", "conditions", "source_uri"):
            if not evidence.get(key):
                errors.append(f"{name}: evidence.{key} is required")
        grade_fields = {
            "DATASHEET_NOMINAL": ("manufacturer", "part_number", "document_id", "revision", "location"),
            "MODEL_DERIVED": ("equation_ref", "input_record_ids", "assumptions"),
            "SIMULATED": ("model_id", "model_revision", "solver", "test_case", "input_record_ids"),
            "MEASURED": ("measurement_record_id", "instrument_id", "calibration_record_id", "uncertainty"),
        }
        for key in grade_fields.get(grade, ()):
            item = evidence.get(key)
            if item is None or item == "" or item == []:
                errors.append(f"{name}: {grade} requires evidence.{key}")
    return errors



def validate_manifest_for_payload(manifest: dict[str, Any], payload: bytes) -> list[str]:
    try:
        valid_mask, values = decode_payload_v1(payload)
    except (TypeError, ValueError, struct.error) as exc:
        return [str(exc)]
    digest = hashlib.sha256(payload).hexdigest()
    return validate_manifest(manifest, valid_mask, digest, values)
