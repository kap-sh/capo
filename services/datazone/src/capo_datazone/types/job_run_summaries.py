"""Generated from Smithy shape ``com.amazonaws.datazone#JobRunSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.job_run_summary

JobRunSummaries: TypeAlias = list["capo_datazone.types.job_run_summary.JobRunSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobRunSummaries:
    import capo_datazone.types.job_run_summary

    out: JobRunSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.job_run_summary._deserialize_json(item))
    return out
