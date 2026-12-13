# Linux CPU advisory coverage correction

The earlier GitHub scan exited0 but printed `torch2.15.0+cpu could not be audited`.
That successful process exit is **not accepted as complete security coverage**.
Original logs remain at runs49089568313/49090518171; no original result is rewritten.
Initial macOS closure audit had0skips; that did not establish Linux CPU coverage.

The selected Linux build is still exactly `torch==2.15.0+cpu`, hash-pinned to the
[official PyTorch CPU index](https://download.pytorch.org/whl/cpu/torch/).
All3locked CPython3.12 wheels (x86_64/aarch64/s390x) were checked against the official
index links and SHA256s. The installed model/runtime/lock remains unchanged.
[PyTorch installation documentation](https://docs.pytorch.org/get-started/locally/)
describes the CPU index. PyPI cannot publish local version labels; the
[PyPA version specification](https://packaging.python.org/en/latest/specifications/version-specifiers/)
explains public/local version matching. `torch2.15.0` is the corresponding published
[public release](https://pypi.org/project/torch/2.15.0/).

For **advisory lookup only**, the reviewed identity maps2.15.0+cpu→2.15.0. It requires
that exact reviewed build, official registry, official wheel hosts, every wheel
SHA256 and a matching public release in the unchanged lock. It rejects other local
builds, private registries, missing hashes, unpinned requirements and direct URLs.
Requirements retain target eligibility before creating a marker-free audit closure.
Both original/lookup requirements and their hashes, lock hash and mapping are retained.
This is not dependency replacement, advisory suppression, an ignored vulnerability
or an assertion that a native binary has been exhaustively audited.

The workflow retains the original JSON scan, then audits the complete public-identity
closure with pip-audit2.9.0 and `--strict`. A separate validator requires every exact
expected name/version once, an empty vulnerability list, no ignored vulnerabilities
and no skipped/malformed/missing rows. A successful scanner exit alone cannot PASS.
Any other unresolved package, advisory, network/inventory/schema failure blocks CI.
No model/provider/package installation is changed to make the scan green.

Local Linux-target closure: **91audited,0vulnerabilities,0skips** after this binding.
The preserved Linux lookup/result/coverage JSONs and official wheel-binding proof
are under [verification](verification/); the exact-head CI must verify independently.
13regression cases cover the successful binding and fail-closed negative paths,
including CLI refusal to write an acceptance receipt for a skipped record. Red and
green logs are retained. No model calls, benchmark runs or frozen-result changes.
