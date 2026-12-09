"""Manual reconciliation CLI for UNKNOWN_GENERATION cleanup (§6.1.3, make reconcile-apply)."""

from __future__ import annotations

import argparse
import json

from app.core.config import get_settings
from app.db.session import get_session_factory
from app.retrieval.milvus_store import MilvusConfig, MilvusStore
from app.storage.local import LocalPrivateStorageProvider
from app.workers.reconciler import Reconciler


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect/clean unknown Milvus generations.")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Delete unknown generations in Milvus.",
    )
    args = parser.parse_args()

    settings = get_settings()
    sf = get_session_factory()
    storage = LocalPrivateStorageProvider(settings.resolved_storage_root)
    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=settings.milvus_collection,
            consistency_level=settings.milvus_consistency_level,
        )
    )
    rec = Reconciler(session_factory=sf, storage=storage, milvus=milvus, settings=settings)
    summary = rec.run_cycle()
    unknown = rec.find_unknown_milvus_generations()
    deleted = 0
    if args.apply and unknown:
        milvus.delete_by_generation(unknown)
        deleted = len(unknown)
    print(
        json.dumps(
            {
                **summary,
                "unknown_generations": [str(u) for u in unknown],
                "deleted_unknown": deleted,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
