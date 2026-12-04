"""Fail-closed membership checks for required Telegram channels."""

import logging

from telegram.error import TelegramError

logger = logging.getLogger(__name__)
REQUIRED_CHANNELS: tuple[str, ...] = ("@TAKNETWORK", "@VHBNOXSHOP")


def _member_status_is_valid(member: object) -> bool:
    status = getattr(member, "status", None)
    if status in {"member", "administrator", "creator"}:
        return True
    return status == "restricted" and bool(getattr(member, "is_member", False))


async def is_channel_member(bot: object, channel: str, user_id: int) -> bool:
    """Check membership; Telegram API errors deny access without leaking details."""
    try:
        member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
    except TelegramError as error:
        logger.warning("Membership lookup failed for a required channel (%s).", type(error).__name__)
        return False
    return _member_status_is_valid(member)


async def check_user_membership(bot: object, user_id: int) -> bool:
    """Return true only when the user belongs to every required channel."""
    for channel in REQUIRED_CHANNELS:
        if not await is_channel_member(bot, channel, user_id):
            return False
    return True


async def check_owner_membership(bot: object, owner_id: int) -> bool:
    """Require the configured owner to belong to every required channel."""
    return await check_user_membership(bot, owner_id)
