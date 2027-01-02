"""Generated from Smithy shape ``com.amazonaws.braket#SearchJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.job_summary_list


class SearchJobsResponse(TypedDict, closed=True):
    jobs: "capo_braket.types.job_summary_list.JobSummaryList"
    """<p>An array of <code>JobSummary</code> objects for devices that match the specified filter values.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used for pagination of results, or <code>null</code> if there are no additional results. Use the token value in a subsequent request to continue search where the previous request ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchJobsResponse:
    out: SearchJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_braket.types.job_summary_list

        out["jobs"] = capo_braket.types.job_summary_list._deserialize_json(data["jobs"])
    else:
        out["jobs"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
