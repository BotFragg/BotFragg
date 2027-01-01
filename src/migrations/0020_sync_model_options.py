"""Sync migration state with the existing analytics index and item price model."""

from tortoise import migrations
from tortoise.indexes import Index
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Record model metadata without changing tables or recreating indexes."""

    dependencies = [("models", "0019_add_alert_all_accounts")]

    initial = False

    operations = [
        # 0010 already created this index with RunPython.
        ops.AlterModelOptions(
            name="CommandInvocation",
            options={
                "table": "commandinvocation",
                "app": "models",
                "indexes": [Index(fields=["created_at"])],
                "pk_attr": "id",
                "table_description": (
                    "Store a completed command and its optional guild and channel context."
                ),
            },
        ),
        ops.AlterModelOptions(
            name="ItemPrice",
            options={
                "table": "itemprice",
                "app": "models",
                "pk_attr": "item_uuid",
                "table_description": (
                    "Store the latest standard VP price observed for a skin or bundle item."
                ),
            },
        ),
    ]
