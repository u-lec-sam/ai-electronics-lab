"""Regression tests for KiCad footprint-frame pad-angle normalization."""
import unittest
from pathlib import Path
from scripts.experiment_c11_pad_orientation_normalization import (
    angle_at, geometry_signature, normalize_c11_pad_angles,
    normalized_pad_signature, parse_sexpr, find_c11, pad_map, child, children, head, value,
)

class C11PadOrientationNormalizationTests(unittest.TestCase):
    def test_rotated_instance_maps_board_world_angle_back_to_library_frame(self):
        board=parse_sexpr('(kicad_pcb (footprint "AEL_Passives:C_0805_2012Metric" '
          '(at 90.5 107 90) (property "Reference" "C11") '
          '(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05) '
          '(layers "F.Cu" "F.Mask" "F.Paste") (net 7 "ADC_VREFHI_TBD") (uuid "board-1")) '
          '(pad "2" smd roundrect (at 0.925 0 0) (size 0.8 1.05) '
          '(layers "F.Cu" "F.Mask" "F.Paste") (net 3 "AGND") (uuid "board-2"))))')
        library=parse_sexpr('(footprint "C_0805_2012Metric" '
          '(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05) (layers "F.Cu" "F.Mask" "F.Paste")) '
          '(pad "2" smd roundrect (at 0.925 0 0) (size 0.8 1.05) (layers "F.Cu" "F.Mask" "F.Paste")))')
        result=normalize_c11_pad_angles(board,library)
        self.assertEqual(result["footprint_rotation_deg"],90.0)
        self.assertEqual(result["pad_changes"]["1"]["board_angle_before_deg"],0.0)
        self.assertEqual(result["pad_changes"]["1"]["expected_board_angle_deg"],90.0)
        self.assertEqual(result["pad_changes"]["1"]["relative_before_deg"],270.0)
        self.assertEqual(result["pad_changes"]["1"]["relative_after_deg"],0.0)


    def test_tracked_c11_board_preserves_all_non_angle_pad_contracts(self):
        board_path = Path(__file__).resolve().parents[1] / "projects/002-modular-servo-drive/hardware/AEL-002_CONTROL_BOARD.kicad_pcb"
        board = parse_sexpr(board_path.read_text(encoding="utf-8"))
        fp = find_c11(board)
        self.assertEqual(float(child(fp, "at")[3]), 90.0)
        self.assertEqual(value(next(p for p in children(fp, "property") if value(p[1]) == "Reference")[2]), "C11")
        self.assertEqual(value(next(p for p in children(fp, "property") if value(p[1]) == "Value")[2]), "4.7uF")
        self.assertEqual(value(child(fp, "uuid")[1]), "f3002000-0000-4000-8000-000000000201")
        pads = pad_map(fp)
        self.assertEqual(set(pads), {"1", "2"})
        expected = {
            "1": {"xy": ["-0.925", "0"], "net_code": "7", "net_name": "ADC_VREFHI_TBD", "uuid": "f4002000-0000-4000-8000-000000000201"},
            "2": {"xy": ["0.925", "0"], "net_code": "3", "net_name": "AGND", "uuid": "f4002000-0000-4000-8000-000000000202"},
        }
        for number, pad in pads.items():
            self.assertEqual(pad[2:4], ["smd", "roundrect"])
            at = child(pad, "at")
            self.assertEqual(at[1:3], expected[number]["xy"])
            self.assertEqual(float(at[3]), 90.0)
            self.assertEqual(child(pad, "size")[1:], ["0.8", "1.05"])
            self.assertEqual(child(pad, "layers")[1:], ['"F.Cu"', '"F.Mask"', '"F.Paste"'])
            self.assertEqual(child(pad, "roundrect_rratio")[1], "0.25")
            self.assertIsNone(child(pad, "drill"))
            net = child(pad, "net")
            self.assertEqual(net[1], expected[number]["net_code"])
            self.assertEqual(value(net[2]), expected[number]["net_name"])
            self.assertEqual(value(child(pad, "uuid")[1]), expected[number]["uuid"])
        library_path = board_path.parent / "AEL_Passives.pretty" / "C_0805_2012Metric.kicad_mod"
        library = parse_sexpr(library_path.read_text(encoding="utf-8"))
        parity = normalize_c11_pad_angles(board, library)
        self.assertTrue(parity["pad_local_geometry_equal"])
        self.assertTrue(parity["graphic_geometry_equal"])
        self.assertEqual(parity["graphic_count_board"], 11)

    def test_zero_degree_instance_keeps_library_pad_angle(self):
        board=parse_sexpr('(kicad_pcb (footprint "AEL_Passives:C_0805_2012Metric" '
          '(at 10 20 0) (property "Reference" "C11") '
          '(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05))))')
        library=parse_sexpr('(footprint "C_0805_2012Metric" '
          '(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05)))')
        result=normalize_c11_pad_angles(board,library)
        self.assertEqual(result["pad_changes"]["1"]["expected_board_angle_deg"],0.0)

    def test_geometry_signature_ignores_net_and_uuid_but_not_size(self):
        a=parse_sexpr('(pad "1" smd roundrect (at 0 0 0) (size 0.8 1.05) (layers "F.Cu" "F.Mask"))')
        b=parse_sexpr('(pad "1" smd roundrect (at 0 0 0) (size 0.8 1.05) (layers "F.Cu" "F.Mask") (net 3 "GND") (uuid "id"))')
        c=parse_sexpr('(pad "1" smd roundrect (at 0 0 0) (size 0.8 1.00) (layers "F.Cu" "F.Mask"))')
        self.assertEqual(geometry_signature(a),geometry_signature(b))
        self.assertNotEqual(geometry_signature(a),geometry_signature(c))

    def test_normalized_signature_is_independent_of_parent_rotation(self):
        board_pad=parse_sexpr('(pad "1" smd roundrect (at -0.925 0 90) (size 0.8 1.05))')
        lib_pad=parse_sexpr('(pad "1" smd roundrect (at -0.925 0 0) (size 0.8 1.05))')
        self.assertEqual(normalized_pad_signature(board_pad,90),geometry_signature(lib_pad))
        self.assertEqual(angle_at(board_pad),90.0)

if __name__=="__main__": unittest.main()
