"""Environment-based application configuration."""

from dataclasses import dataclass, field
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Validated settings; the secret token is excluded from repr output."""

    bot_token: str = field(repr=False)
    owner_id: int


def load_settings() -> Settings:
    """Load settings from the environment, optionally reading a local .env file."""
    load_dotenv()
    token = os.environ.get("BOT_TOKEN", "").strip()
    owner_value = os.environ.get("OWNER_ID", "").strip()

    if not token:
        raise ValueError("BOT_TOKEN is required.")
    try:
        owner_id = int(owner_value)
    except (TypeError, ValueError):
        raise ValueError("OWNER_ID must be a positive integer.") from None
    if owner_id <= 0:
        raise ValueError("OWNER_ID must be a positive integer.")

    return Settings(bot_token=token, owner_id=owner_id)
