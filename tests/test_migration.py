"""Tests for schema migrations and database connection setup."""

from __future__ import annotations

import importlib
from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import UUID

import pytest
from tortoise import Tortoise, connections
from tortoise.exceptions import IntegrityError, OperationalError
from tortoise.migrations.executor import MigrationExecutor, MigrationTarget

import src.database as database
from src.config import Settings
from src.database import TORTOISE_CONFIG
from src.models import (
    Account,
    Alert,
    AlertNotification,
    CommandInvocation,
    DevAnnouncement,
    DevAnnouncementRead,
    DevMaintenance,
    ItemPrice,
    ModerationEvent,
    ModerationTarget,
    ShardStatusMessage,
    ShopOfferObservation,
    User,
)
from src.services.accounts import delete_user_data


@pytest.mark.parametrize(
    ("command", "options"),
    [("migrate", ["--dry-run"]), ("makemigrations", ["--name", "add_field"])],
)
def test_migration_commands_forward_options_and_exit_status(
    monkeypatch, command, options
):
    """Use the bot's configuration and preserve Tortoise's failure status."""
    run = AsyncMock(return_value=1)
    monkeypatch.setattr("tortoise.cli.cli.run_cli_async", run)
    monkeypatch.setattr("sys.argv", [command, *options])

    assert getattr(database, command)() == 1
    run.assert_awaited_once_with(
        ["-c", "src.database.TORTOISE_CONFIG", command, *options]
    )


async def test_rollback_undoes_only_the_last_applied_migration(migration_url, capsys):
    """Check an empty database, preview, two single steps, and reapplication."""
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={"connections": {"default": migration_url}, "apps": apps}
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        history = executor.recorder.applied_migrations
        await database.rollback_latest(executor, dry_run=False)
        assert "No migrations" in capsys.readouterr().out
        await executor.migrate()
        applied = await history()
        await database.rollback_latest(executor, dry_run=True)
        assert applied[-1].name in capsys.readouterr().out
        assert await history() == applied
        for count in (1, 2):
            await database.rollback_latest(executor, dry_run=False)
            assert await history() == applied[:-count]
        await executor.migrate()
        assert await history() == applied
    finally:
        await Tortoise.close_connections()


async def test_rollback_refuses_a_plan_with_multiple_steps():
    executor = SimpleNamespace(
        recorder=SimpleNamespace(
            applied_migrations=AsyncMock(
                return_value=[MigrationTarget("models", "latest")]
            )
        ),
        plan=AsyncMock(return_value=[object(), object()]),
        migrate=AsyncMock(),
    )
    with pytest.raises(SystemExit, match="Check migration history"):
        await database.rollback_latest(executor, dry_run=False)
    executor.migrate.assert_not_awaited()


