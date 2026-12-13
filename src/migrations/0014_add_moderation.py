"""Create retained moderation state and its append-only audit history."""

from tortoise import fields, migrations
from tortoise.indexes import Index
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Create the moderation target and moderation event tables."""

    dependencies = [("models", "0013_add_user_locale")]

    initial = False

    operations = [
        ops.CreateModel(
            name="ModerationEvent",
            fields=[
                (
                    "id",
                    fields.IntField(
                        generated=True, primary_key=True, unique=True, db_index=True
                    ),
                ),
                ("target_type", fields.CharField(max_length=8)),
                ("target_id", fields.BigIntField()),
                ("action", fields.CharField(max_length=8)),
                ("reason", fields.CharField(null=True, max_length=500)),
                ("actor_id", fields.BigIntField()),
                ("created_at", fields.DatetimeField(auto_now_add=True)),
            ],
            options={
                "table": "moderationevent",
                "app": "models",
                "indexes": [Index(fields=["target_type", "target_id", "created_at"])],
                "pk_attr": "id",
                "table_description": (
                    "Retain an append-only ban or unban audit entry."
                ),
            },
            bases=["Model"],
        ),
        ops.CreateModel(
            name="ModerationTarget",
            fields=[
                (
                    "id",
                    fields.IntField(
                        generated=True, primary_key=True, unique=True, db_index=True
                    ),
                ),
                ("target_type", fields.CharField(max_length=8)),
                ("target_id", fields.BigIntField()),
                ("active", fields.BooleanField(default=False)),
                ("reason", fields.CharField(null=True, max_length=500)),
                ("updated_by", fields.BigIntField()),
                ("created_at", fields.DatetimeField(auto_now_add=True)),
                ("updated_at", fields.DatetimeField(auto_now=True)),
            ],
            options={
                "table": "moderationtarget",
                "app": "models",
                "unique_together": (("target_type", "target_id"),),
                "pk_attr": "id",
                "table_description": (
                    "Store the current ban state for one Discord user or server."
                ),
            },
            bases=["Model"],
        ),
    ]
