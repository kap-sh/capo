"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeviceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.device_id

DeviceIdList: TypeAlias = list["capo_networkmanager.types.device_id.DeviceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceIdList) -> list:
    return list(value)
