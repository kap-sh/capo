"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.event_actor
    import capo_resiliencehubv2.types.system_event_details
    import capo_resiliencehubv2.types.system_event_type
    import capo_resiliencehubv2.types.uuid


class SystemEvent(TypedDict, closed=True):
    event_id: "capo_resiliencehubv2.types.uuid.Uuid"
    """<p>The unique identifier of the event.</p>"""
    timestamp: "datetime.datetime"
    """<p>The timestamp of the event.</p>"""
    event_type: "capo_resiliencehubv2.types.system_event_type.SystemEventType"
    """<p>The type of the event.</p>"""
    system_arn: "capo_resiliencehubv2.types.arn.Arn"
    actor: "capo_resiliencehubv2.types.event_actor.EventActor"
    """<p>The actor that triggered the event.</p>"""
    event_details: "capo_resiliencehubv2.types.system_event_details.SystemEventDetails"
    """<p>The details of the event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemEvent:
    out: SystemEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("timestamp") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["timestamp"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["timestamp"]
            )
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("eventType") is not None:
        import capo_resiliencehubv2.types.system_event_type

        out["event_type"] = (
            capo_resiliencehubv2.types.system_event_type._deserialize_json(
                data["eventType"]
            )
        )
    else:
        import typing

        out["event_type"] = typing.cast(
            "capo_resiliencehubv2.types.system_event_type.SystemEventType", ""
        )
    if data.get("systemArn") is not None:
        out["system_arn"] = data["systemArn"]
    else:
        out["system_arn"] = ""
    if data.get("actor") is not None:
        import capo_resiliencehubv2.types.event_actor

        out["actor"] = capo_resiliencehubv2.types.event_actor._deserialize_json(
            data["actor"]
        )
    else:
        raise DeserializationError("SystemEvent.actor required")
    if data.get("eventDetails") is not None:
        import capo_resiliencehubv2.types.system_event_details

        out["event_details"] = (
            capo_resiliencehubv2.types.system_event_details._deserialize_json(
                data["eventDetails"]
            )
        )
    else:
        raise DeserializationError("SystemEvent.event_details required")
    return out
