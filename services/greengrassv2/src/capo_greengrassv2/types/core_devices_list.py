"""Generated from Smithy shape ``com.amazonaws.greengrassv2#CoreDevicesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.core_device

CoreDevicesList: TypeAlias = list["capo_greengrassv2.types.core_device.CoreDevice"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreDevicesList:
    import capo_greengrassv2.types.core_device

    out: CoreDevicesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrassv2.types.core_device._deserialize_json(item))
    return out
