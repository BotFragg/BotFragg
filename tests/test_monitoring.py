"""Behavior and regression checks for monitoring."""

from __future__ import annotations

import asyncio
import json
import logging
import re
import sys
from collections import deque
from datetime import time as daytime
from types import SimpleNamespace as NS

import aiohttp
import discord
import pytest

from src import main as entrypoint
from src.cogs.tasks import (
    MAX_LOG_BATCHES_PER_FLUSH,
    DiscordLogHandler,
    TasksCog,
)
from src.monitoring import (
    PlainFormatter,
    _scrub,
    account_label,
    location_label,
    user_label,
)


def test_operational_log_helpers_include_names_and_ids():
    """Verify operational log labels include both names and identifiers."""
    user = NS(id=123456789012345678, display_name="Example")
    guild = NS(id=234567890123456789, name="Example Server")
    channel = NS(id=345678901234567890, name="general")
    interaction = NS(
        user=user,
        guild=guild,
        guild_id=guild.id,
        channel=channel,
        channel_id=channel.id,
    )

    assert user_label(user) == "Example (123456789012345678)"
    assert location_label(interaction) == (
        "guild Example Server (234567890123456789) / #general (345678901234567890)"
    )
    assert (
        location_label(
            NS(guild=None, guild_id=None, channel=None, channel_id=345678901234567890)
        )
        == "DM (345678901234567890)"
    )
    assert account_label("Example#TAG", "123e4567-e89b-12d3-a456-426614174000") == (
        "Example#TAG (123e4567-e89b-12d3-a456-426614174000)"
    )


def test_colored_console_formatter_adds_level_colors_only_when_requested():
    """Verify console formatting is colored while channel formatting stays plain."""
    timestamp = r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}"
    record = logging.LogRecord(
        "src.services.shop", logging.INFO, "shop.py", 1, "cache hit", (), None
    )
    warning = logging.LogRecord(
        "src.services.shop", logging.WARNING, "shop.py", 1, "cache warning", (), None
    )

    plain = PlainFormatter().format(record)
    colored = PlainFormatter(color=True).format(record)

    assert re.fullmatch(rf"\[  INFO\] {timestamp} cache hit", plain)
    assert re.fullmatch(
        rf"\x1b\[94m\[ \x1b\[34m INFO\x1b\[0m \x1b\[94m\]"
        rf"\x1b\[0m \x1b\[90m{timestamp}\x1b\[0m cache hit\x1b\[0m",
        colored,
    )
    assert re.fullmatch(
        rf"\[  WARN\] {timestamp} cache warning",
        PlainFormatter().format(warning),
    )
    assert "\x1b[93m[ \x1b[33m WARN" in PlainFormatter(color=True).format(warning)


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        (
            "channels/123456789012345678/messages/234567890123456789",
            "channels/123456789012345678/messages/234567890123456789",
        ),
        (
            "guilds/123456789012345678/members/234567890123456789",
            "guilds/123456789012345678/members/234567890123456789",
        ),
        (
            "guilds/123456789012345678/roles/234567890123456789",
            "guilds/123456789012345678/roles/234567890123456789",
        ),
        ("users/123456789012345678", "users/123456789012345678"),
        (
            "webhooks/123456789012345678/AUDIT_SYNTHETIC_TOKEN",
            "webhooks/123456789012345678/[Filtered]",
        ),
        (
            "interactions/123456789012345678/AUDIT_SYNTHETIC_TOKEN/callback",
            "interactions/123456789012345678/[Filtered]/callback",
        ),
        (
            "applications/123456789012345678/commands",
            "applications/123456789012345678/commands",
        ),
        ("users/@me", "users/@me"),
    ],
)
def test_rate_limit_warnings_preserve_ids_and_scrub_secret_tokens(path, expected):
    url = f"https://discord.com/api/v10/{path}"
    record = logging.LogRecord(
        "discord.http",
        logging.WARNING,
        "http.py",
        1,
        "We are being rate limited. POST %s responded with 429. Retrying in 1s.",
        (url,),
        None,
    )
    formatted = PlainFormatter().format(record)
    filtered_url = f"https://discord.com/api/v10/{expected}"
    assert filtered_url in formatted
    assert _scrub(url) == filtered_url


