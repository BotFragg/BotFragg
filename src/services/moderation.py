"""Owner-managed moderation bans, custom regex rules, and retained history."""

from __future__ import annotations

import asyncio
import logging
import re
import time
from collections.abc import Sequence
from typing import TYPE_CHECKING, cast

from tortoise.transactions import in_transaction

from ..models import Account, ModerationEvent, ModerationPattern, ModerationTarget


if TYPE_CHECKING:
    from tortoise.backends.base.client import BaseDBAsyncClient

log = logging.getLogger(__name__)
TARGET_TYPES = frozenset({"user", "server"})
PATTERN_TARGET_TYPE = "pattern"
# Other processes may write a ban; reload often enough to bound the stale window.
REFRESH_SECONDS = 30.0
PATTERN_MAX_LENGTH = 200


def compile_custom_pattern(pattern: str) -> re.Pattern[str]:
    """Compile a case-insensitive custom ban regex after its length check."""
    if not pattern or len(pattern) > PATTERN_MAX_LENGTH:
        raise ValueError(f"Custom pattern must be 1-{PATTERN_MAX_LENGTH} characters")
    try:
        return re.compile(pattern, re.IGNORECASE)
    except re.error as exc:
        raise ValueError("Invalid custom pattern") from exc


def _identity_text(username: str | None, region: str | None) -> str:
    """Build the text matched by custom ban regexes."""
    return f"{region or ''}:{username or ''}"


def _matches_patterns(
    patterns: Sequence[re.Pattern[str]],
    username: str | None,
    region: str | None,
) -> bool:
    """Return whether any compiled custom ban regex fully matches the identity."""
    if not patterns:
        return False
    identity = _identity_text(username, region)
    return any(pattern.fullmatch(identity) for pattern in patterns)


