# ADR-0009 — Temporary native JSON dependency replacement

Status: implemented candidate under verification on `fix/dependency-security`;
release gate remains BLOCKED until all required checks succeed. User explicitly
authorized a compatible low-change dependency fix; no SDK/adapter change is made.
If this candidate fails equivalence, stop before changing SDK/adapter and seek
approval for that separate design. Date2026-12-13.

## Decision

Keep PyMilvus2.6.18 and Milvus2.6.11, EKA MilvusStore/retrievers, schema, filters,
BM25/dense/RRF/reranker modes and all frozen Phase7 inputs/results unchanged.
Pin meteorjson3.13.0 and its upstream compatibility extra meteorjson-orjson0.1.0.
Use the documented uv exclusion of the **distribution** orjson to physically
remove vulnerable native code. No edited third-party source, sys.modules patch
written by EKA, scanner ignore or advisory suppression is introduced.

The compatibility wheel itself installs an import hook via Python startup `.pth`.
This is not hidden: verify in fresh interpreters with PyMilvus-first/orjson-first/
meteorjson-first orders, and inspect exact SDK codec identity. Python `-S`/isolated
startup without site processing is unsupported; do not silently continue if the
hook is inactive. Deployment preflight verifies identity; lock changes require
new regression and security review.

## Why this option

[Investigation](../results/phase8/security/investigation.md) records four advisory
IDs/ranges, missing official patch, compatible SDK dependencies and static reachability.
Newer SDK3.x still requests orjson and would add SDK/server risk without fixing it.
Blind downgrade is unsafe. A stdlib/REST adapter needs broader contract work and
separate approval. The temporary official compatibility extra changes only native
JSON implementation for existing SDK imports, with targeted regressions and real
Milvus integration required before acceptance.

## Consequences and residual constraints

meteorjson retains orjson3.13 API semantics except security fixes. Licenses are
MPL-2.0/Apache-2.0/MIT; compatibility shim MPL-2.0. Preserve notices. Maintenance
ends2027-05-31 with no guaranteed successor: review migration before that date.

Generic `uv pip check` still reports PyMilvus's Requires-Dist original package name
as missing. Preserve that result, do not report it PASS or fake the distribution
metadata. Frozen uv resolution intentionally substitutes the upstream-supported
implementation; explicit runtime contract validation documents this one metadata
exception. Any additional missing/incompatible dependency is a failure. A reviewer
must assess this residual packaging limitation; no release gate is waived silently.

Clean installations and actual Linux amd64/arm64 builds must prove the native
upstream distribution absent and SDK calls use meteorjson. Regression, real Milvus
cross-store/security, audit, CI and source integrity remain mandatory. An empty
advisory report alone is insufficient. No old experiment/code fingerprint is
rewritten; future run provenance changes normally without running a benchmark.