async def test_migrations_apply_write_delete_and_rollback(migration_url):
    """Exercise the actual migration chain and model constraints on both backends."""
    url = migration_url
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={
            "connections": {"default": url},
            "apps": apps,
            "use_tz": True,
            "timezone": "UTC",
        }
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        await executor.migrate()
        await executor.migrate()
        if url.startswith("postgres"):
            _, rows = await connections.get("default").execute_query(
                "SELECT data_type FROM information_schema.sequences "
                "WHERE sequence_name = 'commandinvocation_id_seq' "
                "AND sequence_schema = current_schema()"
            )
            assert rows[0]["data_type"] == "bigint"
        user = await User.create(id=101)
        account = await Account.create(
            puuid="synthetic", user=user, username="Synthetic"
        )
        skin = UUID("00000000-0000-0000-0000-000000000001")
        await Alert.create(account=account, skin_uuid=skin)
        with pytest.raises(IntegrityError):
            await Alert.create(account=account, skin_uuid=skin)
        await AlertNotification.create(
            account=account, skin_uuid=skin, expires=datetime(2026, 1, 1, tzinfo=UTC)
        )
        await DevMaintenance.create(
            id=1, enabled=True, reason="synthetic", updated_by=101
        )
        announcement = await DevAnnouncement.create(message="synthetic", created_by=101)
        await DevAnnouncementRead.create(user_id=101, announcement_id=announcement.id)
        with pytest.raises(IntegrityError):
            await DevAnnouncementRead.create(
                user_id=101, announcement_id=announcement.id
            )
        await ModerationTarget.create(target_type="user", target_id=101, updated_by=101)
        with pytest.raises(IntegrityError):
            await ModerationTarget.create(
                target_type="user", target_id=101, updated_by=101
            )
        await ModerationEvent.create(
            target_type="user", target_id=101, action="ban", actor_id=101
        )
        await ItemPrice.create(item_uuid="synthetic-skin", item_type="skin", price=1775)
        await ItemPrice.create(
            item_uuid="synthetic-card", item_type="player_card", price=375
        )
        observation = await ShopOfferObservation.create(
            account_key="synthetic-account",
            offer_type="daily",
            skin_uuid="synthetic-skin",
            skin_name_en="Synthetic Skin",
            offer_uuid="synthetic-offer",
            region="na",
            window_expires=datetime(2026, 1, 1, tzinfo=UTC),
            base_price=1775,
            final_price=1775,
        )
        assert observation.skin_name_en == "Synthetic Skin"
        with pytest.raises(IntegrityError):
            await ShopOfferObservation.create(
                account_key="synthetic-account",
                offer_type="daily",
                skin_uuid="synthetic-skin",
                skin_name_en="Synthetic Skin",
                offer_uuid="synthetic-offer",
                region="na",
                window_expires=datetime(2026, 1, 1, tzinfo=UTC),
                base_price=1775,
                final_price=1775,
            )
        await CommandInvocation.create(user_id=user.id, command="synthetic")
        large = await CommandInvocation.create(
            id=2**31, user_id=user.id, command="synthetic-large"
        )
        assert large.id == 2**31
        await ShardStatusMessage.create(channel_id=101, message_id=201)
        assert await account.persisted_row().exists()
        assert await delete_user_data(user.id)
        for model in (User, Account, Alert, AlertNotification):
            assert not await model.exists()
        assert await CommandInvocation.exists(user_id=user.id)
        assert await ModerationTarget.exists(target_type="user", target_id=101)
        assert await ModerationEvent.exists(target_type="user", target_id=101)
        # The retention check above keeps these rows. Clear the large id and its
        # sequence before the schema rollback; the guard has its own unit test.
        await CommandInvocation.all().delete()
        if url.startswith("postgres"):
            await connections.get("default").execute_query(
                "ALTER SEQUENCE commandinvocation_id_seq RESTART WITH 1"
            )
        await executor.migrate([MigrationTarget("models", "0003_add_suggestions")])
        await executor.migrate()
        await ShardStatusMessage.create(channel_id=102, message_id=202)
        assert await ShardStatusMessage.exists(channel_id=102)
        await executor.migrate(
            [MigrationTarget("models", "0011_add_alert_notifications")]
        )
        for model in (DevMaintenance, DevAnnouncement, DevAnnouncementRead):
            with pytest.raises(OperationalError):
                await model.all().exists()
        await executor.migrate()
        await DevMaintenance.create(id=1)
    finally:
        await Tortoise.close_connections()


async def test_shop_sharing_migration_backfills_existing_users(migration_url):
    """Verify that opting in survives a rollback and existing users start private."""
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={
            "connections": {"default": migration_url},
            "apps": apps,
            "use_tz": True,
            "timezone": "UTC",
        }
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        await executor.migrate(
            [MigrationTarget("models", "0004_add_shard_status_message")]
        )
        client = connections.get("default")
        # Write through SQL: the live model has columns this schema predates.
        await client.execute_script(
            'INSERT INTO "user" '
            "(id, daily_shop_enabled, hide_ign, others_can_view_shop, "
            "created_at, updated_at) VALUES "
            "(101, FALSE, FALSE, TRUE, '2026-01-01 00:00:00+00', "
            "'2026-01-01 00:00:00+00')"
        )
        await executor.migrate([MigrationTarget("models", "0005_shop_sharing_opt_in")])
        rows = await client.execute_query_dict(
            'SELECT others_can_view_shop FROM "user" WHERE id = 101'
        )
        assert bool(rows[0]["others_can_view_shop"]) is False
        await executor.migrate(
            [MigrationTarget("models", "0004_add_shard_status_message")]
        )
        # Rolling back must not publish shops the user chose to keep private.
        rows = await client.execute_query_dict(
            'SELECT others_can_view_shop FROM "user" WHERE id = 101'
        )
        assert bool(rows[0]["others_can_view_shop"]) is False
    finally:
        await Tortoise.close_connections()


