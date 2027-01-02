"""Generated from Smithy shape ``com.amazonaws.braket#JobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.job_summary

JobSummaryList: TypeAlias = list["capo_braket.types.job_summary.JobSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobSummaryList:
    import capo_braket.types.job_summary

    out: JobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_braket.types.job_summary._deserialize_json(item))
    return out
