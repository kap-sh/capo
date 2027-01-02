"""Generated from Smithy shape ``com.amazonaws.iotwireless#EventConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_configuration_item

EventConfigurationsList: TypeAlias = list[
    "capo_iot_wireless.types.event_configuration_item.EventConfigurationItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventConfigurationsList:
    import capo_iot_wireless.types.event_configuration_item

    out: EventConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.event_configuration_item._deserialize_json(item)
        )
    return out
