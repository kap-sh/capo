"""Generated from Smithy shape ``com.amazonaws.connect#SearchNotificationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token
    import capo_connect.types.notification_search_summary_list


class SearchNotificationsResponse(TypedDict, closed=True):
    notifications: NotRequired[
        "capo_connect.types.notification_search_summary_list.NotificationSearchSummaryList"
    ]
    """<p>A list of notifications matching the search criteria.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. If present, there are more results available.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The approximate total number of notifications matching the search criteria.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchNotificationsResponse:
    out: SearchNotificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Notifications") is not None:
        import capo_connect.types.notification_search_summary_list

        out["notifications"] = (
            capo_connect.types.notification_search_summary_list._deserialize_json(
                data["Notifications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
