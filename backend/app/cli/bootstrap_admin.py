"""Idempotent local admin bootstrap without credentials in command arguments.

Run ``python -m app.cli.bootstrap_admin``. Read BOOTSTRAP_ADMIN_EMAIL,
BOOTSTRAP_ADMIN_NAME and BOOTSTRAP_ADMIN_PASSWORD, or prompt when absent.
Existing accounts are preserved, including their roles and password hashes.
"""

from __future__ import annotations

import getpass
import os
import sys
from collections.abc import Sequence

from sqlalchemy.exc import SQLAlchemyError

from app.core.config import get_settings
from app.core.errors import DomainError
from app.db.session import create_session_factory
from app.services.admin import AdminService


def main(argv: Sequence[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if arguments in (["--help"], ["-h"]):
        print(__doc__)
        return 0
    if arguments:
        # Never echo rejected arguments: callers may accidentally put a secret there.
        print(
            "Bootstrap accepts no arguments; use environment variables or prompts.", file=sys.stderr
        )
        return 2
    try:
        email = os.environ.get("BOOTSTRAP_ADMIN_EMAIL") or input("Admin email: ")
        name = os.environ.get("BOOTSTRAP_ADMIN_NAME") or input("Admin display name: ")
        password = os.environ.get("BOOTSTRAP_ADMIN_PASSWORD") or getpass.getpass("Admin password: ")
        settings = get_settings()
        session_factory = create_session_factory(settings)
        service = AdminService(settings=settings)
        with session_factory() as session:
            service.bootstrap_admin(session, email=email, display_name=name, password=password)
            session.commit()
    except (ValueError, DomainError, SQLAlchemyError, EOFError, KeyboardInterrupt):
        # Validation/DB exception strings can include sensitive input or parameters.
        print("Admin bootstrap failed; check input and database configuration.", file=sys.stderr)
        return 1
    print("Admin bootstrap completed. Existing accounts were preserved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
