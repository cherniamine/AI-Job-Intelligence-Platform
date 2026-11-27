"""Integration tests against a real PostgreSQL server.

Each run creates its own throwaway database, so development data is never touched.
The configured role needs the right to create databases and the ``vector`` extension.
"""

import os
import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import URL, create_engine, text

from app.core.config import Settings, get_settings
from app.core.migrations import alembic_config, head_revisions
from app.main import create_app

pytestmark = pytest.mark.integration


@pytest.fixture
def temp_settings() -> Iterator[Settings]:
    base = get_settings()
    name = f"aijobs_test_{uuid4().hex[:12]}"
    admin = create_engine(base.database_url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        connection.execute(text(f'CREATE DATABASE "{name}"'))
    try:
        yield base.model_copy(update={"postgres_db": name, "app_env": "test"})
    finally:
        with admin.connect() as connection:
            connection.execute(text(f'DROP DATABASE "{name}" WITH (FORCE)'))
        admin.dispose()


def _config(url: URL) -> Config:
    config = alembic_config()
    config.attributes["database_url"] = url
    return config


def _ready(settings: Settings) -> tuple[int, dict[str, str]]:
    with TestClient(create_app(settings)) as client:
        response = client.get("/health/ready")
    return response.status_code, {c["name"]: c["status"] for c in response.json()["checks"]}


def test_not_ready_before_migrations(temp_settings: Settings) -> None:
    code, checks = _ready(temp_settings)
    assert code == 503
    assert checks == {"database": "ok", "pgvector": "error", "migrations": "error"}


def test_ready_after_migrations(temp_settings: Settings) -> None:
    command.upgrade(_config(temp_settings.database_url), "head")
    code, checks = _ready(temp_settings)
    assert code == 200
    assert checks == {"database": "ok", "pgvector": "ok", "migrations": "ok"}


def test_migrations_are_reversible_and_repeatable(temp_settings: Settings) -> None:
    config = _config(temp_settings.database_url)
    command.upgrade(config, "head")
    command.upgrade(config, "head")
    command.downgrade(config, "base")
    command.upgrade(config, "head")

    engine = create_engine(temp_settings.database_url)
    with engine.connect() as connection:
        revisions = set(
            connection.execute(text("SELECT version_num FROM alembic_version")).scalars()
        )
    engine.dispose()
    assert revisions == head_revisions()


def test_vector_distance_query_works(temp_settings: Settings) -> None:
    command.upgrade(_config(temp_settings.database_url), "head")
    engine = create_engine(temp_settings.database_url)
    with engine.connect() as connection:
        distance = connection.execute(
            text("SELECT '[1,0,0]'::vector <=> '[0,1,0]'::vector")
        ).scalar_one()
    engine.dispose()
    assert distance == pytest.approx(1.0)


def test_alembic_command_line_works_like_in_the_container(temp_settings: Settings) -> None:
    """The console script must find the ``app`` package from the backend directory."""
    alembic = shutil.which("alembic", path=str(Path(sys.executable).parent))
    assert alembic is not None
    result = subprocess.run(
        [alembic, "upgrade", "head"],
        cwd=Path(__file__).parents[2],
        env=os.environ | {"POSTGRES_DB": temp_settings.postgres_db},
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "Running upgrade" in result.stdout
