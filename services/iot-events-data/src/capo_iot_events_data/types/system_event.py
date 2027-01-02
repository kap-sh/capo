"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#SystemEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.event_type
    import capo_iot_events_data.types.state_change_configuration


class SystemEvent(TypedDict, closed=True):
    event_type: NotRequired["capo_iot_events_data.types.event_type.EventType"]
    """<p>The event type. If the value is <code>STATE_CHANGE</code>, the event contains information about alarm state changes.</p>"""
    state_change_configuration: NotRequired[
        "capo_iot_events_data.types.state_change_configuration.StateChangeConfiguration"
    ]
    """<p>Contains the configuration information of alarm state changes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemEvent:
    out: SystemEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventType") is not None:
        import capo_iot_events_data.types.event_type

        out["event_type"] = capo_iot_events_data.types.event_type._deserialize_json(
            data["eventType"]
        )
    if data.get("stateChangeConfiguration") is not None:
        import capo_iot_events_data.types.state_change_configuration

        out["state_change_configuration"] = (
            capo_iot_events_data.types.state_change_configuration._deserialize_json(
                data["stateChangeConfiguration"]
            )
        )
    return out
