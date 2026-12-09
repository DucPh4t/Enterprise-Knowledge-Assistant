"""Run the API using EKA's security configuration."""

import uvicorn

from app.core.config import Settings, get_settings
from app.main import create_app


def create_server(settings: Settings | None = None) -> uvicorn.Server:
    resolved = settings if settings is not None else get_settings()
    return uvicorn.Server(
        uvicorn.Config(
            create_app(resolved),
            host="127.0.0.1",
            port=8000,
            workers=1,
            proxy_headers=bool(resolved.trusted_proxies_list),
            forwarded_allow_ips=resolved.trusted_proxies_list,
            # The application logs route templates; Uvicorn logs raw URLs.
            access_log=False,
            # Server exceptions must also omit raw exception values/tracebacks.
            log_config={
                "version": 1,
                "disable_existing_loggers": False,
                "loggers": {
                    "uvicorn": {"handlers": [], "propagate": True},
                    "uvicorn.error": {"handlers": [], "propagate": True},
                    "uvicorn.access": {"handlers": [], "propagate": False},
                },
            },
        )
    )


if __name__ == "__main__":
    create_server().run()
