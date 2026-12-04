"""Commands and callbacks for the bot."""

import logging

from telegram import Update
from telegram.ext import ContextTypes

from memborabot.keyboards import join_keyboard, language_keyboard
from memborabot.localization import get_text, normalize_language
from memborabot.membership import check_owner_membership, check_user_membership

logger = logging.getLogger(__name__)


def _language_for(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    if update.effective_user is None:
        return "en"
    return normalize_language(context.user_data.get("language", "en"))


async def _owner_is_ready(context: ContextTypes.DEFAULT_TYPE) -> bool:
    settings = context.application.bot_data["settings"]
    return await check_owner_membership(context.bot, settings.owner_id)


async def _reply(update: Update, text: str, **kwargs: object) -> None:
    message = update.effective_message
    if message is not None:
        await message.reply_text(text, **kwargs)


async def _gate_owner(update: Update, context: ContextTypes.DEFAULT_TYPE, language: str) -> bool:
    if await _owner_is_ready(context):
        return True
    await _reply(update, get_text(language, "owner_not_in_channels"))
    return False


async def _gate_user(update: Update, context: ContextTypes.DEFAULT_TYPE, language: str) -> bool:
    user = update.effective_user
    if user is not None and await check_user_membership(context.bot, user.id):
        return True
    await _reply(update, get_text(language, "join_required"), reply_markup=join_keyboard(language))
    return False


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Welcome the user only after owner and channel membership checks."""
    language = _language_for(update, context)
    if not await _gate_owner(update, context, language):
        return
    if not await _gate_user(update, context, language):
        return
    await _reply(update, get_text(language, "welcome"), reply_markup=language_keyboard())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    language = _language_for(update, context)
    if not await _gate_owner(update, context, language):
        return
    if not await _gate_user(update, context, language):
        return
    await _reply(update, get_text(language, "help"), reply_markup=language_keyboard())


async def language_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    language = _language_for(update, context)
    if not await _gate_owner(update, context, language):
        return
    await _reply(update, get_text(language, "choose_language"), reply_markup=language_keyboard())


async def language_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None:
        return
    await query.answer()
    if not await _owner_is_ready(context):
        if query.message is not None:
            await query.message.reply_text(get_text("en", "owner_not_in_channels"))
        return

    language = "fa" if query.data == "language:fa" else "en"
    context.user_data["language"] = language
    if query.message is not None:
        await query.message.reply_text(get_text(language, "language_saved"))


async def verify_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if query is None:
        return
    await query.answer()
    language = _language_for(update, context)
    if not await _gate_owner(update, context, language):
        return
    if not await _gate_user(update, context, language):
        return
    if query.message is not None:
        await query.message.reply_text(get_text(language, "verified"), reply_markup=language_keyboard())


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log only the exception class to avoid leaking tokens or private payloads."""
    error = context.error
    error_name = type(error).__name__ if error is not None else "UnknownError"
    logger.error("Unhandled update error (%s).", error_name)
