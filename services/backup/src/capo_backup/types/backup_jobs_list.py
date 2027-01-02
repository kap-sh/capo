"""Generated from Smithy shape ``com.amazonaws.backup#BackupJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_job

BackupJobsList: TypeAlias = list["capo_backup.types.backup_job.BackupJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BackupJobsList:
    import capo_backup.types.backup_job

    out: BackupJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.backup_job._deserialize_json(item))
    return out
