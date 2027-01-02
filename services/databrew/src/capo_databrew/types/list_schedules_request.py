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
def _serialize_json(value: ListSchedulesRequest) -> dict:
    out: dict = {}
    return out
