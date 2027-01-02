"""Generated from Smithy shape ``com.amazonaws.batch#ListJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.job_summary_list
    import capo_batch.types.string


class ListJobsResponse(TypedDict, closed=True):
    job_summary_list: NotRequired["capo_batch.types.job_summary_list.JobSummaryList"]
    """<p>A list of job summaries that match the request.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListJobs</code> request. When the results of a <code>ListJobs</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobsResponse:
    out: ListJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobSummaryList") is not None:
        import capo_batch.types.job_summary_list

        out["job_summary_list"] = capo_batch.types.job_summary_list._deserialize_json(
            data["jobSummaryList"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
