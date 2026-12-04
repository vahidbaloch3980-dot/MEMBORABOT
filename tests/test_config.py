"""Configuration validation tests."""

import pytest

from memborabot.config import load_settings


def test_load_settings_reads_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BOT_TOKEN", "test-token-never-used-for-network")
    monkeypatch.setenv("OWNER_ID", "123456")

    settings = load_settings()

    assert settings.bot_token == "test-token-never-used-for-network"
    assert settings.owner_id == 123456
    assert "test-token-never-used-for-network" not in repr(settings)


def test_missing_token_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BOT_TOKEN", raising=False)
    monkeypatch.setenv("OWNER_ID", "123456")

    with pytest.raises(ValueError, match="BOT_TOKEN is required"):
        load_settings()


def test_invalid_owner_id_is_rejected_without_echoing_input(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BOT_TOKEN", "test-token")
    monkeypatch.setenv("OWNER_ID", "not-an-id-secret")

    with pytest.raises(ValueError) as error:
        load_settings()

    assert "not-an-id-secret" not in str(error.value)
