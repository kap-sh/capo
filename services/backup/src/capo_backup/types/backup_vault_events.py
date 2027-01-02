"""Generated from Smithy shape ``com.amazonaws.backup#BackupVaultEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_vault_event

BackupVaultEvents: TypeAlias = list[
    "capo_backup.types.backup_vault_event.BackupVaultEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BackupVaultEvents) -> list:
    import capo_backup.types.backup_vault_event

    out: list = []
    for item in value:
        out.append(capo_backup.types.backup_vault_event._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BackupVaultEvents:
    import capo_backup.types.backup_vault_event

    out: BackupVaultEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.backup_vault_event._deserialize_json(item))
    return out