class ModerationService:
    """Cache active bans and custom regex rules and record ban history."""

    def __init__(self) -> None:
        """Start with no cached bans; call load before serving interactions."""
        self._users: set[int] = set()
        self._servers: set[int] = set()
        self._patterns: list[re.Pattern[str]] = []
        self._pattern_banned: set[int] = set()
        self._loaded_at: float | None = None
        self._cache_lock = asyncio.Lock()
        self._cache_version = 0
        self._load_lock = asyncio.Lock()
        self._mutation_lock = asyncio.Lock()

    async def _load_once(self) -> bool:
        """Read and apply the ban and pattern-ban caches, returning whether applied."""
        async with self._load_lock:
            version = self._cache_version
            rows = await ModerationTarget.filter(active=True).values_list(
                "target_type", "target_id"
            )
            raw_patterns = cast(
                "list[str]",
                await ModerationPattern.filter(active=True).values_list(
                    "pattern", flat=True
                ),
            )
            patterns: list[re.Pattern[str]] = []
            for raw_pattern in raw_patterns:
                try:
                    patterns.append(compile_custom_pattern(raw_pattern))
                except ValueError:
                    log.warning("Skipping an invalid stored custom ban pattern")
            pattern_banned: set[int] = set()
            if patterns:
                identities = await Account.all().values_list(
                    "user_id", "username", "region"
                )
                for user_id, username, region in identities:
                    if _matches_patterns(patterns, username, region):
                        pattern_banned.add(user_id)
            async with self._cache_lock:
                if version != self._cache_version:
                    # A ban or unban changed the cache while this read was in flight.
                    return False
                self._users = set()
                self._servers = set()
                for target_type, target_id in rows:
                    self._cache(target_type, target_id, True)
                self._patterns = patterns
                self._pattern_banned = pattern_banned
                self._loaded_at = time.monotonic()
                return True

    async def load(self) -> None:
        """Cache the users and servers that are currently banned."""
        await self._load_once()

    async def reload(self) -> None:
        """Force a complete reload, retrying if a local mutation discards it."""
        for _ in range(3):
            if await self._load_once():
                return
        log.warning("Could not reload the moderation ban cache after three attempts")

    async def refresh_if_stale(self, max_age: float = REFRESH_SECONDS) -> None:
        """Reload cached bans when they are older than ``max_age`` seconds."""
        if self._loaded_at is None:
            return
        now = time.monotonic()
        if now - self._loaded_at < max_age:
            return
        # Claim the refresh slot so concurrent interactions do not all query the DB.
        self._loaded_at = now
        try:
            await self.load()
        except Exception:
            # Keep serving the last known bans and wait a full interval before retrying.
            log.exception("Could not refresh the moderation ban cache")
            self._loaded_at = time.monotonic()

    def is_banned(self, user_id: int | None, guild_id: int | None) -> bool:
        """Return whether a user is banned globally or the guild server is banned."""
        return (user_id is not None and user_id in self._users) or (
            guild_id is not None and guild_id in self._servers
        )

    def is_pattern_banned(self, user_id: int | None) -> bool:
        """Return whether a user is blocked by a stored custom ban rule."""
        return user_id is not None and user_id in self._pattern_banned

    def mark_if_pattern_banned(
        self, user_id: int, username: str | None, region: str | None
    ) -> bool:
        """Cache a user as pattern-banned when their linked identity matches."""
        if not _matches_patterns(self._patterns, username, region):
            return False
        self._pattern_banned.add(user_id)
        self._cache_version += 1
        return True

    async def ban(
        self, target_type: str, target_id: int, reason: str | None, actor_id: int
    ) -> tuple[bool, int]:
        """Ban a target, returning whether the state changed and its ban count."""
        self._check_target_type(target_type)
        async with self._mutation_lock:
            target = await self._target(target_type, target_id, actor_id)
            async with in_transaction() as connection:
                current = await (
                    ModerationTarget.filter(id=target.id)
                    .using_db(connection)
                    .select_for_update()
                    .get()
                )
                if current.active:
                    return False, await self._ban_count(
                        target_type, target_id, connection
                    )
                current.active = True
                current.reason = reason
                current.updated_by = actor_id
                await current.save(using_db=connection)
                await ModerationEvent.create(
                    target_type=target_type,
                    target_id=target_id,
                    action="ban",
                    reason=reason,
                    actor_id=actor_id,
                    using_db=connection,
                )
                count = await self._ban_count(target_type, target_id, connection)
            async with self._cache_lock:
                self._cache(target_type, target_id, True)
                self._cache_version += 1
            return True, count

    async def unban(
        self, target_type: str, target_id: int, reason: str | None, actor_id: int
    ) -> tuple[bool, int]:
        """Unban a target, returning whether the state changed and its ban count."""
        self._check_target_type(target_type)
        async with self._mutation_lock:
            async with in_transaction() as connection:
                current = await (
                    ModerationTarget.filter(
                        target_type=target_type, target_id=target_id
                    )
                    .using_db(connection)
                    .select_for_update()
                    .get_or_none()
                )
                if current is None or not current.active:
                    return False, await self._ban_count(
                        target_type, target_id, connection
                    )
                current.active = False
                current.reason = None
                current.updated_by = actor_id
                await current.save(using_db=connection)
                await ModerationEvent.create(
                    target_type=target_type,
                    target_id=target_id,
                    action="unban",
                    reason=reason,
                    actor_id=actor_id,
                    using_db=connection,
                )
                count = await self._ban_count(target_type, target_id, connection)
            async with self._cache_lock:
                self._cache(target_type, target_id, False)
                self._cache_version += 1
            return True, count

    async def ban_pattern(
        self, pattern: str, reason: str | None, actor_id: int
    ) -> bool:
        """Activate a custom regex rule, returning whether it changed."""
        compile_custom_pattern(pattern)
        async with self._mutation_lock, in_transaction() as connection:
            row = await (
                ModerationPattern.filter(pattern=pattern)
                .using_db(connection)
                .select_for_update()
                .get_or_none()
            )
            if row is not None and row.active:
                return False
            if row is None:
                row = await ModerationPattern.create(
                    pattern=pattern,
                    active=True,
                    reason=reason,
                    updated_by=actor_id,
                    using_db=connection,
                )
            else:
                row.active = True
                row.reason = reason
                row.updated_by = actor_id
                await row.save(using_db=connection)
            await ModerationEvent.create(
                target_type=PATTERN_TARGET_TYPE,
                target_id=row.id,
                action="ban",
                reason=reason,
                actor_id=actor_id,
                using_db=connection,
            )
        await self._reload_after_pattern_change()
        return True

    async def unban_pattern(
        self, pattern: str, reason: str | None, actor_id: int
    ) -> bool:
        """Deactivate a custom regex rule, returning whether it changed."""
        async with self._mutation_lock, in_transaction() as connection:
            row = await (
                ModerationPattern.filter(pattern=pattern)
                .using_db(connection)
                .select_for_update()
                .get_or_none()
            )
            if row is None or not row.active:
                return False
            row.active = False
            row.reason = None
            row.updated_by = actor_id
            await row.save(using_db=connection)
            await ModerationEvent.create(
                target_type=PATTERN_TARGET_TYPE,
                target_id=row.id,
                action="unban",
                reason=reason,
                actor_id=actor_id,
                using_db=connection,
            )
        await self._reload_after_pattern_change()
        return True

    async def _reload_after_pattern_change(self) -> None:
        """Refresh the cache without failing a saved write on a read outage."""
        try:
            await self.reload()
        except Exception:
            log.exception(
                "Could not reload the moderation cache after a pattern change"
            )
            self._loaded_at = 0.0

    async def ban_count(self, target_type: str, target_id: int) -> int:
        """Return how many ban events a target has recorded."""
        self._check_target_type(target_type)
        return await self._ban_count(target_type, target_id)

    async def latest_ban(
        self, target_type: str, target_id: int
    ) -> ModerationEvent | None:
        """Return the most recent ban event for a target, if any."""
        self._check_target_type(target_type)
        return await (
            ModerationEvent.filter(
                target_type=target_type, target_id=target_id, action="ban"
            )
            .order_by("-created_at", "-id")
            .first()
        )

    async def _target(
        self, target_type: str, target_id: int, actor_id: int
    ) -> ModerationTarget:
        """Return the target row, creating it once despite concurrent bans."""
        target, _ = await ModerationTarget.get_or_create(
            target_type=target_type,
            target_id=target_id,
            defaults={"updated_by": actor_id},
        )
        return target

    async def _ban_count(
        self,
        target_type: str,
        target_id: int,
        connection: BaseDBAsyncClient | None = None,
    ) -> int:
        """Count ban events, optionally inside the caller's transaction."""
        query = ModerationEvent.filter(
            target_type=target_type, target_id=target_id, action="ban"
        )
        if connection is not None:
            query = query.using_db(connection)
        return await query.count()

    def _cache(self, target_type: str, target_id: int, active: bool) -> None:
        """Add or remove one target from the in-memory ban sets."""
        bucket = self._users if target_type == "user" else self._servers
        if active:
            bucket.add(target_id)
        else:
            bucket.discard(target_id)

    @staticmethod
    def _check_target_type(target_type: str) -> None:
        """Reject target types other than a user or a server."""
        if target_type not in TARGET_TYPES:
            raise ValueError(f"Unknown moderation target type: {target_type!r}")
