"""Generated from Smithy shape ``com.amazonaws.auditmanager#ShareRequestAction``."""

from typing import Literal, TypeAlias

ShareRequestAction: TypeAlias = Literal[
    "ACCEPT",
    "DECLINE",
    "REVOKE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ShareRequestAction) -> str:
    return value
