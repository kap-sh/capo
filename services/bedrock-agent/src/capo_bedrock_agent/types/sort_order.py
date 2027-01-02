"""Generated from Smithy shape ``com.amazonaws.bedrockagent#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortOrder) -> str:
    return value
