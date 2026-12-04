# MEMBORABOT

A small, maintainable Telegram bot built for `python-telegram-bot` v22. It provides English and Persian messages, required-channel membership checks, and automated tests.

## Project layout

```text
memborabot/       Bot application, configuration, handlers, messages, and membership checks
tests/            Offline automated tests
.env.example      Names of required environment variables; contains no secrets
requirements.txt  Python dependencies
```

## Setup

1. Use Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and set `BOT_TOKEN` and numeric `OWNER_ID` locally. Never commit `.env` or paste a real token into chat.
5. Add the bot to `@TAKNETWORK` and `@VHBNOXSHOP` with sufficient rights to query member status. A bot is generally required to be an administrator for reliable membership checks.
6. Ensure the configured owner account belongs to both required channels.

Missing or invalid configuration is rejected without echoing values. Membership lookup failures deny access. The bot checks the owner's membership before handling bot features, then checks each user's membership.

## Tests

Run offline tests with `python -m pytest -q`. The tests use fake bot responses and do not contact Telegram or start polling.

## Security notes

- Keep the real `.env` file private; `.gitignore` excludes it.
- The token is excluded from settings' string representation.
- Application logging avoids update payloads and exception text.
- Store production secrets in your hosting environment's secret manager.
