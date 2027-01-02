"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ActionList``."""

from typing import TypeAlias

ActionList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionList:
    return [item for item in data if item is not None]
