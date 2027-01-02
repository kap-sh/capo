"""Generated from Smithy shape ``com.amazonaws.connect#ListTrafficDistributionGroupUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.traffic_distribution_group_user_summary_list


class ListTrafficDistributionGroupUsersResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    traffic_distribution_group_user_summary_list: NotRequired[
        "capo_connect.types.traffic_distribution_group_user_summary_list.TrafficDistributionGroupUserSummaryList"
    ]
    """<p>A list of traffic distribution group users.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTrafficDistributionGroupUsersResponse:
    out: ListTrafficDistributionGroupUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TrafficDistributionGroupUserSummaryList") is not None:
        import capo_connect.types.traffic_distribution_group_user_summary_list

        out["traffic_distribution_group_user_summary_list"] = (
            capo_connect.types.traffic_distribution_group_user_summary_list._deserialize_json(
                data["TrafficDistributionGroupUserSummaryList"]
            )
        )
    return out
