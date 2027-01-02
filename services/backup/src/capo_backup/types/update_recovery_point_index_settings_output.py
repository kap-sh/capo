"""Generated from Smithy shape ``com.amazonaws.backup#UpdateRecoveryPointIndexSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_name
    import capo_backup.types.index
    import capo_backup.types.index_status


class UpdateRecoveryPointIndexSettingsOutput(TypedDict, closed=True):
    backup_vault_name: NotRequired[
        "capo_backup.types.backup_vault_name.BackupVaultName"
    ]
    """<p>The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created.</p>"""
    recovery_point_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An ARN that uniquely identifies a recovery point; for example, <code>arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45</code>.</p>"""
    index_status: NotRequired["capo_backup.types.index_status.IndexStatus"]
    """<p>This is the current status for the backup index associated with the specified recovery point.</p> <p>Statuses are: <code>PENDING</code> | <code>ACTIVE</code> | <code>FAILED</code> | <code>DELETING</code> </p> <p>A recovery point with an index that has the status of <code>ACTIVE</code> can be included in a search.</p>"""
    index: NotRequired["capo_backup.types.index.Index"]
    """<p>Index can have 1 of 2 possible values, either <code>ENABLED</code> or <code>DISABLED</code>.</p> <p>A value of <code>ENABLED</code> means a backup index for an eligible <code>ACTIVE</code> recovery point has been created.</p> <p>A value of <code>DISABLED</code> means a backup index was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRecoveryPointIndexSettingsOutput:
    out: UpdateRecoveryPointIndexSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    if data.get("RecoveryPointArn") is not None:
        out["recovery_point_arn"] = data["RecoveryPointArn"]
    if data.get("IndexStatus") is not None:
        import capo_backup.types.index_status

        out["index_status"] = capo_backup.types.index_status._deserialize_json(
            data["IndexStatus"]
        )
    if data.get("Index") is not None:
        import capo_backup.types.index

        out["index"] = capo_backup.types.index._deserialize_json(data["Index"])
    return out
