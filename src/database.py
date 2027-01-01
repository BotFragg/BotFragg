"""Database URL normalization, Tortoise setup, and shard-status persistence."""

from __future__ import annotations

import argparse
import asyncio
import sys
from typing import cast

from asyncpg.exceptions import (
    AdminShutdownError,
    CannotConnectNowError,
    CrashShutdownError,
    PostgresConnectionError,
)
from tortoise import Tortoise, connections
from tortoise.context import TortoiseContext
from tortoise.exceptions import DBConnectionError
from tortoise.migrations.executor import MigrationExecutor, MigrationTarget

from .config import ROOT, Settings, settings
from .models import ShardStatusMessage


TRANSIENT_DATABASE_ERRORS = (
    ConnectionError,
    TimeoutError,
    DBConnectionError,
    PostgresConnectionError,
    AdminShutdownError,
    CrashShutdownError,
    CannotConnectNowError,
)


def _database_url(url: str) -> str:
    """Resolve relative SQLite paths against the repository root."""
    if url == "sqlite://:memory:":
        return url
    if url.startswith("sqlite://") and not url.startswith("sqlite:///"):
        relative = url.removeprefix("sqlite://")
        target = (ROOT / relative).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        return f"sqlite://{target.as_posix()}"
    return url


def _tortoise_config(config: Settings) -> dict[str, object]:
    """Build the ORM configuration for the supplied application settings."""
    return {
        "connections": {"default": _database_url(config.database_url)},
        "apps": {
            "models": {
                "models": ["src.models.entities"],
                "default_connection": "default",
                "migrations": "src.migrations",
            }
        },
        "use_tz": True,
        "timezone": "UTC",
    }


TORTOISE_CONFIG = _tortoise_config(settings)


def _run_tortoise(command: str) -> int:
    """Forward command options and exit status to the Tortoise CLI."""
    from tortoise.cli.cli import run_cli_async

    args = ["-c", "src.database.TORTOISE_CONFIG", command, *sys.argv[1:]]
    return asyncio.run(run_cli_async(args))


def makemigrations() -> int:
    """Generate migrations from changes to the BotFragg models."""
    return _run_tortoise("makemigrations")


def migrate() -> int:
    """Apply pending migrations to the configured BotFragg database."""
    return _run_tortoise("migrate")


def rollback() -> None:
    """Undo only the last migration applied to the configured database."""
    parser = argparse.ArgumentParser(
        prog="uv run rollback", description=rollback.__doc__
    )
    parser.add_argument("--dry-run", action="store_true", help="Preview the rollback.")
    args = parser.parse_args()

    async def run() -> None:
        """Open the same database used by the migration command."""
        async with TortoiseContext() as context:
            await context.init(config=TORTOISE_CONFIG)
            await ping_database()
            apps = cast("dict[str, dict]", TORTOISE_CONFIG["apps"])
            executor = MigrationExecutor(connections.get("default"), apps)
            await rollback_latest(executor, dry_run=args.dry_run)

    asyncio.run(run())


async def rollback_latest(executor: MigrationExecutor, *, dry_run: bool) -> None:
    """Verify the plan goes back exactly one step before changing the schema."""
    applied = [
        key.name
        for key in await executor.recorder.applied_migrations()
        if key.app_label == "models"
    ]
    if not applied:
        sys.stdout.write("No migrations to roll back.\n")
        return
    # Tortoise keeps the target migration. __first__ removes even the first one.
    previous = applied[-2] if len(applied) > 1 else "__first__"
    targets = [MigrationTarget("models", previous)]
    plan = await executor.plan(targets)
    if len(plan) != 1 or not plan[0].backward or plan[0].migration.name != applied[-1]:
        raise SystemExit(
            "Cannot safely roll back one migration. Check migration history."
        )
    if dry_run:
        sys.stdout.write(f"Would roll back models.{applied[-1]}.\n")
        return
    await executor.migrate(targets, direction="backward")
    sys.stdout.write(f"Rolled back models.{applied[-1]}.\n")


async def connect_database(config: Settings, *, generate_schemas: bool = False) -> None:
    """Initialize Tortoise and optionally create missing development schemas."""
    await Tortoise.init(config=_tortoise_config(config))
    if generate_schemas:
        await Tortoise.generate_schemas(safe=True)


async def ping_database() -> None:
    """Run a minimal query against the default database connection."""
    await connections.get("default").execute_query("SELECT 1")


async def close_database() -> None:
    """Close all Tortoise database connections."""
    await Tortoise.close_connections()


async def get_shard_status_message_id(channel_id: int) -> int | None:
    """Return the saved status-message ID for a channel, if one exists."""
    saved = await ShardStatusMessage.get_or_none(channel_id=channel_id)
    return saved.message_id if saved else None


async def save_shard_status_message(channel_id: int, message_id: int) -> None:
    """Create or update the status-message reference for a channel."""
    await ShardStatusMessage.update_or_create(
        channel_id=channel_id, defaults={"message_id": message_id}
    )
