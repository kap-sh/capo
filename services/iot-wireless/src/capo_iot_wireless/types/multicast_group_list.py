"""Generated from Smithy shape ``com.amazonaws.iotwireless#MulticastGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group

MulticastGroupList: TypeAlias = list[
    "capo_iot_wireless.types.multicast_group.MulticastGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MulticastGroupList:
    import capo_iot_wireless.types.multicast_group

    out: MulticastGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.multicast_group._deserialize_json(item))
    return out
