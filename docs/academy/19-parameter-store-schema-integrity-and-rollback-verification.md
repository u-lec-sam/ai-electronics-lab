# Chapter 19 — Parameter Store Schema, Integrity and Rollback Verification

> Status: portable storage core and synthetic host fault tests implemented. MCU flash adapter, memory allocation, erase geometry, endurance and target timing are TBD. No target firmware build or hardware test is claimed. **NO STACK / NO POWER**.

## 1. Goal and design boundary

A servo drive must not boot with a partially written, corrupted, stale-schema or physically implausible parameter set. The store uses two independent erase slots, a canonical record envelope, payload and header CRC-32C, a commit marker written last, modular sequence comparison and an application-supplied semantic validator.

Three layers remain separate:

1. **Wire format:** portable byte-level record format, independent of C structure padding and MCU endianness.
2. **Storage algorithm:** two-slot commit/recovery using read/erase/program callbacks.
3. **Target adapter and policy:** actual flash sectors, programming granularity, ECC, execution stalls, watchdog servicing, interrupt behavior, wear limits, parameter ranges and migration. These require an exact MCU, datasheet, TRM, errata and SDK; they are not guessed here.

This is a two-record parameter snapshot store, not a generic EEPROM-emulation replacement. High-rate telemetry and counters must not use it.

## 2. Record format

All integer fields are explicitly little-endian. No compiler struct is written directly to flash.

| Offset | Width | Field | Rule |
|---:|---:|---|---|
| 0 | 4 | Magic AELP | Exact bytes |
| 4 | 2 | Format version | 1 |
| 6 | 2 | Application schema version | Exact configured version; migration is explicit |
| 8 | 4 | Sequence | Unsigned serial number |
| 12 | 2 | Payload length | 1–256 bytes |
| 14 | 2 | Reserved | Must be zero |
| 16 | 4 | Payload CRC-32C | CRC of payload only |
| 20 | 4 | Header CRC-32C | CRC of bytes 0–19 |
| 24 | N | Payload | Application-defined canonical bytes |
| slot end − 8 | 8 | Commit marker | Exact marker bytes, programmed last |

CRC-32C uses reflected Castagnoli polynomial 0x82F63B78, initial value 0xFFFFFFFF and final XOR 0xFFFFFFFF. The standard check vector "123456789" is 0xE3069283. CRC detects accidental corruption; it is not authentication or tamper protection.

The marker is fixed at the end of the slot so the target adapter can align it to a native programming unit. slot_size must be a multiple of 8 and at least 288 bytes in this implementation. Each slot must map to an independently erasable region. The MCU adapter must enforce the exact part's minimum program unit, ECC write granularity, bank restrictions, read-while-write behavior and flash API sequencing.

## 3. Commit and recovery algorithm

### Commit

1. Read and validate both slots; reject I/O errors, unsupported committed schema and ambiguous sequence ordering.
2. Select the slot other than the newest valid record. With no valid record, start at slot 0 and sequence 1.
3. Erase only the inactive slot. The currently selected last-known-good slot remains untouched.
4. Program the complete header and payload.
5. Read back and byte-compare header and payload.
6. Program the fixed 8-byte commit marker last.
7. Re-read and validate the complete new record before reporting success.

A reset or power loss during steps 3–5 leaves the previous slot intact and the candidate without a valid marker. A torn marker is accepted only if every marker byte matches exactly; a completed marker with valid CRCs is a committed record even if reset occurs before the caller receives success.

### Boot selection

- Validate magic, format, reserved bits, lengths, header CRC, payload CRC, commit marker and application validator.
- If both slots are valid, select the newer unsigned sequence using serial-number arithmetic. Wrap from UINT32_MAX to 0 is valid; equal or exactly half-range-separated values are ambiguous and fail closed.
- If a committed slot has a schema version different from the configured version, return a schema error. Do not silently reinterpret, downgrade to an older slot or migrate in place.
- If one slot is corrupt/non-erased but the peer is valid, use the valid record and return AELPS_WARN_ROLLBACK so the supervisory layer can latch/log a recoverable storage diagnostic. A fully erased peer during first commissioning does not generate this warning.
- If neither slot is valid, do not synthesize a plausible motor configuration. Enter the product-defined inhibited/default-safe state and require explicit commissioning.

## 4. Implemented C API

Files:
- firmware/include/parameter_store.h
- firmware/src/parameter_store.c
- firmware/tests/test_parameter_store.c
- firmware/schema/parameter_payload_v1.json

