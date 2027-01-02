"""Generated from Smithy shape ``com.amazonaws.neptunegraph#OutgoingEdgeLabels``."""

from typing import TypeAlias

OutgoingEdgeLabels: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OutgoingEdgeLabels:
    return [item for item in data if item is not None]
