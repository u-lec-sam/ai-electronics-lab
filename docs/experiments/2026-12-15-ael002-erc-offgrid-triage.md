# AEL-002 exact-head ERC off-grid coordinate triage — Session 163

Date: 2026-12-15 (Asia/Seoul)
Repository: u-lec-sam/ai-electronics-lab
PR #3 branch HEAD used by artifact: `97efab67f35f7175a7c9d41f0b2c1f8086972ee9`
KiCad: 9.0.8

## Artifact identity and integrity

- Workflow: PR `electronics-lab-ci`, run `49420566960`; run REST metadata `head_sha` = `97efab67f35f7175a7c9d41f0b2c1f8086972ee9`.
- KiCad job: `152119574938`, conclusion SUCCESS.
- Artifact ID: `16824631045`; archive digest reported by GitHub: `sha256:5d328b714fcbb9972fa96769a7d3b8feaba3ae897994c6c7b94205684e6eb793`.
- Extracted `AEL-002_CONTROL_BOARD-erc.rpt` SHA-256: `358431703a73f7686fd4372e1c6aafcd7144290f68a1d6c5cadd4ea000829cf4`.
- Extracted `AEL-002_CONTROL_BOARD-drc.rpt` SHA-256: `a7c5f6c66413f827e246d835bf66c32c11dc4c28bc3c9aa17ca5398283c33c86`.

## Exact report summary

| Report item | Count | Interpretation |
|---|---:|---|
| ERC messages | 164 | Exact artifact total |
| ERC errors | 8 | Same staged unresolved pin set; ERC not clean |
| ERC warnings | 156 | 129 off-grid + 24 dangling global labels + 3 same-name local/global labels |
| DRC violations | 0 | Geometry/rule violations only |
| Unconnected pads | 40 | Placement-only, unrouted pads; not a fabricated/routed board |
| Footprint errors | 0 | No footprint errors in this report |

The eight staged ERC error pins remain U1.17, U201.16, U201.11, U201.9, U202.11, U3U.1, U3U.4 and U3VBUS.2. Do not infer that CI success means these items were resolved: the workflow applies the documented staged allowlist.

## Hierarchical sheet classification

| ERC report sheet section | pin_not_driven | power_pin_not_driven | endpoint_off_grid | global_label_dangling | same_local_global_label |
|---|---:|---:|---:|---:|---:|
| `/` (root) | 1 | 0 | 129 | 24 | 3 |
| `/CTRL-02_PWM_TRIP/` | 2 | 2 | 0 | 0 | 0 |
| `/CTRL-03_CURRENT_VOLTAGE_AFE/` | 1 | 2 | 0 | 0 | 0 |
| **Total** | **4** | **4** | **129** | **24** | **3** |

All 129 off-grid warnings are emitted in the root sheet section. The eight errors remain distributed across the root and the CTRL-02/CTRL-03 child sheets. Do not run child sheets as standalone ERC roots; the documented verification policy uses the hierarchical root.

## Off-grid object classification

| Endpoint object | Count | Share |
|---|---:|---:|
| Symbol pin endpoints | 71 | 55.0% |
| Wire endpoints | 58 | 45.0% |
| **Total warning entries** | **129** | **100%** |

There are 111 unique (x,y) coordinate pairs among the 129 entries; 18 entries are additional warnings at coordinate pairs already represented by another object endpoint. The exact coordinate and object text for every entry remains in the hashed KiCad ERC report in the artifact. This note deliberately does not duplicate or rewrite all raw coordinates.

## Coarse coordinate density

For triage only, coordinates are grouped into 50-mm-wide bins using the report's absolute x/y values. The bins are not KiCad grid settings, electrical domains, schematic sheet boundaries or connectivity conclusions.

| x range (mm) | y range (mm) | Off-grid entries |
|---|---|---:|
| 0–50 | 0–50 | 1 |
| 0–50 | 50–100 | 2 |
| 0–50 | 100–150 | 3 |
| 0–50 | 150–200 | 3 |
| 50–100 | 0–50 | 2 |
| 50–100 | 50–100 | 4 |
| 50–100 | 100–150 | 4 |
| 50–100 | 150–200 | 6 |
| 50–100 | 200–250 | 1 |
| 100–150 | 0–50 | 1 |
| 100–150 | 50–100 | 3 |
| 100–150 | 100–150 | 2 |
| 100–150 | 150–200 | 4 |
| 100–150 | 200–250 | 2 |
| 150–200 | 50–100 | 6 |
| 150–200 | 100–150 | 6 |
| 150–200 | 150–200 | 6 |
| 150–200 | 200–250 | 13 |
| 150–200 | 250–300 | 6 |
| 200–250 | 50–100 | 8 |
| 200–250 | 100–150 | 5 |
| 200–250 | 150–200 | 5 |
| 200–250 | 200–250 | 15 |
| 200–250 | 250–300 | 1 |
| 250–300 | 50–100 | 3 |
| 250–300 | 100–150 | 3 |
| 250–300 | 150–200 | 3 |
| 250–300 | 200–250 | 10 |
| 250–300 | 250–300 | 1 |
| **Total** | | **129** |

The densest coarse bins are x=200–250 mm / y=200–250 mm (15 entries), x=150–200 mm / y=200–250 mm (13), and x=250–300 mm / y=200–250 mm (10). These are only coordinate-density clusters; do not label them as a functional block without cross-checking the native sheet geometry and references.

## Interpretation and safe next action

1. Treat the report as an endpoint inventory, not proof that a wire is electrically disconnected or that a symbol origin is wrong.
2. For each symbol endpoint, compare the actual library symbol pin coordinate after instance transform with the native wire endpoint and the configured connection grid. For each wire endpoint, inspect its connected-object graph and the native schematic's grid context.
3. Check the root-sheet geometry and symbol transforms before making any coordinate edit. A blanket snap can detach valid pins, change net topology, or conceal a real mismatch.
4. Keep the 8-error staged allowlist, 24 dangling global labels and 3 same-name labels visible as open items. Do not add arbitrary PWR_FLAGs, bias sources, dividers or ground ties to suppress reports.
5. Do not change schematic coordinates, nets, symbols, footprints or board placement under this documentation-only triage.

## Related source-only component evidence refined in Session 163

- Bourns CSS2H-2512: 5.0-mΩ K-type family rating 2.5 W at 70°C terminal temperature; ±75 ppm/°C including copper terminals; short-time overload qualification 5× rated power for 5 s, ΔR max 0.50%; recommended four-terminal layout labels outer current pads I_A/I_B and inner sense terminals, without numeric pad IDs or sense polarity. This is not repetitive pulse SOA or AEL thermal approval. Manufacturer PDF: https://www.bourns.com/docs/product-datasheets/css2h-2512.pdf, printed pp.1–2.
- TI UCC21520/UCC21520A SLUSCJ9F Rev.F: UCC21520A 5-V-UVLO variant requires ≥6.5 V recommended output bias; UCC21520 8-V-UVLO variant requires ≥9.2 V. DISABLE is effective only while VCCI remains above its UVLO threshold; open/ground permits normal operation. Active DW-16 reel orderables per 2026-02-06 addendum are UCC21520DWR and UCC21520ADWR; non-reel DW/ADW variants obsolete. These are component facts, not system safe-off proof. TI PDF: https://www.ti.com/lit/ds/symlink/ucc21520.pdf, §§6.3, 6.8, 8.3.1, 8.4.1 and package option addendum.

**Disposition:** documentation-only evidence. No schematic, PCB, net, footprint, BOM, firmware, hardware, physical assembly, routing, stack-up or power work. NO-CHARGE / NO STACK / NO POWER.
