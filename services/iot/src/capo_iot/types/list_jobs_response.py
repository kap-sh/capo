"""Generated from Smithy shape ``com.amazonaws.iot#ListJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_summary_list
    import capo_iot.types.next_token


class ListJobsResponse(TypedDict, closed=True):
    jobs: NotRequired["capo_iot.types.job_summary_list.JobSummaryList"]
    """<p>A list of jobs.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobsResponse:
    out: ListJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_iot.types.job_summary_list

        out["jobs"] = capo_iot.types.job_summary_list._deserialize_json(data["jobs"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
