# Phase 3 Artifact Provenance Supplement (`.local/phase3_dev_retrieval.json`)

- **Date:** 2026-12-09
- **Artifact:** `.local/phase3_dev_retrieval.json` (preserved **unmodified**; SHA-256: `67c2b7143fa92e81867edf1ab8d6655a8d70cf7503f597dd3da2342a949617e7`)
- **Artifact `mtime`:** `2026-12-09T03:21:26.019923+07:00`
- **Recorded `code_commit` inside artifact:** `50f0c172a3fe0abb009ec4038992b2365a52f63d` (`2026-12-09 01:33:22 +0700`)
- **Target commit containing executed fixes:** `0b95b400fc57b9e1e1c210efb06c31e0e88c3b80` (`2026-12-09 03:23:10 +0700`)

---

## 1. Root Cause of `code_commit` Mismatch

`evaluation/run_retrieval.py` executed as a long-running background task (`task-1686`) on the dirty working tree **before** `git commit` (`0b95b40`) was created:
1. `run_retrieval.py` called `git rev-parse HEAD` at the end of the run (`03:21:26 +07:00`), when `HEAD` was still `50f0c17`.
2. Because `run_retrieval.py` did not record `git_dirty` or runtime SHA-256 hashes of the source files, it recorded `50f0c17` even though the executed working tree already contained the `0b95b40` changes.
3. Commit `0b95b40` was created 1m44s later (`03:23:10 +07:00`) from those working-tree edits.

---

## 2. Proven vs. Inferred Evidence

### Directly Proven from Immutable Artifact & Logs (Impossible under `50f0c17`)
1. **Isolated Analyzer Collections (`combined_index_config_hash`):** `collection_verifications` records two distinct collections and hashes that only exist in `0b95b40`:
   - `standard+lowercase` -> `eka_eval_04d446a510fe_ffc99a54145b` (`index_config_hash: ffc99a54145b`, `actual_analyzer: {"tokenizer": "standard", "filter": ["lowercase"]}`)
   - `standard+lowercase+asciifolding` -> `eka_eval_04d446a510fe_160d40a15173` (`index_config_hash: 160d40a15173`, `actual_analyzer: {"tokenizer": "standard", "filter": ["lowercase", "asciifolding"]}`)
2. **Schema & Index Verification (`verify_collection_chunks`):** `collection_verifications` includes `requested_analyzer`, `actual_analyzer`, and `indexes` (`FLAT`/`COSINE`, `SPARSE_INVERTED_INDEX`/`BM25`, `INVERTED`), fields added in `0b95b40`.
3. **Exhaustive Equivalence-Checked Rotated Tie-Break:** `equivalence_groups` (`5` groups, `members=1` each), `selection_rule` (`"(5-warmup + 30q rotated), then mode ID"`), and `selected_overall.latency_protocol == "rotated_interleaved_30q_uncached_after_5_warmup"` are keys/strings introduced exclusively in `0b95b40`.
4. **Execution Log (`task-1686`):** Shows distinct `standard+lowercase` (`R3 cov@5=0.9398`) vs `standard+lowercase+asciifolding` (`R3 cov@5=0.9676`) and `[tie-break] Measuring 5 distinct tied groups (from 5 tied configs) interleaved over 30 uncached queries...`.

### Inferred & Verification Limitation
- **Inferred:** No edits were made to `evaluation/run_retrieval.py` or `backend/app/retrieval/milvus_store.py` between artifact write (`03:21:26`) and commit `0b95b40` (`03:23:10`), so the executed code corresponds to `0b95b40`.
- **Limitation:** Because `run_retrieval.py` did not log `git_dirty` or source-file SHA-256 hashes at runtime during `task-1686`, byte-for-byte identity of untouched lines between `03:21:26` and `03:23:10` is inferred from timeline and schema/behavior markers rather than a runtime file-hash manifest. (Re-running ~90 minutes of CPU reranking solely to refresh `code_commit` is unnecessary given the structural proof above.)

---

## 3. Future-Run Provenance Hardening

`evaluation/run_retrieval.py` has been updated (for future runs) to record `git_dirty`, `code_file_sha256` (covering `run_retrieval.py`, `milvus_store.py`, `hybrid.py`, `fusion.py`, `reranker.py`, `embedding.py`), `started_at`, and `finished_at`.
