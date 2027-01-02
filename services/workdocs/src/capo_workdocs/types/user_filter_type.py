"""Generated from Smithy shape ``com.amazonaws.workdocs#UserFilterType``."""

from typing import Literal, TypeAlias

UserFilterType: TypeAlias = Literal[
    "ALL",
    "ACTIVE_PENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserFilterType) -> str:
    return value
