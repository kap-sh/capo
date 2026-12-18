"""Generated from Smithy shape ``com.amazonaws.bedrock#ListModelCustomizationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.fine_tuning_job_status
    import capo_bedrock.types.job_name
    import capo_bedrock.types.max_results
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.sort_jobs_by
    import capo_bedrock.types.sort_order
    import capo_bedrock.types.timestamp


class ListModelCustomizationJobsRequest(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Return customization jobs created after the specified time. </p>"""
    creation_time_before: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Return customization jobs created before the specified time. </p>"""
    status_equals: NotRequired[
        "capo_bedrock.types.fine_tuning_job_status.FineTuningJobStatus"
    ]
    """<p>Return customization jobs with the specified status. </p>"""
    name_contains: NotRequired["capo_bedrock.types.job_name.JobName"]
    """<p>Return customization jobs only if the job name contains these characters.</p>"""
    max_results: NotRequired["capo_bedrock.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>"""
    sort_by: NotRequired["capo_bedrock.types.sort_jobs_by.SortJobsBy"]
    """<p>The field to sort by in the returned list of jobs.</p>"""
    sort_order: NotRequired["capo_bedrock.types.sort_order.SortOrder"]
    """<p>The sort order of the results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListModelCustomizationJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListModelCustomizationJobsRequest:
    out: ListModelCustomizationJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("creationTimeAfter") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time_after"] = capo_bedrock.types.timestamp.deserialize_json(
            data["creationTimeAfter"]
        )
    if data.get("creationTimeBefore") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time_before"] = capo_bedrock.types.timestamp.deserialize_json(
            data["creationTimeBefore"]
        )
    if data.get("statusEquals") is not None:
        import capo_bedrock.types.fine_tuning_job_status

        out["status_equals"] = (
            capo_bedrock.types.fine_tuning_job_status.deserialize_json(
                data["statusEquals"]
            )
        )
    if data.get("nameContains") is not None:
        out["name_contains"] = data["nameContains"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("sortBy") is not None:
        import capo_bedrock.types.sort_jobs_by

        out["sort_by"] = capo_bedrock.types.sort_jobs_by.deserialize_json(
            data["sortBy"]
        )
    if data.get("sortOrder") is not None:
        import capo_bedrock.types.sort_order

        out["sort_order"] = capo_bedrock.types.sort_order.deserialize_json(
            data["sortOrder"]
        )
    return out
