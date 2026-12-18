"""Generated from Smithy shape ``com.amazonaws.m2#ListBatchJobExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.batch_job_execution_status
    import capo_m2.types.identifier
    import capo_m2.types.identifier_list
    import capo_m2.types.max_results
    import capo_m2.types.next_token
    import capo_m2.types.string100
    import capo_m2.types.timestamp


class ListBatchJobExecutionsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_m2.types.next_token.NextToken"]
    """<p>A pagination token to control the number of batch job executions displayed in the list.</p>"""
    max_results: NotRequired["capo_m2.types.max_results.MaxResults"]
    """<p>The maximum number of batch job executions to return.</p>"""
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the application.</p>"""
    execution_ids: NotRequired["capo_m2.types.identifier_list.IdentifierList"]
    """<p>The unique identifier of each batch job execution.</p>"""
    job_name: NotRequired["capo_m2.types.string100.String100"]
    """<p>The name of each batch job execution.</p>"""
    status: NotRequired[
        "capo_m2.types.batch_job_execution_status.BatchJobExecutionStatus"
    ]
    """<p>The status of the batch job executions.</p>"""
    started_after: NotRequired["capo_m2.types.timestamp.Timestamp"]
    """<p>The time after which the batch job executions started.</p>"""
    started_before: NotRequired["capo_m2.types.timestamp.Timestamp"]
    """<p>The time before the batch job executions started.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBatchJobExecutionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBatchJobExecutionsRequest:
    out: ListBatchJobExecutionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("executionIds") is not None:
        import capo_m2.types.identifier_list

        out["execution_ids"] = capo_m2.types.identifier_list.deserialize_json(
            data["executionIds"]
        )
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("startedAfter") is not None:
        import capo_m2.types.timestamp

        out["started_after"] = capo_m2.types.timestamp.deserialize_json(
            data["startedAfter"]
        )
    if data.get("startedBefore") is not None:
        import capo_m2.types.timestamp

        out["started_before"] = capo_m2.types.timestamp.deserialize_json(
            data["startedBefore"]
        )
    return out
