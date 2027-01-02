"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#TagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.tag_key
    import capo_marketplace_catalog.types.tag_value

TagMap: TypeAlias = dict[
    "capo_marketplace_catalog.types.tag_key.TagKey",
    "capo_marketplace_catalog.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
