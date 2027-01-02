"""Generated from Smithy shape ``com.amazonaws.iotevents#RecipientDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.recipient_detail

RecipientDetails: TypeAlias = list[
    "capo_iot_events.types.recipient_detail.RecipientDetail"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecipientDetails) -> list:
    import capo_iot_events.types.recipient_detail

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.recipient_detail._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RecipientDetails:
    import capo_iot_events.types.recipient_detail

    out: RecipientDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.recipient_detail._deserialize_json(item))
    return out
