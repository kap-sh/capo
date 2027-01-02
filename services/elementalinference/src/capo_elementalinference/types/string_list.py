"""Generated from Smithy shape ``com.amazonaws.elementalinference#StringList``."""

from typing import TypeAlias

StringList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
