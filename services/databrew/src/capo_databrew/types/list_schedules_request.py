"""Generated from Smithy shape ``com.amazonaws.databrew#ListSchedulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.job_name
    import capo_databrew.types.max_results100
    import capo_databrew.types.next_token


class ListSchedulesRequest(TypedDict, closed=True):
    job_name: NotRequired["capo_databrew.types.job_name.JobName"]
    """<p>The name of the job that these schedules apply to.</p>"""
    max_results: NotRequired["capo_databrew.types.max_results100.MaxResults100"]
    """<p>The maximum number of results to return in this request. </p>"""
    next_token: NotRequired["capo_databrew.types.next_token.NextToken"]
    """<p>The token returned by a previous call to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSchedulesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSchedulesRequest:
    out: ListSchedulesRequest = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
