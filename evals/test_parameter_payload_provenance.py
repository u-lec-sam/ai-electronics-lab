import copy
import hashlib
import json
import pathlib
import sys
import unittest
import struct

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_parameter_provenance import FIELD_BITS, validate_manifest, validate_manifest_for_payload

FIRMWARE = ROOT / "projects/002-modular-servo-drive/firmware"
TEMPLATE = FIRMWARE / "schema/parameter_provenance_v1.template.json"
GRADES = ["DATASHEET_NOMINAL", "MODEL_DERIVED", "SIMULATED", "MEASURED"]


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


def canonical_payload():
    values = [7, 4000, 120000, 50000, 60000, 1234, 12957,
              987654321, 0, -12, 34, 1000, 6000, 25000]
    return struct.pack("<I H I I I I I I Q I i i I I i", 0x3FFF, *values)


class ParameterProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.template = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    def test_checked_in_manifest_is_explicitly_unpopulated(self):
        self.assertEqual(self.template["valid_mask"], 0)
        self.assertIsNone(self.template["payload_sha256"])
        self.assertEqual(len(self.template["parameters"]), 14)
        self.assertEqual(validate_manifest(self.template, 0), [])

    def populated_manifest(self, payload):
        manifest = copy.deepcopy(self.template)
        manifest["valid_mask"] = 0x3FFF
        manifest["payload_sha256"] = hashlib.sha256(payload).hexdigest()
        values = [7, 4000, 120000, 50000, 60000, 1234, 12957,
                  987654321, 0, -12, 34, 1000, 6000, 25000]
        for index, record in enumerate(manifest["parameters"]):
            grade = GRADES[index % len(GRADES)]
            record.update(status="VALID", value_scaled=values[index],
                          evidence_grade=grade, evidence=evidence_for(grade))
        return manifest

    def test_every_valid_field_is_value_and_digest_bound(self):
        payload = canonical_payload()
        manifest = self.populated_manifest(payload)
        self.assertEqual(validate_manifest_for_payload(manifest, payload), [])

    def test_value_or_digest_mismatch_is_rejected(self):
        payload = canonical_payload()
        manifest = self.populated_manifest(payload)
        manifest["parameters"][0]["value_scaled"] = 8
        errors = validate_manifest_for_payload(manifest, payload)
        self.assertTrue(any("does not match canonical payload" in e for e in errors))
        manifest = self.populated_manifest(payload)
        manifest["payload_sha256"] = "0" * 64
        errors = validate_manifest_for_payload(manifest, payload)
        self.assertTrue(any("digest does not match" in e for e in errors))

    def test_each_evidence_grade_has_distinct_required_fields(self):
        for grade in GRADES:
            with self.subTest(grade=grade):
                payload = canonical_payload()
                manifest = self.populated_manifest(payload)
                record = manifest["parameters"][0]
                record["evidence_grade"] = grade
                record["evidence"] = evidence_for(grade)
                self.assertEqual(validate_manifest_for_payload(manifest, payload), [])
        manifest = self.populated_manifest(canonical_payload())
        manifest["parameters"][0]["evidence_grade"] = "MEASURED"
        manifest["parameters"][0]["evidence"] = evidence_for("SIMULATED")
        self.assertTrue(any("measurement_record_id" in e
                            for e in validate_manifest_for_payload(manifest, canonical_payload())))

    def test_measured_requires_calibration_and_uncertainty(self):
        payload = canonical_payload()
        manifest = self.populated_manifest(payload)
        evidence = evidence_for("MEASURED")
        del evidence["calibration_record_id"]
        manifest["parameters"][0]["evidence_grade"] = "MEASURED"
        manifest["parameters"][0]["evidence"] = evidence
        errors = validate_manifest_for_payload(manifest, payload)
        self.assertTrue(any("calibration_record_id" in error for error in errors))

    def test_unset_fields_cannot_carry_values_or_evidence(self):
        manifest = copy.deepcopy(self.template)
        manifest["parameters"][0]["value_scaled"] = 0
        self.assertTrue(any("unset payload field" in error
                            for error in validate_manifest(manifest, 0)))

    def test_mask_duplicate_and_payload_length_are_rejected(self):
        manifest = copy.deepcopy(self.template)
        self.assertTrue(any("does not match" in e for e in validate_manifest(manifest, 1)))
        manifest["parameters"].append(copy.deepcopy(manifest["parameters"][0]))
        self.assertTrue(any("duplicate parameter record" in e for e in validate_manifest(manifest, 0)))
        self.assertTrue(any("exactly 62 bytes" in e
                            for e in validate_manifest_for_payload(self.template, b"short")))

    def test_field_bit_map_is_complete(self):
        self.assertEqual(len(FIELD_BITS), 14)
        self.assertEqual(sorted(bit for bit, _ in FIELD_BITS.values()), list(range(14)))


if __name__ == "__main__":
    unittest.main()
