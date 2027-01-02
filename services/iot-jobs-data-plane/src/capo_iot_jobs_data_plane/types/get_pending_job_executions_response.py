"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#GetPendingJobExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.job_execution_summary_list


class GetPendingJobExecutionsResponse(TypedDict, closed=True):
    in_progress_jobs: NotRequired[
        "capo_iot_jobs_data_plane.types.job_execution_summary_list.JobExecutionSummaryList"
    ]
    """<p>A list of JobExecutionSummary objects with status IN_PROGRESS.</p>"""
    queued_jobs: NotRequired[
        "capo_iot_jobs_data_plane.types.job_execution_summary_list.JobExecutionSummaryList"
    ]
    """<p>A list of JobExecutionSummary objects with status QUEUED.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPendingJobExecutionsResponse:
    out: GetPendingJobExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("inProgressJobs") is not None:
        import capo_iot_jobs_data_plane.types.job_execution_summary_list

        out["in_progress_jobs"] = (
            capo_iot_jobs_data_plane.types.job_execution_summary_list._deserialize_json(
                data["inProgressJobs"]
            )
        )
    if data.get("queuedJobs") is not None:
        import capo_iot_jobs_data_plane.types.job_execution_summary_list

        out["queued_jobs"] = (
            capo_iot_jobs_data_plane.types.job_execution_summary_list._deserialize_json(
                data["queuedJobs"]
            )
        )
    return out
