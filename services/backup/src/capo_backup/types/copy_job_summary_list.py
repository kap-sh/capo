"""Generated from Smithy shape ``com.amazonaws.backup#CopyJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.copy_job_summary

CopyJobSummaryList: TypeAlias = list[
    "capo_backup.types.copy_job_summary.CopyJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CopyJobSummaryList:
    import capo_backup.types.copy_job_summary

    out: CopyJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.copy_job_summary._deserialize_json(item))
    return out
