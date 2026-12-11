# Session record — 2026-12-03: SysConfig run #7 transfer and CTRL-01 safety layer

## Starting repository state

- Branch: `agent/ael-002-48v-modular-servo-brief`
- Starting HEAD: `9de1551c64d8f44574d903a474377ec337d1b97b`
- Exact-head Push #1953 / run `47048233842`: SUCCESS on that SHA.
- Exact-head PR #1954 / run `47048240358`: SUCCESS on that SHA.
- PR #3: Open / Draft / Unmerged. PR #4: Open / Draft / Unmerged. Neither was merged.

## Artifact #7 byte provenance

TI SysConfig run #7 artifact ID `15687131981` was present in the working container at `/mnt/data/ael002-sysconfig-run7.zip`.

- ZIP: 42,605 bytes; SHA-256 `97eece017ea517561684ab2fafab8b015cb87b589dcd2c5913749460220d7935`
- `board.c`: 23,998 bytes; SHA-256 `4f8efc03a7c6e10c8cbc7625943037f6ca3e658908d54fdfc5c7514588248489`
- `board.h`: 8,269 bytes; SHA-256 `55557afaf6fb5ffa2b3f6bc3b08eb8f0822f38df4d042281ffb4cc21b87b5e02`
- `pinmux.csv`: 9,256 bytes; SHA-256 `cae8512c4bd6ef9c2467136f7611f5f65d6f8569d47cc8fba2dfc7ad9102f12e`

The local extracted files were independently re-hashed and match the prior run #7 provenance. The CSV parser confirms 100 package rows. The run #7 CI log previously reported all 100 package pin names and 15 planned CTRL-01 mode/owner assignments passed. This session did not rerun that validator against repository-committed paths.

## Binary Git upload route

The available GitHub connector exposes Git Database operations:

1. `create_blob` accepts `encoding=base64`.
2. `create_tree` can add paths by blob SHA.
3. `create_commit` creates the commit.
4. `update_ref` moves the branch with an expected-SHA lease.

GitHub's official documentation describes this exact raw Git object workflow: https://docs.github.com/en/rest/guides/using-the-rest-api-to-interact-with-your-git-database and https://docs.github.com/en/rest/git/blobs.

**Important: the source files are NOT yet integrated.** The connector API path is now confirmed, but no successful create-blob/tree/commit/ref transaction was completed in this session. Do not mark the files committed or claim byte-identical GitHub verification. Do not repeat the failed temporary Actions workflow handoff.

Target paths:
- `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.c`
- `projects/002-modular-servo-drive/firmware/sysconfig/generated/board.h`
- `projects/002-modular-servo-drive/firmware/sysconfig/generated/pinmux.csv`

After transfer, fetch each Git blob/file, compare byte count and SHA-256 to the three values above, run the 100-pin/15-allocation validator on the committed paths, and add CI coverage.

## CTRL-01 runtime safety design

Created `projects/002-modular-servo-drive/firmware/design/CTRL01_RUNTIME_SAFETY_ARCHITECTURE.md` in commit `d635677157f5f277d9fbd4fbb08f89a7cb22453e`.

The design keeps generated `board.c/.h` immutable and adds a separate application-owned safety layer. It specifies:
- hardware-default-OFF gate disable before peripheral initialization;
- ePWM1/2/3 one-shot Trip Zone setup and forced OST before any output release;
- verified gate-driver truth table before selecting TZA/TZB output state;
- set-dominant fault latch, no automatic restart, and separate clear vs arm actions;
- MCAN FD/BRS OFF and external loopback OFF in the default production profile until the transceiver, clock, rates and bus contract are approved;
- bounded deadlines for every MCAN initialization/mode wait; timeout returns failure while gate disable and OST remain asserted;
- host fault-injection tests, exact toolchain compile-only review, and no hardware activity.

TI F28003x DriverLib API and SPRAD12A page 21 were reviewed:
- https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/epwm.html
- https://www.ti.com/lit/an/sprad12a/sprad12a.pdf

These sources confirm the API and example pattern; they do not determine the AEL-002 gate-driver polarity, fault thresholds, final TZ routing, or production timing.

## Engineering Academy

Created `docs/academy/07-ctrl01-runtime-safety-companion.md` in commit `88a9b9cd18ca187a3bd168c4022b634fb5a4fe67`.

The Chapter 07 companion explains PWM command vs independent protection, maps GPIO0–5 and GPIO10–13 to CTRL-01 candidate functions, explains Trip Zone and MCAN defaults, includes the shutdown-latency equation, and provides review questions/answers plus circuit/firmware traceability.

## Regression contract

Created `evals/test_ctrl01_runtime_safety_contract.py` in commit `ca14221f4f0e3eec1a8791f7fb13650cde4d6260`. It asserts the fail-closed state machine, Trip Zone APIs, bounded MCAN waits, disabled default FD/BRS/loopback, immutable generated-source boundary, and Academy traceability.

The new test has not yet been executed by exact-head CI.

## Safety and open items

- GPIO10–13 remain candidate pinmux assignments only; external polarity, pull state, isolation, reset behavior and fault latency remain unresolved.
- Generated ePWM period=0 / STOP_FREEZE and no Trip Zone calls remain generator facts, not a functioning PWM design.
- Generated MCAN defaults remain unsuitable as production configuration without an approved network contract.
- No fabrication-ready claim. PR #3/#4 remain Open/Draft/Unmerged.
- **NO STACK / NO POWER.** No physical assembly, energization, flashing, motor drive or HIL.

## Next actions

1. Complete exact binary transfer of the three run #7 source files using Git Database Base64 blobs, tree, commit, and expected-SHA ref update.
2. Re-fetch the committed files and verify all three byte counts and SHA-256 values.
3. Re-run the 100-pin and 15-allocation validator against those committed files and add CI assertions.
4. Compile-check the separate runtime safety layer against the exact F280039C DriverLib/toolchain after the dependency version is known; keep unresolved board contracts as explicit gates.
5. Continue native CTRL-01/02/03 circuit capture and Academy section traceability without energizing hardware.
