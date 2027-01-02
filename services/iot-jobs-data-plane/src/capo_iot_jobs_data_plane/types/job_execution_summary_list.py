"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#JobExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.job_execution_summary

JobExecutionSummaryList: TypeAlias = list[
    "capo_iot_jobs_data_plane.types.job_execution_summary.JobExecutionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobExecutionSummaryList:
    import capo_iot_jobs_data_plane.types.job_execution_summary

    out: JobExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_jobs_data_plane.types.job_execution_summary._deserialize_json(item)
        )
    return out
