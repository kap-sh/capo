"""Generated from Smithy shape ``com.amazonaws.qapps#Sender``."""

from typing import Literal, TypeAlias

Sender: TypeAlias = Literal[
    "USER",
    "SYSTEM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Sender) -> str:
    return value
