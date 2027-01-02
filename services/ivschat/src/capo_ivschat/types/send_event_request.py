"""Generated from Smithy shape ``com.amazonaws.ivschat#SendEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivschat.types.event_attributes
    import capo_ivschat.types.event_name
    import capo_ivschat.types.room_identifier


class SendEventRequest(TypedDict, closed=True):
    room_identifier: "capo_ivschat.types.room_identifier.RoomIdentifier"
    """<p>Identifier of the room to which the event will be sent. Currently this must be an ARN.</p>"""
    event_name: "capo_ivschat.types.event_name.EventName"
    """<p>Application-defined name of the event to send to clients.</p>"""
    attributes: NotRequired["capo_ivschat.types.event_attributes.EventAttributes"]
    """<p>Application-defined metadata to attach to the event sent to clients. The maximum length of the metadata is 4 KB total.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendEventRequest) -> dict:
    out: dict = {}
    out["roomIdentifier"] = value["room_identifier"]
    out["eventName"] = value["event_name"]
    if "attributes" in value:
        import capo_ivschat.types.event_attributes

        out["attributes"] = capo_ivschat.types.event_attributes._serialize_json(
            value["attributes"]
        )
    return out
