"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SyncJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.sync_job_summary

SyncJobSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.sync_job_summary.SyncJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SyncJobSummaries:
    import capo_iottwinmaker.types.sync_job_summary

    out: SyncJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.sync_job_summary._deserialize_json(item))
    return out
