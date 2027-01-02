"""Generated from Smithy shape ``com.amazonaws.credentialbroker#SessionStatus``."""

from typing import Literal, TypeAlias, cast

SessionStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SessionStatus:
    return cast(SessionStatus, data)
