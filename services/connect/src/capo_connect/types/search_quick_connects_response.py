"""Generated from Smithy shape ``com.amazonaws.connect#SearchQuickConnectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.quick_connect_search_summary_list


class SearchQuickConnectsResponse(TypedDict, closed=True):
    quick_connects: NotRequired[
        "capo_connect.types.quick_connect_search_summary_list.QuickConnectSearchSummaryList"
    ]
    """<p>Information about the quick connects.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of quick connects which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchQuickConnectsResponse:
    out: SearchQuickConnectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuickConnects") is not None:
        import capo_connect.types.quick_connect_search_summary_list

        out["quick_connects"] = (
            capo_connect.types.quick_connect_search_summary_list._deserialize_json(
                data["QuickConnects"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
