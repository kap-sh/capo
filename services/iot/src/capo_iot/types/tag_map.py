"""Generated from Smithy shape ``com.amazonaws.iot#TagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.tag_key
    import capo_iot.types.tag_value

TagMap: TypeAlias = dict[
    "capo_iot.types.tag_key.TagKey", "capo_iot.types.tag_value.TagValue"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
