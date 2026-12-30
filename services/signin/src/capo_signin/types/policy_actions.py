"""Generated from Smithy shape ``com.amazonaws.signin#PolicyActions``."""

from typing import TypeAlias

PolicyActions: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PolicyActions:
    return [item for item in data if item is not None]
