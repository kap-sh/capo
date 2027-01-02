"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCoverageStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.counts_list
    import capo_inspector2.types.next_token


class ListCoverageStatisticsResponse(TypedDict, closed=True):
    counts_by_group: NotRequired["capo_inspector2.types.counts_list.CountsList"]
    """<p>An array with the number for each group.</p>"""
    total_counts: "int"
    """<p>The total number for all groups.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the <code>NextToken</code> value returned from the previous request to continue listing results after the first page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoverageStatisticsResponse:
    out: ListCoverageStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("countsByGroup") is not None:
        import capo_inspector2.types.counts_list

        out["counts_by_group"] = capo_inspector2.types.counts_list._deserialize_json(
            data["countsByGroup"]
        )
    if data.get("totalCounts") is not None:
        out["total_counts"] = data["totalCounts"]
    else:
        out["total_counts"] = 0
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
