"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactFlowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.contact_flow_search_summary_list
    import capo_connect.types.next_token2500


class SearchContactFlowsResponse(TypedDict, closed=True):
    contact_flows: NotRequired[
        "capo_connect.types.contact_flow_search_summary_list.ContactFlowSearchSummaryList"
    ]
    """<p>Information about the flows.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of flows which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchContactFlowsResponse:
    out: SearchContactFlowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlows") is not None:
        import capo_connect.types.contact_flow_search_summary_list

        out["contact_flows"] = (
            capo_connect.types.contact_flow_search_summary_list._deserialize_json(
                data["ContactFlows"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
