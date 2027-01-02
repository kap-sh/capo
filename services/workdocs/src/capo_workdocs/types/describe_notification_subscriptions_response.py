"""Generated from Smithy shape ``com.amazonaws.workdocs#DescribeNotificationSubscriptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.page_marker_type
    import capo_workdocs.types.subscription_list


class DescribeNotificationSubscriptionsResponse(TypedDict, closed=True):
    subscriptions: NotRequired["capo_workdocs.types.subscription_list.SubscriptionList"]
    """<p>The subscriptions.</p>"""
    marker: NotRequired["capo_workdocs.types.page_marker_type.PageMarkerType"]
    """<p>The marker to use when requesting the next set of results. If there are no additional results, the string is empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeNotificationSubscriptionsResponse:
    out: DescribeNotificationSubscriptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Subscriptions") is not None:
        import capo_workdocs.types.subscription_list

        out["subscriptions"] = capo_workdocs.types.subscription_list._deserialize_json(
            data["Subscriptions"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
