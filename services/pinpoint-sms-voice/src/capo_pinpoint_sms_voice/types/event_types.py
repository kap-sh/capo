"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#EventTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.event_type

EventTypes: TypeAlias = list["capo_pinpoint_sms_voice.types.event_type.EventType"]


# --- restJson1 ser/de ---
def _serialize_json(value: EventTypes) -> list:
    import capo_pinpoint_sms_voice.types.event_type

    out: list = []
    for item in value:
        out.append(capo_pinpoint_sms_voice.types.event_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EventTypes:
    import capo_pinpoint_sms_voice.types.event_type

    out: EventTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_sms_voice.types.event_type._deserialize_json(item))
    return out
