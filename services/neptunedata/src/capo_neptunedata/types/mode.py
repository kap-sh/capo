"""Generated from Smithy shape ``com.amazonaws.neptunedata#Mode``."""

from typing import Literal, TypeAlias

Mode: TypeAlias = Literal[
    "RESUME",
    "NEW",
    "AUTO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Mode) -> str:
    return value
