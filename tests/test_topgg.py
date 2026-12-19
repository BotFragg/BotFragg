"""Behavior checks for the optional top.gg integration."""

from __future__ import annotations

import logging
from datetime import time as utc_time
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock

import pytest

from src.cogs.events import EventsCog
from src.cogs.extra import ExtraCog
from src.cogs.tasks import TasksCog
from src.services.http import HTTPFailureError, HTTPResult
from src.services.topgg import post_stats
from tests.helpers import (
    TEST_LOCALE,
    TEST_TRANSLATOR,
    RecordingFollowup,
    RecordingResponse,
    _localized_bot,
    _localized_interaction,
)


CREDENTIAL = "synthetic-topgg"


async def test_post_stats_sends_counts_and_token() -> None:
    """The stats request uses the documented URL, header, and counts."""
    request = AsyncMock(return_value=HTTPResult(200, {}))
    http = NS(request=request)

    await post_stats(http, token=CREDENTIAL, bot_id=7, server_count=3, shard_count=2)

    request.assert_awaited_once_with(
        "POST",
        "https://top.gg/api/bots/7/stats",
        headers={"Authorization": CREDENTIAL},
        json={"server_count": 3, "shard_count": 2},
    )


async def test_post_stats_omits_an_unknown_shard_count() -> None:
    """A missing shard count is not sent as null."""
    request = AsyncMock(return_value=HTTPResult(200, {}))
    http = NS(request=request)

    await post_stats(http, token=CREDENTIAL, bot_id=7, server_count=3)

    request.assert_awaited_once_with(
        "POST",
        "https://top.gg/api/bots/7/stats",
        headers={"Authorization": CREDENTIAL},
        json={"server_count": 3},
    )


async def test_post_stats_rejects_a_non_success_status() -> None:
    """A rejected stats post is reported instead of silently ignored."""
    http = NS(request=AsyncMock(return_value=HTTPResult(500, {})))

    with pytest.raises(HTTPFailureError):
        await post_stats(http, token=CREDENTIAL, bot_id=7, server_count=3)


def _task_bot(**config: object) -> NS:
    """Build the config and bot attributes the task loop reads."""
    return _localized_bot(
        config=NS(
            user_agent_interval_minutes=15,
            alert_time_utc=utc_time(0, 0),
            log_flush_interval_seconds=10,
            daily_alert_health_grace_seconds=7200,
            **config,
        ),
        user=NS(id=7),
        guilds=[object(), object()],
        shard_count=2,
        riot_http=NS(request=AsyncMock()),
    )


async def test_topgg_stats_skips_without_a_token() -> None:
    """No token means no outbound stats request."""
    bot = _task_bot(topgg_token=None)
    cog = TasksCog(bot)

    await cog.topgg_stats()

    bot.riot_http.request.assert_not_awaited()


async def test_topgg_stats_posts_the_current_counts(monkeypatch) -> None:
    """The loop posts the bot ID, server count, and shard count."""
    posted = AsyncMock()
    monkeypatch.setattr("src.cogs.tasks.post_stats", posted)
    bot = _task_bot(topgg_token=CREDENTIAL)
    cog = TasksCog(bot)

    await cog.topgg_stats()

    posted.assert_awaited_once_with(
        bot.riot_http,
        token=CREDENTIAL,
        bot_id=7,
        server_count=2,
        shard_count=2,
    )


async def test_topgg_stats_logs_and_survives_a_failed_post(monkeypatch, caplog) -> None:
    """A top.gg failure is logged instead of escaping the task loop."""
    monkeypatch.setattr(
        "src.cogs.tasks.post_stats",
        AsyncMock(side_effect=HTTPFailureError("synthetic top.gg failure")),
    )
    bot = _task_bot(topgg_token=CREDENTIAL)
    cog = TasksCog(bot)

    with caplog.at_level(logging.WARNING):
        await cog.topgg_stats()

    assert "Could not post top.gg stats" in caplog.text


def _extra_bot(vote_url: str | None) -> NS:
    """Build the bot attributes the vote and links commands read."""
    return _localized_bot(
        user=NS(
            id=123,
            name="BotFragg",
            display_avatar=NS(url="https://example.com/avatar.png"),
        ),
        config=NS(support_url=None, vote_url=vote_url, website_url=None),
    )


def _interaction() -> NS:
    """Build a deferred interaction that records follow-up messages."""
    return _localized_interaction(
        response=RecordingResponse(),
        followup=RecordingFollowup(),
    )


async def test_vote_command_shows_the_configured_link() -> None:
    """The vote command privately links to the configured top.gg page."""
    vote_url = "https://top.gg/bot/123/vote"
    interaction = _interaction()

    await ExtraCog.vote.callback(ExtraCog(_extra_bot(vote_url)), interaction)

    sent = interaction.followup.sent[0]
    assert sent["embed"].title == TEST_TRANSLATOR.text(TEST_LOCALE, "link-vote")
    assert sent["view"].children[0].url == vote_url
    assert sent["ephemeral"] is True
    assert interaction.response.deferred == [{"thinking": True, "ephemeral": True}]


async def test_vote_command_explains_when_it_is_not_configured() -> None:
    """Without VOTE_URL the command fails gracefully instead of sending a dead link."""
    interaction = _interaction()

    await ExtraCog.vote.callback(ExtraCog(_extra_bot(None)), interaction)

    sent = interaction.followup.sent[0]
    assert sent["embed"].description == TEST_TRANSLATOR.text(
        TEST_LOCALE, "vote-not-configured"
    )


async def test_links_and_help_expose_the_vote_button() -> None:
    """The shared public-links view includes the vote button when configured."""
    vote_url = "https://top.gg/bot/123/vote"
    interaction = _interaction()

    await ExtraCog.links.callback(ExtraCog(_extra_bot(vote_url)), interaction)

    urls = [button.url for button in interaction.followup.sent[0]["view"].children]
    assert vote_url in urls


def _welcome_guild() -> tuple[NS, AsyncMock]:
    """Build a guild whose system channel accepts embeds and records sends."""
    send = AsyncMock()
    channel = NS(
        permissions_for=lambda _member: NS(send_messages=True, embed_links=True),
        send=send,
    )
    guild = NS(system_channel=channel, me=NS(), preferred_locale=TEST_LOCALE)
    return guild, send


@pytest.mark.parametrize("vote_url", ["https://top.gg/bot/123/vote", None])
async def test_join_card_mentions_vote_only_when_configured(vote_url) -> None:
    """The guild welcome card carries the vote ask only with VOTE_URL set."""
    bot = _localized_bot(
        config=NS(support_url=None, vote_url=vote_url, website_url=None),
        tree=NS(fetch_commands=AsyncMock(return_value=[])),
    )
    guild, send = _welcome_guild()

    await EventsCog(bot)._welcome(guild)

    sent = send.await_args.kwargs
    vote_text = TEST_TRANSLATOR.text(TEST_LOCALE, "join-vote")
    urls = [button.url for button in sent["view"].children]
    assert (vote_text in sent["embed"].description) is bool(vote_url)
    assert (vote_url in urls) is bool(vote_url)
