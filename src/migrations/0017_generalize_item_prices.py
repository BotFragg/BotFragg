"""Generalize learned skin prices to all observed storefront items."""

from tortoise import fields, migrations
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Rename the price table and add an item type to support bundle items."""

    dependencies = [("models", "0016_add_shop_stats")]

    initial = False

    operations = [
        ops.RenameModel(old_name="SkinPrice", new_name="ItemPrice"),
        ops.RenameField(
            model_name="ItemPrice", old_name="skin_uuid", new_name="item_uuid"
        ),
        ops.AddField(
            model_name="ItemPrice",
            name="item_type",
            # SQLite cannot add a NOT NULL column without a database default.
            field=fields.CharField(
                max_length=32, default="skin", db_default="skin"
            ),
        ),
    ]
