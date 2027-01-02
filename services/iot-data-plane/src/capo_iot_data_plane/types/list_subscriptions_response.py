"""Generated from Smithy shape ``com.amazonaws.iotdataplane#ListSubscriptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_data_plane.types.next_token
    import capo_iot_data_plane.types.subscription_list


class ListSubscriptionsResponse(TypedDict, closed=True):
    subscriptions: NotRequired[
        "capo_iot_data_plane.types.subscription_list.SubscriptionList"
    ]
    """<p>A list of topic filters and their associated Quality of Service (QoS) levels that the client is subscribed to.</p>"""
    next_token: NotRequired["capo_iot_data_plane.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubscriptionsResponse:
    out: ListSubscriptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriptions") is not None:
        import capo_iot_data_plane.types.subscription_list

        out["subscriptions"] = (
            capo_iot_data_plane.types.subscription_list._deserialize_json(
                data["subscriptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
