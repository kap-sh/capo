"""Generated from Smithy shape ``com.amazonaws.connect#SearchableQueueType``."""

from typing import Literal, TypeAlias

SearchableQueueType: TypeAlias = Literal["STANDARD",]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchableQueueType) -> str:
    return value
