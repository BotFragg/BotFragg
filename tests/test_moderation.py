"""Behavior checks for retained moderation bans and their audit history."""

from __future__ import annotations

import asyncio
import logging
import time
from unittest.mock import AsyncMock

import pytest

from src.models import (
    Account,
    ModerationEvent,
    ModerationPattern,
    ModerationTarget,
    User,
)
from src.services.moderation import ModerationService, compile_custom_pattern


@pytest.mark.usefixtures("database")
async def test_user_ban_blocks_globally_and_records_one_event() -> None:
    """Verify a user ban is cached, applies everywhere, and leaves audit detail."""
    service = ModerationService()

    changed, count = await service.ban("user", 101, "Abuse", 9)

    assert (changed, count) == (True, 1)
    assert service.is_banned(101, None) is True
    assert service.is_banned(101, 999) is True
    target = await ModerationTarget.get(target_type="user", target_id=101)
    assert (target.active, target.reason, target.updated_by) == (True, "Abuse", 9)
    event = await ModerationEvent.get(target_type="user", target_id=101)
    assert (event.action, event.reason, event.actor_id) == ("ban", "Abuse", 9)


@pytest.mark.usefixtures("database")
async def test_server_ban_applies_only_to_that_guild() -> None:
    """Verify a server ban blocks the guild and nothing else."""
    service = ModerationService()

    changed, count = await service.ban("server", 202, None, 9)

    assert (changed, count) == (True, 1)
    assert service.is_banned(None, 202) is True
    assert service.is_banned(101, 202) is True
    assert service.is_banned(101, None) is False
    assert service.is_banned(None, 203) is False


@pytest.mark.usefixtures("database")
async def test_second_ban_is_a_no_op_without_a_duplicate_event() -> None:
    """Verify an already-banned target keeps its first reason and one event."""
    service = ModerationService()
    await service.ban("user", 101, "Abuse", 9)

    changed, count = await service.ban("user", 101, "Other reason", 10)

    assert (changed, count) == (False, 1)
    target = await ModerationTarget.get(target_type="user", target_id=101)
    assert (target.reason, target.updated_by) == ("Abuse", 9)
    assert await ModerationEvent.filter(action="ban").count() == 1


@pytest.mark.usefixtures("database")
async def test_unban_restores_access_and_keeps_the_target_row() -> None:
    """Verify unban clears the stored reason but retains state and history."""
    service = ModerationService()
    await service.ban("user", 101, "Abuse", 9)

    changed, count = await service.unban("user", 101, "Appeal accepted", 10)

    assert (changed, count) == (True, 1)
    assert service.is_banned(101, None) is False
    target = await ModerationTarget.get(target_type="user", target_id=101)
    assert (target.active, target.reason, target.updated_by) == (False, None, 10)
    event = await ModerationEvent.get(action="unban")
    assert (event.reason, event.actor_id) == ("Appeal accepted", 10)


@pytest.mark.usefixtures("database")
async def test_second_unban_is_a_no_op() -> None:
    """Verify unbanning a target that is not banned changes nothing."""
    service = ModerationService()
    await service.ban("server", 202, None, 9)
    await service.unban("server", 202, None, 9)

    changed, count = await service.unban("server", 202, "Again", 10)

    assert (changed, count) == (False, 1)
    assert await ModerationEvent.filter(action="unban").count() == 1


@pytest.mark.usefixtures("database")
async def test_multiple_cycles_retain_every_ban_event() -> None:
    """Verify ban and unban cycles keep appending history and count every ban."""
    service = ModerationService()
    for action, reason in (
        ("ban", "first"),
        ("unban", None),
        ("ban", "second"),
        ("unban", None),
        ("ban", "third"),
    ):
        if action == "ban":
            await service.ban("user", 101, reason, 9)
        else:
            await service.unban("user", 101, reason, 9)

    assert await service.ban_count("user", 101) == 3
    latest = await service.latest_ban("user", 101)
    assert latest is not None and latest.reason == "third"
    assert await ModerationEvent.filter(target_type="user", target_id=101).count() == 5
    assert service.is_banned(101, None) is True


