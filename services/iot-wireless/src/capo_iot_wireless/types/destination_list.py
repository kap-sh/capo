"""Generated from Smithy shape ``com.amazonaws.iotwireless#DestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.destinations

DestinationList: TypeAlias = list["capo_iot_wireless.types.destinations.Destinations"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DestinationList:
    import capo_iot_wireless.types.destinations

    out: DestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.destinations._deserialize_json(item))
    return out
