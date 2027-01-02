"""Generated from Smithy shape ``com.amazonaws.workspacesweb#SessionSortBy``."""

from typing import Literal, TypeAlias

SessionSortBy: TypeAlias = Literal[
    "StartTimeAscending",
    "StartTimeDescending",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SessionSortBy) -> str:
    return value
