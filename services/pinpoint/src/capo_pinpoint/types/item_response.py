"""Generated from Smithy shape ``com.amazonaws.pinpoint#ItemResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.endpoint_item_response
    import capo_pinpoint.types.map_of_event_item_response


class ItemResponse(TypedDict, closed=True):
    endpoint_item_response: NotRequired[
        "capo_pinpoint.types.endpoint_item_response.EndpointItemResponse"
    ]
    """<p>The response that was received after the endpoint data was accepted.</p>"""
    events_item_response: NotRequired[
        "capo_pinpoint.types.map_of_event_item_response.MapOfEventItemResponse"
    ]
    """<p>A multipart response object that contains a key and a value for each event in the request. In each object, the event ID is the key and an EventItemResponse object is the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ItemResponse:
    out: ItemResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointItemResponse") is not None:
        import capo_pinpoint.types.endpoint_item_response

        out["endpoint_item_response"] = (
            capo_pinpoint.types.endpoint_item_response._deserialize_json(
                data["EndpointItemResponse"]
            )
        )
    if data.get("EventsItemResponse") is not None:
        import capo_pinpoint.types.map_of_event_item_response

        out["events_item_response"] = (
            capo_pinpoint.types.map_of_event_item_response._deserialize_json(
                data["EventsItemResponse"]
            )
        )
    return out
