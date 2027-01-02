"""Generated from Smithy shape ``com.amazonaws.inspector#EventSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.inspector_event
    import capo_inspector.types.timestamp


class EventSubscription(TypedDict, closed=True):
    event: "capo_inspector.types.inspector_event.InspectorEvent"
    """<p>The event for which Amazon Simple Notification Service (SNS) notifications are sent.</p>"""
    subscribed_at: "capo_inspector.types.timestamp.Timestamp"
    """<p>The time at which <a>SubscribeToEvent</a> is called.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventSubscription:
    out: EventSubscription = {}  # type: ignore[typeddict-item]
    if data.get("event") is not None:
        import capo_inspector.types.inspector_event

        out["event"] = capo_inspector.types.inspector_event._deserialize_aws_json_1_1(
            data["event"]
        )
    else:
        import typing

        out["event"] = typing.cast(
            "capo_inspector.types.inspector_event.InspectorEvent", ""
        )
    if data.get("subscribedAt") is not None:
        import capo_inspector.types.timestamp

        out["subscribed_at"] = capo_inspector.types.timestamp._deserialize_aws_json_1_1(
            data["subscribedAt"]
        )
    else:
        import datetime

        out["subscribed_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
