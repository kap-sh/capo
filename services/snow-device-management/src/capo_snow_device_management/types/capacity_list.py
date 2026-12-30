"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#CapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.capacity

CapacityList: TypeAlias = list["capo_snow_device_management.types.capacity.Capacity"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CapacityList:
    import capo_snow_device_management.types.capacity

    out: CapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snow_device_management.types.capacity.deserialize_json(item))
    return out
