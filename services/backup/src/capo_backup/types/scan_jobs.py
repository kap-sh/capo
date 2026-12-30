"""Generated from Smithy shape ``com.amazonaws.backup#ScanJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.scan_job

ScanJobs: TypeAlias = list["capo_backup.types.scan_job.ScanJob"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ScanJobs:
    import capo_backup.types.scan_job

    out: ScanJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.scan_job.deserialize_json(item))
    return out
