"""Generated from Smithy shape ``com.amazonaws.backup#RecoveryPointByResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.aggregated_scan_result
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_name
    import capo_backup.types.boolean2
    import capo_backup.types.encryption_key_type
    import capo_backup.types.index_status
    import capo_backup.types.long
    import capo_backup.types.recovery_point_status
    import capo_backup.types.string
    import capo_backup.types.timestamp
    import capo_backup.types.vault_type


class RecoveryPointByResource(TypedDict, closed=True):
    recovery_point_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a recovery point; for example, <code>arn:aws:backup:us-east-1:123456789012:recovery-point:1EB3B5E7-9EB0-435A-A80B-108B488B0D45</code>.</p>"""
    creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a recovery point is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    status: NotRequired["capo_backup.types.recovery_point_status.RecoveryPointStatus"]
    """<p>A status code specifying the state of the recovery point.</p>"""
    status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A message explaining the current status of the recovery point.</p>"""
    encryption_key_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>The server-side encryption key that is used to protect your backups; for example, <code>arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code>.</p>"""
    backup_size_bytes: NotRequired["capo_backup.types.long.Long"]
    """<p>The size, in bytes, of a backup.</p>"""
    backup_vault_name: NotRequired[
        "capo_backup.types.backup_vault_name.BackupVaultName"
    ]
    """<p>The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Amazon Web Services Region where they are created.</p>"""
    is_parent: "capo_backup.types.boolean2.Boolean2"
    """<p>This is a boolean value indicating this is a parent (composite) recovery point.</p>"""
    parent_recovery_point_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the parent (composite) recovery point.</p>"""
    resource_name: NotRequired["capo_backup.types.string.string"]
    """<p>The non-unique name of the resource that belongs to the specified backup.</p>"""
    vault_type: NotRequired["capo_backup.types.vault_type.VaultType"]
    """<p>The type of vault in which the described recovery point is stored.</p>"""
    index_status: NotRequired["capo_backup.types.index_status.IndexStatus"]
    """<p>This is the current status for the backup index associated with the specified recovery point.</p> <p>Statuses are: <code>PENDING</code> | <code>ACTIVE</code> | <code>FAILED</code> | <code>DELETING</code> </p> <p>A recovery point with an index that has the status of <code>ACTIVE</code> can be included in a search.</p>"""
    index_status_message: NotRequired["capo_backup.types.string.string"]
    """<p>A string in the form of a detailed message explaining the status of a backup index associated with the recovery point.</p>"""
    encryption_key_type: NotRequired[
        "capo_backup.types.encryption_key_type.EncryptionKeyType"
    ]
    """<p>The type of encryption key used for the recovery point. Valid values are CUSTOMER_MANAGED_KMS_KEY for customer-managed keys or Amazon Web Services_OWNED_KMS_KEY for Amazon Web Services-owned keys.</p>"""
    aggregated_scan_result: NotRequired[
        "capo_backup.types.aggregated_scan_result.AggregatedScanResult"
    ]
    """<p>Contains the latest scanning results against the recovery point and currently include <code>FailedScan</code>, <code>Findings</code>, <code>LastComputed</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryPointByResource:
    out: RecoveryPointByResource = {}  # type: ignore[typeddict-item]
    if data.get("RecoveryPointArn") is not None:
        out["recovery_point_arn"] = data["RecoveryPointArn"]
    if data.get("CreationDate") is not None:
        import capo_backup.types.timestamp

        out["creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("Status") is not None:
        import capo_backup.types.recovery_point_status

        out["status"] = capo_backup.types.recovery_point_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    if data.get("BackupSizeBytes") is not None:
        out["backup_size_bytes"] = data["BackupSizeBytes"]
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    if data.get("IsParent") is not None:
        out["is_parent"] = data["IsParent"]
    else:
        out["is_parent"] = False
    if data.get("ParentRecoveryPointArn") is not None:
        out["parent_recovery_point_arn"] = data["ParentRecoveryPointArn"]
    if data.get("ResourceName") is not None:
        out["resource_name"] = data["ResourceName"]
    if data.get("VaultType") is not None:
        import capo_backup.types.vault_type

        out["vault_type"] = capo_backup.types.vault_type._deserialize_json(
            data["VaultType"]
        )
    if data.get("IndexStatus") is not None:
        import capo_backup.types.index_status

        out["index_status"] = capo_backup.types.index_status._deserialize_json(
            data["IndexStatus"]
        )
    if data.get("IndexStatusMessage") is not None:
        out["index_status_message"] = data["IndexStatusMessage"]
    if data.get("EncryptionKeyType") is not None:
        import capo_backup.types.encryption_key_type

        out["encryption_key_type"] = (
            capo_backup.types.encryption_key_type._deserialize_json(
                data["EncryptionKeyType"]
            )
        )
    if data.get("AggregatedScanResult") is not None:
        import capo_backup.types.aggregated_scan_result

        out["aggregated_scan_result"] = (
            capo_backup.types.aggregated_scan_result._deserialize_json(
                data["AggregatedScanResult"]
            )
        )
    return out
