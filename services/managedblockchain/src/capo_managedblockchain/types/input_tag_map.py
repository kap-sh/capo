"""Generated from Smithy shape ``com.amazonaws.managedblockchain#InputTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.tag_key
    import capo_managedblockchain.types.tag_value

InputTagMap: TypeAlias = dict[
    "capo_managedblockchain.types.tag_key.TagKey",
    "capo_managedblockchain.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: InputTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