async def test_bundle_item_price_migration_preserves_skin_prices(migration_url):
    """Upgrading keeps existing learned skin prices as skin-typed rows."""
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={
            "connections": {"default": migration_url},
            "apps": apps,
            "use_tz": True,
            "timezone": "UTC",
        }
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        await executor.migrate([MigrationTarget("models", "0016_add_shop_stats")])
        client = connections.get("default")
        await client.execute_script(
            'INSERT INTO "skinprice" (skin_uuid, price, observed_at) '
            "VALUES ('legacy-skin', 1775, '2026-01-01 00:00:00+00')"
        )
        await executor.migrate()
        rows = await client.execute_query_dict(
            'SELECT item_uuid, item_type, price FROM "itemprice" '
            "WHERE item_uuid = 'legacy-skin'"
        )
        assert rows == [
            {"item_uuid": "legacy-skin", "item_type": "skin", "price": 1775}
        ]
    finally:
        await Tortoise.close_connections()


async def test_alert_preferences_are_backfilled_for_existing_users(migration_url):
    """Keep Night Market alerts on and all-account alerts opt-in after upgrades."""
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={
            "connections": {"default": migration_url},
            "apps": apps,
            "use_tz": True,
            "timezone": "UTC",
        }
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        await executor.migrate(
            [MigrationTarget("models", "0010_index_analytics_created_at")]
        )
        client = connections.get("default")
        # Write through SQL: the live model has columns this schema predates.
        await client.execute_script(
            'INSERT INTO "user" '
            "(id, daily_shop_enabled, hide_ign, others_can_view_shop, "
            "created_at, updated_at) VALUES "
            "(101, FALSE, FALSE, TRUE, '2026-01-01 00:00:00+00', "
            "'2026-01-01 00:00:00+00')"
        )
        await client.execute_script(
            'INSERT INTO "account" '
            "(puuid, user_id, username, auth_version, created_at, updated_at) VALUES "
            "('main', 101, 'Main#NA', 3, '2026-01-01 00:00:00+00', "
            "'2026-01-01 00:00:00+00')"
        )
        await executor.migrate()
        user = await User.get(id=101)
        account = await Account.get(puuid="main")
        assert user.night_market_alerts_enabled is True
        assert user.alert_all_accounts is False
        assert account.expiry_notice_sent is False
        assert account.auth_version == 3
    finally:
        await Tortoise.close_connections()


async def test_user_locale_is_backfilled_with_english(migration_url):
    """Upgrading gives existing users a locale instead of a NULL or missing column."""
    apps = TORTOISE_CONFIG["apps"]
    await Tortoise.init(
        config={
            "connections": {"default": migration_url},
            "apps": apps,
            "use_tz": True,
            "timezone": "UTC",
        }
    )
    try:
        executor = MigrationExecutor(connections.get("default"), apps)
        await executor.migrate([MigrationTarget("models", "0012_add_dev_notices")])
        client = connections.get("default")
        # Write through SQL: the live model has columns this schema predates.
        await client.execute_script(
            'INSERT INTO "user" '
            "(id, daily_shop_enabled, hide_ign, others_can_view_shop, "
            "created_at, updated_at) VALUES "
            "(101, FALSE, FALSE, TRUE, '2026-01-01 00:00:00+00', "
            "'2026-01-01 00:00:00+00')"
        )
        await executor.migrate()
        rows = await client.execute_query_dict(
            'SELECT locale FROM "user" WHERE id = 101'
        )
        assert rows[0]["locale"] == "en-US"
    finally:
        await Tortoise.close_connections()


