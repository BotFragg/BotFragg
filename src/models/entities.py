"""Tortoise ORM entities and database constraints for BotFragg data."""

from __future__ import annotations

from tortoise import fields
from tortoise.indexes import Index
from tortoise.models import Model
from tortoise.queryset import QuerySet


class User(Model):
    """Store Discord preferences and the selected linked VALORANT account."""

    id = fields.BigIntField(primary_key=True)
    current_account_id = fields.CharField(max_length=64, null=True)
    # Last locale seen on a successful command; background DMs only. Live
    # responses must use interaction.locale.
    locale = fields.CharField(max_length=16, default="en-US", db_default="en-US")
    daily_shop_enabled = fields.BooleanField(default=False)
    alert_all_accounts = fields.BooleanField(default=False, db_default=False)
    night_market_alerts_enabled = fields.BooleanField(default=True, db_default=True)
    hide_ign = fields.BooleanField(default=False)
    others_can_view_shop = fields.BooleanField(default=False)
    others_can_view_profile = fields.BooleanField(default=False, db_default=False)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    accounts: fields.ReverseRelation[Account]


class Account(Model):
    """Store a user's Riot identity and encrypted authentication payload."""

    def persisted_row(self) -> QuerySet[Account]:
        """Scope access to this account's original owner and creation time."""
        return Account.filter(
            puuid=self.puuid, user_id=self.user_id, created_at=self.created_at
        )

    puuid = fields.CharField(max_length=64, primary_key=True)
    user_id: int  # Tortoise creates the FK scalar alongside the relation at runtime.
    user: fields.ForeignKeyRelation[User] = fields.ForeignKeyField(
        "models.User", related_name="accounts", on_delete=fields.CASCADE
    )
    username = fields.CharField(max_length=128)
    region = fields.CharField(max_length=16, null=True)
    auth_blob = fields.TextField(null=True)
    auth_version = fields.IntField(default=0)
    expiry_notice_sent = fields.BooleanField(default=False, db_default=False)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    alerts: fields.ReverseRelation[Alert]

    class Meta(Model.Meta):
        """Index the owner column used by every account lookup."""

        indexes = (Index(fields=["user_id"]),)


class Alert(Model):
    """Store a skin alert belonging to one linked Riot account."""

    def persisted_row(self) -> QuerySet[Alert]:
        """Scope access to this alert and its account's original identity."""
        return Alert.filter(
            id=self.id,
            created_at=self.created_at,
            account_id=self.account.puuid,
            account__user_id=self.account.user_id,
            account__created_at=self.account.created_at,
        )

    id = fields.IntField(primary_key=True)
    account: fields.ForeignKeyRelation[Account] = fields.ForeignKeyField(
        "models.Account", related_name="alerts", on_delete=fields.CASCADE
    )
    skin_uuid = fields.UUIDField()
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta(Model.Meta):
        """Prevent duplicate alerts for the same account and skin."""

        unique_together = (("account", "skin_uuid"),)


class AlertNotification(Model):
    """Record the live offer window an account was already alerted about.

    Keyed by account and skin rather than by alert so removing and re-adding an
    alert within the same offer window does not repeat the notification.
    """

    id = fields.IntField(primary_key=True)
    account: fields.ForeignKeyRelation[Account] = fields.ForeignKeyField(
        "models.Account", related_name="alert_notifications", on_delete=fields.CASCADE
    )
    skin_uuid = fields.UUIDField()
    expires = fields.DatetimeField()

    class Meta(Model.Meta):
        """Keep one live offer marker per account and skin."""

        unique_together = (("account", "skin_uuid"),)


class CommandInvocation(Model):
    """Store a completed command and its optional guild and channel context."""

    # BigIntField keeps ids from overflowing even if retention is delayed.
    id = fields.BigIntField(primary_key=True)
    command = fields.CharField(max_length=256)
    user_id = fields.BigIntField()
    guild_id = fields.BigIntField(null=True)
    channel_id = fields.BigIntField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta(Model.Meta):
        """Index creation time so retention can prune old analytics efficiently."""

        indexes = (Index(fields=["created_at"]),)


