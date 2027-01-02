"""Generated from Smithy shape ``com.amazonaws.backup#BackupJobChildJobsInState``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_job_state
    import capo_backup.types.long

BackupJobChildJobsInState: TypeAlias = dict[
    "capo_backup.types.backup_job_state.BackupJobState", "capo_backup.types.long.Long"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BackupJobChildJobsInState:
    out: BackupJobChildJobsInState = {}
    for key, value in data.items():
        import capo_backup.types.backup_job_state

        if value is None:
            continue
        out[capo_backup.types.backup_job_state._deserialize_json(key)] = value
    return out
