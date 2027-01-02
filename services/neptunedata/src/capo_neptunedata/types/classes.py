"""Generated from Smithy shape ``com.amazonaws.neptunedata#Classes``."""

from typing import TypeAlias

Classes: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Classes:
    return [item for item in data if item is not None]
