"""Generated from Smithy shape ``com.amazonaws.pinpoint#PutEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.events_response


class PutEventsResponse(TypedDict, closed=True):
    events_response: NotRequired["capo_pinpoint.types.events_response.EventsResponse"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutEventsResponse:
    out: PutEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventsResponse") is not None:
        import capo_pinpoint.types.events_response

        out["events_response"] = capo_pinpoint.types.events_response._deserialize_json(
            data["EventsResponse"]
        )
    return out
