"""Generated from Smithy shape ``com.amazonaws.batch#TagsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.string

TagsMap: TypeAlias = dict[
    "capo_batch.types.string.String", "capo_batch.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> TagsMap:
    out: TagsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
