"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfInteger``."""

from typing import TypeAlias

__listOfInteger: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInteger:
    return [item for item in data if item is not None]
