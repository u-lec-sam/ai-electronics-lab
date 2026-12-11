#!/usr/bin/env python3
"""Strict full-hierarchy pin-to-net contract for the AEL-002 CTRL-01/02/03 capture."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main():
    root = ET.parse(Path(sys.argv[1] if len(sys.argv) > 1 else "ael002-control-board.net")).getroot()
    expected = {}

    def pins(ref, numbers, net):
        for number in numbers:
            key = (ref, str(number))
            if key in expected:
                raise ValueError(f"duplicate expected pin contract: {key}")
            expected[key] = net

    # CTRL-01: TMS320F280039C 100-PZ, all connected power, reference,
    # reset, JTAG, ADC, PWM, eQEP, MCAN and gate-control pins.
    pins("U1", [3,47,70,88,34], "+3V3_MCU")
    pins("U1", [4,46,71,87], "+1V2_CORE")
    pins("U1", [5,45,72,86,73], "GND")
    pins("U1", [33,26,27], "AGND")
    pins("U1", [2], "MCU_XRSN")
    pins("U1", [17], "TEMP_SENSE_ADC_MCU")
    pins("U1", [20], "IC_SENSE_ADC_MCU")
    pins("U1", [22], "VBUS_SENSE_ADC_MCU")
    pins("U1", [23], "IA_SENSE_ADC_MCU")
    pins("U1", [41], "IB_SENSE_ADC_MCU")
    pins("U1", [44], "MCAN_TX_MCU")
    pins("U1", [50], "TRIP_LATCH_CLEAR_MCU")
    pins("U1", [51], "GATE_FAULT_A_MCU")
    pins("U1", [52], "GATE_FAULT_B_MCU")
    pins("U1", [60], "JTAG_TCK_MCU")
    pins("U1", [61], "JTAG_TDO_MCU")
    pins("U1", [62], "JTAG_TMS_MCU")
    pins("U1", [63], "JTAG_TDI_MCU")
    pins("U1", [75], "PWM_WH_MCU")
    pins("U1", [76], "PWM_VL_MCU")
    pins("U1", [77], "PWM_VH_MCU")
    pins("U1", [78], "PWM_UL_MCU")
    pins("U1", [79], "PWM_UH_MCU")
    pins("U1", [84], "EQEP1_B_MCU")
    pins("U1", [89], "PWM_WL_MCU")
    pins("U1", [90], "EQEP1_INDEX_MCU")
    pins("U1", [91], "MCAN_RX_MCU")
    pins("U1", [93], "GATE_EN_MCU")
    pins("U1", [97], "EQEP1_A_MCU")
    pins("U1", [24,25], "ADC_VREFHI_TBD")

    for ref in ("C1","C2","C3","C4"):
        pins(ref, [1], "+3V3_MCU"); pins(ref, [2], "GND")
    pins("C5", [1], "+3V3_MCU"); pins("C5", [2], "AGND")
    for ref in ("C6","C7","C8","C9"):
        pins(ref, [1], "+1V2_CORE"); pins(ref, [2], "GND")
    pins("C10", [1], "MCU_XRSN"); pins("C10", [2], "GND")
    pins("C11", [1], "ADC_VREFHI_TBD"); pins("C11", [2], "AGND")
    pins("R1", [1], "+3V3_MCU"); pins("R1", [2], "MCU_XRSN")
    pins("R2", [1], "+3V3_MCU"); pins("R2", [2], "JTAG_TMS_MCU")

    # TI SPRSP61C Rev.C Figure 6-26 JTAG header. Pins 2 and 6 are NC.
    pins("J201", [1], "JTAG_TMS_MCU")
    pins("J201", [3], "JTAG_TDI_MCU")
    pins("J201", [4,8,10,12,16,17,18,19,20], "GND")
    pins("J201", [5], "JTAG_PD_HEADER")
    pins("J201", [7], "JTAG_TDO_MCU")
    pins("J201", [9,11], "JTAG_TCK_MCU")
    pins("J201", [13], "JTAG_EMU0")
    pins("J201", [14], "JTAG_EMU1")
    pins("J201", [15], "MCU_XRSN")
    for ref, net in (("R3","JTAG_TDI_MCU"),("R4","JTAG_TDO_MCU"),
                     ("R5","JTAG_PD_HEADER"),("R6","JTAG_EMU0"),
                     ("R7","JTAG_EMU1")):
        pins(ref, [1], "+3V3_MCU"); pins(ref, [2], net)

    # CTRL-02: ISO7741F DW-16 package pins and both output enables held LOW.
    ctrl02 = {
        "U201": {
            1:"+3V3_MCU",2:"GND",3:"PWM_UH_MCU",4:"PWM_UL_MCU",
            5:"PWM_VH_MCU",6:"GATE_FAULT_A_MCU",7:"GND",8:"GND",
            9:"GND_GATE_ISO_TBD",10:"GND_GATE_ISO_TBD",
            11:"GATE_FAULT_A_ISO",12:"PWM_VH_ISO",13:"PWM_UL_ISO",
            14:"PWM_UH_ISO",15:"GND_GATE_ISO_TBD",16:"+3V3_GATE_ISO_TBD",
        },
        "U202": {
            1:"+3V3_MCU",2:"GND",3:"PWM_VL_MCU",4:"PWM_WH_MCU",
            5:"PWM_WL_MCU",6:"GATE_FAULT_B_MCU",7:"GND",8:"GND",
            9:"GND_GATE_ISO_TBD",10:"GND_GATE_ISO_TBD",
            11:"GATE_FAULT_B_ISO",12:"PWM_WL_ISO",13:"PWM_WH_ISO",
            14:"PWM_VL_ISO",15:"GND_GATE_ISO_TBD",16:"+3V3_GATE_ISO_TBD",
        },
        "U203": {
            1:"+3V3_MCU",2:"GND",3:"GATE_EN_MCU",
            4:"TRIP_LATCH_CLEAR_MCU",5:"GND",
            6:"SPARE_FAULT_MCU",7:"GND",8:"GND",
            9:"GND_GATE_ISO_TBD",10:"GND_GATE_ISO_TBD",
            11:"GND_GATE_ISO_TBD",12:"SPARE_FWD_ISO",
            13:"TRIP_LATCH_CLEAR_ISO",14:"GATE_EN_ISO",
            15:"GND_GATE_ISO_TBD",16:"+3V3_GATE_ISO_TBD",
        },
    }
    for ref, mapping in ctrl02.items():
        for number, net in mapping.items():
            pins(ref, [number], net)
    pins("R201", [1], "GATE_EN_ISO")
    pins("R201", [2], "GND_GATE_ISO_TBD")
    # TI ISO774x Rev.K Table 8-1: one 100-nF bypass per supply domain per isolator.
    for ref in ("C201", "C203", "C205"):
        pins(ref, [1], "+3V3_MCU"); pins(ref, [2], "GND")
    for ref in ("C202", "C204", "C206"):
        pins(ref, [1], "+3V3_GATE_ISO_TBD"); pins(ref, [2], "GND_GATE_ISO_TBD")

    # TI AMC1300 Rev.D / AMC1311 Rev.C §10: 100-nF || 1-uF per isolated supply domain.
    for first in (401, 405, 409, 413):
        for ref in (f"C{first}", f"C{first+1}"):
            pins(ref, [1], "+3V3_FIELD_AFE_TBD"); pins(ref, [2], "GND_FIELD_AFE_TBD")
        for ref in (f"C{first+2}", f"C{first+3}"):
            pins(ref, [1], "+3V3_MCU"); pins(ref, [2], "AGND")
    # TI OPA320 Rev.F §9: 100-nF bypass on the single +3V3_MCU/AGND supply.
    for ref in ("C417", "C418", "C419", "C420"):
        pins(ref, [1], "+3V3_MCU"); pins(ref, [2], "AGND")

    # CTRL-03: four-terminal Kelvin shunts. Pins 1/2 carry phase current;
    # pins 3/4 are the differential Kelvin sense taps.
    for phase in ("U", "V", "W"):
        pins(f"RSH_{phase}", [1], f"PHASE_{phase}_IN_TBD")
        pins(f"RSH_{phase}", [2], f"PHASE_{phase}_OUT_TBD")
        pins(f"RSH_{phase}", [3], f"SHUNT_{phase}_P")
        pins(f"RSH_{phase}", [4], f"SHUNT_{phase}_N")

    # CTRL-03: AMC1300B DWV-8 -> OPA320 DBV-5 matched difference stages.
    for phase, shunt_p, shunt_n, prefix in (
        ("U","SHUNT_U_P","SHUNT_U_N","IA"),
        ("V","SHUNT_V_P","SHUNT_V_N","IB"),
        ("W","SHUNT_W_P","SHUNT_W_N","IC"),
    ):
        pins("U3"+phase, [1], "+3V3_FIELD_AFE_TBD")
        pins("U3"+phase, [2], shunt_p)
        pins("U3"+phase, [3], shunt_n)
        pins("U3"+phase, [4], "GND_FIELD_AFE_TBD")
        pins("U3"+phase, [5], "AGND")
        pins("U3"+phase, [6], prefix+"_ON")
        pins("U3"+phase, [7], prefix+"_OP")
        pins("U3"+phase, [8], "+3V3_MCU")
        pins("U4"+phase, [1], prefix+"_AMP_OUT")
        pins("U4"+phase, [2], "AGND")
        pins("U4"+phase, [3], prefix+"_PLUS_NODE")
        pins("U4"+phase, [4], prefix+"_MINUS_NODE")
        pins("U4"+phase, [5], "+3V3_MCU")

    # AMC1311B pin 3 SHTDN is LOW at field-side GND1; differential outputs
    # are converted by the fourth OPA320 stage before the MCU ADC RC network.
    pins("U3VBUS", [1], "+3V3_FIELD_AFE_TBD")
    pins("U3VBUS", [2], "VBUS_DIVIDER_HV_P_TBD")
    pins("U3VBUS", [3,4], "GND_FIELD_AFE_TBD")
    pins("U3VBUS", [5], "AGND")
    pins("U3VBUS", [6], "VBUS_ON")
    pins("U3VBUS", [7], "VBUS_OP")
    pins("U3VBUS", [8], "+3V3_MCU")
    pins("U4VBUS", [1], "VBUS_AMP_OUT")
    pins("U4VBUS", [2], "AGND")
    pins("U4VBUS", [3], "VBUS_PLUS_NODE")
    pins("U4VBUS", [4], "VBUS_MINUS_NODE")
    pins("U4VBUS", [5], "+3V3_MCU")

    # Matched difference-amplifier resistor network. Values remain assumptions.
    for first, prefix in ((311,"IA"),(321,"IB"),(331,"IC"),(341,"VBUS")):
        for ref, left_net, right_net in (
            (f"R{first}", prefix+"_OP", prefix+"_PLUS_NODE"),
            (f"R{first+1}", "ADC_BIAS_1V65_TBD", prefix+"_PLUS_NODE"),
            (f"R{first+2}", prefix+"_ON", prefix+"_MINUS_NODE"),
            (f"R{first+3}", prefix+"_AMP_OUT", prefix+"_MINUS_NODE"),
        ):
            pins(ref, [1], left_net)
            pins(ref, [2], right_net)

    # Series damping and ADC shunt-capacitor placeholders.
    for ref, out_net, adc_net in (
        ("R301","IA_AMP_OUT","IA_SENSE_ADC_MCU"),
        ("R302","IB_AMP_OUT","IB_SENSE_ADC_MCU"),
        ("R303","IC_AMP_OUT","IC_SENSE_ADC_MCU"),
        ("R304","VBUS_AMP_OUT","VBUS_SENSE_ADC_MCU"),
    ):
        pins(ref, [1], out_net); pins(ref, [2], adc_net)
    for ref, adc_net in (
        ("C301","IA_SENSE_ADC_MCU"),("C302","IB_SENSE_ADC_MCU"),
        ("C303","IC_SENSE_ADC_MCU"),("C304","VBUS_SENSE_ADC_MCU"),
    ):
        pins(ref, [1], adc_net); pins(ref, [2], "AGND")

    expected_refs = {
        "U1", *[f"C{i}" for i in range(1,12)], *[f"R{i}" for i in range(1,8)], "J201",
        "U201","U202","U203","R201","C201","C202","C203","C204","C205","C206","RSH_U","RSH_V","RSH_W",
        "U3U","U3V","U3W","U3VBUS","U4U","U4V","U4W","U4VBUS",
        *[f"R{i}" for i in (311,312,313,314,321,322,323,324,331,332,333,334,341,342,343,344)],
        "R301","R302","R303","R304","C301","C302","C303","C304", *[f"C{i}" for i in range(401,421)],
    }
    actual = {}
    all_nodes = set()
    for net in root.findall("./nets/net"):
        net_name = net.attrib["name"].lstrip("/")
        for node in net.findall("node"):
            key = (node.attrib["ref"], node.attrib["pin"])
            all_nodes.add(key)
            if net_name.startswith("unconnected-"):
                continue
            actual[key] = net_name

    u1_package_pins = {pin for ref, pin in all_nodes if ref == "U1"}
    expected_u1_package_pins = {str(number) for number in range(1, 101)}
    if u1_package_pins != expected_u1_package_pins:
        missing_u1 = sorted(expected_u1_package_pins - u1_package_pins, key=int)
        extra_u1 = sorted(u1_package_pins - expected_u1_package_pins, key=int)
        print(f"ERROR U1 physical package pin coverage; missing={missing_u1}, extra={extra_u1}")
        return 1

    errors = [(key, want, actual.get(key)) for key, want in expected.items()
              if actual.get(key) != want]
    unexpected = sorted(set(actual) - set(expected))
    if errors:
        for (ref,pin),want,got in errors:
            print(f"ERROR {ref}.{pin}: expected {want}, got {got}")
    if unexpected:
        for ref,pin in unexpected:
            print(f"ERROR unexpected connected pin: {ref}.{pin} -> {actual[(ref,pin)]}")
    if errors or unexpected:
        print("Observed connected netlist nets:", sorted(set(actual.values())))
        return 1

    refs = {c.attrib["ref"] for c in root.findall("./components/comp")}
    missing, extra = sorted(expected_refs - refs), sorted(refs - expected_refs)
    if missing or extra:
        print("ERROR component reference mismatch; missing:", ", ".join(missing),
              "extra:", ", ".join(extra))
        return 1
    print(f"PASS: {len(expected)} full-hierarchy pin-to-net assignments verified across {len(refs)} components; U1 physical package pins 1..100 are all present")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
