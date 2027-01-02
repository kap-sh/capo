"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeviceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.device

DeviceList: TypeAlias = list["capo_networkmanager.types.device.Device"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceList:
    import capo_networkmanager.types.device

    out: DeviceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.device._deserialize_json(item))
    return out


def _redact_sensitive(value: DeviceList) -> list[Any]:
    import capo_networkmanager.types.device

    return [capo_networkmanager.types.device._redact_sensitive(item) for item in value]
