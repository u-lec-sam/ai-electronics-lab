import json
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJECT = ROOT / "projects" / "002-modular-servo-drive" / "firmware"


class Chapter19ParameterStoreContractTests(unittest.TestCase):
    def test_payload_schema_offsets_are_contiguous_and_exact(self):
        schema = json.loads((PROJECT / "schema" / "parameter_payload_v1.json").read_text())
        layout = schema["x-binary-layout"]
        fields = layout["fields"]
        cursor = 0
        for field in fields:
            self.assertEqual(field["offset"], cursor, field["name"])
            cursor += field["width"]
        self.assertEqual(cursor, layout["length_bytes"])
        self.assertEqual(cursor, 62)
        self.assertEqual(len(fields), 15)  # valid_mask plus fourteen parameter fields

    def test_validity_bits_are_unique_and_bounded(self):
        schema = json.loads((PROJECT / "schema" / "parameter_payload_v1.json").read_text())
        bits = [schema["properties"][name]["x-valid-bit"]
                for name in schema["required"] if name != "schema_version"
                and name != "valid_mask"]
        self.assertEqual(sorted(bits), list(range(14)))
        self.assertEqual(schema["properties"]["valid_mask"]["maximum"], (1 << 14) - 1)

    def test_store_contract_is_explicit_in_c_source(self):
        source = (PROJECT / "src" / "parameter_store.c").read_text()
        header = (PROJECT / "include" / "parameter_store.h").read_text()
        self.assertIn("0x82F63B78u", source)
        self.assertIn("commit_marker", source)
        self.assertIn("marker_offset", source)
        self.assertIn("AELPS_MAX_PAYLOAD 256u", header)
        self.assertIn("aelps_validate_fn", header)

    def test_host_fault_injection_covers_every_programmed_byte(self):
        tests = (PROJECT / "tests" / "test_parameter_store.c").read_text()
        self.assertIn("for (cut = 0u; cut < 40u; ++cut)", tests)
        self.assertIn("AELPS_ERR_IO", tests)
        self.assertIn("UINT32_MAX", tests)


    def test_payload_v1_layout_matches_exact_62_byte_contract(self):
        schema = json.loads((PROJECT / "schema" / "parameter_payload_v1.json").read_text())
        layout = schema["x-binary-layout"]
        self.assertEqual(layout["byte_order"], "little-endian")
        self.assertEqual(layout["length_bytes"], 62)
        self.assertEqual(layout["fields"][-1], {
            "name": "reference_winding_temp_mc", "offset": 58, "width": 4, "type": "i32"
        })
        self.assertEqual(schema["properties"]["reference_winding_temp_mc"]["minimum"], -273150)

    def test_codec_is_explicit_and_has_no_struct_serialization(self):
        header = (PROJECT / "include" / "parameter_payload_v1.h").read_text()
        source = (PROJECT / "src" / "parameter_payload_v1.c").read_text()
        self.assertIn("AEL_PARAM_V1_PAYLOAD_BYTES 62u", header)
        self.assertIn("ael_param_v1_encode", header)
        self.assertIn("ael_param_v1_decode", header)
        self.assertIn("put_u64_le", source)
        self.assertIn("get_i32_le", source)
        self.assertIn("ael_param_v1_storage_validate", source)
        self.assertNotIn("memcpy(output", source)
        self.assertNotIn("memcpy(input", source)

    def test_provenance_template_is_empty_and_grade_taxonomy_is_explicit(self):
        manifest = json.loads((PROJECT / "schema" / "parameter_provenance_v1.template.json").read_text())
        schema = json.loads((PROJECT / "schema" / "parameter_provenance_v1.schema.json").read_text())
        self.assertEqual(manifest["valid_mask"], 0)
        self.assertTrue(all(record["status"] == "UNPOPULATED" for record in manifest["parameters"]))
        grades = schema["properties"]["parameters"]["items"]["properties"]["evidence_grade"]["enum"]
        self.assertEqual(set(grades), {"DATASHEET_NOMINAL", "MODEL_DERIVED", "SIMULATED", "MEASURED", None})


if __name__ == "__main__":
    unittest.main()
