"""Generated from Smithy shape ``com.amazonaws.backup#BackupJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.backup_job_summary

BackupJobSummaryList: TypeAlias = list[
    "capo_backup.types.backup_job_summary.BackupJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BackupJobSummaryList:
    import capo_backup.types.backup_job_summary

    out: BackupJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.backup_job_summary._deserialize_json(item))
    return out
