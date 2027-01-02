"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.tag_key
    import capo_customer_profiles.types.tag_value

TagMap: TypeAlias = dict[
    "capo_customer_profiles.types.tag_key.TagKey",
    "capo_customer_profiles.types.tag_value.TagValue",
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
