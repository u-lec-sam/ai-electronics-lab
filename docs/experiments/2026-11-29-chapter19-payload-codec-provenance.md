# Experiment — Chapter 19 canonical payload v1 codec and provenance binding

- Date: 2026-11-29
- Project: AEL-002 modular low-voltage servo drive
- Branch: agent/ael-002-48v-modular-servo-brief
- Implementation candidate SHA: 210f0550777f96dd217533e566e27d5dc852e012
- PR: #3, open/draft/unmerged.
- Safety boundary: NO STACK / NO POWER. No local device access, physical board handling, power application, motor movement or hardware measurement.

## Implemented artifacts

- firmware/include/parameter_payload_v1.h — fixed-width payload type, bit map, API/status contract.
- firmware/src/parameter_payload_v1.c — explicit little-endian encoder/decoder, semantic validation, parameter-store callback adapter and checked SPM magnet torque helper.
- firmware/tests/test_parameter_payload_v1.c — golden byte assertions, round-trip, signed boundaries, malformed lengths, validity rules, cross-field checks, helper overflow, 10,000 deterministic malformed byte payloads and end-to-end dual-slot integration.
- firmware/schema/parameter_payload_v1.json — canonical 62-byte field layout, units, scales and validity semantics.
- firmware/schema/parameter_provenance_v1.schema.json and parameter_provenance_v1.template.json — sidecar contract; checked-in template deliberately has valid_mask=0 and all 14 values UNPOPULATED.
- scripts/validate_parameter_provenance.py — decodes payload, verifies SHA-256, exact scaled values, valid_mask, units, one-to-one field binding and evidence-grade-specific requirements.
- evals/test_parameter_payload_provenance.py — negative/positive evidence-grade, digest, mask, duplicate, unset-field and exact-value tests.
- CI now validates all schema JSON files and compiles/runs codec plus storage integration tests under strict C11 warnings.
- Chapter 19, AEL-002 README, Academy source register, quality checklist and operator queue updated.

## Validation

Exact implementation candidate SHA 210f0550777f96dd217533e566e27d5dc852e012:
- Push CI #420 / run 46204145478: success.
- PR CI #421 / run 46204147996: success.
- Scaffold: repository validation passed; 33 Python tests passed; C scaffold syntax passed; payload/provenance JSON checks passed; existing dual-slot host tests passed; new payload codec/integration host tests passed.
- C outputs: parameter_store: all host tests passed; parameter_payload_v1: all host tests passed.
- KiCad job succeeded, but install/ERC/DRC steps were skipped because no native KiCad schematic/PCB files exist. No ERC/DRC pass is claimed.

## Design decisions and limits

- Payload stays exactly 62 bytes; schema_version is in the outer storage envelope, not an extra payload field.
- No C struct/padding is serialized. Signed int32 decode avoids implementation-defined unsigned-to-signed conversion.
- Zero is valid for B, Tc and TL when their valid bits are set; unknown/unset fields must be zero.
- Rs requires reference winding temperature. psi_f/Kt require pole-pair context. No universal Kt=1.5*p*psi_f equality is imposed for IPMSM; the helper is an SPM magnet-torque component calculation only.
- Temperature below absolute zero is rejected; no motor-specific upper operating limit is invented.
- Provenance SHA-256 binds the sidecar to exact payload bytes but is not a signature/authentication mechanism. Runtime target-side provenance verification is not yet integrated; the Python release validator is a host-side gate.
- DATASHEET_NOMINAL, MODEL_DERIVED, SIMULATED and MEASURED remain distinct. MEASURED requires measurement record, instrument, calibration record and uncertainty.
- The template is empty; no AEL-002 motor/encoder/load/current/speed/temperature parameter is claimed as known or measured.

## Sources reviewed 2026-11-29

- ST AN4894 Rev. 12 (July 2026), including STM32G0/G4 family applicability and program-width/page-specific caveats.
- TI F28003x Driverlib FLASH API guide and C2000Ware Flash Software Guide; exact target Flash API, TRM, errata and SDK still TBD.
- RFC 3720 §12.1 and Appendix B for CRC32C polynomial and error-detection-only semantics; RFC 3385 for CRC selection considerations.
- Previous chapters 06, 08, 09, 11, 17 and 18 rechecked for flux linkage, torque/current convention, encoder counts and signed/range/parameter validation consistency.

## Next task

Signed commissioning package and anti-rollback threat model: canonical package/signature envelope, signer identity/roles, key rotation/revocation, secure storage and monotonic anti-rollback requirements, standards/vendor comparison and ephemeral-key host negative tests. Do not create or commit production signing keys. Exact MCU/boot chain/security hardware remains TBD.
