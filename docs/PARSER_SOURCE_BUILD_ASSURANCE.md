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

The pinned trees contain three distinct MIT notices: py-tree-sitter root `LICENSE`, Tree-sitter core root/`lib/LICENSE`, and JavaScript grammar root `LICENSE`. Do not treat the binding's MIT notice as a substitute for the embedded core's own copyright/license notice. The exact source-distribution manifest matters: py-tree-sitter `MANIFEST.in` includes `tree_sitter/binding/types.h`, grafts `tree_sitter/core/lib/src` and `tree_sitter/core/lib/include/tree_sitter`, and prunes `tree_sitter/core/lib/src/wasm`. At the pinned core tree, the WASM standard-library directory is `lib/src/wasm-stdlib`, not `lib/src/wasm`; therefore that prune pattern does not exclude it from the graft. The core `lib/src/unicode/LICENSE` and `lib/src/wasm-stdlib/libc/LICENSE` are source-tree files within the graft. Conversely, the core root `LICENSE` and `lib/LICENSE` are outside those explicit grafts and are not explicitly added by this manifest; do not assume the sdist contains them without inspecting its final file list.

The core `lib/src/unicode.h` includes ICU-derived `unicode/utf8.h` and `unicode/utf16.h`, which include `umachine.h` and its `ptypes.h`/rename support; `unicode.h` also includes the portable endian header. Those header paths are in the extension's source/header closure and their associated ICU/Unicode notice is relevant. The Unicode LICENSE text also reproduces notices for Chinese/Japanese, Lao and Burmese word-break data, TZ database and Google/V8 double-conversion. The pinned `lib/src` tree inspection did not identify those named dictionary/time-zone payload files; the notice text alone is not evidence that those datasets are bundled or compiled. Do not describe them as included runtime data without file-level evidence.

The musl license file covers the `wasm-stdlib/libc` source subtree and lists compatible third-party components/terms including TRE/BSD, Android/Bionic/BSD and Arm contributions. That subtree is present under the source-manifest graft, so it is a source-distribution notice candidate. The binding setup flags do not define `TREE_SITTER_WASM_STDLIB`; the amalgamation includes `wasm-stdlib/libc.c` only under that macro. The core `wasm_store.c` itself is textually included by `lib.c`, but WASM-specific branches are conditional. This is a source-level conclusion only; compiler/preprocessor output remains unavailable. Distinguish source-sdist inclusion, active compile inputs and final wheel license files.

Neither package currently establishes modern PEP 639 metadata from its pinned source: the binding has a legacy MIT classifier but no `project.license` SPDX expression; the grammar uses the legacy `license.text = "MIT"` table and no explicit `project.license-files`. The declared setuptools floors are `>=43` and `>=62.4.0`; setuptools documents PEP 639 SPDX license-expression and `project.license-files` support from 77.0.0. Because the selected setuptools version is unpinned, neither PEP 639 output nor exact wheel license-file inclusion can be asserted. Current setuptools defaults can collect common root-level license filenames, but nested third-party notices and the missing core MIT notice need explicit file-list policy and final wheel inspection. No wheel was built, so actual `License-Expression`, `License-File`, and `.dist-info/licenses/` contents remain unobserved.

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
- Direct extension sources from pinned setup.py: `tree_sitter/core/lib/src/lib.c` and 12 binding C files (`language.c`, `lookahead_iterator.c`, `node.c`, `parser.c`, `point.c`, `query.c`, `query_cursor.c`, `query_predicates.c`, `range.c`, `tree.c`, `tree_cursor.c`, `module.c`). The core `lib.c` textually includes 13 core implementation files: `alloc.c`, `get_changed_ranges.c`, `language.c`, `lexer.c`, `node.c`, `parser.c`, `point.c`, `query.c`, `stack.c`, `subtree.c`, `tree_cursor.c`, `tree.c`, `wasm_store.c`. All are source inputs; compiler-observed inclusion remains unverified.
- The visible core header closure includes public `lib/include/tree_sitter/api.h`; internal headers referenced across those translation units (alloc/array/atomic/error_costs/get_changed_ranges/host/language/length/lexer/parser/point/reduce_action/reusable_node/stack/subtree/tree/tree_cursor/ts_assert/wasm_store); `unicode.h` and its ICU-derived `unicode/utf8.h`, `utf16.h`, `umachine.h`, `ptypes.h`, `urename.h`, `utf.h`; and `portable/endian.h`. This is a source-inspected candidate closure, not a compiler dependency manifest; platform system headers, conditional includes and exact transitive closure remain TBD.
- Python wheel package selection is explicit: `packages=["tree_sitter"]`, `include_package_data=False`, and `package_data={"tree_sitter": ["py.typed", "*.pyi"]}`. The expected package payload is `tree_sitter/__init__.py`, `__init__.pyi`, `py.typed`, and the compiled `tree_sitter._binding` extension, plus generated `.dist-info` metadata. Binding C files and embedded core C/header sources are build materials, not intended wheel members. Root/nested license-file inclusion is not settled by this setup declaration and must be inspected in an actual wheel.
- The binding `MANIFEST.in` adds `tree_sitter/binding/types.h`, grafts all of `tree_sitter/core/lib/src` and `tree_sitter/core/lib/include/tree_sitter`, and prunes only a directory named `tree_sitter/core/lib/src/wasm`. At the pinned core tree, `wasm-stdlib` is a different path and is not excluded by that prune. The source sdist therefore has a broader material/notice inventory than the default extension's active compile closure. The core root `LICENSE` and `lib/LICENSE` are not explicitly included by these manifest rules; verify the final sdist rather than assuming.
- Record exact core preprocessor branch selection. Reviewed setup flags do not define `TREE_SITTER_FEATURE_WASM` or `TREE_SITTER_WASM_STDLIB`; `lib.c` conditionally includes `wasm-stdlib/libc.c` and `stdio.c` only under the latter macro. `wasm_store.c` is nevertheless textually included. Verify actual compiler command lines and preprocessor dependency output before claiming the selected object-level closure.

**JavaScript grammar 0.25.0**
- Direct extension sources: `bindings/python/tree_sitter_javascript/binding.c`, committed `src/parser.c`, and `src/scanner.c` when present. The pinned tree contains scanner.c; setup conditionally adds it based on filesystem presence. `src/tree_sitter/*.h` are added to the sdist file list and `src` is an include directory; capture every header actually read by the compiler.
- The Python package discovered by `find_packages("bindings/python")` is `tree_sitter_javascript`. Its wheel package payload is expected to include `__init__.py`, `__init__.pyi`, `py.typed` and the built `_binding` extension. Root `queries/` contains six committed `.scm` files and no `__init__.py`, so it is not a regular package discovered by `find_packages`; the `package_data` key for `tree_sitter_javascript.queries` is not by itself proof of inclusion. The custom `Build.run` explicitly copies the root queries directory into `build_lib/tree_sitter_javascript/queries` before running the standard build, which is the source-visible wheel inclusion path. `EggInfo.find_sources` separately includes `queries/*.scm` and `src/tree_sitter/*.h` in the source file list. Confirm all six query paths in the actual wheel before acceptance.
- The grammar source sdist also includes the parser/scanner sources, headers, setup/build metadata and root license/README as selected by its source manifest/backend; these are not wheel runtime files. `src/grammar.json` and `src/node-types.json` are present in the source tree but are not named by the custom wheel-copy path. Include all source-tree identities in provenance even when not wheel members.
- Under the no-regeneration path, `grammar.js`, `tree-sitter.json` and the CLI generator are not executed by the wheel build; they remain part of immutable upstream source identity. Rust/Cargo, Node/npm and Tree-sitter CLI are not direct build dependencies unless a selected command invokes them.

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

Produce an in-toto Statement v1 with a SLSA Provenance v1 predicate. This is a format requirement, **not a claim of any SLSA Build level**. Use the exact envelope identifiers `_type="https://in-toto.io/Statement/v1"` and `predicateType="https://slsa.dev/provenance/v1"`. The statement's top-level `subject` identifies each intended output artifact by name and cryptographic digest (normally the wheel; a detached SBOM is also a subject if it is deliberately emitted as a build output). The predicate must contain `buildDefinition` and `runDetails`; `buildDefinition` must contain `buildType` and `externalParameters`; `runDetails` must contain `builder`, whose `id` identifies the trusted build platform. The approved SLSA v1.2 Build track defines L1, L2 and L3; do not import the older SLSA 1–4 numbering.
- `buildDefinition.buildType`: a stable versioned TypeURI for the repository-owned build procedure. Its resolvable specification should describe the process, schema for external/internal parameters, invocation procedure and a complete example.
- `buildDefinition.externalParameters`: only the actual top-level values supplied by an external caller/tenant that affect the build (for example repository URI/ref, requested package versions, target choice and caller-supplied build options). These values are untrusted and must be verified downstream. Do not put derived digests/tool versions here merely because they are important; record resolved source commits and dependency digests in `resolvedDependencies`. Include every external influence for L3.
- `buildDefinition.internalParameters`: optional platform-controlled top-level parameters. Actual platform-derived values belong here only when they are genuinely controlled by the builder platform; this is not a catch-all for every observed environment variable or command line. Fixed behavior can be implicit in `buildType`; useful resolved configuration/logs can be recorded as byproducts.
- `buildDefinition.resolvedDependencies`: unordered resources actually fetched during build initialization/execution, such as both source commits/root trees, core submodule gitlink/commit/tree, builder image, Python/compiler/toolchain/build dependencies, and immutable workflow/action commits when fetched as build materials. Include a source/material bundle digest only if the builder actually consumes a separately materialized bundle; do not invent a digest for a bundle that was never created or fetched. For a repository URI/ref parameter, record the resolved commit digest here. The field is optional in the predicate schema and its completeness is best-effort even at L3; AEL may impose a stricter complete material lock as an internal acceptance criterion, but must not label that as a normative SLSA requirement.
- `runDetails.builder.id`: stable TypeURI for the transitive closure of trusted platform entities, not merely a workflow filename or run URL. Populate `builder.version` and `builder.builderDependencies` where meaningful; builderDependencies are orchestrator dependencies outside the workload that do not affect the build but may affect provenance/security. Record `metadata.invocationId`, `startedOn` and `finishedOn` when available (the metadata object itself has no fields required by SLSA Build L1). Workflow/configuration identity belongs in the build-type specification and relevant parameter/dependency evidence. There is no `metadata.completeness` field.
- `runDetails.byproducts`: digest-bearing references to useful auxiliary artifacts generated during this same build invocation, such as logs, an external SBOM, license inventory, RECORD report, wheel-inspection report or reproducibility comparison. Do not attach an artifact created by a separate later process as if it were this build's byproduct; give that process its own attestation or a separately linked evidence record. SLSA says byproducts should be useful later and not an indiscriminate dump of reproducible intermediates. The wheel is a subject. A detached SBOM is also a subject if it is an intended output artifact of this build; if it is auxiliary evidence generated during the invocation, it is a byproduct. If embedded under `.dist-info/sboms/` per PEP 770, it is a wheel member included in RECORD before final wheel hashing.

Sign the DSSE/in-toto statement using a supported keyless OIDC identity or an independently managed signing key. The build container must never receive signing credentials. A separate attestor job should verify the two outputs and reports before signing. Keep the signed bundle and transparency evidence with the artifacts.

Independent verification must be performed by a separate verifier (not the builder process) using a separately pinned verifier/tool image and trusted roots:
1. Verify DSSE signature and certificate chain against the trusted Sigstore root.
2. Verify OIDC issuer, certificate identity/SAN, repository, workflow path, immutable workflow ref/SHA and event/ref constraints.
3. Verify Rekor transparency entry inclusion proof, integrated time and signed entry bundle; do not rely only on a UI “verified” badge.
4. Verify the in-toto Statement envelope, exact SLSA predicateType, required schema fields and the approved buildType/parameter schema; apply the AEL internal resolved-dependency completeness policy separately from normative SLSA field requirements.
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

## 8.1 Session 137 — exact source-tree, wheel inclusion, licensing and predicate audit

This source-only addendum supersedes any broader implication above that a license notice proves every named data set is shipped, that a `package_data` declaration alone proves wheel inclusion, or that source-lock contents belong in `externalParameters`.

### Source and license mapping

