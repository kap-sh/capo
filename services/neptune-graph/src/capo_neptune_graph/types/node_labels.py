"""Generated from Smithy shape ``com.amazonaws.neptunegraph#NodeLabels``."""

from typing import TypeAlias

NodeLabels: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeLabels:
    return [item for item in data if item is not None]
