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

    # CTRL-02 logical 3F/1R isolation-channel allocation and default-off path.
    ctrl02 = {
        "U201": {1:"PWM_UH_MCU",2:"PWM_UL_MCU",3:"PWM_VH_MCU",
                 4:"PWM_UH_ISO",5:"PWM_UL_ISO",6:"PWM_VH_ISO",
                 7:"GATE_FAULT_A_ISO",8:"GATE_FAULT_A_MCU",
                 9:"+3V3_MCU",10:"GND_MCU",
                 11:"+3V3_GATE_ISO_TBD",12:"GND_GATE_ISO_TBD"},
        "U202": {1:"PWM_VL_MCU",2:"PWM_WH_MCU",3:"PWM_WL_MCU",
                 4:"PWM_VL_ISO",5:"PWM_WH_ISO",6:"PWM_WL_ISO",
                 7:"GATE_FAULT_B_ISO",8:"GATE_FAULT_B_MCU",
                 9:"+3V3_MCU",10:"GND_MCU",
                 11:"+3V3_GATE_ISO_TBD",12:"GND_GATE_ISO_TBD"},
        "U203": {1:"GATE_EN_MCU",2:"TRIP_LATCH_CLEAR_MCU",3:"SPARE_FWD_MCU",
                 4:"GATE_EN_ISO",5:"TRIP_LATCH_CLEAR_ISO",6:"SPARE_FWD_ISO",
                 7:"SPARE_FAULT_ISO",8:"SPARE_FAULT_MCU",
                 9:"+3V3_MCU",10:"GND_MCU",
                 11:"+3V3_GATE_ISO_TBD",12:"GND_GATE_ISO_TBD"},
    }
    for ref, mapping in ctrl02.items():
        for number, net in mapping.items():
            pins(ref, [number], net)
    pins("R201", [1], "GATE_EN_ISO")
    pins("R201", [2], "GND_GATE_ISO_TBD")

    # CTRL-03 Kelvin shunts and logical isolated AFE blocks.
    for phase, in_net, out_net, p_net, n_net in (
        ("U","PHASE_U_IN_TBD","PHASE_U_OUT_TBD","SHUNT_U_P","SHUNT_U_N"),
        ("V","PHASE_V_IN_TBD","PHASE_V_OUT_TBD","SHUNT_V_P","SHUNT_V_N"),
        ("W","PHASE_W_IN_TBD","PHASE_W_OUT_TBD","SHUNT_W_P","SHUNT_W_N"),
    ):
        ref = f"RSH_{phase}"
        pins(ref, [1], in_net); pins(ref, [2], out_net)
        pins(ref, [3], p_net); pins(ref, [4], n_net)

    for ref, p_net, n_net, out_net in (
        ("U3U","SHUNT_U_P","SHUNT_U_N","IA_AMP_OUT"),
        ("U3V","SHUNT_V_P","SHUNT_V_N","IB_AMP_OUT"),
        ("U3W","SHUNT_W_P","SHUNT_W_N","IC_AMP_OUT"),
        ("U3VBUS","VBUS_DIVIDER_HV_P_TBD","VBUS_DIVIDER_HV_N_TBD","VBUS_AMP_OUT"),
    ):
        pins(ref, [1], p_net); pins(ref, [2], n_net)
        pins(ref, [3], "+3V3_FIELD_AFE_TBD")
        pins(ref, [4], "GND_FIELD_AFE_TBD")
        pins(ref, [5], out_net)
        pins(ref, [6], "+3V3_MCU")
        pins(ref, [7], "AGND")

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
        "U201","U202","U203","R201","RSH_U","RSH_V","RSH_W",
        "U3U","U3V","U3W","U3VBUS",
        "R301","R302","R303","R304","C301","C302","C303","C304",
    }
    actual = {}
    for net in root.findall("./nets/net"):
        net_name = net.attrib["name"].lstrip("/")
        if net_name.startswith("unconnected-"):
            continue
        for node in net.findall("node"):
            actual[(node.attrib["ref"], node.attrib["pin"])] = net_name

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
    print(f"PASS: {len(expected)} full-hierarchy pin-to-net assignments verified across {len(refs)} components")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
