"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#RevocationMode``."""

from typing import Literal, TypeAlias

RevocationMode: TypeAlias = Literal[
    "REVOKE_URL",
    "REVOKE_AND_TERMINATE_SESSIONS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RevocationMode) -> str:
    return value
