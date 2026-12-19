"""In-memory sliding-window quotas for user-initiated Riot work."""

from __future__ import annotations

import time
from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class QuotaLimit:
    """Hold one allowed event count within a sliding time window."""

    limit: int
    window_seconds: int


class QuotaExceededError(RuntimeError):
    """Report that a quota window is full and when it next admits an event."""

    def __init__(self, retry_after: float) -> None:
        """Retain the positive number of seconds until the oldest event expires."""
        super().__init__(f"Quota exceeded; retry after {retry_after:.0f} seconds")
        self.retry_after = retry_after


class CommandQuota:
    """Track per-user events in memory with sliding hourly and daily windows."""

    # shortcut: each process keeps its own counters; a sharded bot enforces the
    # limit per shard until quotas move to shared storage.
    LIMITS: Mapping[str, tuple[QuotaLimit, ...]] = {
        "command": (QuotaLimit(30, 3600), QuotaLimit(100, 86400)),
        "login": (QuotaLimit(5, 3600), QuotaLimit(15, 86400)),
        "login_attempt": (QuotaLimit(5, 600),),
        "storefront": (QuotaLimit(15, 3600), QuotaLimit(50, 86400)),
    }

    def __init__(self) -> None:
        """Start with no recorded events."""
        # shortcut: an idle key stays until that user's next access prunes it.
        self._events: dict[tuple[int, str], list[float]] = {}

    def _recent(self, user_id: int, bucket: str, now: float) -> list[float]:
        """Prune events older than every window and return the remaining timestamps."""
        limits = self.LIMITS.get(bucket)
        events = self._events.get((user_id, bucket))
        if not limits or not events:
            return []
        oldest = now - max(limit.window_seconds for limit in limits)
        events[:] = [at for at in events if at > oldest]
        if not events:
            self._events.pop((user_id, bucket), None)
        return events

    def retry_after(self, user_id: int, bucket: str) -> float | None:
        """Peek at a bucket and return the longest wait until an exceeded window clears.

        No event is recorded, so a blocked caller does not extend its own wait.
        """
        now = time.monotonic()
        events = self._recent(user_id, bucket, now)
        waits = []
        for limit in self.LIMITS.get(bucket, ()):
            window = [at for at in events if at > now - limit.window_seconds]
            if len(window) >= limit.limit:
                waits.append(window[0] + limit.window_seconds - now)
        return max(waits) if waits else None

    def record(self, user_id: int, bucket: str) -> None:
        """Record one event if the bucket has configured limits."""
        if bucket not in self.LIMITS:
            return
        now = time.monotonic()
        self._events.setdefault((user_id, bucket), []).append(now)
        self._recent(user_id, bucket, now)

    def check(self, user_id: int, bucket: str) -> float | None:
        """Record one event unless a window is full and return the blocking wait."""
        retry = self.retry_after(user_id, bucket)
        if retry is None:
            self.record(user_id, bucket)
        return retry
