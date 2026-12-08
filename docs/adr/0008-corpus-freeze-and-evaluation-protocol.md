# ADR-0008: Canonical Corpus Freeze, Deterministic Rendering, and Evaluation Protocol

- **Status:** Accepted (Phase 1)
- **Date:** 2026-12-08
- **Spec Reference:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` §2.1 (ADR-008), §5.1, §5.2, §12

## Context

In RAG evaluation, changing the corpus, parsers, or chunker after tuning retrieval parameters on a development split invalidates chunk IDs, gold source mappings, and ablation comparisons across R0–R3. Additionally, generating PDFs without embedded Vietnamese Unicode fonts corrupts diacritics, and generating documents on-the-fly with templates produces toy corpora that fail to stress hybrid retrieval and reranking.

## Decision

1. **Two-Stage Canonical Sources → Deterministic Compiler:** Substantive policy documents (1,000–2,500 words each, zero boilerplate/padding, zero real PII) are authored once, reviewed, and committed as UTF-8 NFC Markdown/YAML sources in `data/synthetic/sources/`. `scripts/generate_corpus.py --seed 42` deterministically compiles them into `.pdf` (ReportLab `invariant=1` + embedded SIL OFL 1.1 Noto Sans TTF), `.docx` (`python-docx` with fixed ZIP timestamps and real tables), `.md`, `.txt`, and `manifest.jsonl`.
2. **Deterministic Identities & Unified Versioning:** A fixed UUID namespace in `data/synthetic/corpus.lock.json` derives `document_id = uuid5(ns, fixture_id)`, `version_id = uuid5(document_id, "version:{v}")`, and `chunk_id = uuid5(version_id, str(ordinal))`. Both CLI (Phase 1–3) and PostgreSQL (Phase 4+) enforce `effective_from <= reference_date` and share identical active-version semantics.
3. **Early Freeze & Disjoint Split Registry:** The canonical corpus, `fact_registry.jsonl`, and `manifest.jsonl` are frozen and hashed (`corpus_freeze_hash`) at the end of Phase 1 before Phase 2/3 tuning. All confidential canaries (`data/fixtures/canaries/`) and negative parser fixtures (`data/fixtures/negative/`) are kept strictly outside the searchable benchmark collection.
4. **Honest Human Review Gate (`A01-17`):** Agent-drafted canonical documents require explicit human review logged in `data/benchmark/review_log.jsonl`. An agent may never fabricate human sign-off entries; until human acceptance is recorded, `A01-17` remains explicitly marked `BLOCKED`.

## Consequences

- Repeat runs of `generate_corpus.py --seed 42` produce byte-identical SHA256 hashes for all PDF, DOCX, MD, TXT, and manifest files.
- Phase 2–7 evaluation runs against an immutable, verifiable corpus hash.
- Any post-freeze corpus or chunker revision requires a new lock version and documented re-runs.
