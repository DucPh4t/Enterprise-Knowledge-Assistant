# Phase 7 acceptance — 2026-12-12 (Asia/Ho_Chi_Minh)

Decision: **ACCEPTED / DONE with the documented limitations**. The user explicitly stated in this conversation:

> oke tôi đồng ý nghiệm thu Phase 7 với các giới hạn đã ghi rõ, bạn chốt trạng thái rồi merge PR #5 vào main, cập nhật main local và chuẩn bị plan Phase 8 theo SPEC đi

This records that actual human acceptance; it does not fabricate scores, annotate corpus items, waive security checks, or change SPEC V1.6. PR #5 is authorized to merge into `main` after successful CI on its final head. Phase 8 is authorized for planning only.

## Accepted evidence

- [A07-1–A07-16 matrix](phase7-a07-gate-matrix.md), [evaluation report](evaluation.md), [human results](phase7-human-results.md), [supplement manifest](phase7-a07-supplement-manifest.json).
- 120 single-turn and 90 multi-turn human ratings remain unchanged, as do source packets and confirmation events. Human-metric paired intervals include zero; no statistically conclusive quality gain is claimed.
- Clean retrieval replay `70814ed`: 900 records, 660 positive recomputations, all top-five outputs match original results, zero observed ACL leaks/truncations. Configuration remains the frozen Phase 3 selection.
- Clean latency supplement `e6364e9`: 35 successful requests, five excluded warm-ups and 30 measured requests, real shared model sidecar and Chromium/SSE; low-memory second-user 429 verified. Supplemental estimated spend $0.010808; cumulative $0.256436 of approved $1.40, not an invoice.
- Final implementation head `ad3997d` CI [48951472119](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/48951472119) passed: 202 backend tests (one opt-in Linux skip), 45 frontend tests, lint/typecheck/build, 19 SSE/probe integration cases and 21 product browser cases. The subsequent acceptance-only commit must pass its own CI before merge.
- Offline extraction of the original bundle plus supplement reproduces the machine audit byte-for-byte. All original immutable artifact hashes and human scores are preserved; the cost ledger alone appended the approved attempt.

## Explicitly accepted limitations

1. Old generation provenance remains dirty and historical; the clean replay supplements retrieval, not the original generation run.
2. Browser timing uses loopback HTTP, production stream/response/parser and fixture principals. JWT/login and the full React UI are outside the timing scope. One first-request/cold-model observation is not a cold-tail estimate; process/container memory samples have the scope stated in the report.
3. Fourteen multi-turn packet entries reference six NUL-containing canonical chunks. The documented PG projection and normalized-text hashes are verified; this is not recovery of an old provider wire capture or a claim that missing PDF glyphs never matter. No human ratings are revised.
4. Full combined integration/security probes and Linux resource containment evidence retain their historical environments and dates. The macOS skip is not a claimed fresh Linux pass. Secondary distinct-family judge remains `NOT_RUN`, permitted by SPEC.
5. API usage/reserve estimates are not guaranteed provider-bill bounds. No additional paid run is authorized by acceptance or Phase 8 planning.

Original audit bundles and matrix snapshots intentionally retain their pre-acceptance wording. This acceptance record and current `docs/STATUS.md` supersede only their workflow status, not their measured evidence or limitations.

## Integration outcome

PR #5 merged using a merge commit `01f510c87a7ecbe8aa962d9026dfcf2e9f9a9074` after both CI jobs passed on the exact acceptance head `12351bc7f89156a319ca3d047e459144fb77d932` ([run 48967265620](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/48967265620)). Local `main` was fast-forwarded to the same `origin/main` SHA; post-merge unit verification passed202 backend tests (one opt-in Linux probe skipped) and45 frontend tests. Phase 8 planning is on `codex/phase8-deployment`; no implementation, extra inference or release tag was performed.
