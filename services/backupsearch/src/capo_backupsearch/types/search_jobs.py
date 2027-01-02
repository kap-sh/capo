"""Generated from Smithy shape ``com.amazonaws.backupsearch#SearchJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.search_job_summary

SearchJobs: TypeAlias = list[
    "capo_backupsearch.types.search_job_summary.SearchJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SearchJobs:
    import capo_backupsearch.types.search_job_summary

    out: SearchJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.search_job_summary._deserialize_json(item))
    return out
