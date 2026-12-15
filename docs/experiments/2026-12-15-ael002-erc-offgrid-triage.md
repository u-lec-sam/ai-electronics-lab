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

## Session 164 — exact-final-HEAD native endpoint crosswalk (2026-12-15)

This addendum supersedes the earlier interpretation that the report's `Sheet /` heading proves all 129 off-grid objects originate in the root schematic file. The heading is a report grouping, not a source-file attribution. A native crosswalk at PR #3 HEAD `f4df91b3eb11a3a0115262eabecbbdd2911367f7` shows the warnings originate across all three hierarchical schematic files:

| Native source file | Symbol-pin endpoints | Wire endpoints | Total |
|---|---:|---:|---:|
| `AEL-002_CONTROL_BOARD.kicad_sch` | 6 | 28 | 34 |
| `CTRL-02_PWM_TRIP.kicad_sch` | 10 | 2 | 12 |
| `CTRL-03_CURRENT_VOLTAGE_AFE.kicad_sch` | 55 | 28 | 83 |
| **Total** | **71** | **58** | **129** |

### Exact mapping result

- All **71/71 symbol-pin warnings** were matched to a native symbol instance's transformed Pin 1 coordinate. The instance `(at x y angle)`, embedded `lib_id` symbol's Pin 1 `(at x y angle)`, and the KiCad symbol-coordinate transform reproduce each ERC coordinate exactly. No pin-coordinate mismatch remained.
- All **58/58 wire-end warnings** were matched to exactly one native wire segment using source file, endpoint coordinate, orientation and segment length. No unmatched or ambiguous wire mapping remained.
- The full 129-row crosswalk is `docs/experiments/2026-12-15-ael002-erc-endpoint-map.csv`. It records source file, symbol reference / pin and library transform for pin entries, and native wire index / opposite endpoint for wire entries. It is an inventory, not an electrical connectivity sign-off.
- The 111 unique coordinate pairs and 18 repeated object entries remain consistent with the exact ERC report. A symbol pin and a wire endpoint can legitimately produce separate warning entries at the same coordinate.
- The previous “all 129 in root sheet” wording must be read only as “the report printed the 129 entries under the `Sheet /` section”; it must **not** be used to infer the source schematic file. The native file crosswalk is the authoritative attribution.

### Grid-setting provenance

- The tracked AEL-002 hardware tree contains no `.kicad_pro` or `.kicad_prl` file. The CI workflow runs `kicad-cli sch erc "$file"` and does not pass a project file argument.
- KiCad 9.0's official Schematic Editor manual says the endpoint-off-grid check uses the Connection grid configured in Schematic Setup → Formatting; 50 mil is the typical electrical-connection grid. It also says symbol pins and wire ends must align and wire ends connect only when coordinates coincide exactly. Reference: https://docs.kicad.org/9.0/ko/eeschema/eeschema.html (Schematic Setup → Schematic formatting; Electrical Connections → Wires).
- Therefore the repository does **not** currently pin the effective project Connection grid. The observed CI warnings prove that the CI environment's effective grid rejects these 129 endpoints; they do not prove what grid a user's interactive KiCad session had selected. Do not state “the project is configured to 50 mil” without a committed project setting or other direct evidence.
- Next investigation: verify KiCad 9.0.8 CLI behavior and default project-setting resolution when no `.kicad_pro` exists. Only then decide whether to add a minimal, explicit project settings file. Do not move/snap coordinates or alter net topology to silence ERC.

### Exact-head artifact revalidation

- Push workflow run: `49422352328`, metadata `head_sha = f4df91b3eb11a3a0115262eabecbbdd2911367f7`, conclusion SUCCESS.
- Exact-head artifact: `16823773429`, name `kicad-validation-reports-f4df91b3eb11a3a0115262eabecbbdd2911367f7`.
- Archive SHA-256: `27b7b15f251ca3c8b70e9d205fbc56f4156a93c2713bf41ca7203fe472cbfbd9`.
- ERC report SHA-256: `ded1d20f0cde08da4065e0fb51a9af2f280fa7944130fe2c1b588f53235c75b0`; 164 messages / 8 errors / 156 warnings (129 off-grid, 24 dangling global labels, 3 same-name local/global labels).
- DRC report SHA-256: `ae9519c01845e9b5a23f8babf4459747d184cb19d259652ef8fc7ed33f93c59b`; 0 violations / 40 unconnected pads / 0 footprint errors.
- This artifact came from the Push run whose `head_sha` is the branch commit itself; the similarly timed PR artifact used a merge-result SHA in its artifact name and is not substituted for this exact-HEAD artifact.

No schematic, PCB, net, footprint, BOM, firmware, ADC, or hardware change was made.
