"""Generated from Smithy shape ``com.amazonaws.wickr#Devices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.basic_device_object

Devices: TypeAlias = list["capo_wickr.types.basic_device_object.BasicDeviceObject"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Devices:
    import capo_wickr.types.basic_device_object

    out: Devices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.basic_device_object._deserialize_json(item))
    return out
