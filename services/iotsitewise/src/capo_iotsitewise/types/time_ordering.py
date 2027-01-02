"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TimeOrdering``."""

from typing import Literal, TypeAlias

TimeOrdering: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TimeOrdering) -> str:
    return value
