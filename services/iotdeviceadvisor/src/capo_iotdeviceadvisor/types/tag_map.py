"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#TagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.string128
    import capo_iotdeviceadvisor.types.string256

TagMap: TypeAlias = dict[
    "capo_iotdeviceadvisor.types.string128.String128",
    "capo_iotdeviceadvisor.types.string256.String256",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> TagMap:
    out: TagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
