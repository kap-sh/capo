"""Generated from Smithy shape ``com.amazonaws.managedblockchain#OutputTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.tag_key
    import capo_managedblockchain.types.tag_value

OutputTagMap: TypeAlias = dict[
    "capo_managedblockchain.types.tag_key.TagKey",
    "capo_managedblockchain.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OutputTagMap:
    out: OutputTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