@pytest.mark.usefixtures("database")
async def test_load_caches_only_active_targets() -> None:
    """Verify startup loading restores exactly the currently banned targets."""
    await ModerationTarget.create(
        target_type="user", target_id=101, active=True, updated_by=9
    )
    await ModerationTarget.create(
        target_type="server", target_id=202, active=True, updated_by=9
    )
    await ModerationTarget.create(
        target_type="user", target_id=303, active=False, updated_by=9
    )
    service = ModerationService()

    await service.load()

    assert service.is_banned(101, None) is True
    assert service.is_banned(None, 202) is True
    assert service.is_banned(303, None) is False
    assert service.is_banned(None, 101) is False


@pytest.mark.usefixtures("database")
async def test_refresh_if_stale_reloads_active_bans() -> None:
    """Verify a stale cache reloads bans written by another process."""
    service = ModerationService()
    await service.load()
    await ModerationTarget.create(
        target_type="user", target_id=101, active=True, updated_by=9
    )
    service._loaded_at = 0.0

    await service.refresh_if_stale()

    assert service.is_banned(101, None) is True


@pytest.mark.usefixtures("database")
async def test_refresh_does_not_delay_or_overwrite_a_concurrent_ban(
    monkeypatch,
) -> None:
    """A slow reload must neither block nor erase a just-committed ban."""
    service = ModerationService()
    await service.load()
    started = asyncio.Event()
    release = asyncio.Event()
    original_filter = ModerationTarget.filter

    class BlockingQuery:
        async def values_list(self, *fields: str, **kwargs: object) -> list[object]:
            started.set()
            await release.wait()
            return []

    def filter_rows(cls, **kwargs: object):
        if kwargs == {"active": True}:
            return BlockingQuery()
        return original_filter(**kwargs)

    monkeypatch.setattr(ModerationTarget, "filter", classmethod(filter_rows))
    service._loaded_at = 0.0
    refresh = asyncio.create_task(service.refresh_if_stale())
    await started.wait()
    ban = asyncio.create_task(service.ban("user", 101, "Abuse", 9))
    for _ in range(300):
        if await ModerationTarget.exists(target_type="user", target_id=101):
            break
        await asyncio.sleep(0.01)
    else:
        raise AssertionError("ban did not commit")
    for _ in range(300):
        if service.is_banned(101, None):
            break
        await asyncio.sleep(0.01)
    else:
        raise AssertionError("ban cache update waited for the refresh")
    release.set()
    await asyncio.gather(refresh, ban)

    assert service.is_banned(101, None) is True


@pytest.mark.usefixtures("database")
async def test_refresh_if_stale_skips_a_fresh_cache(monkeypatch) -> None:
    """A recent load must not trigger another database query."""
    service = ModerationService()
    await service.load()
    monkeypatch.setattr(service, "load", AsyncMock())

    await service.refresh_if_stale()

    service.load.assert_not_awaited()


@pytest.mark.usefixtures("database")
async def test_concurrent_ban_and_unban_keep_the_cache_in_commit_order() -> None:
    """A ban and unban must not leave the cache opposite to the database."""
    service = ModerationService()
    await service.load()
    ban_waiting = asyncio.Event()
    ban_enter = asyncio.Event()
    unban_entered = asyncio.Event()
    unban_waiting_mutation = asyncio.Event()
    cache_inner = asyncio.Lock()

    class ControlledMutationLock:
        def __init__(self) -> None:
            self._lock = asyncio.Lock()

        async def __aenter__(self) -> None:
            if self._lock.locked():
                unban_waiting_mutation.set()
            await self._lock.acquire()

        async def __aexit__(self, *args: object) -> bool:
            self._lock.release()
            return False

    class ControlledCacheLock:
        ban_task: asyncio.Task[tuple[bool, int]] | None = None

        async def __aenter__(self) -> None:
            if asyncio.current_task() is self.ban_task:
                ban_waiting.set()
                await ban_enter.wait()
            else:
                unban_entered.set()
            await cache_inner.acquire()

        async def __aexit__(self, *args: object) -> bool:
            cache_inner.release()
            return False

    service._mutation_lock = ControlledMutationLock()
    service._cache_lock = ControlledCacheLock()
    ban_task = asyncio.create_task(service.ban("user", 101, "Abuse", 9))
    service._cache_lock.ban_task = ban_task
    await ban_waiting.wait()
    unban_task = asyncio.create_task(service.unban("user", 101, None, 10))
    mutation_wait = asyncio.create_task(unban_waiting_mutation.wait())
    cache_wait = asyncio.create_task(unban_entered.wait())
    _, pending = await asyncio.wait(
        {mutation_wait, cache_wait}, return_when=asyncio.FIRST_COMPLETED
    )
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    ban_enter.set()
    await asyncio.gather(ban_task, unban_task)

    target = await ModerationTarget.get(target_type="user", target_id=101)
    assert target.active is False
    assert service.is_banned(101, None) is False


