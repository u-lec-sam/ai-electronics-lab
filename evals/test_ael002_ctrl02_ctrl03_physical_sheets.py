"""Strict package-pin/net-label and isolation-domain checks for CTRL-02/03."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "projects/002-modular-servo-drive/hardware"
CTRL02 = HW / "CTRL-02_PWM_TRIP.kicad_sch"
CTRL03 = HW / "CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch"
ROOT_SCH = HW / "AEL-002_CONTROL_BOARD.kicad_sch"
SYMBOL_TABLE = HW / "sym-lib-table"

def block_at(source: str, start: int) -> str:
    depth = 0
    quoted = False
    escaped = False
    for index in range(start, len(source)):
        char = source[index]
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return source[start:index + 1]
    raise AssertionError("unterminated KiCad S-expression")

def blocks(source: str, marker: str) -> list[str]:
    found = []
    offset = 0
    while True:
        start = source.find(marker, offset)
        if start < 0:
            return found
        item = block_at(source, start)
        found.append(item)
        offset = start + len(item)

def labels_by_coordinate(source: str) -> dict[tuple[float, float], set[str]]:
    result: dict[tuple[float, float], set[str]] = {}
    pattern = re.compile(
        r'\(global_label "([^"]+)"[\s\S]*?\(at ([\d.]+) ([\d.]+) ([\d.]+)\)'
    )
    for name, x, y, _rotation in pattern.findall(source):
        key = (round(float(x), 2), round(float(y), 2))
        result.setdefault(key, set()).add(name)
    return result

def instance_blocks(source: str, lib_id: str) -> list[str]:
    return [
        item for item in blocks(source, "(symbol (lib_id")
        if f'(lib_id "{lib_id}")' in item
    ]

def ref_of(instance: str) -> str:
    match = re.search(r'\(property "Reference" "([^"]+)"', instance)
    if not match:
        raise AssertionError("symbol instance has no Reference")
    return match.group(1)

def at_of(instance: str) -> tuple[float, float]:
    match = re.search(r'\(at ([\d.]+) ([\d.]+) [\d.]+\)', instance)
    if not match:
        raise AssertionError("symbol instance has no coordinate")
    return float(match.group(1)), float(match.group(2))

def pin_numbers(instance: str) -> set[int]:
    return {int(value) for value in re.findall(r'\(pin "(\d+)"', instance)}

def assert_balanced(test: unittest.TestCase, source: str) -> None:
    depth = 0
    quoted = False
    escaped = False
    for char in source:
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            test.assertGreaterEqual(depth, 0)
    test.assertEqual(depth, 0)
    test.assertFalse(quoted)

def expect_pin_labels(
    test: unittest.TestCase,
    labels: dict[tuple[float, float], set[str]],
    center: tuple[float, float],
    coordinates: dict[int, tuple[float, float]],
    expected: dict[int, str],
) -> None:
    cx, cy = center
    test.assertEqual(set(coordinates), set(expected))
    for pin, net in expected.items():
        dx, dy = coordinates[pin]
        point = (round(cx + dx, 2), round(cy - dy, 2))
        test.assertIn(net, labels.get(point, set()), f"pin {pin} at {point} should be {net}")

ISO_PINS = {
    1: (-15.24, 8.89), 2: (-15.24, 6.35), 3: (-15.24, 3.81),
    4: (-15.24, 1.27), 5: (-15.24, -1.27), 6: (-15.24, -3.81),
    7: (-15.24, -6.35), 8: (-15.24, -8.89), 9: (15.24, -8.89),
    10: (15.24, -6.35), 11: (15.24, -3.81), 12: (15.24, -1.27),
    13: (15.24, 1.27), 14: (15.24, 3.81), 15: (15.24, 6.35),
    16: (15.24, 8.89),
}
AMC_PINS = {
    1: (-15.24, 3.81), 2: (-15.24, 1.27), 3: (-15.24, -1.27),
    4: (-15.24, -3.81), 5: (15.24, -3.81), 6: (15.24, -1.27),
    7: (15.24, 1.27), 8: (15.24, 3.81),
}
OPA_PINS = {
    1: (15.24, 1.27), 2: (0, -15.24), 3: (-15.24, -1.27),
    4: (-15.24, 3.81), 5: (0, 15.24),
}

class Ctrl02PhysicalSheetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = CTRL02.read_text(encoding="utf-8")
        cls.labels = labels_by_coordinate(cls.source)

    def test_three_iso7741_instances_have_all_16_pin_nets(self) -> None:
        devices = {ref_of(x): x for x in instance_blocks(
            self.source, "AEL-002_CTRL02_CTRL03:ISO7741F_DW16"
        )}
        self.assertEqual(set(devices), {"U201", "U202", "U203"})
        expected = {
            "U201": {
                1: "+3V3_MCU", 2: "GND", 3: "PWM_UH_MCU",
                4: "PWM_UL_MCU", 5: "PWM_VH_MCU", 6: "GATE_FAULT_A_MCU",
                7: "GND", 8: "GND", 9: "GND_GATE_ISO_TBD",
                10: "GND_GATE_ISO_TBD", 11: "GATE_FAULT_A_ISO",
                12: "PWM_VH_ISO", 13: "PWM_UL_ISO", 14: "PWM_UH_ISO",
                15: "GND_GATE_ISO_TBD", 16: "+3V3_GATE_ISO_TBD",
            },
            "U202": {
                1: "+3V3_MCU", 2: "GND", 3: "PWM_VL_MCU",
                4: "PWM_WH_MCU", 5: "PWM_WL_MCU", 6: "GATE_FAULT_B_MCU",
                7: "GND", 8: "GND", 9: "GND_GATE_ISO_TBD",
                10: "GND_GATE_ISO_TBD", 11: "GATE_FAULT_B_ISO",
                12: "PWM_WL_ISO", 13: "PWM_WH_ISO", 14: "PWM_VL_ISO",
                15: "GND_GATE_ISO_TBD", 16: "+3V3_GATE_ISO_TBD",
            },
            "U203": {
                1: "+3V3_MCU", 2: "GND", 3: "GATE_EN_MCU",
                4: "TRIP_LATCH_CLEAR_MCU", 5: "GND",
                6: "SPARE_FAULT_MCU", 7: "GND", 8: "GND",
                9: "GND_GATE_ISO_TBD", 10: "GND_GATE_ISO_TBD",
                11: "GND_GATE_ISO_TBD", 12: "SPARE_FWD_ISO",
                13: "TRIP_LATCH_CLEAR_ISO", 14: "GATE_EN_ISO",
                15: "GND_GATE_ISO_TBD", 16: "+3V3_GATE_ISO_TBD",
            },
        }
        for ref, instance in devices.items():
            self.assertEqual(pin_numbers(instance), set(range(1, 17)), ref)
            self.assertIn('(property "Footprint" ""', instance, ref)
            expect_pin_labels(self, self.labels, at_of(instance), ISO_PINS, expected[ref])

    def test_enable_and_power_domains_are_separate_and_disabled(self) -> None:
        devices = instance_blocks(self.source, "AEL-002_CTRL02_CTRL03:ISO7741F_DW16")
        for instance in devices:
            cx, cy = at_of(instance)
            # EN1 pin 7 and EN2 pin 10 are both tied LOW to their own local grounds.
            self.assertIn("GND", self.labels[(round(cx - 15.24, 2), round(cy + 6.35, 2))])
            self.assertIn("GND_GATE_ISO_TBD", self.labels[(round(cx + 15.24, 2), round(cy + 6.35, 2))])
            self.assertNotIn("GND_GATE_ISO_TBD", self.labels[(round(cx - 15.24, 2), round(cy + 6.35, 2))])
            self.assertNotIn("GND", self.labels[(round(cx + 15.24, 2), round(cy + 6.35, 2))])
        # U203's two unused signal inputs are biased to their own local grounds.
        spare = next(x for x in devices if '"U203"' in x)
        cx, cy = at_of(spare)
        self.assertIn("GND", self.labels[(round(cx - 15.24, 2), round(cy + 1.27, 2))])
        self.assertIn("GND_GATE_ISO_TBD", self.labels[(round(cx + 15.24, 2), round(cy + 3.81, 2))])
        self.assertNotIn("AEL_CTRL:ISO_3F1R", self.source)


    def test_three_iso7741_devices_have_source_backed_local_bypass_capacitors(self) -> None:
        caps = {ref_of(x): x for x in instance_blocks(self.source, "AEL_CTRL:C")}
        expected = {
            "C201": (150.0, 65.0, "+3V3_MCU", "GND"),
            "C202": (185.0, 65.0, "+3V3_GATE_ISO_TBD", "GND_GATE_ISO_TBD"),
            "C203": (150.0, 120.0, "+3V3_MCU", "GND"),
            "C204": (185.0, 120.0, "+3V3_GATE_ISO_TBD", "GND_GATE_ISO_TBD"),
            "C205": (150.0, 175.0, "+3V3_MCU", "GND"),
            "C206": (185.0, 175.0, "+3V3_GATE_ISO_TBD", "GND_GATE_ISO_TBD"),
        }
        self.assertEqual(set(caps), set(expected))
        for ref, (cx, cy, supply, ground) in expected.items():
            instance = caps[ref]
            self.assertEqual(at_of(instance), (cx, cy), ref)
            self.assertEqual(pin_numbers(instance), {1, 2}, ref)
            self.assertIn("100nF", instance, ref)
            self.assertIn('(property "Footprint" ""', instance, ref)
            self.assertIn('(on_board no)', instance, ref)
            top = (round(cx, 2), round(cy - 3.81, 2))
            bottom = (round(cx, 2), round(cy + 3.81, 2))
            self.assertIn(supply, self.labels.get(top, set()), ref)
            self.assertIn(ground, self.labels.get(bottom, set()), ref)
        self.assertIn("within 2mm max of its VCC pin", self.source)

    def test_ctrl02_item_uuids_are_unique_and_orphan_wires_are_removed(self) -> None:
        uuids = re.findall(r'\(uuid "([^"]+)"\)', self.source)
        self.assertEqual(len(uuids), len(set(uuids)), "duplicate UUIDs can corrupt annotation/export")
        for stale in (
            '(wire (pts (xy 115.24 182.62) (xy 120.32 182.62))',
            '(wire (pts (xy 84.76 182.62) (xy 79.68 182.62))',
            '(wire (pts (xy 94.92 159.76) (xy 94.92 154.68))',
            '(wire (pts (xy 94.92 190.24) (xy 94.92 195.32))',
            '(wire (pts (xy 105.08 159.76) (xy 105.08 154.68))',
            '(wire (pts (xy 105.08 190.24) (xy 105.08 195.32))',
        ):
            self.assertNotIn(stale, self.source)


    def test_embedded_and_project_library_registration(self) -> None:
        self.assertIn('(symbol "AEL-002_CTRL02_CTRL03:ISO7741F_DW16"', self.source)
        table = SYMBOL_TABLE.read_text(encoding="utf-8")
        self.assertIn('name "AEL-002_CTRL02_CTRL03"', table)
        self.assertIn('kicad_lib/AEL-002_CTRL02_CTRL03.kicad_sym', table)
        assert_balanced(self, self.source)

class Ctrl03PhysicalSheetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = CTRL03.read_text(encoding="utf-8")
        cls.labels = labels_by_coordinate(cls.source)

    def test_physical_device_counts_and_every_pin_net(self) -> None:
        amcs = {ref_of(x): x for x in instance_blocks(
            self.source, "AEL-002_CTRL02_CTRL03:AMC1300B_DWV8"
        )}
        opas = {ref_of(x): x for x in instance_blocks(
            self.source, "AEL-002_CTRL02_CTRL03:OPA320_DBV5"
        )}
        bus = {ref_of(x): x for x in instance_blocks(
            self.source, "AEL-002_CTRL02_CTRL03:AMC1311B_DWV8"
        )}
        self.assertEqual(set(amcs), {"U3U", "U3V", "U3W"})
        self.assertEqual(set(opas), {"U4U", "U4V", "U4W", "U4VBUS"})
        self.assertEqual(set(bus), {"U3VBUS"})
        channels = {
            "U": ("SHUNT_U_P", "SHUNT_U_N", "IA"),
            "V": ("SHUNT_V_P", "SHUNT_V_N", "IB"),
            "W": ("SHUNT_W_P", "SHUNT_W_N", "IC"),
        }
        for phase, (shp, shn, prefix) in channels.items():
            amc = amcs["U3" + phase]
            self.assertEqual(pin_numbers(amc), set(range(1, 9)))
            self.assertIn('(property "Footprint" ""', amc)
            expected_amc = {
                1: "+3V3_FIELD_AFE_TBD", 2: shp, 3: shn,
                4: "GND_FIELD_AFE_TBD", 5: "AGND",
                6: prefix + "_ON", 7: prefix + "_OP", 8: "+3V3_MCU",
            }
            expect_pin_labels(self, self.labels, at_of(amc), AMC_PINS, expected_amc)
            opa = opas["U4" + phase]
            self.assertEqual(pin_numbers(opa), set(range(1, 6)))
            self.assertIn('(property "Footprint" ""', opa)
            expected_opa = {
                1: prefix + "_AMP_OUT", 2: "AGND",
                3: prefix + "_PLUS_NODE", 4: prefix + "_MINUS_NODE",
                5: "+3V3_MCU",
            }
            cx, cy = at_of(opa)
            expect_pin_labels(self, self.labels, (cx, cy), OPA_PINS, expected_opa)

        bus_amc = bus["U3VBUS"]
        self.assertEqual(pin_numbers(bus_amc), set(range(1, 9)))
        expected_bus = {
            1: "+3V3_FIELD_AFE_TBD", 2: "VBUS_DIVIDER_HV_P_TBD",
            3: "GND_FIELD_AFE_TBD", 4: "GND_FIELD_AFE_TBD",
            5: "AGND", 6: "VBUS_ON", 7: "VBUS_OP", 8: "+3V3_MCU",
        }
        expect_pin_labels(self, self.labels, at_of(bus_amc), AMC_PINS, expected_bus)
        bus_opa = opas["U4VBUS"]
        expect_pin_labels(self, self.labels, at_of(bus_opa), OPA_PINS, {
            1: "VBUS_AMP_OUT", 2: "AGND", 3: "VBUS_PLUS_NODE",
            4: "VBUS_MINUS_NODE", 5: "+3V3_MCU",
        })

    def test_four_terminal_shunt_pin_contract_is_in_strict_netlist_validator(self) -> None:
        validator = (ROOT / "scripts/validate_ael002_netlist.py").read_text(encoding="utf-8")
        # The validator intentionally expresses U/V/W once as a loop.
        # Assert the loop domain and all four f-string templates, not duplicated calls.
        expected_templates = (
            'for phase in ("U", "V", "W"):',
            'pins(f"RSH_{phase}", [1], f"PHASE_{phase}_IN_TBD")',
            'pins(f"RSH_{phase}", [2], f"PHASE_{phase}_OUT_TBD")',
            'pins(f"RSH_{phase}", [3], f"SHUNT_{phase}_P")',
            'pins(f"RSH_{phase}", [4], f"SHUNT_{phase}_N")',
        )
        for contract in expected_templates:
            self.assertIn(contract, validator)

    def test_all_four_matched_difference_networks_are_explicit(self) -> None:
        resistors = {
            ref_of(x): x for x in instance_blocks(self.source, "AEL_AFE:R")
            if re.search(r'"R3(?:1[1-4]|2[1-4]|3[1-4]|4[1-4])"', x)
        }
        self.assertEqual(len(resistors), 16)
        for phase, prefix, first in [
            ("U", "IA", 311), ("V", "IB", 321),
            ("W", "IC", 331), ("VBUS", "VBUS", 341),
        ]:
            expected = [
                (f"R{first}", "10k", prefix + "_OP", prefix + "_PLUS_NODE"),
                (f"R{first+1}", "6.98k", "ADC_BIAS_1V65_TBD", prefix + "_PLUS_NODE"),
                (f"R{first+2}", "10k", prefix + "_ON", prefix + "_MINUS_NODE"),
                (f"R{first+3}", "6.98k", prefix + "_AMP_OUT", prefix + "_MINUS_NODE"),
            ]
            for ref, value, left_net, right_net in expected:
                instance = resistors[ref]
                self.assertIn(value, instance, ref)
                x, y = at_of(instance)
                self.assertIn(left_net, self.labels[(round(x - 7.62, 2), round(y, 2))], ref)
                self.assertIn(right_net, self.labels[(round(x + 7.62, 2), round(y, 2))], ref)
                self.assertIn('(property "Footprint" ""', instance, ref)
        self.assertNotIn("AEL_AFE:ISO_AFE", self.source)

    def test_field_and_mcu_ground_domains_do_not_collapse(self) -> None:
        # The isolator/AFE field ground is distinct from MCU-side analog ground.
        for ref in ("U3U", "U3V", "U3W", "U3VBUS"):
            lib = "AMC1311B_DWV8" if ref == "U3VBUS" else "AMC1300B_DWV8"
            instance = next(x for x in instance_blocks(
                self.source, "AEL-002_CTRL02_CTRL03:" + lib
            ) if ref_of(x) == ref)
            x, y = at_of(instance)
            field_ground = (round(x - 15.24, 2), round(y + 3.81, 2))
            mcu_ground = (round(x + 15.24, 2), round(y + 3.81, 2))
            self.assertIn("GND_FIELD_AFE_TBD", self.labels[field_ground])
            self.assertIn("AGND", self.labels[mcu_ground])
            self.assertNotIn("AGND", self.labels[field_ground])
            self.assertNotIn("GND_FIELD_AFE_TBD", self.labels[mcu_ground])
        assert_balanced(self, self.source)


    def test_amc1300_amc1311_and_opa320_supply_bypass_contracts(self) -> None:
        caps = {ref_of(x): x for x in instance_blocks(self.source, "AEL_CTRL:C")}
        expected = {}
        groups = [
            (401, 48.0, 82.0, "AMC1300"),
            (405, 103.0, 137.0, "AMC1300"),
            (409, 158.0, 192.0, "AMC1300"),
            (413, 203.0, 237.0, "AMC1311"),
        ]
        for first, field_y, mcu_y, source in groups:
            expected[f"C{first}"] = (85.0, field_y, "100nF", "+3V3_FIELD_AFE_TBD", "GND_FIELD_AFE_TBD")
            expected[f"C{first+1}"] = (100.0, field_y, "1uF", "+3V3_FIELD_AFE_TBD", "GND_FIELD_AFE_TBD")
            expected[f"C{first+2}"] = (85.0, mcu_y, "100nF", "+3V3_MCU", "AGND")
            expected[f"C{first+3}"] = (100.0, mcu_y, "1uF", "+3V3_MCU", "AGND")
        for i, y in enumerate((86.27, 141.27, 196.27, 241.27)):
            expected[f"C{417+i}"] = (230.0, y, "100nF", "+3V3_MCU", "AGND")
        self.assertEqual(set(caps), set(expected))
        for ref, (cx, cy, value, supply, ground) in expected.items():
            instance = caps[ref]
            self.assertEqual(at_of(instance), (cx, cy), ref)
            self.assertEqual(pin_numbers(instance), {1, 2}, ref)
            self.assertIn(value, instance, ref)
            self.assertIn('(property "Footprint" ""', instance, ref)
            self.assertIn('(on_board no)', instance, ref)
            self.assertIn(supply, self.labels.get((round(cx, 2), round(cy - 3.81, 2)), set()), ref)
            self.assertIn(ground, self.labels.get((round(cx, 2), round(cy + 3.81, 2)), set()), ref)
        self.assertIn("Keep FIELD_AFE ground separate from AGND", self.source)

    def test_root_hierarchy_adc_nets_are_preserved(self) -> None:
        root = ROOT_SCH.read_text(encoding="utf-8")
        for net in ("IA_SENSE_ADC_MCU", "IB_SENSE_ADC_MCU",
                    "IC_SENSE_ADC_MCU", "VBUS_SENSE_ADC_MCU"):
            self.assertIn(f'"{net}"', root)
        self.assertIn("NO STACK / NO POWER", self.source)

if __name__ == "__main__":
    unittest.main()


class ReturnDomainContractTests(unittest.TestCase):
    def test_mcu_ground_and_analog_ground_are_shared_across_hierarchy(self) -> None:
        root = ROOT_SCH.read_text(encoding="utf-8")
        ctrl02 = CTRL02.read_text(encoding="utf-8")
        # The isolator input side is the same MCU ground as U1/JTAG.
        self.assertNotIn("GND_MCU", ctrl02)
        self.assertEqual(ctrl02.count('(global_label "GND"'), 10)
        # AMC1300B/AMC1311B low-side GND2 must join MCU AGND/VSSA,
        # while AGND remains distinct from the unresolved AGND-to-GND tie.
        self.assertNotRegex(root, r'\(label "AGND"')
        self.assertEqual(root.count('(global_label "AGND"'), 6)
        self.assertIn('(global_label "AGND" (shape passive)', root)


class ReturnDomainContractTests(unittest.TestCase):
    def test_mcu_ground_and_analog_ground_are_shared_across_hierarchy(self) -> None:
        root = ROOT_SCH.read_text(encoding="utf-8")
        ctrl02 = CTRL02.read_text(encoding="utf-8")
        # The isolator input side is the same MCU ground as U1/JTAG.
        self.assertNotIn("GND_MCU", ctrl02)
        self.assertEqual(ctrl02.count('(global_label "GND"'), 10)
        # AMC1300B/AMC1311B low-side GND2 must join MCU AGND/VSSA,
        # while AGND remains distinct from the unresolved AGND-to-GND tie.
        self.assertNotRegex(root, r'\(label "AGND"')
        self.assertEqual(root.count('(global_label "AGND"'), 6)
        self.assertIn('(global_label "AGND" (shape passive)', root)

if __name__ == "__main__":
    unittest.main()
