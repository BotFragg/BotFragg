"""Background loops for daily alerts, upstream refresh, and Discord log delivery."""

from __future__ import annotations

import asyncio
import io
import logging
import random
from collections import deque
from collections.abc import Awaitable, Callable
from datetime import UTC, datetime, time, timedelta
from functools import partial
from itertools import batched
from math import ceil
from time import time as unix_time

import discord
from discord.errors import ConnectionClosed
from discord.ext import commands, tasks

from ..bot import BotFraggBot
from ..database import TRANSIENT_DATABASE_ERRORS, ping_database
from ..health import HEALTH_PATH, JobHealth, write_health
from ..models import Account, Alert, User
from ..monitoring import PlainFormatter, account_label, user_label
from ..services.alerts import (
    current_alert_matches,
    mark_alerts_notified,
    retry_lookup,
    run_daily_alerts,
)
from ..services.analytics import prune_command_analytics
from ..services.http import DISCORD_HTTP_ERRORS, HTTPFailureError
from ..services.shop import Offer, ShopData
from ..services.shop_stats import prune_shop_stats
from ..services.topgg import post_stats
from ..views import OwnedActionButton, timestamp
from ..views.shop import (
    _price_line,
    add_shop_mode_buttons,
    add_skin_selector,
    offer_cards,
)
from ..views.ui import embed, view
from .extra import ExtraCog


log = logging.getLogger(__name__)
ALERTS_PER_DM = 10  # Discord allows up to ten embeds in one message.


def _dm_locale(user: User | None) -> discord.Locale:
    """Return the user's saved Discord locale, falling back to English if unknown."""
    try:
        return discord.Locale(user.locale) if user else discord.Locale.american_english
    except ValueError:
        return discord.Locale.american_english


PRESENCE_TEXTS: tuple[tuple[discord.ActivityType, str], ...] = (
    (discord.ActivityType.playing, "ranked at 3 AM"),
    (discord.ActivityType.playing, "hide and seek on Ascent"),
    (discord.ActivityType.playing, "eco simulator"),
    (discord.ActivityType.playing, "musical chairs with the spike"),
    (discord.ActivityType.playing, "yoga in A main"),
    (discord.ActivityType.playing, "1v1 against my ping"),
    (discord.ActivityType.playing, "the 0 RR comeback arc"),
    (discord.ActivityType.playing, "sheriff-only challenge"),
    (discord.ActivityType.playing, "one more game"),
    (discord.ActivityType.playing, "duo queue roulette"),
    (discord.ActivityType.watching, "the Night Market timer"),
    (discord.ActivityType.watching, "my RR graph"),
    (discord.ActivityType.watching, "your shop refresh"),
    (discord.ActivityType.watching, "the bundle trailer on loop"),
    (discord.ActivityType.watching, "my rank drop in real time"),
    (discord.ActivityType.watching, "the queue timer"),
    (discord.ActivityType.watching, "the defeat screen again"),
    (discord.ActivityType.watching, "the surrender vote fail"),
    (discord.ActivityType.watching, "that 9-3 lead slip away"),
    (discord.ActivityType.watching, "my teammates' minimap"),
    (discord.ActivityType.listening, "the last-second defuse beep"),
    (discord.ActivityType.listening, "the spike ticking on B"),
    (discord.ActivityType.listening, "my teammates' callouts"),
    (discord.ActivityType.listening, "my own bad calls"),
    (discord.ActivityType.listening, "the 0-5 Jett complaining"),
    (discord.ActivityType.listening, "the lobby trash talk"),
    (discord.ActivityType.listening, "the reload behind the wall"),
    (discord.ActivityType.listening, "the ambient rage of ranked"),
    (discord.ActivityType.listening, "my duo's excuses"),
    (discord.ActivityType.listening, "the queue pop that never comes"),
)


class DiscordLogHandler(logging.Handler):
    """Buffer privacy-filtered plain log lines for periodic Discord delivery."""

    def __init__(self) -> None:
        """Create a bounded log buffer using BotFragg's privacy-aware formatter."""
        super().__init__()
        self.messages: deque[str] = deque(maxlen=1000)
        self.setFormatter(PlainFormatter(hide_info_level=True))

    def emit(self, record: logging.LogRecord) -> None:
        """Format a log record into the buffer or delegate failures to logging."""
        try:
            self.messages.append(self.format(record))
        except Exception:
            self.handleError(record)


