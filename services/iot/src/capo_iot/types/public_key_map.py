"""Generated from Smithy shape ``com.amazonaws.iot#PublicKeyMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.key_name
    import capo_iot.types.key_value

PublicKeyMap: TypeAlias = dict[
    "capo_iot.types.key_name.KeyName", "capo_iot.types.key_value.KeyValue"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: PublicKeyMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> PublicKeyMap:
    out: PublicKeyMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
