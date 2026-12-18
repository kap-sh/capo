"""Generated from Smithy shape ``com.amazonaws.iot#ListJobExecutionsForJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_execution_status
    import capo_iot.types.job_id
    import capo_iot.types.laser_max_results
    import capo_iot.types.next_token


class ListJobExecutionsForJobRequest(TypedDict, closed=True):
    job_id: "capo_iot.types.job_id.JobId"
    """<p>The unique identifier you assigned to this job when it was created.</p>"""
    status: NotRequired["capo_iot.types.job_execution_status.JobExecutionStatus"]
    """<p>The status of the job.</p>"""
    max_results: NotRequired["capo_iot.types.laser_max_results.LaserMaxResults"]
    """<p>The maximum number of results to be returned per request.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListJobExecutionsForJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListJobExecutionsForJobRequest:
    out: ListJobExecutionsForJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("status") is not None:
        import capo_iot.types.job_execution_status

        out["status"] = capo_iot.types.job_execution_status.deserialize_json(
            data["status"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
