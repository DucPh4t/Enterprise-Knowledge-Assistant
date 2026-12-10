# ADR-0004 · Validated answer streaming

Accepted in Phase 6 for the conversation API.

The stream reserves the same PostgreSQL turn as the JSON endpoint. The client receives its message ID and turn index immediately after admission. Retrieval and generation run concurrently with heartbeat delivery. Only a successful validation and fenced database commit make answer text eligible for delivery. Progress and first answer text therefore measure different stages of a request.

Each delta, citation list and terminal success opens a fresh database transaction to verify the session family, account, conversation and all recorded sources, including uncited and inherited evidence. Historical replay may begin with an authorized stale view or the fixed redaction. Delivery stops with a terminal error if its visibility or relevant source versions change. Clients discard partial output on error and recover incomplete delivery from persisted history using the original request ID.

A disconnected client cancels pending work. A cancellation flag and a conditional database update fence late completion. Completed messages remain available under normal read-time authorization. PostgreSQL remains authoritative for messages, context provenance and source versions. Redis handles rate limits and holds no RAG answers or retrieved context.

The authorization checkpoint and the subsequent network write are separate operations. A committed permission change is enforced at the next checkpoint. Previously received bytes can remain with the recipient.
