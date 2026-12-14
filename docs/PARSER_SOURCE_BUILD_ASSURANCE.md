# Pinned Tree-sitter pair — source-build and provenance assurance specification

Date: 2026-12-14 (Asia/Seoul)  
Status: **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED FOR ADOPTION**

This document defines a no-charge, source-only assurance design for the isolated prototype pair:

- `tree-sitter==0.27.0`
- `tree-sitter-javascript==0.25.0`

It does not authorize installation, artifact download, source compilation, dependency edits, validator/test edits, production integration or corpus expansion. The pinned PyPI wheels remain without PyPI provenance. A reproducible internal build and an attestation would be new evidence, not retrospective proof of the published wheels.

## 1. Immutable source/material lock

### 1.1 Python binding and embedded runtime

| Material | Immutable identity / evidence |
|---|---|
| Repository | `https://github.com/tree-sitter/py-tree-sitter` |
| Release | `v0.27.0` resolves directly to commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2` |
| GitHub signature | Commit signature verified by GitHub (valid PGP signature; verified 2026-11-23) |
| Root tree | `32a9c997b3f82e6962efb666f61cdc7251800da4` |
| `.gitmodules` blob | `52382bd5f920fdb8bca89ae781253c446c546388` |
| `pyproject.toml` blob | `6d84d21363c3ec0bbf988f57779cd26b75e68205` |
| `setup.py` blob | `4569f6b6326e2bcd902f50e8ea5f8439f05fd368` |
| Python binding source | `tree_sitter/binding/*.c`; e.g. parser.c blob `b9f11994267a3fb6464bfad9171fbd2e2220ac69` |
| Embedded runtime submodule | path `tree_sitter/core`, gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, root tree `14789cafc5332f4b7f7f3dd47cb736ce9a155311` |
| Submodule version | The pinned commit message is `release v0.27.2`; tag `v0.27.2` resolves to this commit |
| Submodule signature | GitHub reports the submodule commit as **unsigned**. The signed parent commit does not sign or authenticate the submodule commit independently. |

The parent package version and embedded C runtime version are therefore not identical: Python binding 0.27.0 embeds Tree-sitter core 0.27.2. Do not silently relabel this as a single “0.27.0 source” material. The exact gitlink must be recorded and its unsigned status resolved by an explicit trust decision before a release-grade build.

The binding's `.gitmodules` maps `tree_sitter/core` to `https://github.com/tree-sitter/tree-sitter`. Do not use a moving branch or an unpinned recursive submodule checkout. Verify the exact gitlink and the recursive tree contents independently.

### 1.2 JavaScript grammar

| Material | Immutable identity / evidence |
|---|---|
| Repository | `https://github.com/tree-sitter/tree-sitter-javascript` |
| Tag object | `v0.25.0` annotated tag object `f76aea6aa47322ea5c208c9c2e67f4a350d554f3` |
| Target commit | `44c892e0be055ac465d5eeddae6d3e194424e7de` |
| GitHub signature | Target commit signature verified by GitHub (valid SSH signature) |
| Root tree | `dbbfc601604794797974d4b7aad5d2882156ec54` |
| `grammar.js` | blob `7ca23ffb2db9143e78cc04bb53072d7bb124b3f1` |
| `src/parser.c` | blob `94f8c346cda32ef7b22af38bb7ff8c4128af2b61`, 2,855,934 bytes |
| `src/scanner.c` | blob `795916dd3203674b50d491b198bd01e70b91031b`, 10,576 bytes |
| `src/node-types.json` | blob `e508ff19eb32ec4096dc43968791b721329370f0` |
| `pyproject.toml` / `setup.py` | blobs `4b7fa51cc1987485e8f6be9b9c83c572c11dfb08` / `2313a61991f94d40369653c1f6c69fb508d5cb9b` |

The committed parser identifies its generator as Tree-sitter CLI 0.25.8 and declares grammar ABI 15. The pinned runtime header declares language ABI 15 and minimum compatible ABI 13. This establishes a source-level ABI-number match only; it is not a runtime interoperability test.

### 1.3 Source archive and materials manifest

The lock file for any future build must contain, for every source material: canonical repository URL, tag name, tag object SHA (when annotated), full target commit SHA, root tree SHA, signature type and verification result, signer identity/trust decision, all submodule gitlinks recursively, and SHA-256 of the exact material archive used by the builder. Record generated parser sources separately from grammar source and identify the generator version. Record the source acquisition tool and version.

A Git commit SHA is not a substitute for the SHA-256 of a generated source bundle. `git archive` does not include submodule contents; create a deterministic material bundle that includes the exact submodule tree, then hash that bundle. No source archive digest has been generated in this review because no archive was downloaded or created.

**Hard gate:** the unsigned runtime submodule commit is unresolved. A future verifier must validate the exact commit/tree against an independently trusted upstream release or explicitly document and approve a commit-level exception. A version label or signed parent commit is insufficient.

## 2. License and SBOM inventory

Observed top-level package and grammar licenses are MIT. The embedded Tree-sitter core also has an MIT license. The core source tree's `lib/src/unicode/LICENSE` includes Unicode/ICU terms and notices for ICU 1.8.1–57.1 (IBM and contributors), Chinese/Japanese word-break dictionary data, Lao and Burmese word-break dictionary data, the public-domain Time Zone Database, and Google/V8 double-conversion BSD terms. The separate `lib/src/wasm-stdlib/libc/LICENSE` covers musl and enumerates additional third-party components/terms (including TRE/BSD, Android/Bionic/BSD and Arm contributions); that WASM subtree is not among the Python binding extension's listed C compile inputs. These license files establish notice obligations and candidate inventory items, not that every named dataset/code component is actually present in or compiled into the Python wheel. A path-by-path mapping from material bundle to compiled/copied wheel files is still required; do not collapse all notices into a generic 'ICU/Google' label.

Before build approval, enumerate all source files included in the material bundle and all files actually compiled or copied into each wheel. Produce:
1. SPDX or CycloneDX SBOM for source materials, build tools, compiler/runtime image and output components.
2. File-to-license inventory with license text hashes, copyright notices, third-party notices and source paths.
3. Explicit distinction between compiled/redistributed content and source-only/uncompiled material.
4. Wheel contents and license-file inclusion check; no license inferred solely from repository-level metadata.
5. Dependency closure for setuptools, wheel, build frontend, Python, C compiler/linker, libc/sysroot, auditwheel/patchelf (if used), and the SBOM/attestation tools.

License review is **incomplete**. MIT labels on the two PyPI project pages do not close the transitive source/toolchain license inventory.

## 3. Exact build backend, ABI, flags and unresolved toolchain

### 3.1 What upstream source actually specifies

**Python binding 0.27.0**
- PEP 517 backend: `setuptools.build_meta`; build requirement is the unbounded lower bound `setuptools>=43`.
- `setup.py` builds extension `tree_sitter._binding` from the listed binding C sources plus `tree_sitter/core/lib/src/lib.c`; include directories are the binding, core public headers and core source directories.
- Defines: `_POSIX_C_SOURCE=200112L`, `_DEFAULT_SOURCE`, `PY_SSIZE_T_CLEAN`, `TREE_SITTER_HIDE_SYMBOLS`, `PY_TS_VERSION=0.27.0`.
- Non-MSVC flags: `-std=c11 -fvisibility=hidden -Wno-cast-function-type -Werror=implicit-function-declaration`; AArch64 adds `--param=early-inlining-insns=9`. MSVC flags: `/std:c11 /wd4244`.
- Project metadata requires Python >=3.11. The extension does not opt into the limited CPython ABI; a CPython 3.12 build is therefore expected to carry a CPython-specific ABI tag, subject to wheel inspection.

**JavaScript grammar 0.25.0**
- PEP 517 backend: `setuptools.build_meta`; build requirements `setuptools>=62.4.0` and `wheel`, both unbounded above.
- `setup.py` compiles `bindings/python/tree_sitter_javascript/binding.c`, `src/parser.c` and `src/scanner.c` when present.
- Defines: `PY_SSIZE_T_CLEAN`, `TREE_SITTER_HIDE_SYMBOLS`; when GIL-disabled Python is not detected, also `Py_LIMITED_API=0x030A0000`.
- Non-Windows flags: `-std=c11 -fvisibility=hidden`; Windows flags: `/std:c11 /utf-8`.
- Its wheel tag override emits `cp310-abi3` for CPython wheels when the limited API is enabled. Metadata requires Python >=3.10.

### 3.1.1 CPython ABI and wheel-tag implications

Keep the Tree-sitter **language ABI** separate from the CPython **extension ABI**.

- The Python binding package declares `Requires-Python: >=3.11`. Its extension build does not define `Py_LIMITED_API` or set `py_limited_api=True`; a normal CPython 3.12 build is therefore expected to be tagged for that CPython minor (for example, `cp312-cp312` plus the selected platform tag), not `abi3`. Inspect the actual wheel metadata and filename; this is a source-derived expectation, not a built-wheel observation.
- The JavaScript grammar declares `Requires-Python: >=3.10` and `cibuildwheel.build = "cp310-*"`. For a GIL-enabled CPython build, `setup.py` sets `Py_LIMITED_API=0x030A0000`, enables `py_limited_api`, and its wheel-tag override returns `cp310-abi3`. This is the Stable ABI floor for CPython 3.10; the combined pair's effective Python minimum remains 3.11 because the binding requires 3.11.
- The grammar setup disables `limited_api` when `Py_GIL_DISABLED` is truthy, but its `BdistWheel.get_tag()` override unconditionally rewrites a CPython tag to `cp310-abi3`. The committed cibuildwheel selector `cp310-*` avoids free-threaded builds in the reviewed upstream configuration. Any custom free-threaded build must separately audit this override and reject a misleading `abi3` tag; `abi3` is not the free-threaded `abi3t` ABI.
- The proposed CPython 3.12 internal target would pair a CPython-minor-specific binding wheel with the grammar's `cp310-abi3` wheel, if built exactly as intended. The platform tag, libc/manylinux baseline, architecture, SOABI, and actual compatibility tags remain target-specific and unverified. Do not infer them from `Requires-Python` or the Tree-sitter grammar ABI number.
- Optional extra `core = ["tree-sitter~=0.24"]` is not required by this wheel build. Under PEP 440, `~=0.24` is approximately `>=0.24, ==0.*`, so it does admit `tree-sitter==0.27.0`; the earlier claim that this constraint excludes or conflicts with 0.27.0 was incorrect. This specifier alone does not prove API/runtime compatibility, which remains a separate test gate.

### 3.2 What upstream does not pin

The source tags do **not** lock the build environment. The binding's `setuptools>=43` and grammar's `setuptools>=62.4.0, wheel` are ranges. The binding PyPI workflow installs `build` without a version pin; its wheel job delegates to `pypa/cibuildwheel@v4.3`. The grammar publishing workflow delegates to reusable workflows referenced as `tree-sitter/workflows/...@main`; the reusable workflow currently observed at review time is commit `dca539e07998ac429e185349d3dd194d2c7418d3`, but the upstream ref itself is mutable. The reusable workflow also upgrades pip/build/setuptools/wheel without exact versions.

No exact GCC/Clang/MSVC version, linker/binutils version, manylinux image digest, glibc baseline, Python patch release, pip/build/setuptools/wheel version, cibuildwheel environment, or complete compiler environment is fixed by these source files. Do not invent these values or claim the upstream published wheels are reproducible from the tag alone.

### 3.3 Required internal lock before any build

A separately approved lock must choose and record:
- One target first (proposed scope only): CPython 3.12, Linux x86_64, explicit manylinux/glibc policy and wheel tags. The existing prototype's wheel hashes are not proof that this source-build target reproduces them.
- Exact CPython patch version, implementation/build configuration, SOABI and architecture.
- Exact digest-pinned builder image; OS release, libc/sysroot and manylinux policy.
- Exact compiler, linker, binutils, make and headers; full version output and package hashes.
- Exact `build`, `setuptools`, `wheel`, `pip`, `cibuildwheel` (if used), `auditwheel`/repair tools, SBOM generator and verifier versions with wheel/package hashes.
- Exact build backend and frontend invocation; disable PEP 517 build isolation and package-index access inside the builder. Pre-provision every build dependency in the digest-pinned image/local wheelhouse.
- Exact flags and macros above, plus environment-supplied `CFLAGS`, `CPPFLAGS`, `LDFLAGS`, `CC`, `AR`, linker flags, target triple and architecture. Record the final compiler command lines rather than assuming defaults.
- Any generated files, parser generator, submodule, source patch or codegen command; no unrecorded regeneration or network fetch.

The exact compiler/toolchain/build-package versions remain **TBD / NOT LOCKED**. No build has been run.

## 4. Upstream workflow review and immutable action references

The binding's tagged `.github/workflows/pypi.yml` checks out submodules, sets up Python 3.11 for the sdist, runs unpinned `pip install build` and `python -mbuild -n -s`; the wheel matrix calls `pypa/cibuildwheel@v4.3`; artifacts use actions upload/download; publishing uses `pypa/gh-action-pypi-publish@release/v1` with a PyPI API token. It does not declare a SLSA provenance-generation step or a build-attestation predicate.

The grammar's tagged `.github/workflows/publish.yml` grants contents/id-token/attestations permissions but delegates to `tree-sitter/workflows` reusable workflows via mutable `@main` refs. The PyPI reusable workflow observed at commit `dca539e07998ac429e185349d3dd194d2c7418d3` upgrades pip/build/setuptools/wheel without exact versions, uses mutable action refs, and publishes with a PyPI API token. Its `build_sdist` job is marked `continue-on-error: true`. The top-level workflow's `attestations: write` permission is not itself an attestation: the PyPI reusable workflow does not invoke `actions/attest-build-provenance` for wheel files. The separate reusable GitHub-release workflow invokes that action only for `*.wasm` and the generated source tarball, not the Python wheels. Therefore do not describe that release-job attestation as wheel provenance or SLSA provenance.

For a future internal workflow, pin every action and reusable workflow to a full commit SHA and review the pinned source. The following are **resolved tag/branch targets observed on 2026-12-14**, not approved dependencies or proof of what an earlier upstream run used:

| Upstream reference | Resolved commit at review |
|---|---|
| `actions/checkout@v7` | `3d3c42e5aac5ba805825da76410c181273ba90b1` |
| `actions/setup-python@v7` | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` |
| `actions/upload-artifact@v7` | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` |
| `actions/download-artifact@v8` | `9000827ccba6bdab643e8b6fd33ac0654aef8333` |
| `pypa/cibuildwheel@v4.3` | `f9b966cfadf4109556cadc5bb39ddb72d0ce664e` |
| `tree-sitter/setup-action/cli@v2` | `faab9a23fa6195da0f1cf868219cc1e89f238d3d` |
| `pypa/gh-action-pypi-publish@release/v1` | `7245906fb61fa33a13554f9d5fb856fe61758086` |
| `tree-sitter/workflows` current `main` | `dca539e07998ac429e185349d3dd194d2c7418d3` |

Do not add the PyPI publish action to an internal source-build workflow: this task does not publish to PyPI. Before any future use, independently re-resolve and review every SHA, verify its repository and source, then record the exact pins in the workflow and lock. Prefer a small repository-owned workflow over importing a mutable upstream reusable workflow.

### 4.1 Additional upstream build-material finding — parser generator is mutable

The reviewed JavaScript grammar's tagged `.github/workflows/publish.yml` sets `generate: true` for the PyPI reusable workflow. At reusable-workflow commit `dca539e07998ac429e185349d3dd194d2c7418d3`, both source and wheel jobs call `tree-sitter/setup-action/cli@v2` and then run `tree-sitter generate` before building. The setup action commit reviewed at `faab9a23fa6195da0f1cf868219cc1e89f238d3d` declares `tree-sitter-ref` default `latest` and `rust-toolchain` default `stable`; with the default latest tag it queries the current release and downloads a platform CLI executable from the Tree-sitter GitHub Releases URL, caching it via mutable `actions/cache/restore@v6` / `save@v6`. Thus the actual upstream Python wheel build has a moving parser-generator input and regenerates the committed parser sources. The checked-in `src/parser.c` hash alone does not capture the complete upstream build procedure.

For the proposed internal source-only build, choose explicitly:
- **Preferred bounded path:** do not regenerate; compile only the exact committed `src/parser.c` and `src/scanner.c` from the locked grammar tree, and verify their source hashes before build.
- **Alternative:** if regeneration is required, pin the CLI source commit, build toolchain and generated output, record the CLI binary digest and its provenance, and verify generated parser/scanner hashes. Do not use `latest`, a mutable branch, an unpinned Rust `stable` channel, or an unverified release binary.

This is a source review of workflow definitions, not a claim about the exact CLI binary or wheel bytes used by any historical upstream run. No CLI or executable artifact was downloaded in this review.

## 5. Network-isolated ephemeral build design (proposal only)

Use two logically separate phases:

**A. Source/material acquisition and verification (network permitted, no execution)**
1. Fetch only the exact source Git objects and text needed for the lock. Verify full commit/tree IDs, signatures, signer identity and submodule gitlinks. Reject unexpected refs, dirty patches, extra submodules or changed generated parser files.
2. Build a deterministic source-material bundle containing both source trees and the pinned core submodule; emit SHA-256 manifest and license inventory.
3. Acquire and hash the exact builder image and build-tool wheelhouse as source-independent inputs. Verify all hashes before handing inputs to the build phase.
4. Do not run setup.py, build backends, parser generators or any code from the source phase.

**B. Build phase (ephemeral and no-network)**
1. Use a fresh, unprivileged, disposable runner for each independent build. The build container image must be pinned by OCI digest and contain the exact Python, compiler/linker, backend/frontend and build dependencies.
2. Run the build process in a container with `--network=none`, no host credentials, no GitHub token, no OIDC token, no secrets, no writable source mount, no host Docker socket and no shared cache. Mount source/material inputs read-only; mount only a dedicated output directory writable. Drop Linux capabilities, enable `no-new-privileges`, set resource limits, use a read-only root filesystem plus explicit temporary filesystem, and remove the container after completion.
3. The GitHub-hosted runner itself is not thereby proven network-isolated; only the build container process is. Do not claim a fully isolated SLSA Build L3 platform from `--network=none` alone. A stronger platform-level network policy would require separately verified runner/platform evidence.
4. Do not use pip network resolution, build isolation downloads, git submodule updates, npm, parser generator downloads, or any runtime fetch. Use only the preloaded hashed wheelhouse and local build tools. Fail if any dependency is missing.
5. Suggested invocation shape (not executed): build each source project with its locked PEP 517 backend using `python -m build --wheel --no-isolation`; preserve the exact source root and output path. Capture full command lines, environment, tool versions, stdout/stderr and exit status. Any network attempt or missing input is a hard failure.
6. Run two builds on separate fresh runners/containers from the same immutable lock and image digest, with no shared writable cache or workspace. A single runner running the command twice is not an independent reproducibility test.

### 5.1 Build-input closure for the preferred no-regeneration path

The source review distinguishes the complete immutable source snapshots from the narrower files consumed or copied by the selected wheel build. The complete source commits and submodule tree remain provenance materials; the following is the currently visible direct build closure, not a substitute for a future compiler-generated dependency manifest.

**Python binding 0.27.0**
- Direct extension sources from pinned setup.py: tree_sitter/core/lib/src/lib.c and 12 binding C files: language.c, lookahead_iterator.c, node.c, parser.c, point.c, query.c, query_cursor.c, query_predicates.c, range.c, tree.c, tree_cursor.c, and module.c.
- Critical transitive-source correction: core lib.c is an amalgamation wrapper that textually includes alloc.c, get_changed_ranges.c, language.c, lexer.c, node.c, parser.c, point.c, query.c, stack.c, subtree.c, tree_cursor.c, tree.c, and wasm_store.c. These included C files are material inputs even though setup.py names only lib.c. The corresponding core headers under lib/include and lib/src, plus Python C API headers and compiler/sysroot headers actually opened, must be captured.
- Python package input includes tree_sitter/__init__.py, tree_sitter/__init__.pyi, tree_sitter/py.typed if present in the exact source snapshot, and setup/build metadata. The package uses include_package_data=False; do not assume arbitrary repository files are wheel members.
- Record exact core preprocessor branch selection. Reviewed setup flags do not define TREE_SITTER_FEATURE_WASM or TREE_SITTER_WASM_STDLIB; WASM-only branches in wasm_store.c and lib.c are therefore not part of the default selected compile path. Verify this from actual compiler command lines and preprocessor dependency output, not merely by reading setup.py.

**JavaScript grammar 0.25.0**
- Direct extension sources: bindings/python/tree_sitter_javascript/binding.c, committed src/parser.c, and src/scanner.c when present. Setup conditionally adds scanner.c based on filesystem presence; the material lock must record that predicate and exact file presence/hash.
- The src/tree_sitter/*.h headers are added to the source file list and src is an include directory. Capture every header actually read by the compiler.
- Custom Build.run copies root queries/ into the wheel package when that directory exists. The six committed .scm query files are therefore packaged runtime data, not optional documentation. Also include Python package __init__.py, __init__.pyi, py.typed, setup.py, pyproject.toml, README/license metadata and all package-data selection rules in the lock.
- Under the no-regeneration path, grammar.js, tree-sitter.json and the CLI generator are not executed by the wheel build; they remain part of the immutable upstream source identity and source/license inventory. Rust/Cargo, Node/npm and the Tree-sitter CLI are not direct build dependencies unless a selected command actually invokes them. Do not add them to the direct compiler closure merely because upstream's separate publish workflow runs code generation.

**Compiler-observed closure and environment**
- For each build, preserve compiler dependency files or equivalent preprocessor traces for every C translation unit. They must include all source/header files actually read, including nested textual #include files, and distinguish repository files from Python headers, libc/sysroot headers and toolchain-provided headers. Hash all repository-resident inputs against the locked trees.
- Record exact compiler, compiler driver, preprocessor, assembler, linker, archiver, Python executable/configuration, Python include tree, SOABI, libc/sysroot, architecture, target triple and linker search paths. Setup scripts branch on platform.system(), platform.machine(), Py_GIL_DISABLED, sysconfig and scanner.c presence; capture those values and resulting command lines.
- python -m build --wheel --no-isolation uses the build frontend and its transitive runtime dependencies (including pyproject_hooks and packaging), plus the project's PEP 517 backend. Grammar explicitly requires wheel; both projects require setuptools. Pin the full resolved dependency closure, not only top-level requirements. pip is not a direct build input if no pip command runs inside the builder; if used to provision the immutable image/wheelhouse, record it as an image-provisioning tool outside build-step execution. auditwheel/patchelf become transformation inputs only if wheel repair is actually performed. SBOM and attestation tools run in separate post-build jobs and are evidence-generation dependencies, not wheel compile inputs, unless they mutate the wheel.
- A compiler dependency manifest is the final authority for actual header inclusion; this source-only review has not run a compiler or generated such a manifest.

### Reproducibility environment

Normalize and record `SOURCE_DATE_EPOCH` (derived deterministically from the locked source set), `TZ=UTC`, `LC_ALL=C.UTF-8`, `LANG=C.UTF-8`, umask, path-prefix remapping, archive ordering, file modes, timestamps, `PYTHONHASHSEED`, compiler/linker paths and parallelism. Record all variables, including unset variables that can affect builds. Do not silently rewrite wheel contents or timestamps after building to make hashes match.

**Acceptance:** the two independently produced wheel files must be byte-identical SHA-256 for each package. Compare source bundle digests, toolchain image digest, logs, wheel filenames/tags, full wheel member lists and member hashes. Any mismatch blocks the build; diagnose and document it before a new controlled attempt. No “normalization exception” is allowed without a separate documented review and a clear statement that byte-for-byte reproducibility was not achieved.

## 6. Artifact, ABI, RECORD and SBOM verification

For each wheel:
- Verify filename tags, `WHEEL`, `METADATA`, `Requires-Python`, dependency metadata and extension module names against the locked target.
- Validate ZIP archive and wheel layout: one normalized distribution/version .dist-info directory; required METADATA, WHEEL and RECORD; filename tags consistent with expanded WHEEL Tag entries; Root-Is-Purelib=false for these native-extension wheels. Parse RECORD as CSV, require one self-row for RECORD with empty hash and size, and require every other regular archive file to have a path-matching row, byte-accurate size, and URL-safe-base64/no-padding digest using SHA-256 or stronger (MD5/SHA-1 forbidden). Reject missing, duplicate, malformed, mismatched, unlisted or unexpected regular-file members. ZIP directory entries are not ordinary file payloads and need not have RECORD rows. Treat duplicate ZIP member names, path traversal/absolute paths, backslash ambiguity and symlink entries as additional hardened-policy rejection criteria, clearly distinguished from explicit wheel-format MUSTs. RECORD.jws and RECORD.p7s are deprecated by PEP 815 (January 2026): builders/tools must not add them; if encountered in a legacy wheel, they are narrowly defined RECORD exceptions, are not listed in RECORD, and must not be treated as current signing evidence. Verify the wheel against the current wheel specification rather than treating RECORD as a self-hashing manifest.
- Verify license/notice files and source-to-binary mapping; compare all compiled inputs to the source lock and compiler log.
- Verify native dynamic dependencies, exported symbols, platform tags and ABI. The grammar's parser ABI 15 is compatible by declared runtime range (13–15), but runtime capsule interoperability and the exact extension pair still require isolated tests.
- Generate SPDX/CycloneDX SBOM with source commit/tree, submodule commit/tree, grammar commit/tree, generated parser/scanner files, builder image digest, Python ABI, compiler/linker and every build-time dependency. Include hashes and license expressions; fail on unknown or unreviewed license entries.
- Run static wheel inspection before execution. Then, only after separate authorization, test the exact wheel pair in a disposable no-network environment: import/API compatibility, parser construction, regex node spans, UTF-8 byte-to-codepoint conversion, Unicode and CRLF offsets, malformed syntax/error/missing-node fail-closed behavior, time/size limits, and existing validator regression suite. Do not expand the corpus in this specification task.
- Prove the package performs no runtime network access and no cache mutation when run with networking disabled and read-only filesystem. This is a future test, not a current claim.

## 7. in-toto / SLSA provenance and independent verification

Produce an in-toto Statement v1 with a SLSA Provenance v1 predicate. This is a predicate-format requirement, **not a claim of any SLSA Build level**. The currently approved SLSA v1.2 Build track defines L1, L2 and L3; do not import the older SLSA 1–4 numbering. The statement must bind:
- `subject`: each exact output wheel filename and SHA-256. Treat the source bundle and builder image as `resolvedDependencies`; treat the SBOM, logs and verification reports as digest-bearing `byproducts` unless one is itself an independently released build output.
- `predicate.buildDefinition.buildType`: a stable, versioned identifier for the repository-owned build procedure.
- `externalParameters`: exact source lock, target platform/ABI, requested package versions, build flags and declared build inputs.
- `internalParameters`: actual resolved tool versions, compiler/linker command lines, environment, build command and policy settings.
- `resolvedDependencies`: both source commits and root trees, core submodule commit/tree, grammar tag object/commit/tree, source bundle SHA-256, OCI builder image digest, Python/toolchain/build-tool dependencies and immutable workflow/action commit SHAs.
- `runDetails.builder.id`: stable identity for the trusted build platform (the transitive closure of entities trusted to execute the build and record provenance), not merely the workflow filename or run URL. Record builder version and relevant builder dependencies where supported. Put the repository workflow/configuration identity and immutable workflow commit in the build-type specification, actual external parameters and/or resolved dependencies as appropriate; record `metadata.invocationId`, `startedOn` and `finishedOn`. There is no `metadata.completeness` field in SLSA Provenance v1: completeness is an assurance requirement of the chosen Build level, not a timestamp/metadata property.
- Byproducts: full build logs, license inventory, SBOM, wheel inspection report, `RECORD` verification and dual-build comparison report, each hashed and linked.

Sign the DSSE/in-toto statement using a supported keyless OIDC identity or an independently managed signing key. The build container must never receive signing credentials. A separate attestor job should verify the two outputs and reports before signing. Keep the signed bundle and transparency evidence with the artifacts.

Independent verification must be performed by a separate verifier (not the builder process) using a separately pinned verifier/tool image and trusted roots:
1. Verify DSSE signature and certificate chain against the trusted Sigstore root.
2. Verify OIDC issuer, certificate identity/SAN, repository, workflow path, immutable workflow ref/SHA and event/ref constraints.
3. Verify Rekor transparency entry inclusion proof, integrated time and signed entry bundle; do not rely only on a UI “verified” badge.
4. Verify the SLSA predicate type/version and every required field; reject unknown buildType or missing resolvedDependencies.
5. Recompute subject SHA-256 and compare to the wheel, SBOM and dual-build report.
6. Verify source and submodule signatures independently, with explicit handling for the unsigned core submodule commit.
7. Preserve verifier version/hash, trust-root bundle version/hash, Rekor entry/bundle, certificate identity, verification output and timestamp.



The proposed container `--network=none` setting is a build-process network restriction, not proof of SLSA platform isolation. SLSA Build L2 requires authentic provenance generated by a hosted build platform; L3 additionally requires provenance unforgeable by tenant-controlled build steps and platform-enforced isolation/ephemeral environments. A separate workflow job that runs signing commands is not automatically a trusted control plane. The builder identity must describe the platform trust boundary, including any runner, orchestration, cache and attestation services that can influence the build or provenance. The two proposed GitHub-hosted runs demonstrate separate executions only; they are not independent trust domains or independent platforms. No SLSA level is claimable until the selected platform's provenance-generation and isolation controls are evidenced and assessed.

If transparency services or proof bundles cannot be independently retrieved, mark verification **INCOMPLETE / BLOCKED**. A PyPI Publish attestation, signed source tag, GitHub workflow success or wheel hash alone is not SLSA Build Provenance. Do not claim a SLSA assurance level unless the actual builder platform satisfies the corresponding SLSA requirements and is independently assessed.

### 7.1 Normative SLSA Build v1.2 distinctions and provenance mapping

The approved SLSA v1.2 Build requirements are L1, L2 and L3 (plus L0 as no guarantees); do not apply the older SLSA 1–4 numbering or newer draft requirements.

- **L1:** the build platform automatically generates provenance with a cryptographic output digest and build description. Provenance may be unsigned and incomplete; there is no authenticity or isolation guarantee.
- **L2:** includes L1, uses a hosted build platform, and consumers can validate authentic provenance. Provenance must be generated from platform data in the platform control plane with controls against tenant tampering. Fields not required at L2 (including resolvedDependencies in the cited requirements) may be tenant-generated; dependency completeness is best-effort. A hosted GitHub Actions runner by itself does not prove that the workflow uses a qualifying platform-generated/signed attestation.
- **L3:** includes L2 and requires provenance strongly resistant to tenant forgery: signing secrets are inaccessible to user build steps and every field is generated or verified by the trusted platform control plane, subject to the specification's explicit subject-digest exception. External parameters must be fully enumerated; resolved-dependency completeness remains best-effort. It also requires platform-enforced isolation between builds, including protection against concurrent-run influence, persistence into later runs, cross-run cache poisoning, exposure of platform secrets, and remote services that are not captured as externalParameters.
- SLSA v1.2 explicitly says L3 isolation is **not the same as hermetic/no-network execution**. --network=none is a useful additional build policy but does not establish hosted isolation, control-plane provenance, secret separation, cache integrity or cross-run isolation. Conversely, SLSA L3 isolation does not itself ban all network access; remote interaction must be controlled/captured as the specification requires.
- The current internal gate deliberately requires more than minimum SLSA L2 field requirements: a complete reviewed source/toolchain lock, explicit resolved dependencies, independently verified signatures/transparency and dual-build evidence. Label these as **AEL internal acceptance criteria**, not normative SLSA requirements. Do not state that SLSA L2 universally requires complete resolvedDependencies.

For the SLSA Provenance v1 predicate, put evidence in its actual schema locations:
- subject: the wheel artifact(s), each identified by digest. Add an SBOM as another subject only if it is intentionally released as a separate output.
- buildDefinition.resolvedDependencies: source repository revisions/tree identities, exact submodule gitlink, immutable source/material bundle digest, builder image and actual build dependencies. The full source snapshot is an input identity; the narrower compiler-observed file closure is separately recorded in the materials manifest.
- buildDefinition.externalParameters: caller-controlled, build-affecting request values; enumerate all for L3. Keep actual platform-derived values in appropriate platform/internal evidence rather than mislabeling them as caller inputs.
- runDetails.builder and runDetails.metadata: trusted platform identity and invocation/timing information.
- runDetails.byproducts: digest-bearing logs, external SBOM, RECORD report, license inventory and dual-build comparison. These are not implicitly wheel subjects.
- If an SBOM is embedded under .dist-info/sboms/ per PEP 770, it becomes a wheel member: include it in RECORD before final wheel hashing and reproducibility comparison. Do not inject or rewrite it after the wheel's final digest. The external-byproduct option keeps the wheel stable but must be explicitly chosen.

## 8. Current blockers and decision gates

| Gate | Current state |
|---|---|
| PyPI provenance for pinned wheels | Absent on both releases |
| Python binding source tag/commit | GitHub signature verified |
| Grammar v0.25.0 tag/commit | GitHub signature verified |
| Embedded core submodule | Exact gitlink known; commit unsigned; v0.27.2 vs binding v0.27.0 version distinction requires explicit disposition |
| Grammar/runtime ABI number | Source declares grammar ABI 15; runtime supports 13–15; runtime test not performed here |
| Source archive SHA-256 | Not generated |
| Complete source/toolchain license inventory | Incomplete; compile-input closure and packaged query data mapped at source level, compiler-observed closure not generated |
| Build backend versions | Unpinned upstream ranges |
| Parser generator in upstream PyPI workflow | Mutable `latest` release via setup-action; parser regenerated; not pinned |
| CPython ABI/tag matrix | Binding is CPython-minor ABI; grammar uses cp310-abi3 path for GIL-enabled CPython; custom/free-threaded tags not validated |
| Compiler/linker/Python patch/build image | Not selected or locked |
| Immutable internal workflow/action pins | Not implemented |
| Network isolation | Design only; no builder run |
| Reproducible dual build | Not run |
| Wheel RECORD/SBOM verification | Not run; legacy RECORD.jws/p7s handling and PEP 770 SBOM placement clarified in Session 136 |
| in-toto/SLSA predicate/signature | Not generated |
| Independent signature/Rekor verification | Not run |

**Decision:** keep the exact pair isolated and its PyPI artifacts untrusted for production. This specification is not approval to build, install, test, integrate or adopt. Any future execution requires a separate explicit task and all blockers above to be resolved. Do not incur charges; if free quota or no-charge resources are unavailable, stop and record BLOCKED.

## 9. Sources inspected (source/text only)

- Python binding tag: https://github.com/tree-sitter/py-tree-sitter/tree/79cb0b8e43cf12a9cdbd6613956176d1695020a2
- Python binding setup: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/setup.py
- Python binding workflow: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/.github/workflows/pypi.yml
- Python binding submodule lock: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/.gitmodules
- Embedded runtime source: https://github.com/tree-sitter/tree-sitter/tree/3fb7be49145acfb07e33b61ed5689e2b6771b2e9
- JavaScript grammar tag: https://github.com/tree-sitter/tree-sitter-javascript/tree/44c892e0be055ac465d5eeddae6d3e194424e7de
- JavaScript grammar setup: https://github.com/tree-sitter/tree-sitter-javascript/blob/44c892e0be055ac465d5eeddae6d3e194424e7de/bindings/python/setup.py
- JavaScript grammar workflow: https://github.com/tree-sitter/tree-sitter-javascript/blob/44c892e0be055ac465d5eeddae6d3e194424e7de/.github/workflows/publish.yml
- PyPI reusable workflow: https://github.com/tree-sitter/workflows/blob/dca539e07998ac429e185349d3dd194d2c7418d3/.github/workflows/package-pypi.yml
- GitHub release reusable workflow: https://github.com/tree-sitter/workflows/blob/dca539e07998ac429e185349d3dd194d2c7418d3/.github/workflows/release.yml
- Tree-sitter CLI setup action: https://github.com/tree-sitter/setup-action/blob/faab9a23fa6195da0f1cf868219cc1e89f238d3d/cli/action.yml
- SLSA Build requirements v1.2: https://slsa.dev/spec/v1.2/build-requirements
- SLSA Provenance v1.2: https://slsa.dev/spec/v1.2/build-provenance
- in-toto Statement v1: https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md
- PEP 440 compatible release clauses: https://peps.python.org/pep-0440/
- Reusable workflow inspected at review-time commit: https://github.com/tree-sitter/workflows/tree/dca539e07998ac429e185349d3dd194d2c7418d3
- Current wheel format specification (RECORD, PEP 639 licenses, PEP 770 SBOM placement and PEP 815 legacy signature deprecation): https://packaging.python.org/en/latest/specifications/binary-distribution-format/
- SLSA v1.2 normative Build requirements (L1/L2/L3, authenticity, unforgeability and isolation): https://slsa.dev/spec/v1.2/build-requirements
- SLSA v1.2 Build Track overview: https://slsa.dev/spec/v1.2/build-track-basics

All source review in this session was textual GitHub inspection. No source archives, wheels, executables or packages were downloaded; no build or test was run.
