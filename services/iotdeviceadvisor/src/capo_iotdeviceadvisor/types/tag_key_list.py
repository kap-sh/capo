"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.string128

TagKeyList: TypeAlias = list["capo_iotdeviceadvisor.types.string128.String128"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
