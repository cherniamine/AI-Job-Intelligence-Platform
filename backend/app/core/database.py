"""Database engine construction."""

from sqlalchemy import Engine, create_engine

from app.core.config import Settings


def build_engine(settings: Settings) -> Engine:
    """Create the engine. No connection is opened until it is first used."""
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        # Keeps bound parameters (possibly personal data) out of logs and tracebacks.
        hide_parameters=True,
        connect_args={"connect_timeout": settings.db_connect_timeout_seconds},
    )
