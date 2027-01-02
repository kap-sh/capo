"""Generated from Smithy shape ``com.amazonaws.notifications#Tags``."""

from typing import TypeAlias

Tags: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Tags:
    return [item for item in data if item is not None]
