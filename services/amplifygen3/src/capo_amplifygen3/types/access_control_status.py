"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlStatus``."""

from typing import Literal, TypeAlias, cast

AccessControlStatus: TypeAlias = Literal[
    "ENABLING",
    "ENABLED",
    "ENABLE_FAILED",
    "UPDATING",
    "UPDATE_FAILED",
    "DISABLING",
    "DISABLED",
    "DISABLE_FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AccessControlStatus:
    return cast(AccessControlStatus, data)
