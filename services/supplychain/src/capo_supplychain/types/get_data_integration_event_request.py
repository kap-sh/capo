"""Generated from Smithy shape ``com.amazonaws.supplychain#GetDataIntegrationEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.uuid


class GetDataIntegrationEventRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The Amazon Web Services Supply Chain instance identifier.</p>"""
    event_id: "capo_supplychain.types.uuid.UUID"
    """<p>The unique event identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDataIntegrationEventRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDataIntegrationEventRequest:
    out: GetDataIntegrationEventRequest = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    else:
        out["instance_id"] = ""
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    return out
