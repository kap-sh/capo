"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema

SchemaList: TypeAlias = list["capo_cleanrooms.types.schema.Schema"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaList:
    import capo_cleanrooms.types.schema

    out: SchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.schema._deserialize_json(item))
    return out
