"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListInsightsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.list_insights_max_results
    import capo_devops_guru.types.list_insights_status_filter
    import capo_devops_guru.types.uuid_next_token


class ListInsightsRequest(TypedDict, closed=True):
    status_filter: (
        "capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter"
    )
    """<p> A filter used to filter the returned insights by their status. You can specify one status filter. </p>"""
    max_results: NotRequired[
        "capo_devops_guru.types.list_insights_max_results.ListInsightsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInsightsRequest) -> dict:
    out: dict = {}
    import capo_devops_guru.types.list_insights_status_filter

    out["StatusFilter"] = (
        capo_devops_guru.types.list_insights_status_filter._serialize_json(
            value["status_filter"]
        )
    )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
