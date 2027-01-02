"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#Strings``."""

from typing import TypeAlias

Strings: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Strings:
    return [item for item in data if item is not None]