- py-tree-sitter v0.27.0 `setup.py` names 12 binding C files and core `lib.c`; that amalgamation includes the 13 core C files listed in §5.1. The source-inspected core header paths include `api.h`, internal core headers, the ICU-derived Unicode headers and portable endian support. The compiler-observed closure remains **NOT AVAILABLE** because no compiler/preprocessor run is permitted.
- The pinned core's `lib/src/unicode/LICENSE` is in the py-tree-sitter sdist's `graft tree_sitter/core/lib/src`. It applies to ICU-derived Unicode helper headers in the compile closure. Its bundled text includes third-party notices for dictionary/time-zone/Google-related materials, but the corresponding dictionary/time-zone data payloads were not located in this pinned core `lib/src` tree; record these as notice text, not verified shipped data.
- The core's `lib/src/wasm-stdlib/libc/LICENSE` and WASM stdlib source are also under that graft because the manifest's prune path is `lib/src/wasm`, not `lib/src/wasm-stdlib`. The default binding flags do not define `TREE_SITTER_WASM_STDLIB`, so this subtree is not an active default compile input by source inspection. This is still source-sdist material and must remain in the source license inventory.
- The core's root `LICENSE` and `lib/LICENSE` are not explicitly covered by the binding's current MANIFEST.in graft/include directives. The future material bundle must explicitly add the core MIT notice and verify both sdist and wheel license paths. The Unicode and WASM notices do not replace that core MIT notice.
- Setuptools PEP 639 support starts at 77.0.0. The binding asks for `setuptools>=43` and has only a legacy MIT classifier; the grammar asks for `setuptools>=62.4.0` and uses legacy `license.text = "MIT"`. Neither source pins a version or explicitly declares modern `project.license` SPDX expression / `project.license-files`. No claim about `License-Expression`, `License-File` or `.dist-info/licenses` can be made without selecting the backend version and inspecting a built wheel. A future lock must include the relevant license texts explicitly and verify final metadata/files.

### Exact source-visible wheel package inventory (not a built-wheel observation)

| Distribution | Expected wheel payload from pinned setup code | Source-only limitation |
|---|---|---|
| `tree-sitter` binding | `tree_sitter/__init__.py`, `__init__.pyi`, `py.typed`, compiled `tree_sitter._binding`, plus `.dist-info` | `include_package_data=False`; C sources/core source are build materials, not intended wheel members. License-file output depends on selected setuptools and explicit configuration. |
| `tree-sitter-javascript` grammar | `tree_sitter_javascript/__init__.py`, `__init__.pyi`, `py.typed`, compiled `_binding`, and six root `queries/*.scm` files copied by custom `Build.run` | `queries/` has no `__init__.py` and is not found as a regular package; the custom build copy is the source-visible inclusion path. `package_data` mapping alone is not proof. Actual wheel member list is unobserved. |

Grammar `EggInfo.find_sources` explicitly adds the six query files and `src/tree_sitter/*.h` to the source file list. The grammar wheel build uses committed parser/scanner C sources and does not package those source files or headers as runtime files. `grammar.json` and `node-types.json` are source-tree materials, not identified wheel members by the custom copy path. Verify the actual wheel archive before any acceptance decision.

### Provenance schema reconciliation

- Generic in-toto Statement v1 requires `_type`, `subject` and `predicateType`; each subject ResourceDescriptor MUST carry a digest. The generic Statement specification marks `predicate` optional. That does **not** make it optional for this use: SLSA Build L1 requires the Provenance predicate's `buildDefinition` and `runDetails`; within them it requires `buildType`, `externalParameters`, `builder` and `builder.id`. Keep framework-level optionality separate from SLSA Build-level requirements. At SLSA predicate schema level, `internalParameters`, `resolvedDependencies`, `builder.version`, `builder.builderDependencies`, `metadata` and `byproducts` are optional; metadata timestamps/invocation ID are useful but not required by Build L1.
- SLSA Provenance v1 treats external parameters as actual externally controlled top-level build inputs; dependency digests belong in `resolvedDependencies`. `internalParameters` are platform-controlled inputs, not a general dump of environment/commands. The buildType specification defines how parameters are interpreted. The `builder.id` is the trusted platform boundary; it is not the workflow/run identity.
- SLSA Provenance v1 describes `resolvedDependencies` as an unordered set of artifacts fetched during build execution. Completeness is best effort even at L3. AEL's full locked material manifest is a stricter internal policy and must be labeled as such. `byproducts` should reference useful evidence, not indiscriminately every intermediate file.

### Go/no-go matrix

| Gate | Session 137 result | Decision |
|---|---|---|
| Pinned commit/tree identity and direct setup declarations | Re-read from exact GitHub commits/trees | **GO — source inspection only** |
| Core amalgamation and candidate header closure | 13 textual C includes and source-visible headers mapped; compiler dependency output absent | **HOLD — compiler closure unverified** |
| File-to-license mapping | Core MIT notice omitted by current explicit manifest rules; Unicode and WASM notice paths identified; payload applicability partly bounded | **NO-GO — license inventory/inclusion remediation required** |
| Binding wheel package selection | Explicit package/data declarations inspected; no archive produced | **HOLD — actual wheel members/metadata unverified** |
| Grammar wheel query inventory | Six queries copied by custom Build.run; namespace/package-data ambiguity identified | **HOLD — actual wheel members unverified** |
| PEP 639 license metadata | Backend floors predate guaranteed support; license declarations are legacy/incomplete | **NO-GO — backend lock and metadata/license policy required** |
| SLSA Provenance v1 schema mapping | Envelope, required fields, optional fields and parameter/dependency/byproduct semantics reconciled | **GO — documentation mapping only; no predicate emitted** |
| Build, reproducibility, SBOM, attestation, independent verification | Not run; all execution constraints preserved | **NO-GO — not executed/not approved** |

**Overall:** GO for this bounded source/documentation review; **NO-GO** for source build, wheel acceptance, installation, adoption or production use. The status remains **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED**; no SLSA level is claimed.

## 8.2 Session 138 — independent peer review of license remediation, setuptools package selection and SLSA schema

This addendum corrects and narrows the Session 137 statements using the exact pinned source manifests plus the official PyPA specifications and the source code of setuptools v84.2.1. It remains a no-build review.

### 8.2.1 Core license-file inventory and no-build remediation

A complete recursive tree read of core commit `3fb7be49145acfb07e33b61ed5689e2b6771b2e9` was not truncated. It contains 11 paths matching license/notice names. Of these, only `lib/src/unicode/LICENSE` and `lib/src/wasm-stdlib/libc/LICENSE` fall under the two core subtrees grafted by py-tree-sitter's current `MANIFEST.in`. The following core notices are not explicitly included by the current grafts:

- `tree_sitter/core/LICENSE` — blob `971b81f9a86c0c91827e225aeac9159a13bfd3c1`.
- `tree_sitter/core/lib/LICENSE` — the same blob SHA and text as the core root LICENSE, but a distinct upstream path.
- The other seven `crates/*/LICENSE` files are outside the source-manifest grafts and their crate source trees are not included by this binding manifest; do not imply that those crates are bundled.

The two included nested notices have exact blobs: Unicode `lib/src/unicode/LICENSE` = `2e01e368768a4b992e22f98c05ead747134492a6`; musl/WASM `lib/src/wasm-stdlib/libc/LICENSE` = `c1628e9ac84f927fe791124ec172fb61c760bb9b`. The py-tree-sitter root MIT license and grammar root MIT license are separate package notices. The Unicode notice contains Unicode Inc. terms and multiple historical/third-party notices; the musl notice describes musl's MIT terms and compatible third-party code including BSD-licensed components. Do not reduce these to one MIT label without a file-to-license applicability review.

**Concrete no-build remediation proposal (not applied):**

1. Append the two explicit core notice inclusions after the existing prune rule in the binding's `MANIFEST.in`, so they re-enter the pruned core subtree as individual files:
   ```text
   include tree_sitter/core/LICENSE
   include tree_sitter/core/lib/LICENSE
   ```
2. Once the pinned source tree and all selected license files are present in the build source tree, add explicit PEP 639 `project.license-files` patterns to the binding's `pyproject.toml`:
   ```toml
   license-files = [
     "LICENSE",
     "tree_sitter/core/LICENSE",
     "tree_sitter/core/lib/LICENSE",
     "tree_sitter/core/lib/src/unicode/LICENSE",
     "tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE",
   ]
   ```
   The patterns are relative to the project root. PEP 639 requires matched files to appear in all distribution archives and each path to be represented by `License-File` metadata. This explicit list deliberately carries the musl notice in the wheel as a conservative notice, even though the WASM source subtree is not part of the default extension compile path. The sdist must retain the notice because its current graft retains that source subtree.
3. Raise the binding's build-backend compatibility floor to at least `setuptools>=77.0.0` before relying on PEP 639. This is a compatibility floor only; a future reproducible build still needs one exact backend version plus the complete hashed transitive build-tool lock. The grammar likewise needs a PEP 639-capable setuptools floor and should migrate `license.text = "MIT"` to the SPDX string form `license = "MIT"`, with `license-files = ["LICENSE"]` after the source/license policy is approved.
4. Do **not** yet set `project.license = "MIT"` for the binding. PEP 639 says the static expression is appropriate only when the license expression is the same for all distribution archives produced by the backend. The sdist includes a wider vendored source set (including WASM stdlib material) than the native wheel. The actual file-level licensing/redistribution map and whether the same SPDX expression describes both artifacts are unresolved. Keep the expression unset or dynamic until that mapping is complete; do not guess a composite SPDX expression.
5. When a valid SPDX expression is eventually added to the binding, remove its legacy `License :: OSI Approved :: MIT License` classifier. The current PyPA metadata specification deprecates license classifiers and allows tools to warn or error when a classifier is combined with the new `license` string field.

Setuptools v84.2.1 source inspection confirms that when no explicit license-file configuration is provided, its default patterns are `LICEN[CS]E*`, `COPYING*`, `NOTICE*` and `AUTHORS*`. These are root-level patterns, not recursive paths into `tree_sitter/core`; they therefore do not close the nested core notice gap. Its explicit pattern expansion supports nested glob paths. This is why relying on automatic discovery is insufficient here.

### 8.2.2 Grammar query inclusion — source-code proof and remaining archive gate

The grammar source at commit `44c892e0be055ac465d5eeddae6d3e194424e7de` contains six root `queries/*.scm` files:

| Query file | Git blob |
|---|---|
| `highlights-jsx.scm` | `0bdd886ad2e96d195ad7278070ba1394635072f0` |
| `highlights-params.scm` | `95ffc72485b5f20bd18c0bc2f48bfd467e53236b` |
| `highlights.scm` | `9312d68288070c3c2b90eb8275e8031661c95850` |
| `injections.scm` | `eb4c83635e7262ceab6ee41c6b8387e195f813bd` |
| `locals.scm` | `fa1a9677ffc424da506da3e1bb9cd9ab480c6c26` |
| `tags.scm` | `7a156e7ee4ca3cdaedd2ddb15b17d8f6be29317d` |

The setup source proves three separate mechanisms:

- `find_packages("bindings/python")` is the regular-package finder. The discovered package is `tree_sitter_javascript`; the root `queries/` directory has no `__init__.py` and is not a regular package. The source's `package_data["tree_sitter_javascript.queries"]` key therefore does not create a package and is not sufficient to select these files.
- Setuptools v84.2.1 `build_py` enumerates `self.packages`, then for each package reads only the generic package-data key and the exact `spec.get(package)` key. It does not iterate arbitrary package-data keys that are absent from `self.packages`. Its manifest-to-package mapping also associates files only when their paths are under a discovered package source directory. Thus a root-level `queries/` directory is not selected as package data by the `tree_sitter_javascript.queries` key or by the sdist manifest alone.
- The custom grammar `Build.run` calls `copy_tree("queries", build_lib/tree_sitter_javascript/queries)` before invoking the standard build command. Setuptools' build command then runs the ordinary build subcommands; `build_py` copies modules and selected package data but does not clean the whole build-lib directory. The custom copy is therefore the source-visible mechanism intended to place query files into the wheel's package tree. The grammar's `EggInfo.find_sources` separately adds `queries/*.scm` to the sdist manifest. This proves the intended source-to-build-lib path, **not** the final wheel archive membership.

The build directory must be fresh for any future archive verification. Setuptools documents that files previously copied into build directories can remain orphaned after inclusion rules change; a stale `build_lib` can therefore make an archive contain unexpected query files. Future wheel acceptance must inspect the exact ZIP member list and require precisely these six query files, in addition to the Python package and compiled extension. No build directory or wheel was created in this session.

The reviewed setuptools implementation is v84.2.1, tag object `0bd1a74f8056b50274167982b9f1357da150afbc`, commit `3895f9829fc0e51882981773a823a658eb1d1636`, commit tree `8ddd8dd8ae53ab06f94813db95c4c07c92bbd9cd`. Relevant source blobs: `setuptools/command/build_py.py` `3c7c2d1bd6ac84dfaf82a0906d34cb30f69b9dc3`; `setuptools/command/build.py` `54cbb8d2e7bf41de4e187613718879f2a4c3d8d3`; `setuptools/command/bdist_wheel.py` `298fc40dbdcbbde8d776a132766eaef8eb58b813`. This is an inspected current implementation, not the upstream project's pinned backend: the pinned build requirements remain open-ended.

### 8.2.3 SLSA/in-toto schema cross-check

