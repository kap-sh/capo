"""Generated from Smithy shape ``com.amazonaws.backup#RestoreJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.restore_job_summary

RestoreJobSummaryList: TypeAlias = list[
    "capo_backup.types.restore_job_summary.RestoreJobSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RestoreJobSummaryList:
    import capo_backup.types.restore_job_summary

    out: RestoreJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.restore_job_summary.deserialize_json(item))
    return out
