import copy
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_parameter_provenance import FIELD_BITS, validate_manifest

FIRMWARE = ROOT / "projects/002-modular-servo-drive/firmware"
TEMPLATE = FIRMWARE / "schema/parameter_provenance_v1.template.json"


def evidence_for(grade):
    common = {
        "record_id": "SYNTHETIC-TEST-RECORD",
        "method": "synthetic validator fixture only",
        "conditions": "not an AEL-002 measurement or component claim",
        "source_uri": "https://example.invalid/synthetic-fixture",
    }
    grade_fields = {
        "DATASHEET_NOMINAL": {
            "manufacturer": "Synthetic Fixture", "part_number": "FIXTURE-ONLY",
            "document_id": "FIXTURE", "revision": "0", "location": "test",
        },
        "MODEL_DERIVED": {
            "equation_ref": "fixture equation", "input_record_ids": ["SYNTHETIC-INPUT"],
            "assumptions": ["test fixture only"],
        },
        "SIMULATED": {
            "model_id": "fixture-model", "model_revision": "0",
            "solver": "fixture", "test_case": "fixture-only",
            "input_record_ids": ["SYNTHETIC-INPUT"],
        },
        "MEASURED": {
            "measurement_record_id": "SYNTHETIC-MEASUREMENT-FIXTURE",
            "instrument_id": "SYNTHETIC-INSTRUMENT-FIXTURE",
            "calibration_record_id": "SYNTHETIC-CAL-FIXTURE",
            "uncertainty": "synthetic fixture uncertainty",
        },
    }
    return common | grade_fields[grade]


class ParameterProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.template = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    def test_checked_in_manifest_is_explicitly_unpopulated(self):
        self.assertEqual(self.template["valid_mask"], 0)
        self.assertIsNone(self.template["payload_sha256"])
        self.assertEqual(len(self.template["parameters"]), 14)
        self.assertEqual(validate_manifest(self.template, 0), [])

    def test_every_valid_bit_requires_exactly_one_evidence_record(self):
        for grade in sorted({"DATASHEET_NOMINAL", "MODEL_DERIVED", "SIMULATED", "MEASURED"}):
            with self.subTest(grade=grade):
                manifest = copy.deepcopy(self.template)
                record = manifest["parameters"][0]
                manifest["valid_mask"] = 1
                manifest["payload_sha256"] = "a" * 64
                record.update(status="VALID", value_scaled=7, evidence_grade=grade,
                              evidence=evidence_for(grade))
                self.assertEqual(validate_manifest(manifest, 1, "a" * 64), [])

    def test_payload_digest_must_bind_exact_canonical_bytes(self):
        manifest = copy.deepcopy(self.template)
        record = manifest["parameters"][0]
        manifest["valid_mask"] = 1
        manifest["payload_sha256"] = "a" * 64
        record.update(status="VALID", value_scaled=7,
                      evidence_grade="MODEL_DERIVED",
                      evidence=evidence_for("MODEL_DERIVED"))
        self.assertTrue(any("digest does not match" in error
                            for error in validate_manifest(manifest, 1, "b" * 64)))

    def test_measured_grade_requires_instrument_calibration_and_uncertainty(self):
        manifest = copy.deepcopy(self.template)
        record = manifest["parameters"][0]
        manifest["valid_mask"] = 1
        manifest["payload_sha256"] = "a" * 64
        evidence = evidence_for("MEASURED")
        del evidence["calibration_record_id"]
        record.update(status="VALID", value_scaled=7,
                      evidence_grade="MEASURED", evidence=evidence)
        errors = validate_manifest(manifest, 1, "a" * 64)
        self.assertTrue(any("calibration_record_id" in error for error in errors))

    def test_unset_fields_cannot_carry_values_or_evidence(self):
        manifest = copy.deepcopy(self.template)
        manifest["parameters"][0]["value_scaled"] = 0
        self.assertTrue(any("unset payload field" in error
                            for error in validate_manifest(manifest, 0)))

    def test_mask_and_duplicate_records_are_rejected(self):
        manifest = copy.deepcopy(self.template)
        manifest["valid_mask"] = 1
        errors = validate_manifest(manifest, 0)
        self.assertTrue(any("does not match" in error for error in errors))
        manifest = copy.deepcopy(self.template)
        manifest["parameters"].append(copy.deepcopy(manifest["parameters"][0]))
        self.assertTrue(any("exactly one record" in error
                            for error in validate_manifest(manifest, 0)))

    def test_field_bit_map_is_complete(self):
        self.assertEqual(len(FIELD_BITS), 14)
        self.assertEqual(sorted(bit for bit, _ in FIELD_BITS.values()), list(range(14)))


if __name__ == "__main__":
    unittest.main()
