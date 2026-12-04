"""Localization tests."""

from memborabot.localization import get_text, normalize_language


def test_supported_languages_are_available() -> None:
    assert "Welcome" in get_text("en", "welcome")
    assert "خوش آمدید" in get_text("fa", "welcome")


def test_unknown_language_defaults_to_english() -> None:
    assert normalize_language("xx") == "en"
    assert get_text("xx", "verify_button") == "Verify membership"


def test_join_channel_message_formats_channel_name() -> None:
    assert get_text("fa", "join_channel", channel="@TAKNETWORK") == "عضویت در @TAKNETWORK"
