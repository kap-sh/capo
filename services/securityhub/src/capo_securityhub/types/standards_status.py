"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsStatus``."""

from typing import Literal, TypeAlias, cast

StandardsStatus: TypeAlias = Literal[
    "PENDING",
    "READY",
    "FAILED",
    "DELETING",
    "INCOMPLETE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> StandardsStatus:
    return cast(StandardsStatus, data)
