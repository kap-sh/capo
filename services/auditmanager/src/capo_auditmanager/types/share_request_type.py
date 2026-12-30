"""Generated from Smithy shape ``com.amazonaws.auditmanager#ShareRequestType``."""

from typing import Literal, TypeAlias

ShareRequestType: TypeAlias = Literal[
    "SENT",
    "RECEIVED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ShareRequestType) -> str:
    return value
