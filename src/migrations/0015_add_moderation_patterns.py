"""Add owner-managed custom regex ban rules."""

from tortoise import fields, migrations
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Create the moderation pattern table."""

    dependencies = [("models", "0014_add_moderation")]

    initial = False

    operations = [
        ops.CreateModel(
            name="ModerationPattern",
            fields=[
                (
                    "id",
                    fields.IntField(
                        generated=True, primary_key=True, unique=True, db_index=True
                    ),
                ),
                ("pattern", fields.CharField(unique=True, max_length=200)),
                ("active", fields.BooleanField(default=False)),
                ("reason", fields.CharField(null=True, max_length=500)),
                ("updated_by", fields.BigIntField()),
                ("created_at", fields.DatetimeField(auto_now=False, auto_now_add=True)),
                ("updated_at", fields.DatetimeField(auto_now=True, auto_now_add=False)),
            ],
            options={
                "table": "moderationpattern",
                "app": "models",
                "pk_attr": "id",
                "table_description": (
                    "Store an owner-managed custom regex rule that bans linked users."
                ),
            },
            bases=["Model"],
        ),
    ]