def test_dependency_payloads_stay_out_of_logs(monkeypatch, capsys):
    root = logging.getLogger()
    monkeypatch.setattr(root, "handlers", [])
    monkeypatch.setattr(root, "level", logging.NOTSET)
    for name in ("src", "discord.gateway", "tortoise.db_client", "aiosqlite"):
        monkeypatch.setattr(logging.getLogger(name), "level", logging.NOTSET)
    config = NS(discord_token=None)
    monkeypatch.setattr(entrypoint.Settings, "from_env", lambda: config)

    def run(*args, **kwargs):
        logging.getLogger("src.bot").debug("Application diagnostic")
        for name in ("discord.gateway", "tortoise.db_client", "aiosqlite"):
            logging.getLogger(name).debug("Private payload %s", "SYNTHETIC_PRIVATE")
            logging.getLogger(name).warning("Dependency warning")

    monkeypatch.setattr(entrypoint, "BotFraggBot", lambda _: NS(run=run))
    try:
        entrypoint.main()
        output = capsys.readouterr().err
        assert "Application diagnostic" not in output
        assert "SYNTHETIC_PRIVATE" not in output
        assert "Dependency warning" in output
    finally:
        for handler in root.handlers:
            handler.close()


def test_formatter_removes_webhook_and_interaction_tokens():
    synthetic_token = "AUDIT_SYNTHETIC_" + "a" * 60
    record = logging.LogRecord(
        "discord.webhook.async_",
        logging.DEBUG,
        "synthetic.py",
        1,
        "Webhook ID %s with POST %s has returned status code 200",
        (
            123456789012345678,
            f"https://discord.com/api/webhooks/123456789012345678/{synthetic_token}",
        ),
        None,
    )
    assert synthetic_token not in PlainFormatter().format(record)


def test_formatter_removes_oauth_code_from_gateway_payload():
    record = logging.LogRecord(
        "discord.gateway",
        logging.DEBUG,
        "synthetic.py",
        1,
        "WebSocket Event: %s",
        (
            json.dumps(
                {
                    "components": [
                        {"value": "http://localhost/redirect?code=AUDIT_SYNTHETIC_CODE"}
                    ]
                }
            ),
        ),
        None,
    )
    assert "AUDIT_SYNTHETIC_CODE" not in PlainFormatter().format(record)


@pytest.mark.asyncio
async def test_log_flush_bounds_single_oversized_record():
    attempts = []
    attached = []

    async def send(*, content, **kwargs):
        await asyncio.sleep(0)
        attempts.append(len(content))
        if file := kwargs.get("file"):
            attached.append(file.fp.read().decode("utf-8"))
        if len(content) > 2000:
            raise discord.HTTPException(
                NS(status=400, reason="Bad Request"), "Message content too long"
            )

    channel = NS(send=send)
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: channel))
    cog.discord_log_handler.messages = deque(["x" * 5000, "normal log"], maxlen=1000)
    for _ in range(3):
        await TasksCog.log_flush.coro(cog)
    assert max(attempts) <= 2000 and not cog.discord_log_handler.messages, (
        f"Long record requeued indefinitely: {attempts}"
    )
    assert attached == ["x" * 5000]


@pytest.mark.asyncio
async def test_log_flush_sends_bounded_batches_per_cycle():
    sent = []

    async def send(*, content, **kwargs):
        await asyncio.sleep(0)
        sent.append(content)

    config = NS(
        user_agent_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: NS(send=send)))
    cog.discord_log_handler.messages = deque(
        ["x" * 1992 for _ in range(MAX_LOG_BATCHES_PER_FLUSH + 1)], maxlen=1000
    )

    await TasksCog.log_flush.coro(cog)

    assert len(sent) == MAX_LOG_BATCHES_PER_FLUSH
    assert all(len(content) == 2000 for content in sent)
    assert len(cog.discord_log_handler.messages) == 1


