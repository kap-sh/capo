"""Generated from Smithy shape ``com.amazonaws.deadline#JobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.job_summary

JobSummaries: TypeAlias = list["capo_deadline.types.job_summary.JobSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobSummaries:
    import capo_deadline.types.job_summary

    out: JobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.job_summary._deserialize_json(item))
    return out
