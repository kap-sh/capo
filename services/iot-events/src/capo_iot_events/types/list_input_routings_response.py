"""Generated from Smithy shape ``com.amazonaws.iotevents#ListInputRoutingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.next_token
    import capo_iot_events.types.routed_resources


class ListInputRoutingsResponse(TypedDict, closed=True):
    routed_resources: NotRequired[
        "capo_iot_events.types.routed_resources.RoutedResources"
    ]
    """<p> Summary information about the routed resources. </p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p> The token that you can use to return the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputRoutingsResponse:
    out: ListInputRoutingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("routedResources") is not None:
        import capo_iot_events.types.routed_resources

        out["routed_resources"] = (
            capo_iot_events.types.routed_resources._deserialize_json(
                data["routedResources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
