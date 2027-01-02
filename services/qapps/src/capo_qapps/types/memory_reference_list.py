"""Generated from Smithy shape ``com.amazonaws.qapps#MemoryReferenceList``."""

from typing import TypeAlias

MemoryReferenceList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemoryReferenceList:
    return [item for item in data if item is not None]
