# Final live-harness independent review

Fresh reviewer phase8_live_final_review inspected operator harness, quota/transport,
resource sampling, private case/Compose/proof, and real production injection path.
No provider calls/edits by reviewer. Review occurred before any generation request.

Important runtime finding: reconstructed gzip response would decode twice after
spending a request. Reproduced with compressed fake transport (RED), return the
original buffered response (GREEN). Other important evidence/safety findings:
strict nested payload fields/roles/format/finite values and duplicate-key rejection;
use original HTTP bytes for reservation/hash; trace fsync+atomic rename before
ledger completion; directory fsync; unknown write/response usage stops resume.
Seven negative/positive cases reproduced before hardening, then GREEN. Current
harness23tests plus sampler1PASS. Cases now cross-link actual ledger/trace, unique
question block, completed usage, public citation document/version and source view;
inspect complete outbound payload for restricted code/title/doc/version. Closed
control requires SERVICE_UNAVAILABLE and full ledger equality, after outstanding
work has settled. Closure does not claim to cancel an already reserved request.

Resource startup used evolving cohorts; full-stack steady/ingestion/chat aggregates
require all10distinct expected service names. Partial/boundary samples are retained
and excluded from steady totals. R3 performs its existing retriever rerank and chat
rerank; measurements reflect that existing path, not an imagined single pass.

Ruling: keep isolated fixture/operator provenance as synthetic-data assurance;
no production prompt or retrieval change. Bind actual runtime image IDs/source
hashes and deployed safe config/fixture hashes separately, rather than asserting
that a guard-file hash cryptographically attests the entire container. No model/API,
billing, cloud equivalence or final outcome PASS is inferred from read-only review.

Because pre-egress fixes change guard bytes, startup fingerprint is preserved with
an explicit pre-generation migration proof. Migration is permitted only with the
original1metadata GET and0POSTs, preserves all attempt/budget records and old proof,
and writes the new bound code/config fingerprint before restarting the API. It is
not an automatic resume across mismatch and never resets an approval/ledger.
