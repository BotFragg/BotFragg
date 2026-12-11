"""Store each user's Discord locale for localized background messages."""

from tortoise import fields, migrations
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Add the user locale column with an English backfill."""

    dependencies = [("models", "0012_add_dev_notices")]

    initial = False

    operations = [
        ops.AddField(
            model_name="User",
            name="locale",
            # SQLite cannot add a NOT NULL column without a database default.
            field=fields.CharField(
                max_length=16, default="en-US", db_default="en-US"
            ),
        ),
    ]
