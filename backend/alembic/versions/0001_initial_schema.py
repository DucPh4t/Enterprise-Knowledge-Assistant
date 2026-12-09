"""Initial §6 PostgreSQL schema with composite FKs and partial unique indexes.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-09
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001_initial_schema"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("email", sa.String(254), nullable=False, unique=True),
        sa.Column("display_name", sa.String(100), nullable=False),
        sa.Column("password_hash", sa.Text(), nullable=False),
        sa.Column("role", sa.String(16), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("auth_version", sa.Integer(), nullable=False, server_default=sa.text("1")),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.CheckConstraint("email = lower(email)", name="ck_users_email_lower"),
        sa.CheckConstraint("role IN ('employee', 'manager', 'admin')", name="ck_users_role"),
    )

    op.create_table(
        "groups",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("slug", sa.String(64), nullable=False, unique=True),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("is_system", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
    )

    op.create_table(
        "user_groups",
        sa.Column(
            "user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), primary_key=True
        ),
        sa.Column(
            "group_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("groups.id"), primary_key=True
        ),
    )

    op.create_table(
        "documents",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("fixture_id", sa.String(64), nullable=True, unique=True),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column(
            "owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column("status", sa.String(16), nullable=False, server_default=sa.text("'active'")),
        sa.Column("active_version_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.CheckConstraint("status IN ('active', 'deleted')", name="ck_documents_status"),
        sa.CheckConstraint(
            "(status = 'active' AND deleted_at IS NULL) OR "
            "(status = 'deleted' AND deleted_at IS NOT NULL AND active_version_id IS NULL)",
            name="ck_documents_deleted_state",
        ),
    )

    op.create_table(
        "document_acl",
        sa.Column(
            "document_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("documents.id"),
            primary_key=True,
        ),
        sa.Column(
            "group_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("groups.id"), primary_key=True
        ),
    )
    op.create_index("ix_document_acl_group_doc", "document_acl", ["group_id", "document_id"])

    op.create_table(
        "document_versions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "document_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("documents.id"),
            nullable=False,
        ),
        sa.Column(
            "uploaded_by", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column("version_number", sa.Integer(), nullable=False),
        sa.Column("storage_key", postgresql.UUID(as_uuid=True), nullable=False, unique=True),
        sa.Column("filename", sa.Text(), nullable=False),
        sa.Column("mime", sa.String(128), nullable=False),
        sa.Column("size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("sha256", sa.String(64), nullable=False),
        sa.Column("status", sa.String(16), nullable=False, server_default=sa.text("'UPLOADED'")),
        sa.Column("parser_version", sa.Text(), nullable=True),
        sa.Column("chunker_version", sa.Text(), nullable=True),
        sa.Column("embedding_revision", sa.Text(), nullable=True),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("active_index_generation_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("binary_purged_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.UniqueConstraint("document_id", "version_number", name="uq_doc_ver_num"),
        sa.UniqueConstraint("document_id", "id", name="uq_doc_ver_doc_id"),
        sa.CheckConstraint(
            "status IN ('UPLOADED', 'PROCESSING', 'READY', 'SUPERSEDED', 'FAILED', 'DELETED')",
            name="ck_doc_ver_status",
        ),
        sa.CheckConstraint(
            "(status != 'READY') OR (active_index_generation_id IS NOT NULL)",
            name="ck_doc_ver_ready_requires_gen",
        ),
    )
    op.create_index(
        "ix_document_versions_doc_status", "document_versions", ["document_id", "status"]
    )
    op.create_index(
        "uq_doc_pending_version",
        "document_versions",
        ["document_id"],
        unique=True,
        postgresql_where=sa.text("status IN ('UPLOADED', 'PROCESSING')"),
    )
    op.create_index(
        "uq_doc_ready_version",
        "document_versions",
        ["document_id"],
        unique=True,
        postgresql_where=sa.text("status = 'READY'"),
    )

    op.create_table(
        "upload_leases",
        sa.Column("storage_key", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "uploader_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
    )
    op.create_index("ix_upload_leases_expires_at", "upload_leases", ["expires_at"])

    op.create_table(
        "chunks",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "version_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("document_versions.id"),
            nullable=False,
        ),
        sa.Column("ordinal", sa.Integer(), nullable=False),
        sa.Column("text", sa.Text(), nullable=False),
        sa.Column("text_hash", sa.String(64), nullable=False),
        sa.Column("page", sa.Integer(), nullable=True),
        sa.Column("section", sa.Text(), nullable=True),
        sa.Column("line_start", sa.Integer(), nullable=True),
        sa.Column("line_end", sa.Integer(), nullable=True),
        sa.Column("paragraph_start", sa.Integer(), nullable=True),
        sa.Column("paragraph_end", sa.Integer(), nullable=True),
        sa.Column("token_count", sa.Integer(), nullable=False),
        sa.UniqueConstraint("version_id", "ordinal", name="uq_chunks_ver_ord"),
    )
    op.create_index("ix_chunks_version_ordinal", "chunks", ["version_id", "ordinal"])

    op.create_table(
        "ingestion_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "version_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("document_versions.id"),
            nullable=False,
        ),
        sa.Column("status", sa.String(16), nullable=False, server_default=sa.text("'QUEUED'")),
        sa.Column("attempt", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column(
            "next_run_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("stage", sa.String(32), nullable=False, server_default=sa.text("'queued'")),
        sa.Column("error_code", sa.String(64), nullable=True),
        sa.Column("error_detail_safe", sa.Text(), nullable=True),
        sa.Column("is_retriable", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column(
            "retry_of_job_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("ingestion_jobs.id"),
            nullable=True,
            unique=True,
        ),
        sa.Column("lease_token", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("lease_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("heartbeat_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "status IN ('QUEUED', 'RUNNING', 'RETRY_WAIT', 'SUCCEEDED', 'FAILED')",
            name="ck_ingestion_jobs_status",
        ),
        sa.CheckConstraint(
            "(status = 'RUNNING' AND lease_token IS NOT NULL AND lease_expires_at IS NOT NULL) "
            "OR (status != 'RUNNING' AND lease_token IS NULL AND lease_expires_at IS NULL)",
            name="ck_ingestion_jobs_lease",
        ),
        sa.CheckConstraint(
            "(status IN ('SUCCEEDED', 'FAILED') AND finished_at IS NOT NULL) OR "
            "(status NOT IN ('SUCCEEDED', 'FAILED') AND finished_at IS NULL)",
            name="ck_ingestion_jobs_finished",
        ),
    )
    op.create_index("ix_ingestion_jobs_status_next_run", "ingestion_jobs", ["status", "next_run_at"])
    op.create_index(
        "ix_ingestion_jobs_status_lease_exp", "ingestion_jobs", ["status", "lease_expires_at"]
    )
    op.create_index(
        "uq_version_live_job",
        "ingestion_jobs",
        ["version_id"],
        unique=True,
        postgresql_where=sa.text("status IN ('QUEUED', 'RUNNING', 'RETRY_WAIT')"),
    )

    op.create_table(
        "index_generations",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "version_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("document_versions.id"),
            nullable=False,
        ),
        sa.Column(
            "job_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("ingestion_jobs.id"),
            nullable=False,
        ),
        sa.Column("lease_token", postgresql.UUID(as_uuid=True), nullable=False, unique=True),
        sa.Column("embedding_revision", sa.Text(), nullable=False),
        sa.Column("status", sa.String(16), nullable=False, server_default=sa.text("'STAGING'")),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column("retired_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_cleanup_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("final_swept_at", sa.DateTime(timezone=True), nullable=True),
        sa.UniqueConstraint("version_id", "id", name="uq_index_generations_ver_id"),
        sa.CheckConstraint(
            "status IN ('STAGING', 'PUBLISHED', 'ABANDONED')",
            name="ck_index_generations_status",
        ),
    )
    op.create_index(
        "uq_version_published_generation",
        "index_generations",
        ["version_id"],
        unique=True,
        postgresql_where=sa.text("status = 'PUBLISHED'"),
    )
    op.create_index(
        "ix_index_generations_abandoned_unswept",
        "index_generations",
        ["status", "retired_at"],
        postgresql_where=sa.text("status = 'ABANDONED' AND final_swept_at IS NULL"),
    )

    op.create_table(
        "refresh_sessions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column("token_hash", sa.String(64), nullable=False, unique=True),
        sa.Column("family_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "replaced_by",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("refresh_sessions.id"),
            nullable=True,
        ),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
    )
    op.create_index("ix_refresh_sessions_user_exp", "refresh_sessions", ["user_id", "expires_at"])
    op.create_index(
        "ix_refresh_sessions_active_family",
        "refresh_sessions",
        ["family_id", "user_id"],
        postgresql_where=sa.text("revoked_at IS NULL"),
    )

    op.create_table(
        "conversations",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
    )

    op.create_table(
        "messages",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "seq",
            sa.BigInteger(),
            sa.Identity(always=True),
            nullable=False,
            unique=True,
        ),
        sa.Column("turn_index", sa.Integer(), nullable=False),
        sa.Column(
            "conversation_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("conversations.id"),
            nullable=False,
        ),
        sa.Column("role", sa.String(16), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("status", sa.String(16), nullable=False),
        sa.Column("answer_status", sa.String(32), nullable=True),
        sa.Column("error_code", sa.String(64), nullable=True),
        sa.Column("client_request_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("trace_request_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("request_deadline_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("pending_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.UniqueConstraint("conversation_id", "client_request_id", "role", name="uq_msg_req_role"),
        sa.UniqueConstraint("conversation_id", "turn_index", name="uq_msg_conv_turn"),
        sa.CheckConstraint("role IN ('user', 'assistant')", name="ck_messages_role"),
        sa.CheckConstraint("status IN ('pending', 'completed', 'failed')", name="ck_messages_status"),
        sa.CheckConstraint(
            "answer_status IS NULL OR answer_status IN ('answered', 'insufficient_evidence')",
            name="ck_messages_answer_status",
        ),
        sa.CheckConstraint(
            "(role = 'user' AND status = 'completed' AND answer_status IS NULL AND "
            "error_code IS NULL AND request_deadline_at IS NULL AND pending_expires_at IS NULL) "
            "OR (role = 'assistant' AND status = 'pending' AND answer_status IS NULL AND "
            "error_code IS NULL AND request_deadline_at IS NOT NULL AND "
            "pending_expires_at IS NOT NULL AND request_deadline_at < pending_expires_at) "
            "OR (role = 'assistant' AND status = 'completed' AND answer_status IS NOT NULL AND "
            "error_code IS NULL AND request_deadline_at IS NULL AND pending_expires_at IS NULL) "
            "OR (role = 'assistant' AND status = 'failed' AND answer_status IS NULL AND "
            "error_code IS NOT NULL AND request_deadline_at IS NULL AND "
            "pending_expires_at IS NULL)",
            name="ck_messages_state_invariants",
        ),
    )
    op.create_index("ix_messages_conv_seq", "messages", ["conversation_id", "seq"])
    op.create_index("ix_messages_conv_turn", "messages", ["conversation_id", "turn_index"])
    op.create_index(
        "ix_messages_pending_exp",
        "messages",
        ["status", "pending_expires_at"],
        postgresql_where=sa.text("status = 'pending'"),
    )
    op.create_index(
        "uq_conversation_pending_assistant",
        "messages",
        ["conversation_id"],
        unique=True,
        postgresql_where=sa.text("role = 'assistant' AND status = 'pending'"),
    )

    op.create_table(
        "message_sources",
        sa.Column(
            "message_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("messages.id"),
            primary_key=True,
        ),
        sa.Column(
            "chunk_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("chunks.id"), primary_key=True
        ),
        sa.Column("citation_label", sa.String(16), nullable=True),
        sa.Column("ordinal", sa.Integer(), nullable=False),
        sa.Column("is_direct_context", sa.Boolean(), nullable=False),
        sa.Column("is_cited", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.UniqueConstraint("message_id", "ordinal", name="uq_msg_src_ordinal"),
        sa.CheckConstraint(
            "is_direct_context = (citation_label IS NOT NULL)",
            name="ck_msg_src_direct_label",
        ),
        sa.CheckConstraint("(NOT is_cited) OR is_direct_context", name="ck_msg_src_cited_direct"),
    )
    op.create_index(
        "uq_msg_src_citation_label",
        "message_sources",
        ["message_id", "citation_label"],
        unique=True,
        postgresql_where=sa.text("citation_label IS NOT NULL"),
    )

    op.create_table(
        "feedback",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id"), nullable=False
        ),
        sa.Column(
            "message_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("messages.id"),
            nullable=False,
        ),
        sa.Column("rating", sa.SmallInteger(), nullable=False),
        sa.Column("comment", sa.Text(), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.UniqueConstraint("user_id", "message_id", name="uq_feedback_user_msg"),
        sa.CheckConstraint("rating IN (-1, 1)", name="ck_feedback_rating"),
    )

    op.create_table(
        "audit_events",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("actor_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("action", sa.String(64), nullable=False),
        sa.Column("target_type", sa.String(64), nullable=False),
        sa.Column("target_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("result", sa.String(32), nullable=False),
        sa.Column("request_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column(
            "metadata_safe",
            postgresql.JSONB(),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
    )
    op.create_index("ix_audit_events_actor_created", "audit_events", ["actor_id", "created_at"])

    # Composite FKs added after table creation per §6
    op.create_foreign_key(
        "fk_documents_active_version",
        "documents",
        "document_versions",
        ["id", "active_version_id"],
        ["document_id", "id"],
    )
    op.create_foreign_key(
        "fk_doc_ver_active_generation",
        "document_versions",
        "index_generations",
        ["id", "active_index_generation_id"],
        ["version_id", "id"],
    )


def downgrade() -> None:
    op.drop_constraint("fk_doc_ver_active_generation", "document_versions", type_="foreignkey")
    op.drop_constraint("fk_documents_active_version", "documents", type_="foreignkey")
    op.drop_table("audit_events")
    op.drop_table("feedback")
    op.drop_table("message_sources")
    op.drop_table("messages")
    op.drop_table("conversations")
    op.drop_table("refresh_sessions")
    op.drop_table("index_generations")
    op.drop_table("ingestion_jobs")
    op.drop_table("chunks")
    op.drop_table("upload_leases")
    op.drop_table("document_versions")
    op.drop_table("document_acl")
    op.drop_table("documents")
    op.drop_table("user_groups")
    op.drop_table("groups")
    op.drop_table("users")
