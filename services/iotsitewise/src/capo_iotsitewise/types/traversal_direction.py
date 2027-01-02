"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TraversalDirection``."""

from typing import Literal, TypeAlias

TraversalDirection: TypeAlias = Literal[
    "PARENT",
    "CHILD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TraversalDirection) -> str:
    return value
