"""Generated from Smithy shape ``com.amazonaws.entityresolution#JobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.job_summary

JobList: TypeAlias = list["capo_entityresolution.types.job_summary.JobSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobList:
    import capo_entityresolution.types.job_summary

    out: JobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.job_summary._deserialize_json(item))
    return out