DAILY_BAN_REFRESH_SECONDS = 5.0
MAX_LOG_BATCHES_PER_FLUSH = 4


class TasksCog(commands.Cog):
    """Own periodic application jobs and stop them cleanly when unloaded."""

    def __init__(self, bot: BotFraggBot) -> None:
        """Set job intervals from settings and prepare the optional log handler."""
        self.bot = bot
        self._presence_queues: dict[discord.ActivityType, list[str]] = {}
        self._presence_order: list[discord.ActivityType] = []
        self._presence_turn = 0
        self._last_presence_kind: discord.ActivityType | None = None
        self.version_refresh.change_interval(
            minutes=bot.config.user_agent_interval_minutes
        )
        self.version_refresh.add_exception_type(HTTPFailureError)
        self.analytics_retention.add_exception_type(*TRANSIENT_DATABASE_ERRORS)
        self.daily_alerts.change_interval(time=bot.config.alert_time_utc)
        self.discord_log_handler = DiscordLogHandler()
        self.log_flush.change_interval(seconds=bot.config.log_flush_interval_seconds)
        now = datetime.now(UTC)
        first_alert = datetime.combine(now.date(), bot.config.alert_time_utc, UTC)
        if first_alert <= now:
            first_alert += timedelta(days=1)
        first_retention = datetime.combine(now.date(), time(0, 15, tzinfo=UTC))
        if first_retention <= now:
            first_retention += timedelta(days=1)
        alert_grace = getattr(bot.config, "daily_alert_health_grace_seconds", 7200)
        retention_grace = 1800
        self.job_health = {
            "daily_alerts": JobHealth(
                86400 + alert_grace, first_alert.timestamp() + alert_grace
            ),
            "version_refresh": JobHealth(
                bot.config.user_agent_interval_minutes * 60 + 300
            ),
            "log_flush": JobHealth(bot.config.log_flush_interval_seconds + 300),
            "analytics_retention": JobHealth(
                86400 + retention_grace,
                first_retention.timestamp() + retention_grace,
            ),
        }
        self._health_problems: list[str] | None = None

    async def cog_load(self) -> None:
        """Start background loops and attach the log handler when configured."""
        HEALTH_PATH.unlink(missing_ok=True)
        self.daily_alerts.start()
        self.version_refresh.start()
        if self.bot.config.topgg_token:
            self.topgg_stats.start()
        self.analytics_retention.start()
        self.rotate_presence.start()
        if self.bot.config.log_channel_id:
            logging.getLogger().addHandler(self.discord_log_handler)
            self.log_flush.start()
        self.health_watch.start()

    async def cog_unload(self) -> None:
        """Cancel and await all active loops, then detach the root log handler."""
        loops = (
            self.daily_alerts,
            self.version_refresh,
            self.analytics_retention,
            self.rotate_presence,
            self.log_flush,
            self.health_watch,
            self.topgg_stats,
        )
        loop_tasks = [loop.get_task() for loop in loops]
        for loop in loops:
            loop.cancel()
        running = [
            task
            for task in loop_tasks
            if task is not None and task is not asyncio.current_task()
        ]
        if running:
            await asyncio.gather(*running, return_exceptions=True)
        logging.getLogger().removeHandler(self.discord_log_handler)
        HEALTH_PATH.unlink(missing_ok=True)

    @tasks.loop(time=time(0, 0, 10, tzinfo=UTC))
    async def daily_alerts(self) -> None:
        """Run the daily shop and skin-alert job."""
        with self.job_health["daily_alerts"].track("daily_alerts"):
            try:
                summary = await self.run_alerts()
                if summary["shop_failures"] or summary["delivery_failures"]:
                    self.job_health["daily_alerts"].failure("daily_alerts")
            except* TRANSIENT_DATABASE_ERRORS as group:
                # Clock-loop retries can execute the next scheduled day's run twice.
                self.job_health["daily_alerts"].failure("daily_alerts")
                log.warning("Daily alert run failed", exc_info=group)

    async def run_alerts(self) -> dict[str, int]:
        """Process eligible users' shops and return counts for the completed run."""
        await self.bot.moderation.reload()
        summary = await run_daily_alerts(
            self.bot.shop,
            alert_concurrency=self.bot.config.alert_concurrency,
            delay_between_alerts_seconds=self.bot.config.delay_between_alerts_seconds,
            dry_run=False,
            on_shop=self._deliver_daily_alert_result,
            on_credentials_expired=self._credentials_expired,
            skip_user=self._skip_banned,
        )
        log.info(
            "daily run finished: "
            f"{summary['users']} users, {summary['shops']} shops, "
            f"{summary['alerts']} alerts, {summary['failures']} failures "
            f"(expired logins {summary['expired_logins']}, "
            f"shop {summary['shop_failures']}, "
            f"delivery {summary['delivery_failures']})"
        )
        return summary

    async def _skip_banned(self, user_id: int) -> bool:
        """Refresh with the shorter daily window and report whether the user is blocked."""
        await self.bot.moderation.refresh_if_stale(max_age=DAILY_BAN_REFRESH_SECONDS)
        return self.bot.moderation.is_banned(
            user_id, None
        ) or self.bot.moderation.is_pattern_banned(user_id)

    @tasks.loop(time=time(0, 15, tzinfo=UTC))
    async def analytics_retention(self) -> None:
        """Delete expired command analytics and storefront observations."""
        with self.job_health["analytics_retention"].track("analytics_retention"):
            now = datetime.now(UTC)
            days = getattr(self.bot.config, "analytics_retention_days", 90)
            removed = await prune_command_analytics(now - timedelta(days=days))
            log.info(f"removed {removed} analytics rows older than {days} days")
            shop_days = getattr(self.bot.config, "shop_stats_retention_days", 365)
            removed = await prune_shop_stats(now - timedelta(days=shop_days))
            log.info(
                f"removed {removed} storefront observations older than {shop_days} days"
            )

    @tasks.loop(minutes=30)
    async def topgg_stats(self) -> None:
        """Post the guild and shard counts to top.gg while a token is configured."""
        token = self.bot.config.topgg_token
        user = self.bot.user
        if not token or user is None:
            return
        try:
            await post_stats(
                self.bot.riot_http,
                token=token,
                bot_id=user.id,
                server_count=len(self.bot.guilds),
                shard_count=self.bot.shard_count,
            )
        except HTTPFailureError:
            log.warning("Could not post top.gg stats", exc_info=True)

    async def _deliver_daily_alert_result(
        self,
        user: User,
        matches: list[tuple[Alert, Offer]],
        daily_shop: tuple[Account, ShopData] | None,
    ) -> int:
        """Deliver a user's matches together and their daily shop separately."""
        try:
            target = self.bot.get_user(user.id) or await self.bot.fetch_user(user.id)
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not resolve alert recipient", exc_info=True)
            return ceil(len(matches) / ALERTS_PER_DM) + bool(daily_shop)
        failures = 0
        locale = _dm_locale(user)
        for batch in batched(matches, ALERTS_PER_DM, strict=False):
            try:
                currency = await self.bot.emoji_service.currency("vp") or "VP"
            except DISCORD_HTTP_ERRORS:
                log.warning("Could not prepare skin alerts", exc_info=True)
                failures += 1
                continue
            live = await retry_lookup(partial(current_alert_matches, user.id, batch))
            if not live:
                continue
            if not await self._send_alerts(target, live, locale, currency):
                failures += 1
                continue
            await retry_lookup(partial(mark_alerts_notified, user.id, live))
        if daily_shop:
            failures += not await self._send_daily_shop(target, user, *daily_shop)
        return failures

    async def _send_alerts(
        self,
        target: discord.User | discord.Member,
        matches: list[tuple[Alert, Offer]],
        locale: discord.Locale,
        currency: str,
    ) -> bool:
        """Send a user's matching skins with an account-specific button for each."""

        def alert_card(alert: Alert, offer: Offer) -> discord.Embed:
            """Show the skin's own store, expiry, and price."""
            skin_name = self.bot.emoji_service.skin_name(
                offer.skin.name_for(locale)
                or self.bot.translator.text(locale, "alert-unknown-skin"),
                offer.skin.tier_uuid,
            )
            # Only Night Market offers carry a discount in the shop service.
            message = (
                "alert-notification-night-market"
                if offer.discount_price is not None
                else "alert-notification"
            )
            card = embed(
                self.bot.translator.text(
                    locale,
                    message,
                    skin=skin_name,
                    username=discord.utils.escape_markdown(alert.account.username),
                    timestamp=timestamp(offer.expires),
                )
                + "\n"
                + _price_line(
                    currency,
                    offer.discount_price
                    if offer.discount_price is not None
                    else offer.price,
                    offer.price,
                    offer.discount_percent,
                    translator=self.bot.translator,
                    locale=locale,
                )
            )
            if offer.skin.icon:
                card.set_thumbnail(url=offer.skin.icon)
            return card

        controls = view()
        remove = self.bot.translator.text(locale, "alerts-remove-button")
        multiple_accounts = len({a.account.puuid for a, _ in matches}) > 1
        cards = []
        for alert, offer in matches:
            cards.append(alert_card(alert, offer))
            label = remove
            if multiple_accounts:
                label += f" · {alert.account.username}"
            if len(matches) > 1:
                label += f" · {offer.skin.name_for(locale)}"
            controls.add_item(
                OwnedActionButton(
                    "remove_alert",
                    alert.account.user_id,
                    str(alert.id),
                    label=label[:80],
                    style=discord.ButtonStyle.danger,
                )
            )
        try:
            await target.send(embeds=cards, view=controls)
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not deliver skin alerts", exc_info=True)
            return False
        log.info(
            "Delivered %d skin alerts to %s",
            len(matches),
            user_label(target),
        )
        return True

    async def _send_daily_shop(
        self,
        target: discord.User | discord.Member,
        user: User,
        account: Account,
        shop: ShopData,
    ) -> bool:
        """DM the selected account's daily shop and report delivery success."""
        try:
            vp = await self.bot.emoji_service.currency("vp") or "VP"
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not deliver daily shop notification", exc_info=True)
            return False
        current = await retry_lookup(
            account.persisted_row().select_related("user").get_or_none
        )
        if (
            current is None
            or current.user_id != user.id
            or not current.user.daily_shop_enabled
            or current.user.current_account_id != current.puuid
        ):
            return True
        account = current
        locale = _dm_locale(current.user)
        controls = view()
        try:
            cards = offer_cards(
                self.bot.translator.text(
                    locale,
                    "shop-daily-header",
                    username=discord.utils.escape_markdown(account.username),
                    timestamp=timestamp(shop.expires),
                ),
                shop.offers,
                vp,
                link_item_image=self.bot.config.link_item_image,
                unknown_skin_name=self.bot.translator.text(locale, "common-unknown"),
                translator=self.bot.translator,
                emoji_service=self.bot.emoji_service,
                locale=locale,
            )
            add_skin_selector(
                controls,
                user.id,
                shop.offers,
                shop.expires,
                self.bot.emoji_service,
                self.bot.translator,
                locale,
            )
            add_shop_mode_buttons(
                controls,
                user.id,
                account.puuid,
                shop,
                self.bot.translator,
                locale,
            )
            controls.add_item(
                OwnedActionButton(
                    "disable_daily_shop",
                    user.id,
                    label=self.bot.translator.text(locale, "daily-shop-disable-button"),
                )
            )
            await target.send(embeds=cards, view=controls)
        except DISCORD_HTTP_ERRORS:
            log.warning("Could not deliver daily shop notification", exc_info=True)
            return False
        log.info(
            "Delivered daily shop for Riot account %s to %s",
            account_label(
                getattr(account, "username", None),
                getattr(account, "puuid", None),
            ),
            user_label(target),
        )
        return True

    async def _credentials_expired(self, user: User, names: list[str]) -> int:
        """List the affected Riot accounts in one private login reminder."""
        try:
            target = self.bot.get_user(user.id) or await self.bot.fetch_user(user.id)
            locale = _dm_locale(user)
            accounts = "\n".join(
                f"• {discord.utils.escape_markdown(name)}" for name in names
            )
            await target.send(
                embed=embed(
                    self.bot.translator.text(locale, "alerts-credentials-expired")
                    + "\n\n"
                    + accounts
                ),
                view=view(
                    OwnedActionButton(
                        "login_start",
                        user.id,
                        label=self.bot.translator.text(locale, "login-button"),
                        style=discord.ButtonStyle.primary,
                    )
                ),
            )
        except DISCORD_HTTP_ERRORS:
            log.warning(
                "Could not notify user about expired Riot credentials", exc_info=True
            )
            return 1
        log.info(
            "Notified %s that Riot credentials expired",
            user_label(target),
        )
        return 0

    @tasks.loop(minutes=15)
    async def version_refresh(self) -> None:
        """Refresh the Riot client version, the catalog, and the game metadata."""
        with self.job_health["version_refresh"].track("version_refresh"):
            # One upstream fetch feeds both the request headers and the catalog check.
            failure: HTTPFailureError | None = None
            try:
                version = await self.bot.auth.refresh_version()
            except HTTPFailureError as exc:
                # The catalog has its own, looser parser; let it still run.
                failure = exc
                version = None
            self.bot.shop.prune_expired()
            await self.bot.catalog.refresh(check_version=True, version=version)
            # Warm the maps, ranks, and seasons so a profile never fetches them.
            await self.bot.catalog.refresh_game_metadata()
            if failure is not None:
                # Re-raise so the loop retries and the job is marked failed.
                raise failure

    @tasks.loop(seconds=10)
    async def log_flush(self) -> None:
        """Measure log delivery, preserving the queue after Discord failures."""
        with self.job_health["log_flush"].track("log_flush"):
            await self._flush_logs()

    def _take_log_batch(self) -> list[str]:
        """Take the next code-block message body from buffered log lines."""
        # Discord message content caps at 2000 characters; fences take 8.
        budget = 1992
        lines: list[str] = []
        length = 0
        while self.discord_log_handler.messages:
            line = self.discord_log_handler.messages[0]
            if lines and length + len(line) + 2 > budget:
                break
            self.discord_log_handler.messages.popleft()
            lines.append(line)
            length += len(line) + (2 if len(lines) > 1 else 0)
        return lines

    def _requeue_log_batch(self, lines: list[str]) -> None:
        """Restore a failed batch without dropping newer buffered log lines."""
        messages = self.discord_log_handler.messages
        room = (
            len(lines)
            if messages.maxlen is None
            else max(0, messages.maxlen - len(messages))
        )
        # Keep the newest lines when the buffer filled during the failed send.
        # Clamp the slice: room can exceed the batch and a negative start
        # would silently restore only the last line.
        for line in reversed(lines[max(0, len(lines) - room) :]):
            messages.appendleft(line)

    async def _flush_logs(self) -> None:
        """Send buffered log lines to Discord and requeue them after delivery failures."""
        if not self.discord_log_handler.messages or not self.bot.config.log_channel_id:
            return

        def messageable_send(
            channel: object,
        ) -> Callable[..., Awaitable[object]]:
            send = getattr(channel, "send", None)
            if not callable(send):
                raise TypeError("LOG_CHANNEL_ID must reference a messageable channel")
            return send

        def fail(exc: Exception) -> None:
            """Record one log-channel delivery failure."""
            self.job_health["log_flush"].failure("log_flush")
            log.warning(
                "Could not deliver buffered logs to the log channel", exc_info=exc
            )

        try:
            channel = self.bot.get_channel(
                self.bot.config.log_channel_id
            ) or await self.bot.fetch_channel(self.bot.config.log_channel_id)
            send = messageable_send(channel)
        except (*DISCORD_HTTP_ERRORS, TypeError) as exc:
            fail(exc)
            return
        for _ in range(MAX_LOG_BATCHES_PER_FLUSH):
            lines = self._take_log_batch()
            if not lines:
                break
            body = "\n\n".join(lines)
            content = "```\n" + body + "\n```"
            try:
                if len(content) <= 2000:
                    await send(
                        content=content,
                        allowed_mentions=discord.AllowedMentions.none(),
                    )
                else:
                    await send(
                        content="Oversized log entry attached.",
                        file=discord.File(
                            io.BytesIO(body.encode("utf-8")),
                            filename="log-entry.txt",
                        ),
                        allowed_mentions=discord.AllowedMentions.none(),
                    )
            except (*DISCORD_HTTP_ERRORS, TypeError) as exc:
                fail(exc)
                self._requeue_log_batch(lines)
                break

    @tasks.loop(seconds=30)
    async def health_watch(self) -> None:
        """Publish Discord, database, and scheduled-job health for Docker and operators."""
        now = unix_time()
        jobs = {
            name: state.snapshot(
                running=loop.is_running(), failed=loop.failed(), now=now
            )
            for name, state in self.job_health.items()
            if name != "log_flush" or self.bot.config.log_channel_id
            for loop in (getattr(self, name),)
        }
        extra = self.bot.get_cog("ExtraCog")
        missing_shard_job = False
        if self.bot.config.shard_status_channel_id:
            missing_shard_job = not isinstance(extra, ExtraCog)
        if isinstance(extra, ExtraCog) and self.bot.config.shard_status_channel_id:
            jobs["shard_status"] = extra.job_health.snapshot(
                running=extra.shard_status.is_running(),
                failed=extra.shard_status.failed(),
                now=now,
            )
        problems = [name for name, state in jobs.items() if not state["healthy"]]
        if missing_shard_job:
            problems.append("shard_status")
        if (
            not self.bot.is_ready()
            or self.bot.is_closed()
            or any(shard.is_closed() for shard in self.bot.shards.values())
        ):
            problems.append("discord")
        try:
            await asyncio.wait_for(ping_database(), timeout=5)
        except Exception:
            log.warning("Database health probe failed", exc_info=True)
            problems.append("database")
        if problems != self._health_problems:
            if problems:
                log.error(f"health problems: {', '.join(problems)}")
            else:
                log.info("healthy again")
            self._health_problems = problems
        write_health(
            {
                "healthy": not problems,
                "checked_at": unix_time(),
                "jobs": jobs,
                "problems": problems,
            }
        )

    @tasks.loop(minutes=2)
    async def rotate_presence(self) -> None:
        """Rotate the bot's presence through the shuffled status texts."""
        kind, text = self._next_presence()
        activity = discord.Activity(type=kind, name=text)
        self.bot.activity = activity
        try:
            await self.bot.change_presence(activity=activity)
        except ConnectionClosed, discord.HTTPException:
            log.debug("Presence rotation skipped while the gateway reconnects")

    def _next_presence(self) -> tuple[discord.ActivityType, str]:
        """Return the next text, cycling activity types so each stays balanced."""
        if not any(self._presence_queues.values()):
            self._refill_presence_queues()
        for _ in self._presence_order:
            kind = self._presence_order[self._presence_turn]
            self._presence_turn = (self._presence_turn + 1) % len(self._presence_order)
            if self._presence_queues[kind]:
                self._last_presence_kind = kind
                return kind, self._presence_queues[kind].pop()
        raise RuntimeError("presence rotation queue is empty")

    def _refill_presence_queues(self) -> None:
        """Shuffle each type's texts and choose a fresh rotating type order."""
        queues: dict[discord.ActivityType, list[str]] = {}
        for kind, text in PRESENCE_TEXTS:
            queues.setdefault(kind, []).append(text)
        for texts in queues.values():
            random.shuffle(texts)
        order = list(queues)
        random.shuffle(order)
        if len(order) > 1 and order[0] == self._last_presence_kind:
            order.append(order.pop(0))
        self._presence_queues = queues
        self._presence_order = order
        self._presence_turn = 0

    @topgg_stats.before_loop
    @rotate_presence.before_loop
    @daily_alerts.before_loop
    @version_refresh.before_loop
    @analytics_retention.before_loop
    @log_flush.before_loop
    @health_watch.before_loop
    async def before_jobs(self) -> None:
        """Wait for Discord readiness before starting any background job."""
        await self.bot.wait_until_ready()


async def setup(bot: BotFraggBot) -> None:
    """Register the background-task cog with the bot."""
    await bot.add_cog(TasksCog(bot))