- The generic in-toto Statement v1 requires `_type`, `subject` and `predicateType`; every subject descriptor must have a digest. The generic Statement marks `predicate` optional. SLSA Build L1 nevertheless requires its predicate to contain `buildDefinition` and `runDetails`, with required nested `buildType`, `externalParameters`, `builder` and `builder.id`. The Session 137 wording that grouped all of these as a generic envelope requirement was too broad; this distinction is now explicit.
- SLSA v1.2 schema fields `internalParameters`, `resolvedDependencies`, `builder.version`, `builder.builderDependencies`, `metadata` and `byproducts` are optional. The Build L1 required list is as above. At L3, `externalParameters` must enumerate all external influences; `resolvedDependencies` completeness remains best effort through L3. AEL's complete material lock remains a stricter internal acceptance rule.
- `builder.id` denotes the transitive closure of trusted platform entities; `builderDependencies` are orchestrator dependencies outside the workload that do not affect the build but may affect provenance generation/security. `metadata.completeness` does not exist; invocation/timestamp fields are optional metadata.
- `subject` should list outputs of the build invocation, not merely whatever is convenient to hash. A wheel is a subject; a detached SBOM is also a subject if it is an intended output. A support report generated during the same invocation is a byproduct. An artifact generated by a separate later process must not be mislabeled as this invocation's byproduct. An SBOM embedded under `.dist-info/sboms/` is a wheel member and is covered by the wheel's RECORD and final digest.

### 8.2.4 Updated decision matrix

| Gate | Session 138 evidence | Decision |
|---|---|---|
| Exact pinned upstream manifests, package setup and core license paths | GitHub source/tree inspection at exact commits; recursive core tree complete | **GO — source review only** |
| Core root/lib MIT notice inclusion | Both paths omitted by current MANIFEST.in grafts; explicit include + PEP 639 paths proposed, not applied | **NO-GO — notice remediation required** |
| PEP 639 license-file output | setuptools v84.2.1 defaults are root-level only; nested files need explicit paths; upstream backend floors are below 77 | **NO-GO — metadata/configuration remediation required** |
| Binding composite SPDX expression | Source sdist and wheel have different material scopes; file-to-license applicability incomplete | **HOLD — do not assert MIT-only expression** |
| Grammar wheel query selection semantics | Exact setup source plus setuptools v84.2.1 package discovery/build_py source establish custom copy path; package_data key alone does not | **GO — source-path proof only** |
| Actual grammar wheel query membership | No wheel built; clean build-lib and ZIP inspection not performed | **HOLD** |
| Compiler-observed header/conditional closure | No compiler/preprocessor run | **HOLD** |
| SLSA/in-toto schema mapping | Generic Statement optional predicate separated from SLSA Build L1 required predicate fields; output/byproduct distinction corrected | **GO — documentation mapping only** |
| Build/reproducibility/SBOM/attestation/independent verification/adoption | Not executed | **NO-GO** |

**Overall:** bounded source/documentation peer review GO. Core license inclusion and PEP 639 metadata remain NO-GO; actual wheel contents and compiler closure remain HOLD; all build/adoption activities remain NO-GO. Status stays **SPECIFICATION ONLY / NOT EXECUTED / NOT APPROVED**. No SLSA level claimed.

## 9. Sources inspected (source/text only)

- Python binding tag: https://github.com/tree-sitter/py-tree-sitter/tree/79cb0b8e43cf12a9cdbd6613956176d1695020a2
- Python binding setup: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/setup.py
- Python binding workflow: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/.github/workflows/pypi.yml
- Python binding submodule lock: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/.gitmodules
- Embedded runtime source: https://github.com/tree-sitter/tree-sitter/tree/3fb7be49145acfb07e33b61ed5689e2b6771b2e9
- JavaScript grammar tag: https://github.com/tree-sitter/tree-sitter-javascript/tree/44c892e0be055ac465d5eeddae6d3e194424e7de
- JavaScript grammar setup: https://github.com/tree-sitter/tree-sitter-javascript/blob/44c892e0be055ac465d5eeddae6d3e194424e7de/setup.py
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
- Setuptools current pyproject configuration and PEP 639 support floor: https://setuptools.pypa.io/en/stable/userguide/pyproject_config.html
- PyPA licensing migration and license-file behavior: https://packaging.python.org/en/latest/guides/licensing-examples-and-user-scenarios/
- Pinned core amalgamation: https://github.com/tree-sitter/tree-sitter/blob/3fb7be49145acfb07e33b61ed5689e2b6771b2e9/lib/src/lib.c
- Pinned py-tree-sitter manifest: https://github.com/tree-sitter/py-tree-sitter/blob/79cb0b8e43cf12a9cdbd6613956176d1695020a2/MANIFEST.in
- Pinned grammar Python setup: https://github.com/tree-sitter/tree-sitter-javascript/blob/44c892e0be055ac465d5eeddae6d3e194424e7de/setup.py
- Pinned grammar query directory: https://github.com/tree-sitter/tree-sitter-javascript/tree/44c892e0be055ac465d5eeddae6d3e194424e7de/queries
- Setuptools v84.2.1 tag/commit: https://github.com/pypa/setuptools/tree/3895f9829fc0e51882981773a823a658eb1d1636
- Setuptools v84.2.1 build_py source: https://github.com/pypa/setuptools/blob/3895f9829fc0e51882981773a823a658eb1d1636/setuptools/command/build_py.py
- Setuptools v84.2.1 build command source: https://github.com/pypa/setuptools/blob/3895f9829fc0e51882981773a823a658eb1d1636/setuptools/command/build.py
- Setuptools v84.2.1 license-file discovery source: https://github.com/pypa/setuptools/blob/3895f9829fc0e51882981773a823a658eb1d1636/setuptools/dist.py
- Setuptools package discovery: https://setuptools.pypa.io/en/stable/userguide/package_discovery.html
- Setuptools data-file/package_data semantics: https://setuptools.pypa.io/en/stable/userguide/datafiles.html
- PyPA PEP 639 licensing migration: https://packaging.python.org/en/latest/guides/licensing-examples-and-user-scenarios/
- PyPA pyproject.toml license/license-files specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- Setuptools PEP 639 migration and v77.0.0 floor: https://setuptools.pypa.io/en/stable/userguide/license_migration.html
- in-toto Statement v1 specification: https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md

All source review in this session was textual GitHub inspection. No source archives, wheels, executables or packages were downloaded; no build or test was run.


## 8.3 Session 139 — final license-file ordering, archive-specific metadata and wheel copy-path reconciliation

This source-only addendum supersedes the Session 138 proposal in §8.2.1 where it requested explicit MANIFEST.in include directives for both core MIT paths, and narrows its statement about PEP 639 expression semantics. No build, package download, install or test was performed.

### PEP 639 expression semantics

- Core Metadata License-Expression is scoped to the individual distribution archive containing the metadata; it does not purport to describe the project globally or another archive. PEP 639 explicitly lists differing sdist/binary license scopes as a non-goal. Therefore, it is not accurate to say the standard requires every archive to carry an identical expression.
- However, a static [project].license value in the shared pyproject source metadata maps to License-Expression for artifacts produced from that project. It does not provide a built-in per-format switch. If the source distribution and wheel have different applicable license sets, a single static expression is not a safe shortcut; a backend-specific per-artifact metadata design would need separate specification and review. Keep binding project.license unset/dynamic until the exact code-to-license map and per-archive strategy are established. Do not use MIT alone by inference from the root notice.
- project.license-files is different: every matched file must be included in every distribution archive, with a corresponding License-File metadata entry. This permits a conservative shared notice inventory even where a notice covers source-only material not compiled into a particular wheel. Including a notice does not prove that its associated code/data is in that archive.
- If/when a valid License-Expression is added, remove the binding's legacy MIT license classifier; do not emit both legacy License and License-Expression metadata. The grammar's legacy license.text table remains a separate PEP 639 migration item.

### Setuptools v84.2.1 sdist license-file ordering — correction to Session 138

Exact source inspection of setuptools v84.2.1 setuptools/command/egg_info.py shows manifest_maker.run() performs add_defaults(), then reads/applies MANIFEST.in via read_template(), then calls add_license_files(), then prune_file_list(), sorts and writes SOURCES.txt. add_license_files() extends the file list with the already-resolved distribution.metadata.license_files paths. In setuptools/dist.py, explicit license patterns are expanded into actual file paths with match enforcement; unmatched user-specified patterns raise rather than silently pass.

Consequently, project.license-files paths are re-added after the MANIFEST.in template has applied prune tree_sitter/core. The two proposed explicit include tree_sitter/core/LICENSE and include tree_sitter/core/lib/LICENSE directives are redundant when those paths are correctly listed in project.license-files; remove both from the no-build patch proposal. The later generic prune_file_list() is setuptools' standard build/cache pruning, not a replay of MANIFEST.in directives. This is source-code ordering proof, not an observed sdist.

### Core duplicate MIT paths and refined file list

- Core LICENSE and lib/LICENSE are different upstream paths but have the same exact blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1 and identical text.
- The vendored source graft is tree_sitter/core/lib/src plus tree_sitter/core/lib/include/tree_sitter; the most precise adjacent core MIT provenance path is tree_sitter/core/lib/LICENSE. Retain that one path, not the redundant tree_sitter/core/LICENSE copy. Keep the py-tree-sitter root LICENSE separately: its copyright line differs and it covers the Python binding project.
- Refined binding PEP 639 list (candidate only; not applied):

  license-files = ["LICENSE", "tree_sitter/core/lib/LICENSE", "tree_sitter/core/lib/src/unicode/LICENSE", "tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE"]

- Unicode and musl/WASM notices remain explicit. The Unicode notice is a large composite notice text with multiple historical/third-party sections; the musl notice describes MIT terms plus compatible third-party components including BSD terms. Do not derive a complete SPDX expression solely from the notice filename or its first paragraph. The musl/WASM source is present in the sdist graft but is not an active default native compile input under the reviewed binding flags; retaining its notice in all archives is conservative PEP 639 notice inclusion, not a claim that the wheel contains WASM code.

### Grammar query copy path and wheel command resolution

- The grammar setup imports wheel.bdist_wheel, not setuptools.command.bdist_wheel directly. The reviewed current wheel 0.48.0 shim warns that this import is deprecated and delegates to setuptools.command.bdist_wheel when that module is available; with setuptools 84.2.1, that is the resolved command path. If setuptools is too old, the shim falls back to wheel's legacy _bdist_wheel implementation. The grammar's build requirements remain unbounded (setuptools>=62.4.0, wheel), so the actual command implementation is not locked by the source tag. A future builder must pin/hash both packages and select a compatible pair; setuptools 84.2.1 + wheel 0.48.0 is a source-reviewed candidate, not an adopted dependency change.
- In the modern resolved path, the custom grammar Build.run() calls copy_tree("queries", build_lib/tree_sitter_javascript/queries) before super().run(). The wheel command runs the build command (unless skip-build is set), runs install into its temporary bdist tree, converts egg-info to dist-info, and writes the installed tree into the wheel archive. The custom copy therefore supplies the six query files to build_lib and then to the wheel install/archive tree; package_data[tree_sitter_javascript.queries] is not the operative mechanism.
- Stale-build caveat is now source-confirmed: setuptools _distutils.dir_util.copy_tree() recursively copies current source files but does not delete destination-only files. build_py copies selected package data but does not clean the entire build-lib tree. The wheel command's normal cleanup removes its temporary bdist directory after archiving, not the reusable build_lib. A deleted/renamed query can therefore remain in a reused build directory and leak into a later wheel. Future acceptance must use a genuinely fresh/empty build base and must not use --skip-build.

### Exact future build assertions (not run)

