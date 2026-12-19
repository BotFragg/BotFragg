"""Plain-text log formatting and privacy filters for console and Discord logs."""

from __future__ import annotations

import logging
import re
from datetime import UTC, datetime


# Applied in order; each pair is (pattern, replacement).
_REDACTIONS = (
    (
        re.compile(
            r"(?i)(/api/(?:v\d+/)?(?:webhooks|interactions)/\d+/)[A-Za-z0-9._-]+"
        ),
        r"\1[Filtered]",
    ),
    (
        re.compile(
            r"(?i)([?&#](?:code|state|nonce|access_token|refresh_token|id_token)=)"
            r"[^&#\s\"'\\]+"
        ),
        r"\1[Filtered]",
    ),
    (re.compile(r"(?i)\b(Bearer\s+)[A-Za-z0-9._~+/-]+=*"), r"\1[Filtered]"),
    (
        re.compile(
            r"(?i)\b(authorization|cookie|credential|password|secret|token|rso|idt|ent|"
            r"auth[_ -]?blob|access[_ -]?token|refresh[_ -]?token|id[_ -]?token)\b"
            r"([\"']?\s*[:=]\s*)([\"']?)([^\"'\s,;]+)\3"
        ),
        r"\1\2\3[Filtered]\3",
    ),
    (
        re.compile(
            r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
            r"\.[A-Za-z0-9_-]{8,}(?![A-Za-z0-9_-])"
        ),
        "[Filtered]",
    ),
)

_RESET = "\x1b[0m"
_GREY = "\x1b[90m"
# level -> (label, primary colour, secondary colour)
_LEVELS = {
    logging.DEBUG: ("DEBUG", "\x1b[90m", "\x1b[90m"),
    logging.INFO: ("INFO", "\x1b[34m", "\x1b[94m"),
    logging.WARNING: ("WARN", "\x1b[33m", "\x1b[93m"),
    logging.ERROR: ("ERROR", "\x1b[31m", "\x1b[91m"),
    logging.CRITICAL: ("CRIT", "\x1b[1;31m", "\x1b[1;91m"),
}


def _scrub(value: str) -> str:
    """Filter credentials and secret tokens from operational log text."""
    for pattern, replacement in _REDACTIONS:
        value = pattern.sub(replacement, value)
    return value


def _log_text(value: object | None) -> str:
    """Normalize one log value without newlines or excess length."""
    text = " ".join(str(value).split()) if value is not None else ""
    return text[:120] or "unknown"


def _named(obj: object | None, *attrs: str) -> str:
    """Return the first truthy attribute of obj, normalized for logs."""
    for attr in attrs:
        value = getattr(obj, attr, None)
        if value:
            return _log_text(value)
    return "unknown"


def user_label(user: object | None) -> str:
    """Return a Discord user's display name and ID for operational logs."""
    if user is None:
        return "unknown user"
    return (
        f"{_named(user, 'display_name', 'name')} "
        f"({_log_text(getattr(user, 'id', None))})"
    )


def guild_label(guild: object | None) -> str:
    """Return a Discord guild's name and ID for operational logs."""
    if guild is None:
        return "unknown guild"
    return f"{_named(guild, 'name')} ({_log_text(getattr(guild, 'id', None))})"


def location_label(interaction: object) -> str:
    """Return the interaction's guild and channel names and IDs."""
    guild = getattr(interaction, "guild", None)
    channel = getattr(interaction, "channel", None)
    guild_id = getattr(interaction, "guild_id", None) or getattr(guild, "id", None)
    channel_id = getattr(interaction, "channel_id", None) or getattr(
        channel, "id", None
    )
    if guild_id is None:
        return f"DM ({_log_text(channel_id)})"
    return (
        f"guild {_named(guild, 'name')} ({_log_text(guild_id)}) / "
        f"#{_named(channel, 'name')} ({_log_text(channel_id)})"
    )


def account_label(username: object | None, puuid: object | None) -> str:
    """Return a Riot account's username and PUUID for operational logs."""
    return f"{_log_text(username)} ({_log_text(puuid)})"


class PlainFormatter(logging.Formatter):
    """Render scrubbed logs in the discord.http style with optional ANSI colors."""

    def __init__(self, *, color: bool = False, hide_info_level: bool = False) -> None:
        """Choose ANSI colors for console output or omit INFO labels in channels."""
        super().__init__()
        self.color = color
        self.hide_info_level = hide_info_level

    def format(self, record: logging.LogRecord) -> str:
        """Render prefix, timestamp, scrubbed message, and traceback."""
        label, primary, secondary = _LEVELS.get(
            record.levelno, (record.levelname[:5], "\x1b[37m", "\x1b[97m")
        )
        label = label.rjust(5)
        moment = datetime.fromtimestamp(record.created, UTC)
        timestamp = moment.strftime("%Y-%m-%d %H:%M:%S") + f".{int(record.msecs):03d}"
        message = _scrub(record.getMessage())
        if self.color:
            line = (
                f"{secondary}[ {primary}{label}{_RESET} {secondary}]{_RESET} "
                f"{_GREY}{timestamp}{_RESET} {message}{_RESET}"
            )
        elif self.hide_info_level and record.levelno == logging.INFO:
            line = f"{timestamp} {message}"
        else:
            line = f"[ {label}] {timestamp} {message}"
        if record.exc_info:
            line += "\n" + _scrub(self.formatException(record.exc_info))
        return line


def configure_logging(level: int = logging.INFO) -> None:
    """Configure the unified colored console operational logging pipeline."""
    handler = logging.StreamHandler()
    handler.setFormatter(PlainFormatter(color=True))
    logging.basicConfig(level=level, handlers=[handler])
