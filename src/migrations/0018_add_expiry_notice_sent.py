"""Remember delivered Riot session expiry notices across daily runs."""

from tortoise import fields, migrations
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Start existing accounts with no recorded expiry notice."""

    dependencies = [("models", "0017_generalize_item_prices")]

    initial = False

    operations = [
        ops.AddField(
            model_name="Account",
            name="expiry_notice_sent",
            field=fields.BooleanField(default=False, db_default=False),
        ),
    ]
