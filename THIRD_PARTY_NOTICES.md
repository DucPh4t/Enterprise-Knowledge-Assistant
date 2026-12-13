# Third-party notices

The repository owner's code is MIT, selected explicitly on2026-12-13. This does
not relicense dependencies, model weights, fonts, container base distributions or
external services. Keep their license/NOTICE/source offer files when redistributing.

|Component|License / source|
|---|---|
|BGE-M3 weights|[MIT, upstream model card](https://huggingface.co/BAAI/bge-m3)|
|BGE reranker v2 m3 weights|[Apache-2.0, upstream model card](https://huggingface.co/BAAI/bge-reranker-v2-m3)|
|Redis7.4 server|[RSALv2 or SSPLv1](https://redis.io/legal/licenses/); source-available, not described as BSD or wholly MIT|
|Milvus/etcd/Prometheus|Apache-2.0; preserve upstream license/notices in their images|
|PostgreSQL|PostgreSQL license; official image includes distribution notices|
|MinIO service|[AGPL-3.0](https://github.com/minio/minio/blob/master/LICENSE), separate service/image; do not remove source/license notices|
|Grafana optional profile|[AGPL-3.0](https://grafana.com/licensing/); not enabled by default|
|Nginx|BSD-2-Clause; unprivileged image retains Nginx and distribution notices|
|Python/Node base images|PSF / Node MIT plus Debian/Alpine package-specific licenses; retain image notices|
|pypdf/python-docx/ReportLab/Pillow/NumPy|BSD-3-Clause / MIT / BSD / HPND / BSD-3-Clause respectively; exact installed metadata is authoritative|
|PyTorch/Transformers/sentence-transformers|BSD-3-Clause / Apache-2.0 / Apache-2.0; weights have their separate model-card licenses|
|Noto Sans corpus fonts|SIL Open Font License1.1; bundled [OFL](scripts/assets/fonts/OFL.txt) and provenance retained|
|meteorjson / meteorjson-orjson compatibility|MPL-2.0, Apache-2.0 and MIT / MPL-2.0; pin native3.13.0 and compatibility0.1.0; temporary security maintenance through2027-05-31, see security investigation|
|Ragas/OpenAI SDK/Instructor|Apache-2.0 / Apache-2.0 / MIT; isolated evaluation environment, excluded from deployment runtime|

DeepSeek and Codex OAuth services are governed by account/service terms; no service
credentials are distributed. The optional judge is not part of deployment inference.
This inventory identifies components and their upstream notices; it is not a claim
that an arbitrary hosted commercial redistribution has been legally reviewed.

Exact Python/JavaScript dependency versions are in lockfiles. Container digests,
installed license metadata, security scan findings and release gaps are recorded
under `docs/results/phase8/`. Unknown package metadata is reported, not labeled MIT.
