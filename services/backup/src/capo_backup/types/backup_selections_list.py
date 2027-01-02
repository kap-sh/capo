"""Generated from Smithy shape ``com.amazonaws.backup#BackupSelectionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_selections_list_member

BackupSelectionsList: TypeAlias = list[
    "capo_backup.types.backup_selections_list_member.BackupSelectionsListMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BackupSelectionsList:
    import capo_backup.types.backup_selections_list_member

    out: BackupSelectionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.backup_selections_list_member._deserialize_json(item)
        )
    return out
