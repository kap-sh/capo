"""Generated from Smithy shape ``com.amazonaws.backup#GetRecoveryPointIndexDetailsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.index_status
    import capo_backup.types.long
    import capo_backup.types.string
    import capo_backup.types.timestamp


class GetRecoveryPointIndexDetailsOutput(TypedDict, closed=True):
    recovery_point_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An ARN that uniquely identifies a recovery point; for example, <code>arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45</code>.</p>"""
    backup_vault_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An ARN that uniquely identifies the backup vault where the recovery point index is stored.</p> <p>For example, <code>arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault</code>.</p>"""
    source_resource_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>A string of the Amazon Resource Name (ARN) that uniquely identifies the source resource.</p>"""
    index_creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a backup index was created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    index_deletion_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a backup index was deleted, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    index_completion_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a backup index finished creation, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    index_status: NotRequired["capo_backup.types.index_status.IndexStatus"]
    """<p>This is the current status for the backup index associated with the specified recovery point.</p> <p>Statuses are: <code>PENDING</code> | <code>ACTIVE</code> | <code>FAILED</code> | <code>DELETING</code> </p> <p>A recovery point with an index that has the status of <code>ACTIVE</code> can be included in a search.</p>"""
    index_status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A detailed message explaining the status of a backup index associated with the recovery point.</p>"""
    total_items_indexed: NotRequired["capo_backup.types.long.Long"]
    """<p>Count of items within the backup index associated with the recovery point.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecoveryPointIndexDetailsOutput:
    out: GetRecoveryPointIndexDetailsOutput = {}  # type: ignore[typeddict-item]
    if data.get("RecoveryPointArn") is not None:
        out["recovery_point_arn"] = data["RecoveryPointArn"]
    if data.get("BackupVaultArn") is not None:
        out["backup_vault_arn"] = data["BackupVaultArn"]
    if data.get("SourceResourceArn") is not None:
        out["source_resource_arn"] = data["SourceResourceArn"]
    if data.get("IndexCreationDate") is not None:
        import capo_backup.types.timestamp

        out["index_creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["IndexCreationDate"]
        )
    if data.get("IndexDeletionDate") is not None:
        import capo_backup.types.timestamp

        out["index_deletion_date"] = capo_backup.types.timestamp._deserialize_json(
            data["IndexDeletionDate"]
        )
    if data.get("IndexCompletionDate") is not None:
        import capo_backup.types.timestamp

        out["index_completion_date"] = capo_backup.types.timestamp._deserialize_json(
            data["IndexCompletionDate"]
        )
    if data.get("IndexStatus") is not None:
        import capo_backup.types.index_status

        out["index_status"] = capo_backup.types.index_status._deserialize_json(
            data["IndexStatus"]
        )
    if data.get("IndexStatusMessage") is not None:
        out["index_status_message"] = data["IndexStatusMessage"]
    if data.get("TotalItemsIndexed") is not None:
        out["total_items_indexed"] = data["TotalItemsIndexed"]
    return out