1. Build from the exact pinned source commits and initialized core gitlink; record a source-tree manifest and every build-tool/input digest.
2. In the sdist, assert the four binding license paths above are present with expected source hashes; assert their License-File entries in PKG-INFO; assert the core root duplicate path and excluded crates/*/LICENSE files are absent unless a later source-scope review changes the policy.
3. In the wheel, assert the same four license files exist under <dist-info>/licenses/ at their metadata-relative paths, each has a valid RECORD SHA-256 entry, and each corresponding License-File entry exists in METADATA. Assert no conflicting legacy License field is emitted with License-Expression.
4. Do not assert a binding License-Expression until legal review supplies a valid SPDX expression for the exact archive contents; if per-archive expressions differ, explicitly test the chosen backend strategy for each archive.
5. For the grammar wheel, assert exactly six .scm members under tree_sitter_javascript/queries/, with no extras or omissions, and verify their contents against the six pinned source query hashes in §8.2.2. Confirm importlib.resources can locate all six after install in the approved later test phase.
6. Inspect the full wheel ZIP member list, METADATA, WHEEL and RECORD; verify RECORD covers every member except its permitted self-entry. Verify the final wheel digest after all metadata/SBOM decisions.
7. Run the source-only manifest and package inventory checks before any authorized build. Keep all host/toolchain evidence separate from repository source evidence.

### Exact source identities inspected in this addendum

- py-tree-sitter v0.27.0: MANIFEST.in blob 15f6e744ec2293513f5ba3863556ad2f372baa3f; pyproject blob 6d84d21363c3ec0bbf988f57779cd26b75e68205; setup.py blob 4569f6b6326e2bcd902f50e8ea5f8439f05fd368; root LICENSE blob fd49b6ecaf742f1252c3f83b93d2b1651ae31411.
- Tree-sitter core gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9: core root/lib MIT blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1; Unicode notice blob 2e01e368768a4b992e22f98c05ead747134492a6; musl/WASM notice blob c1628e9ac84f927fe791124ec172fb61c760bb9b.
- JavaScript grammar v0.25.0: setup.py blob 2313a61991f94d40369653c1f6c69fb508d5cb9b; pyproject blob 4b7fa51cc1987485e8f6be9b9c83c572c11dfb08.
- setuptools v84.2.1: egg_info.py blob de368e9c0d589a5d06f257ffd2751f9f8f4a50c7; dist.py blob a9eda67e54f3d72004778e8bce623a11c33f964c; build_py.py blob 3c7c2d1bd6ac84dfaf82a0906d34cb30f69b9dc3; bdist_wheel.py blob 298fc40dbdcbbde8d776a132766eaef8eb58b813; _distutils/dir_util.py blob 144478ccbf6a2331dbfa4c273b65da32cb3c81b2.
- wheel 0.48.0: src/wheel/bdist_wheel.py shim blob 24199c246d44a6874ad991c2f3492ca30fc10f27; legacy fallback src/wheel/_bdist_wheel.py blob 575fbfb35105eb82faee5a368781ecf818379354.

Decision: bounded source/legal/packaging reconciliation GO for documentation only. Proposed redundant MANIFEST include directives removed; project.license-files becomes the single explicit license-file inclusion mechanism. SPDX expression remains HOLD. No dependency, validator, test, corpus, firmware or hardware changes. No archive or package downloaded; no build/install/test executed.


## Session 140 — independent native compile-closure and notice applicability audit

Date: 2026-12-14. Source-only; no archive, package, wheel, executable, install, build, compiler, test, or host inspection.

### Exact declared native source closure

**py-tree-sitter v0.27.0** setup.py blob 4569f6b6326e2bcd902f50e8ea5f8439f05fd368 declares 13 extension translation-unit inputs: tree_sitter/core/lib/src/lib.c plus the 12 binding files language.c, lookahead_iterator.c, node.c, parser.c, point.c, query.c, query_cursor.c, query_predicates.c, range.c, tree.c, tree_cursor.c, and module.c under tree_sitter/binding/. The binding root LICENSE is MIT (blob fd49b6ecaf742f1252c3f83b93d2b1651ae31411). The binding C inputs include types.h; setup declares the binding, core public include and core source include directories. The package source itself does not pin compiler, Python headers, sysroot or environment-supplied CFLAGS/CPPFLAGS.

At the pinned core gitlink 3fb7be49145acfb07e33b61ed5689e2b6771b2e9, lib/src/lib.c (blob c94719f806caefe4de7a30cda496584167679c03) textually includes these 13 core C files: alloc.c, get_changed_ranges.c, language.c, lexer.c, node.c, parser.c, point.c, query.c, stack.c, subtree.c, tree_cursor.c, tree.c, and wasm_store.c. The core MIT notice at lib/LICENSE is blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1; core root LICENSE is the same blob. The core wasm_store.c body is guarded by TREE_SITTER_FEATURE_WASM; lib.c includes wasm-stdlib/libc.c and stdio.c only under TREE_SITTER_WASM_STDLIB. Neither macro appears in the binding's declared setup macro list. Thus the WASM store source file is textually included but its feature body is not enabled by the source-declared configuration, and the musl libc amalgamation is not an active native compile input. This is not compiler/preprocessor observation; environment-injected macros remain unverified.

### Non-MIT source notices in the native include closure

- lib/src/lexer.c (blob b0ac3b6f3b352798eae8ad4ab70bd1b4cc165391) includes unicode.h.
- Core lib/src/unicode.h (blob 196c6bf416b6bf7c2e4efcd67a5ef083a90f49ab) includes unicode/utf8.h, unicode/utf16.h, and portable/endian.h.
- ICU-derived Unicode header chain: utf8.h blob bb001303747efec58edf0e60c18561e225467a05; utf16.h blob 9fd7d5c8a7727979c172dc781a7c6a4ee3fc839a; umachine.h blob 9195824d5b9959a985779da9081d259b7a6e841c; ptypes.h and utf.h are the same minimal stub blob ac79ad0f983d054e3d53930b52a7e91ab2f61817. The exact adjacent notice is lib/src/unicode/LICENSE, blob 2e01e368768a4b992e22f98c05ead747134492a6; it starts with the Unicode/ICU 58+ permission notice and then contains a separate third-party notice section.
- portable/endian.h blob 70df2c874ca8d510e42a70c8a3ed922ab413482f declares public domain, but also says that where public-domain dedication is not supported it may be considered dual licensed under BSD, MIT and Apache. It does not identify a specific BSD SPDX license or provide an unambiguous single expression. This header is reached from the native unicode.h include chain and is inside the source manifest's graft tree_sitter/core/lib/src.

The Unicode notice's headings for Chinese/Japanese, Lao and Burmese word-break dictionaries, time-zone data, and Google/V8 double-conversion are notice text, not evidence those payloads are part of this compile closure. The inspected native include chain uses ICU UTF macros/types; it does not include those named data payloads. Conversely, the Unicode notice itself is required provenance for the included ICU-derived headers. The WASM musl notice at lib/src/wasm-stdlib/libc/LICENSE (blob c1628e9ac84f927fe791124ec172fb61c760bb9b) describes a source subtree that is grafted into the sdist but not enabled by the declared native macro set; do not attribute musl code to the native wheel solely because its notice is packaged.

### JavaScript grammar wheel native closure

Grammar v0.25.0 setup.py blob 2313a61991f94d40369653c1f6c69fb508d5cb9b declares bindings/python/tree_sitter_javascript/binding.c (blob 18853904f1563be619299fc51ffad86750718315), src/parser.c (blob 94f8c346cda32ef7b22af38bb7ff8c4128af2b61), and conditional src/scanner.c (present; blob 795916dd3203674b50d491b198bd01e70b91031b). The grammar root LICENSE is MIT (blob 4b52d191cead337b11e274b79459a86f1b5a7779). Its src/tree_sitter/parser.h is byte-identical to core lib/src/parser.h (both blob 858107deb9e4a1ffcd2ed5e6ffe98a5fcab3e1f6), so its source provenance is core MIT. No Unicode or WASM libc source enters this grammar extension's declared compile list. A source-only candidate for the grammar extension closure is therefore MIT; this is not an observed wheel metadata result.

### SPDX decision

**Binding/core expression: HOLD — no SPDX expression proposed.** The native closure has at least the core/binding MIT material, ICU-derived Unicode material, and the portable/endian.h public-domain/alternative-license notice. The latter's fallback does not identify the BSD variant, and the compiler's effective macro/include closure is not observed. Do not publish MIT alone, do not infer that all core code is MIT-only, and do not collapse the Unicode notice's unrelated third-party headings into included compiled components. The grammar extension's source-only MIT candidate does not resolve the separate binding/core archive.

### PEP 639 license-files path audit

All four Session 139 binding candidates resolve to exact paths in the pinned binding/core source tree:
1. LICENSE — binding root, blob fd49b6ecaf742f1252c3f83b93d2b1651ae31411.
2. tree_sitter/core/lib/LICENSE — core MIT, blob 971b81f9a86c0c91827e225aeac9159a13bfd3c1; retain this provenance path, not the duplicate core root path.
3. tree_sitter/core/lib/src/unicode/LICENSE — Unicode/ICU notice, blob 2e01e368768a4b992e22f98c05ead747134492a6.
4. tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE — source-grafted musl/WASM notice, blob c1628e9ac84f927fe791124ec172fb61c760bb9b.

**New gap:** the four-path list omits tree_sitter/core/lib/src/portable/endian.h, which is a compiled include-closure header carrying its own public-domain/alternative-license notice. The source manifest graft includes this header in the sdist, but source inclusion does not prove that its notice is copied to the binary wheel's .dist-info/licenses/. Add this exact path as a candidate PEP 639 License-File entry (or provide a separately reviewed notice file) before any future wheel claim. This is a candidate only; no pyproject or manifest was changed.

Setuptools v84.2.1's reviewed ordering remains: process MANIFEST.in, then add resolved project.license-files paths. The four prior paths are valid exact source paths; explicit MANIFEST include directives remain redundant. The additional endian header path must be evaluated as a License-File payload. project.license-files is shared across sdist and wheel, so the musl notice remains conservative source-sdist notice preservation, not proof of native compilation. Actual License-File metadata and .dist-info/licenses/ members remain unobserved.

### Evidence boundary and disposition

This is an independent source-only path/include/notice audit from the pinned upstream source refs. It does not establish compiler-preprocessed closure, final archive members, or legal approval. The build environment is not pinned and no compiler command lines, preprocessor output, source archive, wheel, package or executable was obtained. **GO: documentation only. HOLD: binding SPDX expression, actual PEP 639 metadata, actual archive membership and any build.** No dependencies, production validators/tests, corpus, integration or hardware artifacts changed.


## Session 141 — PEP 639 / Core Metadata / SPDX review of portable/endian.h

### PEP 639 and Core Metadata disposition

The inline header is a valid candidate for `project.license-files` and repeated Core Metadata `License-File` fields. PEP 639 §License-File explicitly covers license text, author/attribution information, and other legal notices; it does not require the file to be named LICENSE or to contain a complete standalone license instrument. The pyproject metadata specification defines paths relative to the project root and requires each matched file in all distribution archives and each path in Core Metadata. A literal relative path is a valid glob. The Core Metadata field is a path pointer, not an SPDX conclusion.

Candidate path: `tree_sitter/core/lib/src/portable/endian.h`.

Expected PEP 639 archive paths, if emitted by the configured build:
- sdist: `tree_sitter/core/lib/src/portable/endian.h` relative to the sdist project root;
- wheel: `.dist-info/licenses/tree_sitter/core/lib/src/portable/endian.h`.

The PEP requires wheel `.dist-info/licenses/` to reproduce the path relative to the project root. The file must be UTF-8 text; the exact pinned header is source text. This is a specification-level conclusion only: no sdist, wheel, PKG-INFO or METADATA was generated or inspected.

### Exact setuptools v84.2.1 source path

Pinned backend tag `v84.2.1` resolves in the Session 139 record to commit `3895f9829fc0e51882981773a823a658eb1d1636` (tag object `0bd1a74f8056b50274167982b9f1357da150afbc`). Reviewed source files:
- `setuptools/dist.py`: `Distribution._finalize_license_files` treats explicitly configured values as patterns, calls `_expand_patterns(..., enforce_match=True)`, filters to regular files, normalizes path separators to `/`, and stores resolved file paths in `metadata.license_files`. `_find_pattern` rejects absolute paths and warns on `..`; the candidate path is relative, contains no parent traversal and resolves to a regular source header.
- `setuptools/command/egg_info.py`: `manifest_maker.run` calls `add_defaults()`, then reads `MANIFEST.in` via `read_template()`, then calls `add_license_files()`, then prunes/sorts/deduplicates and writes the manifest. `add_license_files()` extends the file list with the already resolved `distribution.metadata.license_files`. Thus an explicit resolved license path is added after MANIFEST.in processing; this is source-manifest inclusion, not proof of a wheel member.
- `setuptools/command/bdist_wheel.py`: `license_paths` returns the resolved `distribution.metadata.license_files` for modern setuptools. During `egg2dist`, the command copies PKG-INFO to dist-info/METADATA and separately copies each resolved license path to `.dist-info/licenses/<same relative path>`, creating parent directories. This is the distinct wheel copy path.
- `setuptools/config/_apply_pyprojecttoml.py`: applies project table then finalizes license expression and license files; legacy `tool.setuptools.license-files` is deprecated and must not coexist with `project.license-files`.

Source links (immutable tag):
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/dist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/egg_info.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/sdist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/bdist_wheel.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/config/_apply_pyprojecttoml.py

### Exact header and SPDX disposition

Pinned Tree-sitter core header blob `70df2c874ca8d510e42a70c8a3ed922ab413482f` begins:

```c
// "License": Public Domain
// I, Mathias Panzenböck, place this file hereby into the public domain. Use it at your own risk for whatever you like.
// In case there are jurisdictions that don't support putting things in the public domain you can also consider it to
// be "dual licensed" under the BSD, MIT and Apache licenses, if you want to. This code is trivial anyway. Consider it
// an example on how to get the endian conversion functions on different platforms.
```

The notice asserts a public-domain placement and then offers a fallback described as dual-licensed under BSD, MIT and Apache. It does not name a BSD version/variant, include the corresponding complete BSD/MIT/Apache license texts, state an SPDX identifier, or define the jurisdictional trigger or exact relationship of the fallback choices with enough precision for this audit to map it to a specific SPDX expression. Do not replace this with BSD-2-Clause, BSD-3-Clause, 0BSD, MIT, Apache-2.0, CC0-1.0 or Unlicense by analogy.

SPDX permits a custom `LicenseRef-[idstring]` only as a reference to a license not on the SPDX License List, with a corresponding way for recipients to determine the license text. The header is the notice being analyzed, but it is not the full text of the alternative BSD/MIT/Apache licenses and does not identify the BSD variant. Naming a LicenseRef would label an inferred legal construct rather than resolve the source's stated ambiguity. The source evidence therefore does not justify a custom LicenseRef for the binding/core package's concluded license expression. **Binding/core SPDX expression remains HOLD.** This is a source-evidence boundary, not legal advice or a conclusion that the header's public-domain dedication is ineffective.

### Minimal notice-preservation strategy

No source edit or production packaging change is made in this review. For a future separately approved packaging change, the minimal source-backed candidate is to add the exact relative path `tree_sitter/core/lib/src/portable/endian.h` to the existing `project.license-files` array. Do not modify the vendored header, invent a duplicate license text, or add a redundant MANIFEST.in include directive: setuptools v84.2.1 resolves the explicit file path and adds it after MANIFEST.in template processing for the sdist, while the wheel command separately copies the resolved path into dist-info/licenses. Preserve the existing core MIT, Unicode and source-grafted musl notice paths as separate entries; this header does not replace them.

Before any package claim, a future approved artifact-level check must inspect both sdist PKG-INFO and members, then wheel METADATA and exact dist-info/licenses member plus RECORD hash. The present source review does not establish that a build configuration currently declares this path or that any artifact contains it.

### Evidence boundaries

- Official specifications: https://peps.python.org/pep-0639/ ; https://packaging.python.org/en/latest/specifications/core-metadata/ ; https://packaging.python.org/en/latest/specifications/pyproject-toml/ ; https://packaging.python.org/en/latest/specifications/binary-distribution-format/
- SPDX: https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/ ; https://spdx.github.io/spdx-spec/v2.3.1/using-SPDX-short-identifiers-in-source-files/
- Header: https://github.com/tree-sitter/tree-sitter/blob/v0.27.0/lib/src/portable/endian.h
- No archive/package/wheel/executable was downloaded; no install/build/test, dependency change, vendored source edit, production validator/test edit, corpus expansion or integration occurred.
- Source-level result: PEP 639 License-File candidate **GO**; actual sdist/wheel output **NOT OBSERVED**; binding/core SPDX **HOLD**; packaging adoption **NOT APPROVED**.


### Core Metadata 2.4 serialization cross-check — Session 141 addendum

A further read of the exact setuptools v84.2.1 `setuptools/_core_metadata.py` closes the serialization-path question at source level:
- `get_metadata_version()` defaults `metadata_version` to `2.4` when not otherwise set.
- `write_pkg_file()` emits that `Metadata-Version`, maps the resolved `self.license_files` through `_safe_license_file`, and writes each as a repeated `License-File` field. This writer is used for PKG-INFO; the bdist_wheel command copies that PKG-INFO to wheel `METADATA`.
- `egg_info.manifest_maker.add_license_files()` contributes the resolved source paths to the sdist manifest; `bdist_wheel.egg2dist()` separately copies each source file into `.dist-info/licenses/` preserving its relative path.

Thus the pinned backend source contains both the Core Metadata 2.4+ field serialization and the distinct sdist/wheel file-copy mechanisms. This still does not prove that the current upstream py-tree-sitter project declares the candidate path, nor that a real build produced any specific metadata/member. No artifact was generated or inspected.


## Session 142 — PEP 639 archive inventory reconciliation (source-only)

### Exact pinned project inputs

Reviewed py-tree-sitter tag `v0.27.0` and its core gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`.

- `pyproject.toml` blob `6d84d21363c3ec0bbf988f57779cd26b75e68205`: no `project.license` or `project.license-files` key. The classifiers include the legacy OSI MIT classifier, which is not a PEP 639 SPDX License-Expression.
- `MANIFEST.in` blob `15f6e744ec2293513f5ba3863556ad2f372baa3f`:
  ```text
  include tree_sitter/binding/types.h

  prune tree_sitter/core
  graft tree_sitter/core/lib/src
  graft tree_sitter/core/lib/include/tree_sitter
  prune tree_sitter/core/lib/src/wasm
  ```
- Exact-tag `setup.py` declares the 13 binding/core extension translation units and `include_dirs` for binding, core public include and core source. It sets `include_package_data=False` and package data only to `tree_sitter/py.typed` and `*.pyi`; there is no `license_files` argument. It uses `setuptools>=43` in `pyproject.toml`, not a pinned 84.2.1 backend. The 84.2.1 source trace below is therefore conditional on that backend version being selected; this audit does not claim the project pins it.
- Binding root `LICENSE` blob `fd49b6ecaf742f1252c3f83b93d2b1651ae31411` is the binding's MIT notice.
- Core `tree_sitter/core/LICENSE` and `tree_sitter/core/lib/LICENSE` are byte-identical blob `971b81f9a86c0c91827e225aeac9159a13bfd3c1`; candidate path selected is the more precise `tree_sitter/core/lib/LICENSE`.
- Unicode notice `tree_sitter/core/lib/src/unicode/LICENSE` blob `2e01e368768a4b992e22f98c05ead747134492a6`.
- Inline portable notice `tree_sitter/core/lib/src/portable/endian.h` blob `70df2c874ca8d510e42a70c8a3ed922ab413482f`.
- musl notice `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE` blob `c1628e9ac84f927fe791124ec172fb61c760bb9b`.

### Source-sdist manifest versus native wheel closure

The MANIFEST template first prunes the entire core submodule, then grafts `tree_sitter/core/lib/src` and `tree_sitter/core/lib/include/tree_sitter`. Therefore:

- Binding root `LICENSE` is found by setuptools' root default license glob and also added to the source manifest through resolved license files.
- Core `tree_sitter/core/lib/LICENSE` is outside the grafted `lib/src` and `lib/include/tree_sitter` directories, so MANIFEST.in does not restore it. It requires an explicit license-file candidate (or an equivalent source-manifest rule); the backend's resolved explicit license list is appended after MANIFEST.in template actions.
- Unicode `LICENSE` is inside grafted `lib/src`, so it is in the source-sdist source manifest even without a license-files declaration. Its notice remains a distinct candidate because ICU-derived Unicode headers are in the native include closure. The extra third-party dictionary/TZ/V8 headings in that notice do not prove those payloads are compiled.
- `portable/endian.h` is inside grafted `lib/src` and hence the source manifest; it is also in the native include closure. Its inline notice should be listed as a license-related path candidate, without changing the vendored header or inventing an SPDX expression.
- musl `wasm-stdlib/libc/LICENSE` is inside grafted `lib/src`. The template prunes `lib/src/wasm`, not the separate `lib/src/wasm-stdlib` path, so the musl subtree and notice are source-sdist candidates. Session 140's declared native macro/extension closure did not enable that WASM libc subtree; its notice is not required by the native wheel compile closure.

The native extension wheel carries the compiled extension, not the C source/header tree as package data (`include_package_data=False`, package_data only Python typing files). The license paths are copied separately into wheel dist-info. The compile-closure-relevant notice candidates are binding `LICENSE`, core `lib/LICENSE`, Unicode `unicode/LICENSE`, and inline `portable/endian.h`. The musl notice is source-sdist preservation only from the compile-closure perspective.

### Unified PEP 639 candidate list and per-archive consequence

PEP 639 project-level `project.license-files` is a single project source-tree list, not a per-wheel/per-sdist selector. Build tools MUST include all matched files in all distribution archives and list each path as a repeated Core Metadata `License-File` field. Consequently the source-only candidate list is:

1. `LICENSE` — binding MIT; retain explicitly because declaring `project.license-files` replaces setuptools' default auto-discovery patterns.
2. `tree_sitter/core/lib/LICENSE` — core MIT; explicit because the MANIFEST template prunes core and does not graft this path.
3. `tree_sitter/core/lib/src/unicode/LICENSE` — ICU/Unicode notice; source-sdist graft plus native include-closure notice.
4. `tree_sitter/core/lib/src/portable/endian.h` — included inline legal notice; source-sdist graft plus native include-closure notice; SPDX remains HOLD.
5. `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE` — source-grafted musl notice; included in a unified project license-files list and therefore carried into the wheel as conservative notice preservation, despite not being in the native compile closure.

Expected PEP 639 paths if a future approved project configuration declares this exact list and emits Metadata-Version 2.4+:
- sdist: the five paths above, relative to the sdist project root;
- wheel: `.dist-info/licenses/<same project-root-relative path>` for each of the five files.

The distinction is intentional: musl is required to preserve the source-sdist notice because its source subtree is grafted; it is not a native extension compile dependency. A unified PEP 639 list cannot include it in the sdist while excluding it from the wheel. Carrying it into the wheel is the conservative consequence of using one project-level list, not proof musl code is compiled into the wheel.

### Current v0.27.0 config versus proposed inventory

The pinned project currently has no `project.license-files`, no `setup.py license_files`, and no `project.license` SPDX expression. Setuptools v84.2.1's `Distribution._finalize_license_files` falls back to root-only patterns `LICEN[CS]E*`, `COPYING*`, `NOTICE*`, `AUTHORS*` only when neither `license_files` nor legacy `license_file` is configured. Those patterns find root `LICENSE`; they are not recursive and do not discover the nested core, Unicode, portable or musl paths. If a future explicit array is added, setuptools uses that list instead of defaults, so root `LICENSE` must remain in it.

Therefore, conditional on setuptools v84.2.1, the source-derived current default metadata candidate is root `LICENSE` only. The MANIFEST may still carry Unicode, portable and musl source files by graft, but that does not automatically make each a Core Metadata License-File entry. Core `lib/LICENSE` is outside the MANIFEST graft and is not restored by the current template. This is a source/config analysis, not observed PKG-INFO, METADATA or archive output. Since `setuptools>=43` is unbounded, behavior at the project's minimum/other backend versions is not established by the v84.2.1 review.

### Exact setuptools v84.2.1 source flow

- `setuptools/dist.py`: `_finalize_license_files` uses root defaults only if neither explicit license_files nor legacy license_file is set. Explicit patterns are resolved to regular files; explicit unmatched patterns are enforced. The configured array therefore must include root `LICENSE` if it replaces defaults.
- `setuptools/command/egg_info.py`: `manifest_maker.run` order is `add_defaults()`, `read_template()` (which processes MANIFEST.in graft/prune actions), `add_license_files()`, `_add_referenced_files()`, generic pruning/sorting/deduplication and manifest write. Thus resolved explicit license paths are appended after MANIFEST.in template prune/graft actions; they are not equivalent to adding an include line before a later `prune tree_sitter/core` directive.
- `setuptools/_core_metadata.py`: `get_metadata_version()` defaults to 2.4. `write_pkg_file()` serializes every resolved path as a repeated `License-File` field after safe path normalization.
- `setuptools/command/bdist_wheel.py`: `license_paths` returns resolved metadata.license_files. `egg2dist()` copies PKG-INFO to METADATA and each resolved path to `.dist-info/licenses/<same relative path>`, creating parent directories. This is a distinct wheel copy path.

Immutable source links:
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/pyproject.toml
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/setup.py
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/MANIFEST.in
- https://github.com/tree-sitter/py-tree-sitter/blob/v0.27.0/LICENSE
- https://github.com/tree-sitter/tree-sitter/tree/3fb7be49145acfb07e33b61ed5689e2b6771b2e9/lib
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/dist.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/egg_info.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/_core_metadata.py
- https://github.com/pypa/setuptools/blob/v84.2.1/setuptools/command/bdist_wheel.py

### License expression and disposition

Core Metadata 2.4 defines `License-File` as a multi-use path field and `License-Expression` as an SPDX expression applying to the specific distribution archive whose metadata contains it. The py-tree-sitter source has only the legacy MIT classifier; no `project.license` or SPDX expression was found. The candidate license-file inventory is a notice-preservation list, not an expression. The portable/endian.h inline public-domain plus unspecified BSD/MIT/Apache fallback ambiguity remains unresolved, so do not infer MIT-only or any composite SPDX expression for binding/core. **Binding/core SPDX remains HOLD.**

### Evidence boundary and prohibited work

No source archives, packages, wheels or executables were downloaded. No install/build/test, dependency change, production packaging/validator/test modification, vendored upstream source edit, corpus expansion or integration occurred. No artifact metadata or archive member is claimed as observed. This is a source-only candidate inventory and exact backend implementation review. All electrical and provenance gates remain unchanged.


## Session 143 — setuptools PEP 639 minimum-version compatibility (source-only)

### Version boundary and first supported releases

The current py-tree-sitter v0.27.0 build-system requirement, setuptools>=43, is not a PEP 639 compatibility floor. Exact setuptools v43.0.0 source was reviewed at tag level:

- setuptools/dist.py blob 1ba262ec8b6fa43f3a42047260dac076ad0d70d3 computes legacy Core Metadata versions only through 2.1 (1.0/1.1/1.2/2.1 branches). Its write_pkg_file emits the legacy License field and does not serialize repeated License-File fields.
- setuptools/command/sdist.py blob a851453f9aa9506d307e1aa7e802fdee9e943eae has a legacy check_license() path that appends configured license_file and metadata.license_files paths to the source file list. This is pre-PEP-639 source inclusion; it is not Core Metadata 2.4 License-File serialization.
- setuptools 43.0.0 has no setuptools/command/bdist_wheel.py at that tag. Wheel generation/copy behavior therefore belongs to a separately supplied wheel implementation, whose version is not fixed by the inspected py-tree-sitter build-system requirement. Do not infer the PEP 639 .dist-info/licenses layout from the setuptools 43 sdist code.
- Legacy setup.cfg metadata license_files was supported by setuptools 42.0.0 according to setuptools declarative-config documentation. That legacy option is distinct from the standardized project.license-files key and repeated Core Metadata License-File field.

Setuptools release history records the first PEP 639 implementation in v77.0.0: project SPDX license support, License-File serialization, .dist-info/licenses placement, recursive license globs, and Core Metadata 2.4 default. The setuptools pyproject configuration guide also says project.license-files was introduced in v77.0.0. The current Python Packaging User Guide backend compatibility table lists setuptools 77.0.3 as its minimum supported PEP 639 backend version. v77.0.1–77.0.3 contain immediate follow-up fixes; v77.0.3 addresses ../ glob handling, packaging<24.2 import errors, and simultaneous legacy/new license-files configuration. For a conservative future build-system floor, use setuptools>=77.0.3 rather than the initial v77.0.0 release.

### Source implementation comparison: v77.0.0 / v77.0.3 and v84.2.1

- v77.0.0 generated pyproject schema includes project.license-files as an array of strings. The config expander transfers standardized project metadata to Distribution metadata; dist.py resolves the license file patterns. v77.0.3 retains the same PEP 639 implementation surface.
- v77.0.0 and v77.0.3 _core_metadata.py default Metadata-Version to 2.4 and serialize the resolved file list as repeated License-File fields. The v84.2.1 writer retains that behavior and applies safe path normalization before writing.
- v77.0.0 and v84.2.1 egg_info manifest_maker.run order is add_defaults(), read_template() (MANIFEST.in graft/prune), add_license_files(), referenced files, pruning, sorting and manifest write. Explicitly resolved license paths are therefore appended after MANIFEST.in template operations. This is a source-sdist mechanism, not an observed sdist.
- v77.0.0 and v84.2.1 bdist_wheel.egg2dist copy PKG-INFO to METADATA and separately copy each resolved license path to .dist-info/licenses/<project-relative-path>, creating parent directories. v84.2.1 applies _safe_license_file to the destination path. This is a source wheel mechanism, not an observed wheel.
- PEP 639 requires a Metadata-Version 2.4+ sdist to contain every License-File at its sdist-root-relative path; the wheel stores each under .dist-info/licenses while preserving its relative path. Backend source behavior and the archive specification align from the PEP 639-capable backend generation onward.

### Consequence for the proposed five-path inventory

The current setuptools>=43 lower bound cannot guarantee any of the following: recognition of project.license-files, Core Metadata 2.4 repeated License-File serialization, or the standardized wheel .dist-info/licenses copy path. It can support older legacy license_files behavior in sdist, but that is not the modern metadata contract and the project currently declares neither that legacy option nor the PEP 639 key.

A future approved configuration needs both parts; neither alone is sufficient:

1. Add the exact five project-root-relative candidate paths to project.license-files: LICENSE; tree_sitter/core/lib/LICENSE; tree_sitter/core/lib/src/unicode/LICENSE; tree_sitter/core/lib/src/portable/endian.h; tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE. Retain root LICENSE because an explicit list replaces automatic defaults. Confirm each path exists in the pinned source tree before adopting the list.
2. Raise the build-system minimum to setuptools>=77.0.3 (or a later supported PEP 639-capable version). A backend pin to 84.2.1 is not required to obtain the standardized feature; the lower bound is the compatibility contract. An exact pin/constraints lock may be chosen separately for reproducible CI, but should not be confused with the minimum feature requirement.

The backend lower-bound change alone would not create the five entries: py-tree-sitter v0.27.0 currently has no project.license-files declaration. Conversely, adding the key while retaining setuptools>=43 allows an older backend to ignore/reject the standardized key or emit legacy metadata. The two changes must be coordinated in a future separately approved packaging change.

### Status and evidence boundary

Source-only compatibility review: GO. Current config remains unchanged. Proposed inventory remains a candidate, not production configuration. No sdist/wheel/PKG-INFO/METADATA/RECORD was produced or inspected; all archive and emitted metadata claims remain NOT OBSERVED. Binding/core SPDX remains HOLD because portable/endian.h still has an ambiguous public-domain plus unspecified BSD/MIT/Apache fallback notice. No source archive, package, wheel or executable was downloaded; no install/build/test, dependency change, validator/test modification, corpus integration or expansion occurred.

Official references:
- https://setuptools.pypa.io/en/latest/history.html#v77-0-0
- https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html
- https://setuptools.pypa.io/en/latest/userguide/license_migration.html
- https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- https://packaging.python.org/en/latest/specifications/core-metadata/
- https://peps.python.org/pep-0639/
- https://github.com/pypa/setuptools/tree/v43.0.0
- https://github.com/pypa/setuptools/tree/v77.0.0
- https://github.com/pypa/setuptools/tree/v77.0.3
- https://github.com/pypa/setuptools/tree/v84.2.1

Preserve all electrical, provenance, no-charge, no-stack and no-power gates unchanged.

## Session 144 — build interpreter and License-File path compatibility (source-only)

### Python interpreter compatibility

Exact pinned py-tree-sitter v0.27.0 `pyproject.toml` declares `project.requires-python = ">=3.11"`; its `[build-system]` remains `requires = ["setuptools>=43"]`, `build-backend = "setuptools.build_meta"`. Its cibuildwheel configuration selects `build-frontend = "build"` and does not declare a no-isolation override in this file.

Setuptools source metadata declares:
- v77.0.3: `requires-python = ">=3.9"` (`pyproject.toml` blob `b5e17f874a5c4af323c165e1441a95b786626e25`).
- v84.2.1: `requires-python = ">=3.10"` (`pyproject.toml` blob `47205e314df311e707c1a31ce2eed0fd2edee5f8`).

Therefore every interpreter in py-tree-sitter's declared >=3.11 range satisfies both backend releases' Python requirements. The project's minimum Python does not force the resolver to select a setuptools version below 77.0.3. The two backend versions also use the same TOML compatibility branch: Python >=3.11 imports stdlib `tomllib`; older supported interpreters import `tomli` (`setuptools/compat/py310.py`, v77 blob `b3912f8e02a57a5b9ba738673a21a596e94c1122`, v84 blob `58a4d9f36606d3be8c288418568b0f2e1ef8bcf2`).

Under a normal isolated PEP 517 build, the frontend provisions the backend requirements from `[build-system].requires` using the build interpreter. `setuptools>=77.0.3` is thus satisfiable for this project on Python >=3.11. The frontend version itself does not select an older backend merely by being a frontend; it must implement PEP 517 and honor the declared build requirements. A `--no-build-isolation` or externally pre-provisioned backend path would instead make the caller responsible for ensuring the installed backend meets the floor. The repository's `build-frontend = "build"` setting is source configuration only; it does not prove which frontend version or exact invocation ran in a particular CI job.

Recommendation: a future coordinated change to `setuptools>=77.0.3` is interpreter-compatible with the package's declared Python floor. Keep PEP 517 build isolation enabled, or explicitly assert the backend version in any deliberately non-isolated build. A separate build-constraints policy is not required to enforce the minimum capability floor; it is optional if exact backend reproducibility (for example, pinning 84.2.1) is a separate requirement. If a constraint conflicts with `>=77.0.3`, the resolver should fail rather than validly satisfy the build with a lower backend. Do not claim a particular frontend/runtime version without exact CI environment evidence.

### License-File path normalization and glob resolution

Compared `setuptools/dist.py`, `setuptools/config/_apply_pyprojecttoml.py`, `setuptools/config/pyprojecttoml.py`, `setuptools/_core_metadata.py`, `setuptools/command/bdist_wheel.py`, `setuptools/glob.py`, and `setuptools/compat/py310.py` at v77.0.3 and v84.2.1.

- Both releases map standardized `project.license-files` through the project-table metadata correspondence to `Distribution.metadata.license_files`, then finalize it relative to the pyproject root/current project directory.
- Both `_finalize_license_files` implementations use the backend default root patterns (`LICEN[CS]E*`, `COPYING*`, `NOTICE*`, `AUTHORS*`) only when neither `license_files` nor legacy `license_file` was supplied. An explicit list replaces the default set; retain root `LICENSE` explicitly in any future five-path list.
- Both `_expand_patterns` implementations recursively glob, sort matches for each pattern, convert platform separators to `/`, filter backup names ending `~`, keep files only, and deduplicate while preserving first-seen order. `setuptools/glob.py` behavior is materially unchanged between the inspected tags.
- Both `_find_pattern` implementations reject absolute paths; patterns containing `..` and invalid glob characters emit deprecation warnings (and can be enforced as errors through `SETUPTOOLS_ENFORCE_DEPRECATION`). Exact candidate paths are relative and contain no `..` or glob metacharacters.
- Both `_safe_license_file` implementations apply `os.path.normpath`, normalize separators to `/`, and collapse a path containing `../` to its basename as a transitional legacy-safety behavior. The five candidate paths contain no parent traversal, so this normalization does not alter their intended relative names.
- An explicitly listed path with no glob match invokes the `enforce_match=True` warning path. In v77.0.3 the warning due date is 2026-03-20 (now past); in v84.2.1 it is 2027-02-18 (future). `SetuptoolsWarning.emit` raises an overdue warning only when `SETUPTOOLS_ENFORCE_DEPRECATION` is enabled; otherwise the current source emits a warning rather than an unconditional immediate exception. This transitional behavior is not an archive validation.
- Both wheel commands consume resolved metadata paths and copy them below `.dist-info/licenses/` using `_safe_license_file`; the metadata writer uses the same normalization for repeated `License-File` fields.

Source identifiers:
- py-tree-sitter v0.27.0 pyproject.toml blob `6d84d21363c3ec0bbf988f57779cd26b75e68205`; setup.py blob `4569f6b6326e2bcd902f50e8ea5f8439f05fd368`; MANIFEST.in blob `15f6e744ec2293513f5ba3863556ad2f372baa3f`.
- setuptools v77.0.3: dist.py `8f00cf0189ea1dbd27a74119a1cd6c7c63f0fcc1`; pyprojecttoml.py `fd6c5968c820435a0a8a82ecfacbe94abd7e8d3d`; _apply_pyprojecttoml.py `f6fd1e3d1e7be6ae5851556311e45f53568aa335`; _core_metadata.py `a52d5cf755cdd6a502e752c2f7a3afa3b25897d5`; bdist_wheel.py `1e3f637bcc31e6b49f2f9415934f553e9cf55c4a`; glob.py `1dfff2cd50ff87b8cef9d936f1fc9d4a2478b136`; warnings.py `96467787c237846bfbacf2d44eb833be0a88b633`.
- setuptools v84.2.1: dist.py `a9eda67e54f3d72004778e8bce623a11c33f964c`; pyprojecttoml.py `8b62227b90cedfe346999a49d4db26aa4723919d`; _apply_pyprojecttoml.py `286ed43cb8f5207f12eca4eec6315e3a8c08c11a`; _core_metadata.py `a52d5cf755cdd6a502e752c2f7a3afa3b25897d5`; bdist_wheel.py `298fc40dbdcbbde8d776a132766eaef8eb58b813`; glob.py `c8b53d4f3b30d1486f1572709d324e3fcec0f192`; warnings.py `e677460a8482b7e944ecfe9cb19402f21339bcc4`.

### Updated decision and evidence boundary

Future setuptools>=77.0.3 is compatible with py-tree-sitter's Python >=3.11 floor; no interpreter-driven reason to choose a lower backend was found. A separate constraints file is optional for exact reproducibility, not necessary for the PEP 639 minimum. The proposed five paths remain candidates only: `LICENSE`; `tree_sitter/core/lib/LICENSE`; `tree_sitter/core/lib/src/unicode/LICENSE`; `tree_sitter/core/lib/src/portable/endian.h`; `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE`.

Current upstream pyproject still has no `project.license-files`; no packaging or dependency changes were made. No archive/package/wheel/executable was downloaded, no installation/build/test performed, and no metadata or archive member was observed. All artifact claims remain NOT OBSERVED; binding/core SPDX remains HOLD. Source inspection does not establish actual build frontend version, build-isolation runtime behavior in CI, or emitted archive contents.

References: https://github.com/tree-sitter/py-tree-sitter/tree/v0.27.0 ; https://github.com/pypa/setuptools/tree/v77.0.3 ; https://github.com/pypa/setuptools/tree/v84.2.1 ; https://peps.python.org/pep-0517/ ; https://peps.python.org/pep-0518/ .

All AEL electrical and safety gates remain unchanged.

## Session 145 — PEP 639 License-File without SPDX expression; notice-scope audit (source-only)

### Metadata boundary — independent review

- PEP 639 defines `License-Expression` as an **optional** Core Metadata field and `License-File` as a separate **optional, multi-use** field. License-File entries may identify license text, author/attribution information, and other legal notices. The two fields are not coupled by the PEP. The current pyproject specification says all project keys except name/version are optional; `project.license` maps to License-Expression and `project.license-files` independently maps to License-File.
- PEP 639 requires every matched `project.license-files` path to be included in every distribution archive and listed as a repeated License-File field. It does not require a project.license expression to accompany the paths. Therefore a future license-notice preservation declaration may use `project.license-files` while leaving `project.license` absent. This preserves notices; it does **not** assert or resolve the distribution's overall license.
- Compared exact setuptools v77.0.3 and v84.2.1 generated pyproject validators. Both have an `allOf` condition equivalent to: if `license-files` is present, then the `license` property, **if present**, must be a string. The conditional does not add `license` to a required list. The project schema requires name and version, not license. The string restriction rejects the deprecated TOML-table form when license-files is used; it does not require an SPDX expression.
- Both tags' `_apply_pyprojecttoml.py` map project license expression only when `project.license` is supplied and independently finalize license files. Both tags' `_core_metadata.py` writer emits License-Expression only when `license_expression` is truthy (otherwise it may emit legacy License if present), then separately serializes `self.license_files` as repeated License-File fields. Exact `_core_metadata.py` blob is identical at both tags. Source logic therefore permits License-File-only metadata with no License-Expression.
- No `LicenseRef`, SPDX expression, legacy License text, or replacement classifier is assigned. Existing legacy MIT classifier does not resolve the separate portable/endian.h fallback ambiguity. Keep binding/core SPDX **HOLD**. A License-File-only candidate is a valid notice-transport mechanism, not a legal conclusion about the aggregate package license.

### Five candidate notice texts and scope

| Candidate path | Exact pinned source blob | Text and scope finding |
|---|---|---|
| `LICENSE` | py-tree-sitter v0.27.0 `fd49b6ecaf742f1252c3f83b93d2b1651ae31411` | Standard MIT notice, copyright Max Brunsfeld; binding-level notice. |
| `tree_sitter/core/lib/LICENSE` | Tree-sitter core gitlink `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`, blob `971b81f9a86c0c91827e225aeac9159a13bfd3c1` | Standard MIT notice, copyright Max Brunsfeld; core runtime notice. |
| `tree_sitter/core/lib/src/unicode/LICENSE` | blob `2e01e368768a4b992e22f98c05ead747134492a6` | ICU 58+ Unicode notice plus a long “Third-Party Software Licenses” section. The adjacent README (blob `623b8e38430406db87ea955934b1e461af38a5ea`) says this directory is a **small subset** of ICU headers: utf8.h, utf16.h, umachine.h, plus empty referenced stubs. The LICENSE text contains terms/notices for the much broader ICU distribution and multiple third-party datasets/components (including legacy ICU, cjdict and other word-break data). Its notice catalogue is broader than the exact ICU header subset present in this tree. Retain the original notice as a conservative legal-notice candidate; do not infer that every listed third-party component is included or compiled. |
| `tree_sitter/core/lib/src/portable/endian.h` | blob `70df2c874ca8d510e42a70c8a3ed922ab413482f` | Inline notice says “Public Domain” and alternatively offers BSD, MIT and Apache licensing if public-domain dedication is unsupported; it does not identify the BSD variant or state a single unambiguous choice. The header is in the previously reviewed native include closure. Preserve the exact file/notice; no SPDX expression or LicenseRef can be inferred. This remains the decisive expression ambiguity. |
| `tree_sitter/core/lib/src/wasm-stdlib/libc/LICENSE` | blob `c1628e9ac84f927fe791124ec172fb61c760bb9b` | Text says “musl as a whole” is under MIT and lists contributors. Adjacent Wasm stdlib README (blob `c8153977b5807307079dd0f85fe7d148d8b667dd`) says `libc/` contains sources vendored from a pinned wasi-libc revision and describes a Wasm-only subset/module. The py-tree-sitter native setup.py extension source list does not compile `wasm-stdlib`; MANIFEST.in grafts `lib/src` and prunes `lib/src/wasm` (not the distinct `wasm-stdlib` directory). Thus this notice is source-graft relevant but outside the native extension compile closure, and its “musl as a whole” wording is broader than the specific wasi-libc vendored subset evidenced here. Keep it candidate-only pending upstream wasi-libc provenance/scope confirmation. |

The two MIT notices are direct package/runtime notices. The Unicode and musl notices are intentionally conservative candidates with broader text scope than the small vendored subsets. The portable header's inline terms are ambiguous. PEP 639 permits notice/attribution files to be carried without using them to manufacture an SPDX expression. Because a single project.license-files list applies to all archives, any adopted five-path list would also carry the source-only Wasm notice into wheels as conservative notice preservation; it must not be described as compiled wheel code.

### Exact upstream source identities

- py-tree-sitter v0.27.0: LICENSE `fd49b6ecaf742f1252c3f83b93d2b1651ae31411`; MANIFEST.in `15f6e744ec2293513f5ba3863556ad2f372baa3f`; setup.py `4569f6b6326e2bcd902f50e8ea5f8439f05fd368`; pyproject.toml `6d84d21363c3ec0bbf988f57779cd26b75e68205`.
- Tree-sitter core pinned gitlink: `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`; notice/README blobs listed above.
- setuptools v77.0.3: generated validator `c69368a83ff1bdb89cf4853e00429f0125ca3dce`; `_apply_pyprojecttoml.py` `f6fd1e3d1e7be6ae5851556311e45f53568aa335`; `_core_metadata.py` `a52d5cf755cdd6a502e752c2f7a3afa3b25897d5`.
- setuptools v84.2.1: generated validator `d8a03de9bfacf5e3401211ddb852354bb86c12f6`; `_apply_pyprojecttoml.py` `286ed43cb8f5207f12eca4eec6315e3a8c08c11a`; `_core_metadata.py` `a52d5cf755cdd6a502e752c2f7a3afa3b25897d5`.
- Standards: PEP 639 (final), current PyPA pyproject.toml specification, and Core Metadata 2.4 field definitions. These are normative specification evidence; no package metadata or archive was generated/observed.

### Disposition

- **License-File-only mechanism: SOURCE-REVIEW GO.** The five notice paths can be carried as License-File entries without a project.license expression, subject to exact source path and archive inclusion verification in a separately approved future build.
- **Binding/core SPDX: HOLD.** Do not add an SPDX expression or LicenseRef. The public-domain/BSD/MIT/Apache alternative in endian.h is unresolved, and the broader Unicode/musl notices do not establish a package-wide license expression.
- Candidate five-path list remains unchanged; root LICENSE must remain explicit because explicit setuptools patterns replace root defaults.
- Actual sdist/wheel membership, PKG-INFO/METADATA, RECORD and emitted License-File-only metadata remain NOT OBSERVED. No source archive/package/wheel/executable download, install, build, test, dependency/config change, validator/test modification, or corpus change occurred.



## Session 146 — pinned wasi-libc and ICU notice provenance audit

### wasi-libc exact provenance and license completeness

- Pinned Tree-sitter core commit: 3fb7be49145acfb07e33b61ed5689e2b6771b2e9. Its crates/xtask/src/build_wasm.rs is blob 5ebfaf5ffff3ca034dbe67fb446d7785018acf4b. The source pins WASI_LIBC_REVISION to 161b3195fc2558d2b1ba3eb9ffae3b2b47407623 and declares a 29-entry WASI_LIBC_FILES allowlist (14 ctype, 15 string paths).
- vendor_wasm_stdlib() explicitly changes source root to libc-top-half/musl, copies ctype/ and string/ allowlisted files, and copies libc-top-half/musl/COPYRIGHT to the vendored destination as libc/LICENSE. This exactly explains the existing vendored LICENSE blob c1628e9ac84f927fe791124ec172fb61c760bb9b. The file is byte-identical to upstream wasi-libc commit 161b3195fc2558d2b1ba3eb9ffae3b2b47407623 at libc-top-half/musl/COPYRIGHT.
- wasi-libc libc-top-half/README.md at the same revision states the musl directory is based on musl revision 040c1d16b468c50c04fc94edff521f1637708328 (v1.2.0); whole unused files are omitted and wasi-libc changes are wrapped in __wasilibc_unmodified_upstream preprocessor conditionals. The exact allowlist is therefore a selected musl-derived subset, not the complete musl tree.
- Crucial distinction: the upstream wasi-libc root LICENSE (blob d3e737899d93ea0794d8dd67eac9f6020bb105bf) separately states wasi-libc's changes to files are multi-licensed under Apache-2.0 WITH LLVM-exception, Apache-2.0, MIT, and original third-party licenses. It points to LICENSE-APACHE-LLVM (f9d81955f4bcb8f96a025e2ecc46f39ec536d465), LICENSE-APACHE (16fe87b06e802f094b3fbb0894b137bca2b16ef1), and LICENSE-MIT (31aa79387f27e730e33d871925e152e35e428031). The current vendoring function copies only musl COPYRIGHT, not this wasi-libc root license or its referenced license texts. The copied musl notice accurately preserves the original musl notice, but alone is not demonstrated to be the complete notice set for wasi-libc-modified files.
- The root wasi-libc LICENSE also lists dlmalloc, emmalloc, cloudlibc, musl, and musl-fts third-party components. The 29-entry allowlist is restricted to libc-top-half/musl/src/ctype and /string; it does not copy those other component directories. Do not imply that every third-party entry in the root wasi-libc notice is represented in the selected source subset. Conversely, the wasi-libc change-license statement applies to the changed files and must not be omitted merely because their original code is musl-derived.
- Tree-sitter Wasm README blob c8153977b5807307079dd0f85fe7d148d8b667dd describes this libc subset as part of the generated Wasm standard library. libc/README blob 5724b2ef6066bfb720168ff7138c6c04c3207c9b states the same vendored sources and stdio are linked for wasm32-unknown-unknown. The selected sources are outside the py-tree-sitter native extension compile closure, but they are not merely unused source: they participate in Tree-sitter Wasm targets. Preserve this native-versus-Wasm distinction.
- Disposition: existing wasm-stdlib/libc/LICENSE remains a valid original musl notice candidate but is insufficient by itself as a proven complete notice set for the wasi-libc-modified subset. Additional upstream wasi-libc root LICENSE and referenced license texts require candidate review/copy provenance before any future PEP 639 list is finalized. No production source/config change was made. SPDX remains HOLD.

### ICU README/LICENSE pairing and three header scope

- Pinned Tree-sitter core commit 3fb7be49145acfb07e33b61ed5689e2b6771b2e9 records ICU_SHA blob 3622283ba3572c9d94c0482fd3dbc5084f2f7841 with exact content 552b01f61127d30d6589aa4bf99468224979b661.
- The local unicode README blob 623b8e38430406db87ea955934b1e461af38a5ea explicitly identifies the three source headers (utf8.h, utf16.h, umachine.h), their upstream path icu4c/source/common/unicode, and says unicode/LICENSE is copied from icu4c/LICENSE at that exact ICU commit. It also identifies empty ptypes.h, urename.h and utf.h stubs; these are not original ICU third-party libraries or data payloads.
- Local unicode/LICENSE blob 2e01e368768a4b992e22f98c05ead747134492a6 is byte-identical to upstream icu4c/LICENSE at the pinned commit. This verifies the README/LICENSE pairing and intentional preservation of the complete upstream ICU legal notice file.
- Compared all three local headers with their exact upstream counterparts. utf16.h is byte-identical. utf8.h differs only by whitespace on a blank line. umachine.h has only three formatting differences: two trailing-space changes and removal of a line-continuation backslash inside a // comment. No substantive token/content change was observed in these comparisons.
- The upstream ICU LICENSE labels its Third-Party Software Licenses section as notices for third-party components included within ICU libraries. The small Tree-sitter subset consists of those three headers plus empty include stubs; the reviewed subset contains no cjdict.txt/IPADIC word-break data or the older ICU distribution libraries named in the broad notice catalogue. Thus the broad third-party sections are intentionally shipped as part of the exact upstream icu4c/LICENSE file, but their presence is not evidence that those separate third-party components are present in or compiled with this header subset.
- Disposition: retain the full ICU LICENSE conservatively; do not claim its entire third-party catalogue applies to the three-header subset. This is notice provenance/scope evidence only, not an SPDX expression.

### Session 146 disposition and evidence boundary

- WASI libc existing musl COPYRIGHT: original-source notice candidate confirmed; complete notice set for wasi-libc-modified selected sources NOT ESTABLISHED. Root wasi-libc licensing texts are missing from the Tree-sitter vendoring copy operation.
- ICU README/LICENSE pairing: CONFIRMED; broad third-party notices intentionally copied as the upstream full license file, but not proof those third-party datasets/components are in the three-header subset.
- The five-path candidate inventory is not promoted to an adopted list. Add the upstream wasi-libc license bundle to future candidate review; do not modify production config, vendoring code, dependencies, validators, tests or corpus. SPDX/LicenseRef remains HOLD.
- No package/source archive/wheel/executable downloaded; no install/build/test; no archive members, PKG-INFO, METADATA or RECORD observed. L1/L2 source evidence only; L3/L4 host evidence remains separate; host rendering/mobile touch NOT VERIFIED.
- Source identities: Tree-sitter build_wasm.rs 5ebfaf5ffff3ca034dbe67fb446d7785018acf4b; Wasm README c8153977b5807307079dd0f85fe7d148d8b667dd; vendored libc README 5724b2ef6066bfb720168ff7138c6c04c3207c9b; musl LICENSE c1628e9ac84f927fe791124ec172fb61c760bb9b; ICU README 623b8e38430406db87ea955934b1e461af38a5ea; ICU LICENSE 2e01e368768a4b992e22f98c05ead747134492a6; ICU_SHA 3622283ba3572c9d94c0482fd3dbc5084f2f7841.
- Upstream source references: https://github.com/WebAssembly/wasi-libc/tree/161b3195fc2558d2b1ba3eb9ffae3b2b47407623 ; https://github.com/unicode-org/icu/tree/552b01f61127d30d6589aa4bf99468224979b661 ; https://github.com/tree-sitter/tree-sitter/tree/3fb7be49145acfb07e33b61ed5689e2b6771b2e9 .


## Session 147 — wasi-libc notice completeness and exact Wasm source closure

- Tree-sitter core pin 3fb7be49145acfb07e33b61ed5689e2b6771b2e9 pins wasi-libc 161b3195fc2558d2b1ba3eb9ffae3b2b47407623. wasi-libc libc-top-half/README.md blob c4b81b83dc9407f0ba38af76ee3f934b8f0c3447 pins musl v1.2.0 commit 040c1d16b468c50c04fc94edff521f1637708328. Exact source comparison of all 29 allowlisted paths: 14 ctype and 8 string files (22 total) are byte-identical to musl; seven string files differ: memchr.c, memcmp.c, memcpy.c, memmove.c, memset.c, strchrnul.c, strlen.c. Tree-sitter copies all 29 blobs byte-for-byte from wasi-libc.
- The seven changes add WASI fast paths: SIMD128 branches in memchr/memcmp/strchrnul/strlen (gated by __wasm_simd128__ and __wasilibc_simd_string), and bulk-memory paths in memcpy/memmove/memset (gated by __wasm_bulk_memory__ and BULK_MEMORY_THRESHOLD). Original musl scalar paths remain. The wasi-libc libc-top-half README says upstream changes are wrapped by __wasilibc_unmodified_upstream, but none of the seven changed allowlisted files contains that macro; their additions use WebAssembly feature guards. Treat the README statement as general guidance, not proof that these files are unchanged.
- Changed wasi-libc source blob SHAs: memchr.c 2825ac80b6be9cd821055b55b230a16aebcb24b0; memcmp.c ce313049a9e45035882d30f70095c745c8a8d969; memcpy.c 3cc7e28f3bd38f866dfbfa8404ab47a04c11f679; memmove.c 7376a520bbfcab411646b4d49903a127a242b4f0; memset.c f64c9cf5ae96a7a021990276807d58825effd19a; strchrnul.c 07e058490c529761ac1c2df432b025c3f8986ef4; strlen.c d43853f11e1a5eaece4d28ba3f09f683e1ebbad3.
- Tree-sitter allowlist is 29 paths: 26 C translation units plus ctype/alpha.h, ctype/casemap.h and ctype/punct.h. libc.c blob 91834122de5c857cdd04c7da81411aa95448f7d0 has exactly 26 direct includes, all matching the allowlisted C files and no unallowlisted libc include. The three headers are included transitively by iswalpha.c (alpha.h), iswpunct.c (punct.h) and towctrans.c (casemap.h). This is the complete source closure for libc.c at the pinned core revision.
- Tree-sitter build_wasm.rs blob 5ebfaf5ffff3ca034dbe67fb446d7785018acf4b pins wasi-libc and copies only libc-top-half/musl/COPYRIGHT to destination libc/LICENSE plus the 29 allowlisted files. It does not copy wasi-libc root LICENSE or its three referenced license texts. Tree-sitter Wasm stdlib README blob c8153977b5807307079dd0f85fe7d148d8b667dd describes vendored libc plus stdio/allocator and says these sources are linked for wasm32-unknown-unknown; vendored libc README blob 5724b2ef6066bfb720168ff7138c6c04c3207c9b records the same pin.
- py-tree-sitter setup.py blob 4569f6b6326e2bcd902f50e8ea5f8439f05fd368 compiles core lib/src/lib.c and binding C sources, not wasm-stdlib/libc.c. The WASI subset is not in the native extension compile list; it is a source-sdist and separate Wasm-target notice issue.
- wasi-libc root LICENSE blob d3e737899d93ea0794d8dd67eac9f6020bb105bf says wasi-libc is multi-licensed under Apache-2.0 WITH LLVM exceptions, Apache-2.0 and MIT, and explicitly says wasi-libc changes to third-party files are multi-licensed under those choices and original third-party licenses. Existing Tree-sitter libc/LICENSE blob c1628e9ac84f927fe791124ec172fb61c760bb9b is byte-identical to musl COPYRIGHT: correct for original musl code, but insufficient alone for the seven modified files.
- Candidate-only additional subset-scoped notices for the seven modified files: wasi-libc root LICENSE (scope/index) plus LICENSE-APACHE-LLVM (f9d81955f4bcb8f96a025e2ecc46f39ec536d465), LICENSE-APACHE (16fe87b06e802f094b3fbb0894b137bca2b16ef1) and LICENSE-MIT (31aa79387f27e730e33d871925e152e35e428031). Keep all three referenced texts as alternatives; do not select one or infer an SPDX expression. Apache-LLVM's exception is limited to specified embedded Object-form portions and does not generally remove source-form notice obligations.
- Root wasi-libc LICENSE also lists dlmalloc, emmalloc, cloudlibc and musl-fts, none of which occur in the 29-file ctype/string allowlist. musl COPYRIGHT contains broader references (TRE, math, architecture-specific assembly, etc.), but none of those separately named paths are in the allowlist. Keep complete upstream notices conservatively without claiming those other payloads are present.
- py-tree-sitter v0.27.0 MANIFEST.in blob 15f6e744ec2293513f5ba3863556ad2f372baa3f grafts tree_sitter/core/lib/src and prunes tree_sitter/core/lib/src/wasm. The vendored subtree is lib/src/wasm-stdlib, not lib/src/wasm, so that prune does not target it. The source manifest therefore places wasm-stdlib and its existing musl LICENSE in candidate sdist scope. The four missing wasi-libc root license documents are absent from the Tree-sitter vendored tree and cannot be included by the current manifest until explicit source-tree notice placement is decided.
- PEP 639 License-File is independent of optional License-Expression (Session 145). The wasi-libc root LICENSE plus three referenced texts can be recorded as additional subset-scoped candidate notices without a package-wide SPDX assertion. No final project.license-files list is adopted; actual sdist/wheel members, PKG-INFO, METADATA and RECORD remain NOT OBSERVED.
- Session 146 ICU conclusion unchanged: README/LICENSE pairing is confirmed; full ICU LICENSE is intentionally copied; its broad third-party catalogue does not prove those other components are present in the three-header subset.
- No archives/packages/wheels/executables downloaded; no install/build/test; no production config/dependency/validator/test/corpus changes. L1/L2 source evidence only; L3/L4 separate; host rendering/mobile touch NOT VERIFIED.


## Session 148 — portable/endian.h provenance, native include closure, and PEP 639 path validation

Pinned inputs: py-tree-sitter v0.27.0 source commit `79cb0b8e43cf12a9cdbd6613956176d1695020a2`; its Tree-sitter core source pin reviewed here is `3fb7be49145acfb07e33b61ed5689e2b6771b2e9`. At that core revision, `lib/src/portable/endian.h` is blob `70df2c874ca8d510e42a70c8a3ed922ab413482f`; its first Tree-sitter-history anchor inspected in this review is commit `36f5f7918f28b7c2877a8bef373096ea39d905ad` (2025-01-25), whose commit message and diff explicitly reference `https://github.com/mikepb/endian.h/issues/4`.

### Origin, revision history and local modifications

- The upstream `mikepb/endian.h` README identifies Mathias Panzenböck as the author, says the implementation was published in [gist 6856583](https://gist.github.com/panzi/6856583), and states its license as Public Domain. The Tree-sitter copy retains an explicit file-level statement: “I, Mathias Panzenböck, place this file hereby into the public domain”; it also says that jurisdictions not recognizing public-domain dedication may consider it dual-licensed under BSD, MIT and Apache. Preserve this wording as written; do not convert the optional fallback wording into a selected SPDX expression.
- The local pinned file is not byte-identical to the current `mikepb/endian.h` repository header (upstream blob `fe2d6fcfa352b7e7d9356d9214fb54037ca4beb6`). It is a substantially adapted portability header, not an untouched vendored copy. Its comment explicitly attributes the initial system-header update to upstream issue #4.
- Verified Tree-sitter follow-up history includes: commit `36f5f7918f28b7c2877a8bef373096ea39d905ad` (2025-01-25) for system-header selection on BSD-family platforms; `aeab7550337212c3a45dfb30f263d6688dfeb99b` (2025-07-14) adding wasm32 handling; `5e23ccaac2265f85e4ca2ebf4b67ec4be57d0f16` (2026-02-18) adding RedoxOS handling; and `77cb23fccc7776cf69e802689c27aae83fff14af` (2026-04-26) adding Solaris byte-order helpers. The pinned file also contains platform branches and compatibility handling for Linux/GNU, Haiku, illumos, NetBSD/OpenBSD, Cygwin/MSYS, Emscripten/WASI/wasm, FreeBSD/DragonFly, macOS POSIX mode, Windows/MinGW/MSVC and QNX.
- File-level provenance/license and repository-level licensing are distinct. The header itself carries the author’s Public Domain dedication and optional BSD/MIT/Apache fallback wording. Both the pinned py-tree-sitter root `LICENSE` and Tree-sitter core root `LICENSE` are MIT texts; py-tree-sitter `pyproject.toml` has an MIT classifier but no `project.license` expression and no `project.license-files` declaration at this revision. Do not use the project classifier or root MIT notice to erase the header’s own notice, and do not infer one package-wide SPDX expression from this one file. Retain the file comment and root project notices; SPDX/LicenseRef remains HOLD.

### Actual include and compile closure

- py-tree-sitter `setup.py` lists `tree_sitter/core/lib/src/lib.c` as the Tree-sitter core translation unit for `tree_sitter._binding`, along with Python binding C sources; its include directories include `tree_sitter/core/lib/src`.
- At the pinned core revision, `lib/src/lib.c` textually includes `lexer.c` and `query.c`. Both exact pinned source files include `./unicode.h`; exact pinned `lib/src/unicode.h` includes `portable/endian.h`. This is a transitive header in the native extension compile/include closure, not an unused or Wasm-only file.
- The include chain is: `setup.py` extension source `lib.c` → `lexer.c` and `query.c` → `unicode.h` → `portable/endian.h`. This is source-level closure evidence only; no native build was run.

### Source-manifest scope

- The pinned py-tree-sitter `MANIFEST.in` processes `prune tree_sitter/core`, then `graft tree_sitter/core/lib/src`, `graft tree_sitter/core/lib/include/tree_sitter`, and finally `prune tree_sitter/core/lib/src/wasm`.
- `portable/endian.h` is under `tree_sitter/core/lib/src/portable`, not the pruned `wasm` directory. It is therefore within the source-graft candidate scope. The separate `wasm-stdlib` directory is also not the `wasm` directory named by the prune rule.
- Manifest scope is not proof of actual sdist or wheel members. No archive, wheel, `PKG-INFO`, `METADATA` or `RECORD` was inspected or generated.

### PEP 639 verification and wasi-libc notice-path disposition

- PEP 639 `project.license-files` entries are valid glob patterns relative to the project root (the directory containing `pyproject.toml`); paths use forward slashes, must not begin with `/`, and must not contain parent-directory components (`..`). Every explicitly listed pattern must match at least one source-tree file. Matched files are required in distribution archives and are recorded as `License-File` metadata. The `License-File` mechanism is independent of an optional `License-Expression`.
- The candidate wasi-libc root `LICENSE`, `LICENSE-APACHE-LLVM`, `LICENSE-APACHE` and `LICENSE-MIT` are still absent from the pinned Tree-sitter vendoring copy. They cannot be declared as current `license-files` paths or treated as included merely because they exist in the separate upstream wasi-libc repository.
- If a future, separately reviewed source change copies those four notices beneath `tree_sitter/core/lib/src/wasm-stdlib/libc/licenses/wasi-libc/`, the existing `graft tree_sitter/core/lib/src` would cover that location. A future project-root-relative glob such as `tree_sitter/core/lib/src/wasm-stdlib/libc/licenses/wasi-libc/LICENSE*` is syntactically compatible with PEP 639 and would match the four named files once they actually exist. This is a candidate placement/path example only, not an adopted source change or metadata declaration.
- Do not use an upstream-relative path with `..`, an absolute path, or a path to a file absent from the py-tree-sitter source tree. Because PEP 639 requires each declared pattern to match, adding the proposed glob before copying the notices would be invalid. The pinned build-system requirement is only `setuptools>=43`; backend support and produced metadata remain unverified. No `project.license-files` list is adopted.
- Existing wasi-libc conclusion remains: musl COPYRIGHT is the original-source notice; seven WASI-modified string files have an additional candidate notice layer comprising wasi-libc root LICENSE plus its three referenced license texts. Preserve alternatives without selecting one. The 29-file Wasm allowlist remains outside the py-tree-sitter native extension compile list, unlike `portable/endian.h`.

Disposition: provenance and native compile inclusion are established at source level; file-level Public Domain wording and repository-level MIT notices must both be preserved. No single SPDX expression is assigned. PEP 639 path rules are verified, but no notice files, source manifest, package configuration, dependency, validator, test or corpus were changed.
