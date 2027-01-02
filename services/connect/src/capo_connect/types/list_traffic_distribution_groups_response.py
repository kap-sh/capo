"""Generated from Smithy shape ``com.amazonaws.connect#ListTrafficDistributionGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.traffic_distribution_group_summary_list


class ListTrafficDistributionGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    traffic_distribution_group_summary_list: NotRequired[
        "capo_connect.types.traffic_distribution_group_summary_list.TrafficDistributionGroupSummaryList"
    ]
    """<p>A list of traffic distribution groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTrafficDistributionGroupsResponse:
    out: ListTrafficDistributionGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TrafficDistributionGroupSummaryList") is not None:
        import capo_connect.types.traffic_distribution_group_summary_list

        out["traffic_distribution_group_summary_list"] = (
            capo_connect.types.traffic_distribution_group_summary_list._deserialize_json(
                data["TrafficDistributionGroupSummaryList"]
            )
        )
    return out
