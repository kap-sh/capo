"""Generated from Smithy shape ``com.amazonaws.backup#LocalBackupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.boolean
    import capo_backup.types.long


class LocalBackupConfiguration(TypedDict, closed=True):
    backup_to_local_vault_only: NotRequired["capo_backup.types.boolean.Boolean"]
    """<p>If the value is true, Backup stores backups only in the local backup vault of the appliance and doesn't copy them to the target backup vault of the backup rule. The default is false.</p>"""
    delete_after_days: "capo_backup.types.long.Long"
    """<p>The number of days after creation that a backup in the local backup vault is deleted. This retention period applies only to the local backup, not to its copies in other backup vaults.</p>"""
    delete_after_next_backup: NotRequired["capo_backup.types.boolean.Boolean"]
    """<p>If the value is true, Backup deletes a backup in the local backup vault only when both of the following are true: a newer backup of the same resource exists in the same local backup vault, and the scheduled copy of the backup to the target backup vault has completed successfully. If <code>BackupToLocalVaultOnly</code> is true, there is no copy, so only the first condition applies. The backup is also deleted when the <code>DeleteAfterDays</code> retention period ends, whichever happens first.</p> <p>This setting applies only to snapshot backups. Log backups follow the <code>DeleteAfterDays</code> retention period.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LocalBackupConfiguration) -> dict:
    out: dict = {}
    if "backup_to_local_vault_only" in value:
        out["BackupToLocalVaultOnly"] = value["backup_to_local_vault_only"]
    out["DeleteAfterDays"] = value["delete_after_days"]
    if "delete_after_next_backup" in value:
        out["DeleteAfterNextBackup"] = value["delete_after_next_backup"]
    return out


def _deserialize_json(data: dict) -> LocalBackupConfiguration:
    out: LocalBackupConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BackupToLocalVaultOnly") is not None:
        out["backup_to_local_vault_only"] = data["BackupToLocalVaultOnly"]
    if data.get("DeleteAfterDays") is not None:
        out["delete_after_days"] = data["DeleteAfterDays"]
    else:
        out["delete_after_days"] = 0
    if data.get("DeleteAfterNextBackup") is not None:
        out["delete_after_next_backup"] = data["DeleteAfterNextBackup"]
    return out
