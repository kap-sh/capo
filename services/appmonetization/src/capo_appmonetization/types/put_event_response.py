"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutEventResponse``."""

from typing_extensions import TypedDict


class PutEventResponse(TypedDict, closed=True):
    event_id: "str"
    """The server-assigned identifier for the recorded event."""
    status: "str"
    """The status of the recorded event."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutEventResponse:
    out: PutEventResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    return out
