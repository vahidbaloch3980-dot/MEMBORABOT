"""Inline keyboards used by the bot."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from memborabot.localization import get_text
from memborabot.membership import REQUIRED_CHANNELS


def join_keyboard(language: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(get_text(language, "join_channel", channel=channel), url=f"https://t.me/{channel.lstrip('@')}")]
        for channel in REQUIRED_CHANNELS
    ]
    rows.append([InlineKeyboardButton(get_text(language, "verify_button"), callback_data="verify_membership")])
    rows.append([InlineKeyboardButton(get_text(language, "language_button"), callback_data="language:en")])
    return InlineKeyboardMarkup(rows)


def language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("English", callback_data="language:en"),
            InlineKeyboardButton("فارسی", callback_data="language:fa"),
        ]]
    )
