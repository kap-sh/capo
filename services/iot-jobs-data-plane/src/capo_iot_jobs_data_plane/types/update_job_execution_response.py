"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#UpdateJobExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.job_document
    import capo_iot_jobs_data_plane.types.job_execution_state


class UpdateJobExecutionResponse(TypedDict, closed=True):
    execution_state: NotRequired[
        "capo_iot_jobs_data_plane.types.job_execution_state.JobExecutionState"
    ]
    """<p>A JobExecutionState object.</p>"""
    job_document: NotRequired["capo_iot_jobs_data_plane.types.job_document.JobDocument"]
    """<p>The contents of the Job Documents.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateJobExecutionResponse:
    out: UpdateJobExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("executionState") is not None:
        import capo_iot_jobs_data_plane.types.job_execution_state

        out["execution_state"] = (
            capo_iot_jobs_data_plane.types.job_execution_state._deserialize_json(
                data["executionState"]
            )
        )
    if data.get("jobDocument") is not None:
        out["job_document"] = data["jobDocument"]
    return out
