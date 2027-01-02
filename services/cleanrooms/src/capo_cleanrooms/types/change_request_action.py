"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ChangeRequestAction``."""

from typing import Literal, TypeAlias

ChangeRequestAction: TypeAlias = Literal[
    "APPROVE",
    "DENY",
    "CANCEL",
    "COMMIT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChangeRequestAction) -> str:
    return value
