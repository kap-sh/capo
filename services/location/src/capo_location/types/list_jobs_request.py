"""Generated from Smithy shape ``com.amazonaws.location#ListJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.jobs_filter
    import capo_location.types.large_token


class ListJobsRequest(TypedDict, closed=True):
    filter: NotRequired["capo_location.types.jobs_filter.JobsFilter"]
    """<p>An optional structure containing criteria by which to filter job results.</p>"""
    max_results: NotRequired["int"]
    """<p>Maximum number of jobs to return.</p>"""
    next_token: NotRequired["capo_location.types.large_token.LargeToken"]
    """<p>The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListJobsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_location.types.jobs_filter

        out["Filter"] = capo_location.types.jobs_filter._serialize_json(value["filter"])
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
