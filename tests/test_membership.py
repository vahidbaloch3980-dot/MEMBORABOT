"""Membership-check tests using a fake Telegram bot (no network calls)."""

import asyncio
from types import SimpleNamespace

from telegram.error import TelegramError

from memborabot.membership import (
    REQUIRED_CHANNELS,
    check_owner_membership,
    check_user_membership,
    is_channel_member,
)


class FakeBot:
    def __init__(self, status: str = "member", *, is_member: bool = True, fail: bool = False) -> None:
        self.status = status
        self.is_member = is_member
        self.fail = fail
        self.calls: list[tuple[str, int]] = []

    async def get_chat_member(self, *, chat_id: str, user_id: int) -> SimpleNamespace:
        self.calls.append((chat_id, user_id))
        if self.fail:
            raise TelegramError("simulated error containing no real credentials")
        return SimpleNamespace(status=self.status, is_member=self.is_member)


def test_user_must_be_member_of_every_required_channel() -> None:
    bot = FakeBot()

    assert asyncio.run(check_user_membership(bot, 42)) is True
    assert [channel for channel, _ in bot.calls] == list(REQUIRED_CHANNELS)


def test_owner_membership_uses_owner_id_and_all_channels() -> None:
    bot = FakeBot(status="administrator")

    assert asyncio.run(check_owner_membership(bot, 77)) is True
    assert all(user_id == 77 for _, user_id in bot.calls)
    assert len(bot.calls) == len(REQUIRED_CHANNELS)


def test_left_or_banned_membership_is_denied() -> None:
    bot = FakeBot(status="left")

    assert asyncio.run(is_channel_member(bot, REQUIRED_CHANNELS[0], 42)) is False


def test_restricted_membership_depends_on_is_member() -> None:
    included = FakeBot(status="restricted", is_member=True)
    excluded = FakeBot(status="restricted", is_member=False)

    assert asyncio.run(is_channel_member(included, REQUIRED_CHANNELS[0], 42)) is True
    assert asyncio.run(is_channel_member(excluded, REQUIRED_CHANNELS[0], 42)) is False


def test_telegram_api_error_fails_closed() -> None:
    bot = FakeBot(fail=True)

    assert asyncio.run(is_channel_member(bot, REQUIRED_CHANNELS[0], 42)) is False
