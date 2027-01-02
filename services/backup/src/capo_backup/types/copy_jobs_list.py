"""Generated from Smithy shape ``com.amazonaws.backup#CopyJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.copy_job

CopyJobsList: TypeAlias = list["capo_backup.types.copy_job.CopyJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CopyJobsList:
    import capo_backup.types.copy_job

    out: CopyJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.copy_job._deserialize_json(item))
    return out
