"""Generated from Smithy shape ``com.amazonaws.odb#UpdateAutonomousDatabaseBackupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id


class UpdateAutonomousDatabaseBackupInput(TypedDict, closed=True):
    autonomous_database_backup_id: "capo_odb.types.resource_id.ResourceId"
    """<p>The unique identifier of the Autonomous Database backup to update.</p>"""
    retention_period_in_days: NotRequired["int"]
    """<p>The retention period, in days, for the Autonomous Database backup.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateAutonomousDatabaseBackupInput) -> dict:
    out: dict = {}
    out["autonomousDatabaseBackupId"] = value["autonomous_database_backup_id"]
    if "retention_period_in_days" in value:
        out["retentionPeriodInDays"] = value["retention_period_in_days"]
    return out
