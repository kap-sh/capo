"""Generated from Smithy shape ``com.amazonaws.entityresolution#SchemaList``."""

from typing import TypeAlias

SchemaList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaList:
    return [item for item in data if item is not None]
