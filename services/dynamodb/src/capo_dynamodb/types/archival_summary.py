"""Generated from Smithy shape ``com.amazonaws.dynamodb#ArchivalSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.archival_reason
    import capo_dynamodb.types.backup_arn
    import capo_dynamodb.types.date


class ArchivalSummary(TypedDict, closed=True):
    archival_date_time: NotRequired["capo_dynamodb.types.date.Date"]
    """<p>The date and time when table archival was initiated by DynamoDB, in UNIX epoch time format.</p>"""
    archival_reason: NotRequired["capo_dynamodb.types.archival_reason.ArchivalReason"]
    """<p>The reason DynamoDB archived the table. Currently, the only possible value is:</p> <ul> <li> <p> <code>INACCESSIBLE_ENCRYPTION_CREDENTIALS</code> - The table was archived due to the table's KMS key being inaccessible for more than seven days. An On-Demand backup was created at the archival time.</p> </li> </ul>"""
    archival_backup_arn: NotRequired["capo_dynamodb.types.backup_arn.BackupArn"]
    """<p>The Amazon Resource Name (ARN) of the backup the table was archived to, when applicable in the archival reason. If you wish to restore this backup to the same table name, you will need to delete the original table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ArchivalSummary:
    out: ArchivalSummary = {}  # type: ignore[typeddict-item]
    if data.get("ArchivalDateTime") is not None:
        import capo_dynamodb.types.date

        out["archival_date_time"] = capo_dynamodb.types.date._deserialize_aws_json_1_0(
            data["ArchivalDateTime"]
        )
    if data.get("ArchivalReason") is not None:
        out["archival_reason"] = data["ArchivalReason"]
    if data.get("ArchivalBackupArn") is not None:
        out["archival_backup_arn"] = data["ArchivalBackupArn"]
    return out
