"""Generated from Smithy shape ``com.amazonaws.backup#GetRecoveryPointRestoreMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.account_id
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_name


class GetRecoveryPointRestoreMetadataInput(TypedDict, closed=True):
    backup_vault_name: "capo_backup.types.backup_vault_name.BackupVaultName"
    """<p>The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.</p>"""
    recovery_point_arn: "capo_backup.types.arn.ARN"
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, <code>arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45</code>.</p>"""
    backup_vault_account_id: NotRequired["capo_backup.types.account_id.AccountId"]
    """<p>The account ID of the specified backup vault.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRecoveryPointRestoreMetadataInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRecoveryPointRestoreMetadataInput:
    out: GetRecoveryPointRestoreMetadataInput = {}  # type: ignore[typeddict-item]
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    else:
        out["backup_vault_name"] = ""
    if data.get("RecoveryPointArn") is not None:
        out["recovery_point_arn"] = data["RecoveryPointArn"]
    else:
        out["recovery_point_arn"] = ""
    if data.get("BackupVaultAccountId") is not None:
        out["backup_vault_account_id"] = data["BackupVaultAccountId"]
    return out
