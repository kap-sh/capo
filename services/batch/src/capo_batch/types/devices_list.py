"""Generated from Smithy shape ``com.amazonaws.batch#DevicesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.device

DevicesList: TypeAlias = list["capo_batch.types.device.Device"]


# --- restJson1 ser/de ---
def _serialize_json(value: DevicesList) -> list:
    import capo_batch.types.device

    out: list = []
    for item in value:
        out.append(capo_batch.types.device._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DevicesList:
    import capo_batch.types.device

    out: DevicesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.device._deserialize_json(item))
    return out
