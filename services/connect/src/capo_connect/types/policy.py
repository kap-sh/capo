"""Generated from Smithy shape ``com.amazonaws.connect#Policy``."""

from typing import Literal, TypeAlias

Policy: TypeAlias = Literal[
    "None",
    "RedactedOnly",
    "RedactedAndOriginal",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Policy) -> str:
    return value
