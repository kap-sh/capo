"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#StartNextPendingJobExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.job_execution


class StartNextPendingJobExecutionResponse(TypedDict, closed=True):
    execution: NotRequired["capo_iot_jobs_data_plane.types.job_execution.JobExecution"]
    """<p>A JobExecution object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartNextPendingJobExecutionResponse:
    out: StartNextPendingJobExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("execution") is not None:
        import capo_iot_jobs_data_plane.types.job_execution

        out["execution"] = (
            capo_iot_jobs_data_plane.types.job_execution._deserialize_json(
                data["execution"]
            )
        )
    return out
