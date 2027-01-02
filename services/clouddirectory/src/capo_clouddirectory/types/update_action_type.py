"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpdateActionType``."""

from typing import Literal, TypeAlias

UpdateActionType: TypeAlias = Literal[
    "CREATE_OR_UPDATE",
    "DELETE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateActionType) -> str:
    return value