@pytest.mark.asyncio
async def test_log_flush_requeues_failed_batch_after_successful_batch():
    sent = []
    calls = 0

    async def send(*, content, **kwargs):
        nonlocal calls
        await asyncio.sleep(0)
        calls += 1
        if calls == 2:
            raise discord.HTTPException(NS(status=503, reason="Unavailable"), "retry")
        sent.append(content)

    config = NS(
        user_agent_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: NS(send=send)))
    lines = [f"line {index} " + "x" * 1800 for index in range(4)]
    cog.discord_log_handler.messages = deque(lines, maxlen=1000)

    await TasksCog.log_flush.coro(cog)

    assert len(sent) == 1
    assert lines[0] in sent[0]
    assert list(cog.discord_log_handler.messages) == lines[1:]
    assert cog.job_health["log_flush"].failures == 1


@pytest.mark.asyncio
async def test_log_flush_failure_keeps_newest_logs_when_buffer_is_full():
    cog = None

    async def send(*, content, **kwargs):
        await asyncio.sleep(0)
        cog.discord_log_handler.messages.extend(f"new {i}" for i in range(1000))
        raise discord.HTTPException(NS(status=503, reason="Unavailable"), "retry")

    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: NS(send=send)))
    cog.discord_log_handler.messages.append("stale")
    await TasksCog.log_flush.coro(cog)
    assert "stale" not in cog.discord_log_handler.messages
    assert "new 999" in cog.discord_log_handler.messages


@pytest.mark.asyncio
async def test_log_flush_requeues_when_log_channel_is_not_messageable():
    config = NS(
        user_agent_interval_minutes=15,
        game_version_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: NS()))
    cog.discord_log_handler.messages.append("kept")
    await TasksCog.log_flush.coro(cog)
    assert "kept" in cog.discord_log_handler.messages
    assert cog.job_health["log_flush"].failures == 1


@pytest.mark.parametrize(
    "failure",
    [discord.HTTPException, aiohttp.ServerDisconnectedError, TimeoutError, OSError],
)
@pytest.mark.parametrize("stage", ["fetch", "send"])
async def test_split_log_retries_preserve_content_and_order(failure, stage):
    attempts, delivered = [], []
    interrupted = False

    def interrupt(current_stage):
        nonlocal interrupted
        if current_stage == stage and not interrupted:
            interrupted = True
            if failure is discord.HTTPException:
                raise failure(NS(status=503, reason="Unavailable"), "retry")
            raise failure("Synthetic Discord disconnect")

    async def send(*, content, **kwargs):
        await asyncio.sleep(0)
        attempts.append(content)
        interrupt("send")
        delivered.append(content[4:-4])

    async def fetch_channel(_):
        await asyncio.sleep(0)
        interrupt("fetch")
        return NS(send=send)

    cog = TasksCog(
        NS(
            config=NS(
                user_agent_interval_minutes=15,
                game_version_interval_minutes=15,
                alert_time_utc=daytime(0, 0),
                log_flush_interval_seconds=10,
                log_channel_id=123,
            ),
            get_channel=lambda _: None,
            fetch_channel=fetch_channel,
        )
    )
    cog.discord_log_handler.messages.extend(["x" * 1500 for _ in range(6)] + ["last"])
    for _ in range(6):
        await TasksCog.log_flush.coro(cog)
    if stage == "send":
        assert attempts[0] == attempts[1]
    assert all(len(attempt) <= 2000 for attempt in attempts)
    assert "".join(delivered) == "x" * 9000 + "\n\nlast"
    assert not cog.discord_log_handler.messages
    assert cog.job_health["log_flush"].failures == 1
    assert cog.job_health["log_flush"].last_success is not None
    for loop in (
        cog.daily_alerts,
        cog.version_refresh,
        cog.analytics_retention,
        cog.log_flush,
    ):
        assert loop._before_loop is TasksCog.before_jobs


def test_scrub_removes_compact_auth_fields_and_raw_tokens() -> None:
    """Verify auth values and raw tokens are scrubbed while operational IDs stay."""
    message = (
        "Bearer bearer-secret, refresh_token=refresh-secret, "
        "headerpayload.claimspayload.signaturepayload, "
        "notification failed for user 123456789012345678 <@123456789012345678>"
    )

    scrubbed = _scrub(message)

    assert all(
        secret not in scrubbed
        for secret in (
            "bearer-secret",
            "refresh-secret",
            "headerpayload.claimspayload.signaturepayload",
        )
    )
    assert "123456789012345678" in scrubbed


