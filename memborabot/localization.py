"""English and Persian interface text."""

MESSAGES: dict[str, dict[str, str]] = {
    "en": {
        "welcome": "Welcome! You can use the bot now. Use /help to see available commands.",
        "help": "Available commands:\n/start — start the bot\n/help — show this help\n/language — choose English or Persian",
        "choose_language": "Choose your language:",
        "language_saved": "Language updated to English.",
        "owner_not_in_channels": "The bot owner must join all required channels before the bot can be used. Please try again later.",
        "join_required": "Please join both required channels, then press Verify to continue.",
        "join_channel": "Join {channel}",
        "verify_button": "Verify membership",
        "language_button": "Choose language",
        "verified": "Membership verified. Welcome!",
    },
    "fa": {
        "welcome": "خوش آمدید! اکنون می‌توانید از ربات استفاده کنید. برای دیدن راهنما /help را بفرستید.",
        "help": "دستورهای موجود:\n/start — شروع ربات\n/help — نمایش راهنما\n/language — انتخاب فارسی یا انگلیسی",
        "choose_language": "زبان خود را انتخاب کنید:",
        "language_saved": "زبان به فارسی تغییر کرد.",
        "owner_not_in_channels": "مالک ربات باید پیش از استفاده از ربات در همه کانال‌های لازم عضو باشد. لطفاً بعداً دوباره تلاش کنید.",
        "join_required": "لطفاً در هر دو کانال عضو شوید و سپس دکمهٔ تأیید را بزنید.",
        "join_channel": "عضویت در {channel}",
        "verify_button": "بررسی عضویت",
        "language_button": "انتخاب زبان",
        "verified": "عضویت تأیید شد. خوش آمدید!",
    },
}


def normalize_language(language: str | None) -> str:
    """Return a supported language code, defaulting to English."""
    return "fa" if language == "fa" else "en"


def get_text(language: str | None, key: str, **values: str) -> str:
    """Get a localized message with optional named formatting values."""
    normalized = normalize_language(language)
    return MESSAGES[normalized][key].format(**values)
