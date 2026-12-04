"""Application construction and optional command-line entry point."""

import logging

from telegram.ext import Application, CallbackQueryHandler, CommandHandler

from memborabot.config import Settings, load_settings
from memborabot.handlers import (
    error_handler,
    help_command,
    language_callback,
    language_command,
    start_command,
    verify_callback,
)
from memborabot.logging_config import configure_logging

logger = logging.getLogger(__name__)


def create_application(settings: Settings | None = None) -> Application:
    """Build and return the bot application without starting it or polling."""
    settings = settings or load_settings()
    application = Application.builder().token(settings.bot_token).build()
    application.bot_data["settings"] = settings

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("language", language_command))
    application.add_handler(CallbackQueryHandler(verify_callback, pattern=r"^verify_membership$"))
    application.add_handler(CallbackQueryHandler(language_callback, pattern=r"^language:(en|fa)$"))
    application.add_error_handler(error_handler)
    return application


def main() -> None:
    """Run polling only when this module is explicitly invoked by the operator."""
    configure_logging()
    try:
        application = create_application()
    except (RuntimeError, ValueError):
        logger.error("Bot configuration is missing or invalid; review the setup instructions.")
        return

    logger.info("Starting MEMBORABOT polling.")
    application.run_polling()


if __name__ == "__main__":
    main()
