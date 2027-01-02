"""Generated from Smithy shape ``com.amazonaws.datazone#ChangeAction``."""

from typing import Literal, TypeAlias

ChangeAction: TypeAlias = Literal[
    "PUBLISH",
    "UNPUBLISH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChangeAction) -> str:
    return value