@pytest.mark.parametrize(
    ("message", "raises"),
    [
        ("index idx_account_user_id_synthetic already exists", False),
        ("disk I/O error", True),
    ],
)
async def test_index_migration_tolerates_a_preexisting_index(message, raises) -> None:
    """A dev database may already have the index from schema generation."""
    module = importlib.import_module(
        "src.migrations.0006_index_owners_and_widen_analytics"
    )
    editor = SimpleNamespace(add_index=AsyncMock(side_effect=OperationalError(message)))
    apps = SimpleNamespace(get_model=lambda *_args: SimpleNamespace())

    if raises:
        with pytest.raises(OperationalError):
            await module._create_account_index(apps, editor)
    else:
        await module._create_account_index(apps, editor)


@pytest.mark.parametrize(
    ("message", "raises"),
    [
        ("index idx_commandinvocation_created_at already exists", False),
        ("disk I/O error", True),
    ],
)
async def test_retention_index_migration_tolerates_a_preexisting_index(
    message, raises
) -> None:
    """A dev database may already have the index from schema generation."""
    module = importlib.import_module("src.migrations.0010_index_analytics_created_at")
    editor = SimpleNamespace(add_index=AsyncMock(side_effect=OperationalError(message)))
    apps = SimpleNamespace(get_model=lambda *_args: SimpleNamespace())

    if raises:
        with pytest.raises(OperationalError):
            await module._create_index(apps, editor)
    else:
        await module._create_index(apps, editor)


@pytest.mark.parametrize(
    ("max_id", "sequence_value", "refused"),
    [
        (2**31, 1, True),
        (1, 2**31, True),
        (None, 1, False),
        (2**31 - 1, 2**31 - 1, False),
    ],
)
async def test_rollback_guard_checks_ids_and_sequence(
    max_id, sequence_value, refused
) -> None:
    """Rolling back must not silently narrow a column that no longer fits."""
    module = importlib.import_module(
        "src.migrations.0006_index_owners_and_widen_analytics"
    )
    client = SimpleNamespace(
        execute_query=AsyncMock(
            return_value=(1, [{"max_id": max_id, "sequence_value": sequence_value}])
        )
    )
    editor = SimpleNamespace(DIALECT="postgres", client=client)

    if refused:
        with pytest.raises(RuntimeError):
            await module._guard_rollback(None, editor)
    else:
        await module._guard_rollback(None, editor)


def test_sqlite_in_memory_url_is_preserved() -> None:
    """Verify that the SQLite in-memory URL is preserved."""
    assert database._database_url("sqlite://:memory:") == "sqlite://:memory:"