The C API uses read, erase and program callbacks; the algorithm owns no MCU register definitions. A caller-supplied validation callback is mandatory and enforces application-level cross-field constraints; a null validator is rejected. The AEL-002 payload schema is 62 bytes and defines integer-scaled SI fields, validity bits, units and reference conventions. A cleared validity bit means the encoded field must be zero; a valid field requires an evidence/provenance entry in the commissioning manifest.

The storage library deliberately does not define universal motor-current, speed, temperature or torque ranges. Those limits depend on selected motor, inverter, supply, cooling, load and validated protection paths. Actual motor/encoder parameters remain TBD.

## 5. Failure model and limitations

Covered by host tests:
- blank store / no valid record;
- successful first and second commits;
- payload corruption and fallback to the prior valid slot;
- byte-by-byte interruption across header, payload and commit marker;
- complete commit after the same fault-injection baseline;
- sequence wrap;
- application validator rejection and null-validator fail-closed behavior;
- explicit rollback-warning reporting and successful replacement of the corrupt peer;
- CRC-32C known-answer vector.

Not yet covered / target-specific:
- flash controller ECC faults and double-bit errors;
- erase/program timeout and watchdog interaction;
- read-while-write and instruction-fetch stalls;
- brownout detector threshold/hold-up and power-fail interrupt latency;
- flash wear/endurance, retention and temperature derating;
- concurrent readers/writers, DMA/cache coherency, multicore ownership;
- target linker placement, protected sectors, bootloader overlap and security policy;
- schema migration, signed/authenticated parameter packages and service export/import.

The host fake flash models byte-programmable 1→0 flash and independently erasable slots. Real MCUs may require aligned 64/128-bit programming, ECC phrase writes, bank-specific erase sequences or RAM-resident routines. The callback adapter must satisfy exact MCU constraints; passing host tests does not prove the target adapter.

## 6. AEL-002 payload v1

The machine-readable schema is in firmware/schema/parameter_payload_v1.json. It stores:
- pole pairs and decoded encoder counts/revolution;
- phase resistance and d/q inductance;
- PM flux linkage and torque constant under Chapter 08's amplitude-invariant Park / peak phase-current convention;
- motor-side equivalent inertia, viscous friction, Coulomb friction and signed load torque;
- peak phase-current limit, mechanical speed limit and winding reference temperature.

Fixed-point scale factors are part of the schema and must not change without incrementing schema version. valid_mask distinguishes unknown values from numeric zero. The payload is not a measurement certificate: every valid parameter must reference an evidence record containing source, method, units, temperature, uncertainty, instrument/calibration data and evidence grade. Synthetic test vectors remain SIMULATED.

## 7. Worked integrity example

For the CRC-32C check vector:
- ASCII bytes: 31 32 33 34 35 36 37 38 39;
- reflected polynomial: 0x82F63B78;
- initial and final XOR: 0xFFFFFFFF;
- expected result: 0xE3069283.

For two committed records with sequences 0xFFFFFFFF and 0x00000000, unsigned serial arithmetic gives delta (0 - 0xFFFFFFFF) mod 2^32 = 1; sequence zero is newer. A delta of exactly 0x80000000 has no unambiguous ordering and is rejected.

## 8. Verification gates

1. **Host:** compile with strict warnings; execute deterministic C tests and byte-cut fault injection.
2. **Target adapter design review:** exact MCU order code, flash sector map, erase/program unit, ECC, errata, API revision, linker ownership, timing and watchdog behavior.
3. **Target build:** pinned compiler, SDK, startup, linker script and flash API; build only after target selection.
4. **Unpowered design review:** review memory reservation and boot/update interactions without applying power.
5. **Physical validation:** remains prohibited by current NO STACK / NO POWER instruction; no power-failure or motor test is authorized.

No parameter value is promoted to MEASURED by a host test. No physical flash was programmed.

## 9. Review questions

1. Why is the active slot never erased before the new slot is verified?
2. Why is a commit marker insufficient without payload and header CRCs?
3. Why does CRC not provide authenticity?
4. Why must schema migration be explicit rather than silently loading an older version?
5. Which exact MCU facts are needed before writing the flash adapter?

## 10. Completion criteria

- [x] Portable record format and explicit little-endian encoding.
- [x] Dual-slot commit, readback, final commit marker and last-known-good recovery.
- [x] CRC-32C and modular sequence selection.
- [x] Host fake-flash tests with every-byte interruption injection and explicit rollback-warning behavior.
- [x] Machine-readable AEL-002 payload schema.
- [ ] Exact MCU flash adapter and linker reservation (MCU not frozen).
- [ ] Target build and target timing/errata review.
- [ ] Independent firmware/storage review.
- [ ] Physical power-failure testing (prohibited under current instruction).

