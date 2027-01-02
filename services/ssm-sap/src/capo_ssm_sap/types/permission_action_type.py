"""Generated from Smithy shape ``com.amazonaws.ssmsap#PermissionActionType``."""

from typing import Literal, TypeAlias

PermissionActionType: TypeAlias = Literal["RESTORE",]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionActionType) -> str:
    return value
