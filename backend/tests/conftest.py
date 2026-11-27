import pytest

from app.core.config import Settings


@pytest.fixture
def unreachable_settings() -> Settings:
    """Settings pointing at a closed port, so no database is needed."""
    return Settings(
        _env_file=None,
        app_env="test",
        postgres_host="127.0.0.1",
        postgres_port=1,
        postgres_password="not-a-real-secret",
        db_connect_timeout_seconds=1,
    )