## 11. Sources and applicability

- STMicroelectronics, **AN4894 Rev. 12, July 2026**, How to use EEPROM emulation on STM32 MCUs. Describes at least two flash pages, page swapping, wear levelling, power-failure/asynchronous-reset robustness, and device-family-specific page/program behavior. It is not a drop-in algorithm for the selected AEL target; MCU selection and exact flash mode remain TBD. https://www.st.com/content/st_com/en/technical-documents/an4894-how-to-use-eeprom-emulation-on-stm32-mcus-stmicroelectronics.html
- Texas Instruments, **C2000Ware F28003x Driverlib FLASH API guide**, current online API reference. Documents F28003x flash bank/pump power modes, wait states, cache/prefetch and ECC controls. It is not a complete application-level parameter-store algorithm. https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/flash.html
- Texas Instruments, **C2000 Software Guide — Flash**, current online guide. Describes Flash API erase/program/verify, ECC and flash-kernel examples; exact C2000Ware release and target Flash API still need pinning after MCU selection. https://software-dl.ti.com/C2000/docs/software_guide/c2000ware/flash.html
- RFC 3385, Internet Protocol Small Computer System Interface (iSCSI) Cyclic Redundancy Check (CRC) Considerations, CRC32C reference/check vector. CRC is error detection, not cryptographic authentication. https://www.rfc-editor.org/rfc/rfc3385

The latest ST AN4894 Rev. 12 was published July 2026. It explicitly covers STM32G0/G4 families but does not justify using STM32 flash page sizes or ECC behavior for a C2000 target. TI's F28003x Flash API reference is the appropriate family-level starting point if C2000 is later selected; exact part and SDK evidence remains required.

## 12. Canonical payload v1 codec and semantic validation

Implemented files:
- firmware/include/parameter_payload_v1.h
- firmware/src/parameter_payload_v1.c
- firmware/tests/test_parameter_payload_v1.c
- firmware/schema/parameter_payload_v1.json
- firmware/schema/parameter_provenance_v1.schema.json
- firmware/schema/parameter_provenance_v1.template.json
- scripts/validate_parameter_provenance.py

The payload remains exactly 62 bytes. The parameter-store envelope carries schema_version=1; the version is not an additional payload field. Encoder/decoder use explicit little-endian operations and never serialize a C structure or its padding.

Validation rules:
- Reject unknown valid_mask bits above bit 13.
- Every unset field must be encoded as zero.
- pole_pairs, encoder counts, Rs, Ld, Lq, psi_f, Kt, J, peak current and speed limit must be nonzero when marked valid. Zero B, Coulomb friction or load torque may be valid; the mask distinguishes unknown from measured/modelled zero.
- A valid Rs requires a valid reference winding temperature. Temperature below absolute zero is rejected; no arbitrary upper thermal limit is invented before motor insulation class and design limits are selected.
- Valid psi_f or Kt requires valid pole-pair count. Both follow Chapter 08 amplitude-invariant Park / peak phase-current convention. No universal Kt=1.5*p*psi_f equality is enforced for IPMSM or vendor-specific torque tests. An optional 64-bit checked helper calculates the SPM magnet torque component and reports u32 overflow; it is not a universal Kt estimator.
- Signed Tc/TL retain the declared positive mechanical direction; no absolute-value conversion or hidden sign flip occurs.
- Signed int32 decoding avoids implementation-defined unsigned-to-signed casts.

Provenance sidecar:
- The checked-in template intentionally has valid_mask=0, null digest and all fourteen fields UNPOPULATED. No actual AEL-002 value is populated or claimed.
- When a field is valid, exactly one VALID manifest entry must carry the matching bit, unit and exact scaled integer value.
- The sidecar SHA-256 binds the exact 62 canonical bytes. This is a content binding, not authenticity; signing, key lifecycle, service authorization and anti-rollback need a separate threat model.
- DATASHEET_NOMINAL requires exact manufacturer/part/document/revision/location/conditions; MODEL_DERIVED requires equation/input IDs/assumptions; SIMULATED requires model/revision/solver/test case/input IDs; MEASURED requires measurement record, instrument, calibration record and uncertainty.
- Python validator rejects missing records, duplicate records, wrong mask/value/digest, unset-field evidence and grade substitution. Synthetic fixtures are tests only and are not AEL evidence.

Integration: the C validator is exposed with the exact callback signature used by the dual-slot store. End-to-end host tests commit/load a valid 62-byte payload and reject an unknown-mask payload.

No actual motor, encoder, load, current, speed, winding temperature or instrument result is claimed.