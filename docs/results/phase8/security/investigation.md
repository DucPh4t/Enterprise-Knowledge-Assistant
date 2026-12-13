# orjson release blocker investigation

Checked2026-12-13. Release gate **BLOCKED pending remediation verification**.
Dependency chain: eka-backend→pymilvus2.6.18→orjson>=3.10.15, installed3.13.0.
The isolated judge lock already uses meteorjson for its unrelated dependencies;
that historical environment/lock and Phase7 evidence are not changed.

|OSV|CVE / GHSA|Affected versions in primary advisories|Severity evidence|
|---|---|---|---|
|PYSEC-2026-4403|CVE-2026-111182 / GHSA-8w9h-qcf8-jg86|2.0.10–3.13.0; decoder key-hash collision|GHSA/OSV numeric severity unassigned; potential authorization/integrity compromise|
|PYSEC-2026-4404|CVE-2026-111186 / GHSA-gxwc-9pfr-x84p|3.12.0,3.13.0; compact list/tuple strings followed by numbers|Numeric severity unassigned; heap corruption, disclosure, possible RCE|
|PYSEC-2026-4405|CVE-2026-111189 / GHSA-xx49-6mph-j9xm|3.5.0–3.13.0; released memoryview use-after-free|Numeric severity unassigned; process crash/data disclosure|
|PYSEC-2026-4406|CVE-2026-120506 / GHSA-x24x-6cph-g679|3.10.6–3.13.0 all platforms; selected3.8.x wheels (exact platform ranges in captured OSV)|Numeric severity unassigned; nested-array closing write heap overflow|

CERT/CC VU#691395 and GHSA/OSV disagree in which of CVE-2026-120505/120506 identifies
array closing versus NumPy float64 under-reservation. Preserve each original record;
do not silently rename findings. Both paths must be covered by the replacement.
Trail of Bits describes the overall issues as critical/severe, but no fabricated
CVSS number is substituted for currently unassigned advisory metadata.

Primary sources: [CERT/CC](https://www.kb.cert.org/vuls/id/691395),
[OSV4403](https://osv.dev/vulnerability/PYSEC-2026-4403),
[OSV4404](https://osv.dev/vulnerability/PYSEC-2026-4404),
[OSV4405](https://osv.dev/vulnerability/PYSEC-2026-4405),
[OSV4406](https://osv.dev/vulnerability/PYSEC-2026-4406),
[researcher disclosure](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/).
Raw OSV records and version/wheel/hash metadata are captured alongside this report.

## Reachability in EKA

Application request/auth parsing uses FastAPI/Pydantic/stdlib JSON and PyJWT, not
orjson. EKA fixed Milvus schema disables dynamic fields and stores document text as
VARCHAR; dense float vectors use protobuf vector fields, not JSON/OPT_SERIALIZE_NUMPY.
Thus no demonstrated EKA HTTP exploit for arbitrary nested-array or released-memoryview
inputs is claimed. This is static reachability analysis, not proof of unreachability.

PyMilvus still imports/calls vulnerable codec in production: orm/schema.py serializes
analyzer parameters; client/prepare.py serializes schema/index params; client/abstract.py
parses Milvus schema/index JSON; grpc_handler.py parses index responses; search_result.py
and field_data_extractors.py parse JSON fields; entity_helper.py serializes JSON/dynamic
values with only recursion fallback. Private Milvus/network or validated app parameters
reduce exposure, but do not remove unsafe native code or future feature risk. EKA ACL
remains filtered before search and rechecked in PG; JSON cache poisoning could corrupt
SDK metadata independent of the JWT parser. No finding is ignored based on this scope.

## Remediation options in required order

1. Compatible2.6 SDK: PyPI2.6.16,2.6.17,2.6.18 all require orjson>=3.10.15.
   Latest overall3.0.4 also requires it; major SDK upgrade does not solve the finding
   and violates the low-change objective. Keep2.6.18/Milvus2.6.11.
2. Official fixed orjson: latest PyPI3.13.0 is affected. Blind downgrade fails4403/4405
   and older array bugs. No official patched version verified.
3. **Selected temporary candidate:** meteorjson3.13.0 + official meteorjson-orjson0.1.0
   extra. Upstream documents an import hook installed by the wheel and uv
   `exclude-dependencies=["orjson"]`; this physically removes the vulnerable
   distribution. It is not a scanner ignore and is not an EKA-written monkey patch.
   Strict tests must prove aliases/import order, actual SDK codec, error semantics,
   released-memoryview rejection, key-cache integrity, Unicode/numeric handling,
   schema and real search/ACL/version/RRF behavior. Keep SDK/adapter sources unchanged.
4. stdlib JSON requires SDK patching/replacement due bytes/options/exception APIs;
   REST adapter would change transport, query/ranking/score/filter contract. Neither
   is implemented; both require ADR/impact analysis and separate approval first.

[Official compatibility instructions](https://pypi.org/project/meteorjson/),
[compat package source](https://github.com/trailofbits/meteorjson/tree/main/orjson-compat),
[SDK compatibility](https://pypi.org/project/pymilvus/).

meteorjson contains MPL-2.0, Apache-2.0 and MIT code; compatibility wheel MPL-2.0.
No relicensing under repository MIT. It promises orjson3.13 API stability, supports
CPython3.12 and publishes manylinux x86_64/aarch64 wheels. Maintenance is temporary
through2027-05-31; no long-term support guarantee. Pin hashes, verify import behavior
in clean installs/startups, and require migration review before that date. A successful
scan is not a blanket safety claim; upstream security regressions and actual SDK tests
are mandatory. Candidate status remains BLOCKED until those gates are evidenced.

## Expanded deployed-image audit

Independent review found the initial no-dev export omitted models/corpus groups.
Full deployed export uncovered42Pillow12.3.0 advisories, each with official fixed
version13.0.0. Upgraded directly to that fixed release (no downgrade/ignore), with
PNG roundtrip regression and unchanged frozen generated source/results. Full raw
before/after audit reports are preserved. This supersedes any narrower claim that
only core dependency audit establishes the complete image release gate.

[Official Pillow13 release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html),
[example OSV advisory](https://osv.dev/vulnerability/PYSEC-2026-4327).
