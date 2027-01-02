"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#EventDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.event_destination

EventDestinations: TypeAlias = list[
    "capo_pinpoint_sms_voice.types.event_destination.EventDestination"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventDestinations:
    import capo_pinpoint_sms_voice.types.event_destination

    out: EventDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice.types.event_destination._deserialize_json(item)
        )
    return out
