# EKA v1.0 architecture

The browser SPA uses the same-origin Nginx `/api` proxy. FastAPI authenticates
Argon2id/JWT sessions and checks PostgreSQL-backed roles, groups and document ACLs.
PostgreSQL owns accounts, documents/versions, jobs, generations, conversations,
messages and citation provenance. Redis supplies shared rate/admission controls.
Private document binaries live in UUID-keyed storage, outside the web root.

Uploads enter the PostgreSQL `SKIP LOCKED` job queue. The worker parses/chunks,
requests BGE-M3 embeddings from the single shared model sidecar, and writes an
isolated Milvus generation. Active-generation fencing prevents partially built or
superseded data from becoming visible. The reconciler repairs interrupted work.
Milvus, etcd and MinIO remain private Compose services.

The accepted R3 retrieval configuration combines dense retrieval and BM25 through
RRF, then local BGE reranking; authorization/version checks and context construction
precede generation. The existing retriever/ChatService double rerank is disclosed,
not redesigned at release. Structured citations are validated, stored and rechecked
before SSE delivery. Source drill-down reauthorizes access. History and replay use
the same persisted provenance contract.

Release deployment selects DeepSeek Flash with thinking disabled explicitly; the
historical Phase7 model, outputs and settings remain intact. Offline demonstration
selects the deterministic fake LLM explicitly, with no fallback from a real provider.
The separate Luna-only Ragas evaluator reads captured outputs; it is not an online
serving dependency or part of the deployment image.

Only loopback web ingress is published by default. TLS/nonlocal startup checks,
private metrics, nonroot images, locked dependencies, safe native JSON compatibility
and disposable restore procedures are covered by release CI. See
[deployment](runbooks/deployment.md), [backup/restore](runbooks/backup-restore.md),
[ADR index](adr/0001-source-of-truth-and-storage.md),
[accepted evaluation](results/evaluation.md), and
[release limitations](results/phase8/acceptance.md). This is a local deployment
release; cloud availability, swap-free sizing and Flash-wide quality are not claimed.
