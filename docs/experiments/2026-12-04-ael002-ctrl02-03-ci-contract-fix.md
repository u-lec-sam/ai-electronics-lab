# AEL-002 CTRL-02/03 exact-head CI diagnosis — 2026-12-04

## Scope

Verify the requested exact starting HEAD, diagnose both CI failures, and repair only the demonstrated regression.

## Exact starting state

- Branch: `agent/ael-002-48v-modular-servo-brief`
- SHA: `e21fc134c38cbb37eef664ae1aa003e8546b13ff`
- Push run #2208: `47247735789` — failed.
- PR run #2209: `47247746277` — failed.
- Both runs inspected once; no polling.

## Evidence

- Both `scaffold` jobs failed after 151 tests with one failure: `test_four_terminal_shunt_pin_contract_is_in_strict_netlist_validator`.
- Validator used a loop with f-string references to encode the correct four-pin contracts for RSH_U/V/W. Test incorrectly required literal per-reference calls.
- All other 150 scaffold tests passed.
- Both KiCad jobs succeeded: hierarchical netlist export and strict netlist validator succeeded; ERC policy accepted its documented exceptions; DRC policy accepted 40 expected unrouted pads and one documented C11 library override, with zero hard geometry errors.
- All other parallel jobs (Qrr, RK4, post-Qrr slice, LIAN, resistive zero-event, MNA comparison, power-model validation) succeeded.

## Change

Changed only `scripts/validate_ael002_netlist.py` to spell out all 12 U/V/W four-terminal Kelvin-shunt pin contracts explicitly. This preserves the strict expected pin-to-net mapping and makes the validator source directly auditable against the existing contract test.

- Commit: `1950a64ac59d63d1dbcfe8a48a14258850513342`
- Branch was re-fetched after commit and confirmed at the exact commit SHA.
- Exact-head CI for this new SHA remains to be inspected once; no pass is claimed yet.

## Unchanged constraints

Run #7 blobs remain unchanged: board.c `3c67ac7917f90e9fef2ec7c0b7de8648e0fe23d5`; board.h `ee5c5743f9d13f47b2c38303acd953e89f0fa819`; pinmux.csv `6c6428813239417ac47904b306b0a98b82a30944`. PR #3/#4 remain Open/Draft/Unmerged. No footprints before land-pattern/isolation review. No target adapter without exact C2000Ware 26.02.00.00.LTS headers. **NO STACK / NO POWER**.
