"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.map_key
    import capo_inspector2.types.map_value

CisTagMap: TypeAlias = dict[
    "capo_inspector2.types.map_key.MapKey", "capo_inspector2.types.map_value.MapValue"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CisTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> CisTagMap:
    out: CisTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