@pytest.mark.usefixtures("database")
async def test_reload_forces_a_fresh_read() -> None:
    """A background reload must query even when the cache is recent."""
    service = ModerationService()
    await service.load()
    await ModerationTarget.create(
        target_type="user", target_id=101, active=True, updated_by=9
    )

    await service.reload()

    assert service.is_banned(101, None) is True


async def test_reload_retries_after_a_discarded_read(monkeypatch) -> None:
    """A discarded reload must retry once before giving up."""
    service = ModerationService()
    load = AsyncMock(side_effect=[False, True])
    monkeypatch.setattr(service, "_load_once", load)

    await service.reload()

    assert load.await_count == 2


async def test_reload_logs_after_exhausted_retries(monkeypatch, caplog) -> None:
    """Three discarded reads must leave an operator-visible warning."""
    service = ModerationService()
    load = AsyncMock(return_value=False)
    monkeypatch.setattr(service, "_load_once", load)

    with caplog.at_level(logging.WARNING):
        await service.reload()

    assert load.await_count == 3
    assert "Could not reload the moderation ban cache" in caplog.text


async def test_refresh_if_stale_uses_the_requested_max_age(monkeypatch) -> None:
    """A shorter daily age must query even when the default TTL is still fresh."""
    service = ModerationService()
    service._loaded_at = time.monotonic() - 10
    load = AsyncMock()
    monkeypatch.setattr(service, "load", load)

    await service.refresh_if_stale(max_age=5)

    load.assert_awaited_once()


@pytest.mark.usefixtures("database")
async def test_refresh_failure_keeps_the_last_known_bans(monkeypatch) -> None:
    """A failed reload keeps serving the previous ban cache."""
    service = ModerationService()
    await service.load()
    service._users.add(101)
    service._loaded_at = 0.0
    monkeypatch.setattr(service, "load", AsyncMock(side_effect=RuntimeError("db down")))

    await service.refresh_if_stale()

    assert service.is_banned(101, None) is True


@pytest.mark.usefixtures("database")
async def test_ban_reuses_a_target_created_by_a_concurrent_command() -> None:
    """Verify a pre-existing state row is reused instead of duplicated."""
    await ModerationTarget.create(target_type="user", target_id=101, updated_by=7)
    service = ModerationService()

    changed, count = await service.ban("user", 101, "Abuse", 9)

    assert (changed, count) == (True, 1)
    assert await ModerationTarget.filter(target_type="user", target_id=101).count() == 1
    assert await ModerationEvent.filter(action="ban").count() == 1


@pytest.mark.usefixtures("database")
async def test_concurrent_bans_of_a_new_target_create_one_row_and_one_event() -> None:
    """Verify two owner commands racing on a new target converge on one ban."""
    service = ModerationService()

    results = await asyncio.gather(
        service.ban("user", 101, "first", 1),
        service.ban("user", 101, "second", 2),
    )

    assert sorted(results) == [(False, 1), (True, 1)]
    assert await ModerationTarget.filter(target_type="user", target_id=101).count() == 1
    assert await ModerationEvent.filter(action="ban").count() == 1


@pytest.mark.usefixtures("database")
async def test_unknown_target_types_are_rejected() -> None:
    """Verify every service entry point refuses targets other than user or server."""
    service = ModerationService()

    for call in (
        service.ban("guild", 1, None, 1),
        service.unban("guild", 1, None, 1),
        service.ban_count("guild", 1),
        service.latest_ban("guild", 1),
    ):
        with pytest.raises(ValueError, match="Unknown moderation target type"):
            await call


