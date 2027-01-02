"""Generated from Smithy shape ``com.amazonaws.connecthealth#ChecklistItemStatus``."""

from typing import Literal, TypeAlias, cast

ChecklistItemStatus: TypeAlias = Literal[
    "DISCUSSED",
    "PARTIALLY_DISCUSSED",
    "NOT_DISCUSSED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ChecklistItemStatus:
    return cast(ChecklistItemStatus, data)
