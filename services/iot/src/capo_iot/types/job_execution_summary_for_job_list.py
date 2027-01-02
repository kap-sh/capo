"""Generated from Smithy shape ``com.amazonaws.iot#JobExecutionSummaryForJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.job_execution_summary_for_job

JobExecutionSummaryForJobList: TypeAlias = list[
    "capo_iot.types.job_execution_summary_for_job.JobExecutionSummaryForJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobExecutionSummaryForJobList:
    import capo_iot.types.job_execution_summary_for_job

    out: JobExecutionSummaryForJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.job_execution_summary_for_job._deserialize_json(item))
    return out
