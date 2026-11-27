import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_password_is_required(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("POSTGRES_PASSWORD", raising=False)
    with pytest.raises(ValidationError, match="postgres_password"):
        Settings(_env_file=None)


def test_password_is_not_exposed_in_representations() -> None:
    settings = Settings(_env_file=None, postgres_password="s3cret-value")
    assert "s3cret-value" not in repr(settings)
    assert "s3cret-value" not in str(settings.database_url)


def test_special_characters_in_password_are_preserved() -> None:
    settings = Settings(_env_file=None, postgres_password="p@ss:/w#rd")
    assert settings.database_url.password == "p@ss:/w#rd"


def test_cors_origins_are_read_from_comma_separated_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("POSTGRES_PASSWORD", "x")
    monkeypatch.setenv("CORS_ALLOW_ORIGINS", "http://a.test, http://b.test")
    settings = Settings(_env_file=None)
    assert settings.cors_allow_origins == ["http://a.test", "http://b.test"]


def test_wildcard_cors_origin_is_rejected() -> None:
    with pytest.raises(ValidationError, match="Wildcard"):
        Settings(_env_file=None, postgres_password="x", cors_allow_origins=["*"])
