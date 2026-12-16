"""Add deduplicated storefront observations and learned skin prices."""

from tortoise import fields, migrations
from tortoise.indexes import Index
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Create the storefront observation and skin price tables."""

    dependencies = [("models", "0015_add_moderation_patterns")]

    initial = False

    operations = [
        ops.CreateModel(
            name="ShopOfferObservation",
            fields=[
                (
                    "id",
                    fields.IntField(
                        generated=True, primary_key=True, unique=True, db_index=True
                    ),
                ),
                ("account_key", fields.CharField(max_length=64)),
                ("offer_type", fields.CharField(max_length=16)),
                ("skin_uuid", fields.CharField(max_length=64)),
                ("skin_name_en", fields.CharField(max_length=256)),
                ("offer_uuid", fields.CharField(max_length=64)),
                ("region", fields.CharField(null=True, max_length=16)),
                ("window_expires", fields.DatetimeField(auto_now=False, auto_now_add=False)),
                ("base_price", fields.IntField()),
                ("final_price", fields.IntField()),
                ("discount_percent", fields.IntField(null=True)),
                ("observed_at", fields.DatetimeField(auto_now=False, auto_now_add=True)),
            ],
            options={
                "table": "shopofferobservation",
                "app": "models",
                "unique_together": (
                    ("account_key", "offer_type", "skin_uuid", "window_expires"),
                ),
                "indexes": [
                    Index(fields=["observed_at", "offer_type", "skin_uuid"])
                ],
                "pk_attr": "id",
                "table_description": (
                    "Store one deduplicated storefront offer observation for public "
                    "insights."
                ),
            },
            bases=["Model"],
        ),
        ops.CreateModel(
            name="SkinPrice",
            fields=[
                (
                    "skin_uuid",
                    fields.CharField(
                        primary_key=True, unique=True, db_index=True, max_length=64
                    ),
                ),
                ("price", fields.IntField()),
                ("observed_at", fields.DatetimeField(auto_now=True, auto_now_add=False)),
            ],
            options={
                "table": "skinprice",
                "app": "models",
                "pk_attr": "skin_uuid",
                "table_description": (
                    "Store the latest standard VP price observed for a skin."
                ),
            },
            bases=["Model"],
        ),
    ]
