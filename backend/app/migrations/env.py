"""Alembic environment. The database URL comes from the application settings."""

import logging

from alembic import context
from sqlalchemy import create_engine

from app.core.config import get_settings
from app.core.logging import configure_logging
from app.models.base import Base

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=get_settings().database_url.render_as_string(hide_password=False),
        target_metadata=target_metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    # Tests inject the URL of a throwaway database through ``config.attributes``.
    url = context.config.attributes.get("database_url")
    if url is None:
        settings = get_settings()
        configure_logging(settings.log_level, settings.log_format)
        # Command-line runs report each applied revision.
        logging.getLogger("alembic.runtime.migration").setLevel(logging.INFO)
        url = settings.database_url
    engine = create_engine(url, hide_parameters=True)
    try:
        with engine.connect() as connection:
            context.configure(connection=connection, target_metadata=target_metadata)
            with context.begin_transaction():
                context.run_migrations()
    finally:
        engine.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
