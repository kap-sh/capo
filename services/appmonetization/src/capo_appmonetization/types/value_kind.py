"""Generated from Smithy shape ``com.amazonaws.appmonetization#ValueKind``."""

from typing import Literal, TypeAlias

"""What kind of value an app gives its users."""
ValueKind: TypeAlias = Literal[
    "PRODUCTIVITY",
    "EXPERIENTIAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ValueKind) -> str:
    return value
