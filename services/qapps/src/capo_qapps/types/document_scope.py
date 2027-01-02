"""Generated from Smithy shape ``com.amazonaws.qapps#DocumentScope``."""

from typing import Literal, TypeAlias

DocumentScope: TypeAlias = Literal[
    "APPLICATION",
    "SESSION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentScope) -> str:
    return value