def test_scrub_preserves_riot_puuids() -> None:
    """Verify that operational log text preserves Riot PUUIDs."""
    puuid = "123e4567-e89b-12d3-a456-426614174000"

    assert _scrub(f"failed for {puuid}") == f"failed for {puuid}"


def test_plain_logs_preserve_values_and_ignore_extras() -> None:
    """Verify message values stay and extra fields are not rendered."""
    puuid = "123e4567-e89b-12d3-a456-426614174000"
    record = logging.LogRecord(
        "src.services.shop",
        logging.INFO,
        "shop.py",
        12,
        "Loaded account %s",
        (puuid,),
        None,
    )
    record.user_id = 123456789012345678

    formatted = PlainFormatter().format(record)

    assert "[  INFO] " in formatted
    assert f" Loaded account {puuid}" in formatted
    assert "user_id" not in formatted


def _raise_runtime(message: str) -> None:
    """Raise a runtime error from outside a try block."""
    raise RuntimeError(message)


def test_plain_logs_render_timestamp_level_and_traceback() -> None:
    """Verify the operator line format and that tracebacks are scrubbed."""
    try:
        _raise_runtime("delivery failed token=Bearer eyJhbGciOi.SECRET.SIG")
    except RuntimeError:
        record = logging.LogRecord(
            "src.health",
            logging.INFO,
            "shop.py",
            12,
            "version refresh finished in 0.0s",
            (),
            sys.exc_info(),
        )

    formatted = PlainFormatter().format(record)

    assert re.search(
        r"^\[  INFO\] \d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3} "
        r"version refresh finished in 0\.0s$",
        formatted,
        re.MULTILINE,
    )
    assert "SECRET" not in formatted
    assert "Traceback (most recent call last):" in formatted
    assert "delivery failed" in formatted


def test_plain_formatter_does_not_mutate_the_record() -> None:
    """Verify that repeated formatting keeps the traceback for later handlers."""
    try:
        _raise_runtime("private database detail")
    except RuntimeError:
        record = logging.LogRecord(
            "src.cogs.tasks",
            logging.WARNING,
            "tasks.py",
            9,
            "Could not deliver daily shop notification",
            (),
            sys.exc_info(),
        )

    first = PlainFormatter().format(record)
    second = PlainFormatter().format(record)

    assert first == second
    assert "[  WARN] " in second
    assert " Could not deliver daily shop notification" in second
    assert "private database detail" in second
    assert "Traceback (most recent call last):" in second


def test_discord_log_handler_uses_the_plain_formatter() -> None:
    """Verify Discord log lines omit INFO labels and preserve values."""
    puuid = "123e4567-e89b-12d3-a456-426614174000"
    handler = DiscordLogHandler()
    record = logging.LogRecord(
        "src.services.shop",
        logging.INFO,
        "shop.py",
        12,
        "Failed for %s",
        (puuid,),
        None,
    )
    record.user_id = 123456789012345678
    warning = logging.LogRecord(
        "src.services.shop",
        logging.WARNING,
        "shop.py",
        12,
        "Warning for %s",
        (puuid,),
        None,
    )

    handler.emit(record)
    handler.emit(warning)

    info_line, warning_line = handler.messages
    assert "[  INFO] " not in info_line
    assert re.fullmatch(
        r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3} "
        rf"Failed for {puuid}",
        info_line,
    )
    assert "user_id" not in info_line
    assert warning_line.startswith("[  WARN] ")
    assert f" Warning for {puuid}" in warning_line


@pytest.mark.asyncio
async def test_log_flush_failure_restores_a_partial_batch():
    """A failed send must restore every line when the buffer still had room."""

    async def send(*, content, **kwargs):
        await asyncio.sleep(0)
        raise discord.HTTPException(NS(status=503, reason="Unavailable"), "retry")

    config = NS(
        user_agent_interval_minutes=15,
        alert_time_utc=daytime(0, 0),
        log_flush_interval_seconds=10,
        log_channel_id=123,
    )
    cog = TasksCog(NS(config=config, get_channel=lambda _: NS(send=send)))
    cog.discord_log_handler.messages.extend(f"line {index}" for index in range(600))

    await TasksCog.log_flush.coro(cog)

    assert len(cog.discord_log_handler.messages) == 600
