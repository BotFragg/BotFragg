"""Executable entry point that configures logging and starts BotFragg."""

from __future__ import annotations

from .bot import BotFraggBot
from .config import Settings
from .monitoring import configure_logging


def main() -> None:
    """Load settings, configure logging, and run the Discord client."""
    config = Settings.from_env()
    configure_logging()
    bot = BotFraggBot(config)
    bot.run(config.discord_token, log_handler=None)


if __name__ == "__main__":
    main()
