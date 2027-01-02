"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#TargetStatus``."""

from typing import Literal, TypeAlias, cast

TargetStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "UNREACHABLE",
    "INACTIVE",
    "DEACTIVATED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TargetStatus:
    return cast(TargetStatus, data)
