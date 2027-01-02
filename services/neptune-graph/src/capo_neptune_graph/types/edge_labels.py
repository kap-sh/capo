"""Generated from Smithy shape ``com.amazonaws.neptunegraph#EdgeLabels``."""

from typing import TypeAlias

EdgeLabels: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeLabels:
    return [item for item in data if item is not None]
