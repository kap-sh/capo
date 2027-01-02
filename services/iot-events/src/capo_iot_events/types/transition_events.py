"""Generated from Smithy shape ``com.amazonaws.iotevents#TransitionEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.transition_event

TransitionEvents: TypeAlias = list[
    "capo_iot_events.types.transition_event.TransitionEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TransitionEvents) -> list:
    import capo_iot_events.types.transition_event

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.transition_event._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TransitionEvents:
    import capo_iot_events.types.transition_event

    out: TransitionEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.transition_event._deserialize_json(item))
    return out