class ShardStatusMessage(Model):
    """Map each configured Discord channel to its persistent status message."""

    channel_id = fields.BigIntField(primary_key=True)
    message_id = fields.BigIntField()


class DevMaintenance(Model):
    """Store the singleton maintenance mode and its operator audit details."""

    id = fields.BigIntField(primary_key=True, default=1)
    enabled = fields.BooleanField(default=False)
    reason = fields.CharField(max_length=500, null=True)
    updated_by = fields.BigIntField(null=True)
    updated_at = fields.DatetimeField(auto_now=True)


class DevAnnouncement(Model):
    """Retain an operator-published announcement for private delivery."""

    id = fields.IntField(primary_key=True)
    message = fields.TextField()
    created_by = fields.BigIntField()
    created_at = fields.DatetimeField(auto_now_add=True)


class DevAnnouncementRead(Model):
    """Record that a Discord user has read a specific announcement."""

    id = fields.IntField(primary_key=True)
    user_id = fields.BigIntField()
    announcement_id = fields.BigIntField()
    read_at = fields.DatetimeField(auto_now_add=True)

    class Meta(Model.Meta):
        """Allow one read marker per user and announcement with indexed lookups."""

        unique_together = (("user_id", "announcement_id"),)
        indexes = (Index(fields=["user_id"]),)


class ModerationTarget(Model):
    """Store the current ban state for one Discord user or server."""

    id = fields.IntField(primary_key=True)
    target_type = fields.CharField(max_length=8)
    target_id = fields.BigIntField()
    active = fields.BooleanField(default=False)
    reason = fields.CharField(max_length=500, null=True)
    updated_by = fields.BigIntField()
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta(Model.Meta):
        """Keep one state row per target."""

        unique_together = (("target_type", "target_id"),)


class ModerationEvent(Model):
    """Retain an append-only ban or unban audit entry."""

    id = fields.IntField(primary_key=True)
    target_type = fields.CharField(max_length=8)
    target_id = fields.BigIntField()
    action = fields.CharField(max_length=8)
    reason = fields.CharField(max_length=500, null=True)
    actor_id = fields.BigIntField()
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta(Model.Meta):
        """Index the target and time used by history lookups."""

        indexes = (Index(fields=["target_type", "target_id", "created_at"]),)


class ModerationPattern(Model):
    """Store an owner-managed custom regex rule that bans linked users."""

    id = fields.IntField(primary_key=True)
    pattern = fields.CharField(max_length=200, unique=True)
    active = fields.BooleanField(default=False)
    reason = fields.CharField(max_length=500, null=True)
    updated_by = fields.BigIntField()
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)


class ShopOfferObservation(Model):
    """Store one deduplicated storefront offer observation for public insights."""

    id = fields.IntField(primary_key=True)
    account_key = fields.CharField(max_length=64)
    offer_type = fields.CharField(max_length=16)
    skin_uuid = fields.CharField(max_length=64)
    skin_name_en = fields.CharField(max_length=256)
    offer_uuid = fields.CharField(max_length=64)
    region = fields.CharField(max_length=16, null=True)
    window_expires = fields.DatetimeField()
    base_price = fields.IntField()
    final_price = fields.IntField()
    discount_percent = fields.IntField(null=True)
    observed_at = fields.DatetimeField(auto_now_add=True)

    class Meta(Model.Meta):
        """Deduplicate offers per shop window and index time-based queries."""

        unique_together = (
            ("account_key", "offer_type", "skin_uuid", "window_expires"),
        )
        indexes = (Index(fields=["observed_at", "offer_type", "skin_uuid"]),)


class ItemPrice(Model):
    """Store the latest standard VP price observed for a skin or bundle item."""

    item_uuid = fields.CharField(max_length=64, primary_key=True)
    item_type = fields.CharField(max_length=32, default="skin", db_default="skin")
    price = fields.IntField()
    observed_at = fields.DatetimeField(auto_now=True)
