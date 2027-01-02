"""Generated from Smithy shape ``com.amazonaws.backup#DeleteBackupVaultNotificationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_vault_name


class DeleteBackupVaultNotificationsInput(TypedDict, closed=True):
    backup_vault_name: "capo_backup.types.backup_vault_name.BackupVaultName"
    """<p>The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteBackupVaultNotificationsInput) -> dict:
    out: dict = {}
    return out