def test_native_initial_migration_matches_current_models() -> None:
    """Verify that native initial migration matches current models."""
    module = importlib.import_module("src.migrations.0001_initial")

    assert TORTOISE_CONFIG["apps"]["models"]["migrations"] == "src.migrations"
    assert module.Migration.initial is True
    assert {operation.name for operation in module.Migration.operations} == {
        "User",
        "Account",
        "Alert",
    }

    analytics_module = importlib.import_module(
        "src.migrations.0002_add_command_analytics"
    )
    assert analytics_module.Migration.dependencies == [("models", "0001_initial")]
    assert [operation.name for operation in analytics_module.Migration.operations] == [
        "CommandInvocation"
    ]

    suggestions_module = importlib.import_module("src.migrations.0003_add_suggestions")
    assert suggestions_module.Migration.dependencies == [
        ("models", "0002_add_command_analytics")
    ]
    assert {
        operation.name for operation in suggestions_module.Migration.operations
    } == {
        "Suggestion",
        "SuggestionFollower",
    }

    status_module = importlib.import_module(
        "src.migrations.0004_add_shard_status_message"
    )
    assert status_module.Migration.dependencies == [("models", "0003_add_suggestions")]
    assert [operation.name for operation in status_module.Migration.operations] == [
        "ShardStatusMessage"
    ]

    sharing_module = importlib.import_module("src.migrations.0005_shop_sharing_opt_in")
    assert sharing_module.Migration.dependencies == [
        ("models", "0004_add_shard_status_message")
    ]
    assert [
        type(operation).__name__ for operation in sharing_module.Migration.operations
    ] == ["AlterField", "RunPython"]

    index_module = importlib.import_module(
        "src.migrations.0006_index_owners_and_widen_analytics"
    )
    assert index_module.Migration.dependencies == [
        ("models", "0005_shop_sharing_opt_in")
    ]
    assert [
        type(operation).__name__ for operation in index_module.Migration.operations
    ] == ["RunPython", "AlterField", "RunPython"]

    options_module = importlib.import_module("src.migrations.0007_record_model_options")
    assert options_module.Migration.dependencies == [
        ("models", "0006_index_owners_and_widen_analytics")
    ]
    assert {
        type(operation).__name__ for operation in options_module.Migration.operations
    } == {"AlterModelOptions"}
    assert len(options_module.Migration.operations) == 7

    profile_module = importlib.import_module("src.migrations.0008_add_profile_sharing")
    assert profile_module.Migration.dependencies == [
        ("models", "0007_record_model_options")
    ]
    assert [
        type(operation).__name__ for operation in profile_module.Migration.operations
    ] == ["AddField"]

    removal_module = importlib.import_module("src.migrations.0009_remove_suggestions")
    assert removal_module.Migration.dependencies == [
        ("models", "0008_add_profile_sharing")
    ]
    assert [
        (type(operation).__name__, operation.name)
        for operation in removal_module.Migration.operations
    ] == [("DeleteModel", "SuggestionFollower"), ("DeleteModel", "Suggestion")]

    retention_module = importlib.import_module(
        "src.migrations.0010_index_analytics_created_at"
    )
    assert retention_module.Migration.dependencies == [
        ("models", "0009_remove_suggestions")
    ]
    assert [
        type(operation).__name__ for operation in retention_module.Migration.operations
    ] == ["RunPython"]

    notification_module = importlib.import_module(
        "src.migrations.0011_add_alert_notifications"
    )
    assert notification_module.Migration.dependencies == [
        ("models", "0010_index_analytics_created_at")
    ]
    assert [
        (type(operation).__name__, operation.name)
        for operation in notification_module.Migration.operations
    ] == [
        ("CreateModel", "AlertNotification"),
        ("AddField", "night_market_alerts_enabled"),
    ]

    dev_notices_module = importlib.import_module("src.migrations.0012_add_dev_notices")
    assert dev_notices_module.Migration.dependencies == [
        ("models", "0011_add_alert_notifications")
    ]
    assert {
        (type(operation).__name__, operation.name)
        for operation in dev_notices_module.Migration.operations
    } == {
        ("CreateModel", "DevMaintenance"),
        ("CreateModel", "DevAnnouncement"),
        ("CreateModel", "DevAnnouncementRead"),
    }
    read_model = next(
        operation
        for operation in dev_notices_module.Migration.operations
        if operation.name == "DevAnnouncementRead"
    )
    assert read_model.options["unique_together"] == (("user_id", "announcement_id"),)
    assert [index.fields for index in read_model.options["indexes"]] == [["user_id"]]

    locale_module = importlib.import_module("src.migrations.0013_add_user_locale")
    assert locale_module.Migration.dependencies == [("models", "0012_add_dev_notices")]
    assert [
        (type(operation).__name__, operation.name)
        for operation in locale_module.Migration.operations
    ] == [("AddField", "locale")]

    moderation_module = importlib.import_module("src.migrations.0014_add_moderation")
    assert moderation_module.Migration.dependencies == [
        ("models", "0013_add_user_locale")
    ]
    assert [
        (type(operation).__name__, operation.name)
        for operation in moderation_module.Migration.operations
    ] == [
        ("CreateModel", "ModerationEvent"),
        ("CreateModel", "ModerationTarget"),
    ]
    target_model = next(
        operation
        for operation in moderation_module.Migration.operations
        if operation.name == "ModerationTarget"
    )
    assert target_model.options["unique_together"] == (("target_type", "target_id"),)
    event_model = next(
        operation
        for operation in moderation_module.Migration.operations
        if operation.name == "ModerationEvent"
    )
    assert [index.fields for index in event_model.options["indexes"]] == [
        ["target_type", "target_id", "created_at"]
    ]

    pattern_module = importlib.import_module(
        "src.migrations.0015_add_moderation_patterns"
    )
    assert pattern_module.Migration.dependencies == [("models", "0014_add_moderation")]
    assert [
        (type(operation).__name__, operation.name)
        for operation in pattern_module.Migration.operations
    ] == [("CreateModel", "ModerationPattern")]

    shop_stats_module = importlib.import_module("src.migrations.0016_add_shop_stats")
    assert shop_stats_module.Migration.dependencies == [
        ("models", "0015_add_moderation_patterns")
    ]
    assert [
        (type(operation).__name__, operation.name)
        for operation in shop_stats_module.Migration.operations
    ] == [
        ("CreateModel", "ShopOfferObservation"),
        ("CreateModel", "SkinPrice"),
    ]
    observation_model = next(
        operation
        for operation in shop_stats_module.Migration.operations
        if operation.name == "ShopOfferObservation"
    )
    assert observation_model.options["unique_together"] == (
        ("account_key", "offer_type", "skin_uuid", "window_expires"),
    )
    assert [index.fields for index in observation_model.options["indexes"]] == [
        ["observed_at", "offer_type", "skin_uuid"]
    ]

    item_price_module = importlib.import_module(
        "src.migrations.0017_generalize_item_prices"
    )
    assert item_price_module.Migration.dependencies == [
        ("models", "0016_add_shop_stats")
    ]
    assert [
        type(operation).__name__ for operation in item_price_module.Migration.operations
    ] == ["RenameModel", "RenameField", "AddField"]

    expiry_module = importlib.import_module(
        "src.migrations.0018_add_expiry_notice_sent"
    )
    assert expiry_module.Migration.dependencies == [
        ("models", "0017_generalize_item_prices")
    ]
    (expiry_field,) = expiry_module.Migration.operations
    assert expiry_field.model_name == "Account"
    assert expiry_field.name == "expiry_notice_sent"
    assert expiry_field.field.db_default is False

    all_accounts = importlib.import_module("src.migrations.0019_add_alert_all_accounts")
    assert all_accounts.Migration.dependencies == [
        ("models", "0018_add_expiry_notice_sent")
    ]
    (preference,) = all_accounts.Migration.operations
    assert preference.model_name == "User"
    assert preference.name == "alert_all_accounts"
    assert preference.field.db_default is False

    metadata = importlib.import_module("src.migrations.0020_sync_model_options")
    assert metadata.Migration.dependencies == [
        ("models", "0019_add_alert_all_accounts")
    ]
    analytics, prices = metadata.Migration.operations
    assert analytics.name == "CommandInvocation"
    assert [index.fields for index in analytics.options["indexes"]] == [["created_at"]]
    assert prices.name == "ItemPrice"
    assert prices.options["pk_attr"] == "item_uuid"


