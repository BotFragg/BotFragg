"""Make creating skin alerts for every linked Riot account opt-in."""

from tortoise import fields, migrations
from tortoise.migrations import operations as ops


class Migration(migrations.Migration):
    """Keep the selected-account default for new and existing users."""

    dependencies = [("models", "0018_add_expiry_notice_sent")]

    initial = False

    operations = [
        ops.AddField(
            model_name="User",
            name="alert_all_accounts",
            field=fields.BooleanField(default=False, db_default=False),
        ),
    ]