@pytest.mark.usefixtures("database")
async def test_custom_pattern_ban_matches_linked_accounts_and_unbans() -> None:
    """A regex bans matching linked users across regions and username case."""
    matching = await User.create(id=101)
    await Account.create(
        puuid="match", user=matching, username="sample#T11", region="eu"
    )
    other_region = await User.create(id=102)
    await Account.create(
        puuid="region", user=other_region, username="Sample#T11", region="na"
    )
    similar_name = await User.create(id=103)
    await Account.create(
        puuid="name", user=similar_name, username="sample2#T11", region="eu"
    )
    service = ModerationService()
    pattern = "^[a-z]+:sample#.*$"

    assert await service.ban_pattern(pattern, "Loop", 9) is True
    assert await service.ban_pattern(pattern, "Loop again", 9) is False

    assert service.is_pattern_banned(101) is True
    assert service.is_pattern_banned(102) is True
    assert service.is_pattern_banned(103) is False
    assert service.is_pattern_banned(None) is False
    row = await ModerationPattern.get(pattern=pattern)
    assert (row.active, row.reason, row.updated_by) == (True, "Loop", 9)
    events = await ModerationEvent.filter(
        target_type="pattern", target_id=row.id
    ).order_by("id")
    assert [(event.action, event.reason, event.actor_id) for event in events] == [
        ("ban", "Loop", 9)
    ]

    assert await service.unban_pattern(pattern, "Accepted", 10) is True
    assert await service.unban_pattern(pattern, "Again", 10) is False
    assert service.is_pattern_banned(101) is False
    assert service.is_pattern_banned(102) is False
    row = await ModerationPattern.get(pattern=pattern)
    assert (row.active, row.reason, row.updated_by) == (False, None, 10)
    events = await ModerationEvent.filter(
        target_type="pattern", target_id=row.id
    ).order_by("id")
    assert [(event.action, event.reason, event.actor_id) for event in events] == [
        ("ban", "Loop", 9),
        ("unban", "Accepted", 10),
    ]


@pytest.mark.usefixtures("database")
async def test_custom_pattern_ban_requires_a_full_match() -> None:
    """A partial identity regex must not ban a linked user."""
    user = await User.create(id=101)
    await Account.create(puuid="partial", user=user, username="sample#T11", region="eu")
    service = ModerationService()

    assert await service.ban_pattern("sample#T11", None, 9) is True

    assert service.is_pattern_banned(101) is False


@pytest.mark.usefixtures("database")
async def test_mark_if_pattern_banned_caches_new_links_immediately() -> None:
    """A newly linked matching account is pattern-banned before the next refresh."""
    service = ModerationService()
    await service.load()
    assert service.mark_if_pattern_banned(201, "Sample#T11", "na") is False

    await service.ban_pattern("^[a-z]+:sample#.*$", None, 9)

    assert service.mark_if_pattern_banned(201, "Sample#T11", "na") is True
    assert service.is_pattern_banned(201) is True
    assert service.mark_if_pattern_banned(202, "sample2#T11", "eu") is False


@pytest.mark.usefixtures("database")
async def test_pattern_change_succeeds_when_reload_fails(monkeypatch) -> None:
    """A saved pattern change must not report failure when the cache reload reads fail."""
    service = ModerationService()
    await service.load()
    monkeypatch.setattr(
        service, "reload", AsyncMock(side_effect=RuntimeError("db down"))
    )

    assert await service.ban_pattern("^[a-z]+:sample#.*$", "Loop", 9) is True

    assert await ModerationPattern.exists(pattern="^[a-z]+:sample#.*$")
    assert service._loaded_at == pytest.approx(0.0)


@pytest.mark.parametrize("pattern", ["(", "x" * 201])
def test_invalid_or_overlong_custom_patterns_are_rejected(pattern: str) -> None:
    """Invalid or overlong regexes fail validation before touching the database."""
    with pytest.raises(
        ValueError, match=r"Invalid custom pattern|Custom pattern must be 1-200"
    ):
        compile_custom_pattern(pattern)
