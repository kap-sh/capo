"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlResponse``."""

from typing import Literal, TypeAlias, cast

ControlResponse: TypeAlias = Literal[
    "MANUAL",
    "AUTOMATE",
    "DEFER",
    "IGNORE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ControlResponse:
    return cast(ControlResponse, data)
