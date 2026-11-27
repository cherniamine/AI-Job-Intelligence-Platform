"""Health evaluation of the platform's dependencies."""

import logging
import time
from datetime import UTC, datetime

from sqlalchemy import Engine
from sqlalchemy.exc import SQLAlchemyError

from app import __version__
from app.core.migrations import head_revisions
from app.repositories.system import SystemRepository
from app.schemas.health import ComponentCheck, SystemStatus

logger = logging.getLogger(__name__)


class HealthService:
    def __init__(self, engine: Engine, environment: str) -> None:
        self._engine = engine
        self._environment = environment

    def status(self) -> SystemStatus:
        checks = self._run_checks()
        healthy = all(check.status == "ok" for check in checks)
        return SystemStatus(
            status="ok" if healthy else "degraded",
            version=__version__,
            environment=self._environment,
            checked_at=datetime.now(UTC),
            checks=checks,
        )

    def _run_checks(self) -> list[ComponentCheck]:
        started = time.perf_counter()
        try:
            with self._engine.connect() as connection:
                repository = SystemRepository(connection)
                version = repository.server_version()
                latency = round((time.perf_counter() - started) * 1000, 2)
                return [
                    ComponentCheck(
                        name="database",
                        status="ok",
                        detail=f"PostgreSQL {version}",
                        latency_ms=latency,
                    ),
                    self._check_pgvector(repository),
                    self._check_migrations(repository),
                ]
        except SQLAlchemyError as exc:
            # Only the exception type is logged: driver messages can include connection data.
            logger.warning("database_check_failed", extra={"error_type": type(exc).__name__})
            return [
                ComponentCheck(name="database", status="error", detail="Database unreachable"),
                ComponentCheck(name="pgvector", status="error", detail="Not checked"),
                ComponentCheck(name="migrations", status="error", detail="Not checked"),
            ]

    @staticmethod
    def _check_pgvector(repository: SystemRepository) -> ComponentCheck:
        version = repository.extension_version("vector")
        if version is None:
            return ComponentCheck(
                name="pgvector", status="error", detail="Extension 'vector' is not installed"
            )
        return ComponentCheck(name="pgvector", status="ok", detail=f"pgvector {version}")

    @staticmethod
    def _check_migrations(repository: SystemRepository) -> ComponentCheck:
        current = repository.current_revisions()
        expected = head_revisions()
        if current != expected:
            found = ", ".join(sorted(current)) or "none"
            return ComponentCheck(
                name="migrations",
                status="error",
                detail=f"Schema revision {found}; expected {', '.join(sorted(expected))}",
            )
        return ComponentCheck(
            name="migrations", status="ok", detail=f"Up to date ({', '.join(sorted(current))})"
        )
