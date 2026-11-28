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


if __name__ == "__main__":
    unittest.main()
