"""Generated from Smithy shape ``com.amazonaws.dynamodb#BackupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.backup_arn
    import capo_dynamodb.types.backup_creation_date_time
    import capo_dynamodb.types.backup_name
    import capo_dynamodb.types.backup_size_bytes
    import capo_dynamodb.types.backup_status
    import capo_dynamodb.types.backup_type
    import capo_dynamodb.types.date
    import capo_dynamodb.types.table_arn
    import capo_dynamodb.types.table_id
    import capo_dynamodb.types.table_name


class BackupSummary(TypedDict, closed=True):
    table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>Name of the table.</p>"""
    table_id: NotRequired["capo_dynamodb.types.table_id.TableId"]
    """<p>Unique identifier for the table.</p>"""
    table_arn: NotRequired["capo_dynamodb.types.table_arn.TableArn"]
    """<p>ARN associated with the table.</p>"""
    backup_arn: NotRequired["capo_dynamodb.types.backup_arn.BackupArn"]
    """<p>ARN associated with the backup.</p>"""
    backup_name: NotRequired["capo_dynamodb.types.backup_name.BackupName"]
    """<p>Name of the specified backup.</p>"""
    backup_creation_date_time: NotRequired[
        "capo_dynamodb.types.backup_creation_date_time.BackupCreationDateTime"
    ]
    """<p>Time at which the backup was created.</p>"""
    backup_expiry_date_time: NotRequired["capo_dynamodb.types.date.Date"]
    """<p>Time at which the automatic on-demand backup created by DynamoDB will expire. This <code>SYSTEM</code> on-demand backup expires automatically 35 days after its creation.</p>"""
    backup_status: NotRequired["capo_dynamodb.types.backup_status.BackupStatus"]
    """<p>Backup can be in one of the following states: CREATING, ACTIVE, DELETED.</p>"""
    backup_type: NotRequired["capo_dynamodb.types.backup_type.BackupType"]
    """<p>BackupType:</p> <ul> <li> <p> <code>USER</code> - You create and manage these using the on-demand backup feature.</p> </li> <li> <p> <code>SYSTEM</code> - If you delete a table with point-in-time recovery enabled, a <code>SYSTEM</code> backup is automatically created and is retained for 35 days (at no additional cost). System backups allow you to restore the deleted table to the state it was in just before the point of deletion. </p> </li> <li> <p> <code>AWS_BACKUP</code> - On-demand backup created by you from Backup service.</p> </li> </ul>"""
    backup_size_bytes: NotRequired[
        "capo_dynamodb.types.backup_size_bytes.BackupSizeBytes"
    ]
    """<p>Size of the backup in bytes.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BackupSummary:
    out: BackupSummary = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("TableId") is not None:
        out["table_id"] = data["TableId"]
    if data.get("TableArn") is not None:
        out["table_arn"] = data["TableArn"]
    if data.get("BackupArn") is not None:
        out["backup_arn"] = data["BackupArn"]
    if data.get("BackupName") is not None:
        out["backup_name"] = data["BackupName"]
    if data.get("BackupCreationDateTime") is not None:
        import capo_dynamodb.types.backup_creation_date_time

        out["backup_creation_date_time"] = (
            capo_dynamodb.types.backup_creation_date_time._deserialize_aws_json_1_0(
                data["BackupCreationDateTime"]
            )
        )
    if data.get("BackupExpiryDateTime") is not None:
        import capo_dynamodb.types.date

        out["backup_expiry_date_time"] = (
            capo_dynamodb.types.date._deserialize_aws_json_1_0(
                data["BackupExpiryDateTime"]
            )
        )
    if data.get("BackupStatus") is not None:
        import capo_dynamodb.types.backup_status

        out["backup_status"] = (
            capo_dynamodb.types.backup_status._deserialize_aws_json_1_0(
                data["BackupStatus"]
            )
        )
    if data.get("BackupType") is not None:
        import capo_dynamodb.types.backup_type

        out["backup_type"] = capo_dynamodb.types.backup_type._deserialize_aws_json_1_0(
            data["BackupType"]
        )
    if data.get("BackupSizeBytes") is not None:
        out["backup_size_bytes"] = data["BackupSizeBytes"]
    return out
