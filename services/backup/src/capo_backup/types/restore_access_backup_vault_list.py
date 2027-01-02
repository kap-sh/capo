"""Generated from Smithy shape ``com.amazonaws.backup#RestoreAccessBackupVaultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.restore_access_backup_vault_list_member

RestoreAccessBackupVaultList: TypeAlias = list[
    "capo_backup.types.restore_access_backup_vault_list_member.RestoreAccessBackupVaultListMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RestoreAccessBackupVaultList:
    import capo_backup.types.restore_access_backup_vault_list_member

    out: RestoreAccessBackupVaultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.restore_access_backup_vault_list_member._deserialize_json(
                item
            )
        )
    return out
