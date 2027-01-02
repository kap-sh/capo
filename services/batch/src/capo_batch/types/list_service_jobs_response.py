"""Generated from Smithy shape ``com.amazonaws.batch#ListServiceJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.service_job_summary_list
    import capo_batch.types.string


class ListServiceJobsResponse(TypedDict, closed=True):
    job_summary_list: NotRequired[
        "capo_batch.types.service_job_summary_list.ServiceJobSummaryList"
    ]
    """<p>A list of service job summaries.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListServiceJobs</code> request. When the results of a <code>ListServiceJobs</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceJobsResponse:
    out: ListServiceJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobSummaryList") is not None:
        import capo_batch.types.service_job_summary_list

        out["job_summary_list"] = (
            capo_batch.types.service_job_summary_list._deserialize_json(
                data["jobSummaryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
