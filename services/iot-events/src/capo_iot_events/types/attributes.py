"""Generated from Smithy shape ``com.amazonaws.iotevents#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.attribute

Attributes: TypeAlias = list["capo_iot_events.types.attribute.Attribute"]


# --- restJson1 ser/de ---
def _serialize_json(value: Attributes) -> list:
    import capo_iot_events.types.attribute

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.attribute._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Attributes:
    import capo_iot_events.types.attribute

    out: Attributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.attribute._deserialize_json(item))
    return out