async def test_connect_database_uses_passed_settings(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify that connect database uses passed settings."""
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("DATABASE_URL", "postgres://runtime/database")
    settings = Settings.from_env(require_secrets=False)
    initialized: dict[str, object] = {}
    generated: dict[str, object] = {}

    class Runtime:
        """Stub Tortoise's model registry and schema-generation call during database setup."""

        @staticmethod
        async def init(*, config: dict[str, object]) -> None:
            """Record the ORM configuration passed to database initialization."""
            initialized.update(config)

        @staticmethod
        async def generate_schemas(*, safe: bool) -> None:
            """Record whether schema generation was requested."""
            generated["safe"] = safe

    monkeypatch.setattr(database, "Tortoise", Runtime)

    await database.connect_database(settings, generate_schemas=True)

    assert initialized["connections"] == {"default": "postgres://runtime/database"}
    assert initialized["apps"]["models"]["migrations"] == "src.migrations"
    assert generated == {"safe": True}


async def test_ping_database_queries_the_default_connection(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify that ping database queries the default connection."""
    calls: list[str] = []

    class Connection:
        """Capture the health-check SQL sent to Tortoise's default database connection."""

        async def execute_query(self, query: str) -> None:
            """Record the query and return the configured fake database result."""
            calls.append(query)

    def get_connection(alias: str) -> Connection:
        """Return the fake default database connection."""
        calls.append(alias)
        return Connection()

    monkeypatch.setattr(database, "connections", SimpleNamespace(get=get_connection))

    await database.ping_database()

    assert calls == ["default", "SELECT 1"]
