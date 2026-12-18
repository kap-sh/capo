"""Generated from Smithy shape ``com.amazonaws.emrserverless#ListJobRunAttemptsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.application_id
    import capo_emr_serverless.types.job_run_id
    import capo_emr_serverless.types.next_token


class ListJobRunAttemptsRequest(TypedDict, closed=True):
    application_id: "capo_emr_serverless.types.application_id.ApplicationId"
    """<p>The ID of the application for which to list job runs.</p>"""
    job_run_id: "capo_emr_serverless.types.job_run_id.JobRunId"
    """<p>The ID of the job run to list.</p>"""
    next_token: NotRequired["capo_emr_serverless.types.next_token.NextToken"]
    """<p>The token for the next set of job run attempt results.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of job run attempts to list.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListJobRunAttemptsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListJobRunAttemptsRequest:
    out: ListJobRunAttemptsRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("jobRunId") is not None:
        out["job_run_id"] = data["jobRunId"]
    else:
        out["job_run_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
