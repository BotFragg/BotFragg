"""Behavior checks for in-memory sliding-window command quotas."""

from __future__ import annotations

from src.services.quotas import CommandQuota, QuotaExceeded


def _quota(monkeypatch, clock: list[float]) -> CommandQuota:
    """Build a quota whose monotonic clock is controlled by the caller."""
    monkeypatch.setattr("src.services.quotas.time.monotonic", lambda: clock[0])
    return CommandQuota()


def test_login_allows_fifteen_events_in_the_hour_then_blocks(monkeypatch) -> None:
    """The sixteenth login inside one hour waits for the oldest event to expire."""
    clock = [1000.0]
    quota = _quota(monkeypatch, clock)

    for _ in range(15):
        assert quota.check(1, "login") is None
    retry = quota.check(1, "login")

    assert retry is not None
    assert 0 < retry <= 3600


def test_sliding_window_releases_when_the_oldest_event_expires(monkeypatch) -> None:
    """A full hourly window admits a new event exactly as its oldest one expires."""
    clock = [1000.0]
    quota = _quota(monkeypatch, clock)
    for _ in range(15):
        quota.record(1, "login")

    clock[0] += 3599
    assert quota.retry_after(1, "login") is not None

    clock[0] += 1
    assert quota.check(1, "login") is None


def test_login_blocks_the_fifty_first_event_for_the_daily_window(monkeypatch) -> None:
    """Fifty logins in a day block the next one even when each hour is under limit."""
    clock = [0.0]
    quota = _quota(monkeypatch, clock)
    for start in (0.0, 3700.0, 7400.0):
        clock[0] = start
        for _ in range(15):
            quota.record(1, "login")
    clock[0] = 11100.0
    for _ in range(5):
        assert quota.check(1, "login") is None

    retry = quota.check(1, "login")

    assert retry is not None
    assert retry > 3600


def test_retry_after_peeks_without_recording(monkeypatch) -> None:
    """Repeated peeks must not spend capacity that a check would use."""
    clock = [1000.0]
    quota = _quota(monkeypatch, clock)
    for _ in range(14):
        quota.record(1, "login")

    for _ in range(100):
        assert quota.retry_after(1, "login") is None

    assert quota.check(1, "login") is None
    assert quota.check(1, "login") is not None


def test_check_records_only_when_allowed(monkeypatch) -> None:
    """Each allowed check consumes one event and a blocked check consumes none."""
    clock = [1000.0]
    quota = _quota(monkeypatch, clock)
    for _ in range(15):
        assert quota.check(1, "storefront") is None

    assert quota.check(1, "storefront") is not None
    clock[0] += 3601
    assert quota.check(1, "storefront") is None


def test_command_usage_allows_thirty_an_hour_and_one_hundred_a_day(monkeypatch) -> None:
    """Global command usage blocks the thirty-first hourly and hundred-first daily event."""
    clock = [0.0]
    quota = _quota(monkeypatch, clock)
    for _ in range(30):
        assert quota.check(1, "command") is None
    assert quota.check(1, "command") is not None

    for _ in range(2):
        clock[0] += 3601
        for _ in range(30):
            assert quota.check(1, "command") is None
    clock[0] += 3601
    for _ in range(10):
        assert quota.check(1, "command") is None

    retry = quota.check(1, "command")
    assert retry is not None
    assert retry > 3600


def test_failed_login_attempts_block_after_ten_in_ten_minutes(monkeypatch) -> None:
    """A burst of rejected callbacks must stop after ten attempts."""
    clock = [1000.0]
    quota = _quota(monkeypatch, clock)
    for _ in range(10):
        assert quota.check(1, "login_attempt") is None

    retry = quota.check(1, "login_attempt")

    assert retry is not None
    assert 0 < retry <= 600


def test_quota_exceeded_carries_the_retry_wait() -> None:
    """The raised error exposes the same wait a caller can show to the user."""
    error = QuotaExceeded(42.5)

    assert error.retry_after == 42.5
