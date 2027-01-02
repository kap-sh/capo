"""Generated from Smithy shape ``com.amazonaws.connectparticipant#SortKey``."""

from typing import Literal, TypeAlias

SortKey: TypeAlias = Literal[
    "DESCENDING",
    "ASCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortKey) -> str:
    return value
