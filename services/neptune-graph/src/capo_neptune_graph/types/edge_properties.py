"""Generated from Smithy shape ``com.amazonaws.neptunegraph#EdgeProperties``."""

from typing import TypeAlias

EdgeProperties: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeProperties:
    return [item for item in data if item is not None]
