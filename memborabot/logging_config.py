"""Minimal logging setup with no secrets or message payloads."""

import logging


def configure_logging() -> None:
    """Configure standard output logging without enabling HTTP/token debug logs."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
