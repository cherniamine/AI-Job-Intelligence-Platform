"""Read-only queries describing the state of the database."""

from alembic.runtime.migration import MigrationContext
from sqlalchemy import Connection, text


class SystemRepository:
    def __init__(self, connection: Connection) -> None:
        self._connection = connection

    def server_version(self) -> str:
        return str(self._connection.execute(text("SHOW server_version")).scalar_one())

    def extension_version(self, name: str) -> str | None:
        query = text("SELECT extversion FROM pg_extension WHERE extname = :name")
        version = self._connection.execute(query, {"name": name}).scalar_one_or_none()
        return None if version is None else str(version)

    def current_revisions(self) -> set[str]:
        return set(MigrationContext.configure(self._connection).get_current_heads())
