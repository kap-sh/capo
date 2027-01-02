"""Generated from Smithy shape ``com.amazonaws.qbusiness#ReadAccessType``."""

from typing import Literal, TypeAlias

ReadAccessType: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReadAccessType) -> str:
    return value
