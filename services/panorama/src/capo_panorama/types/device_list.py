"""Generated from Smithy shape ``com.amazonaws.panorama#DeviceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.device

DeviceList: TypeAlias = list["capo_panorama.types.device.Device"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceList:
    import capo_panorama.types.device

    out: DeviceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.device._deserialize_json(item))
    return out
