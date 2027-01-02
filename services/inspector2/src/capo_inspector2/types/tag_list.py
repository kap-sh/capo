"""Generated from Smithy shape ``com.amazonaws.inspector2#TagList``."""

from typing import TypeAlias

TagList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TagList:
    return [item for item in data if item is not None]
