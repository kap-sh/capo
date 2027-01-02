"""Generated from Smithy shape ``com.amazonaws.backupexternal#NodeHealthStatus``."""

from typing import Literal, TypeAlias, cast

NodeHealthStatus: TypeAlias = Literal[
    "UNKNOWN",
    "HEALTHY",
    "WARNING",
    "CRITICAL",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> NodeHealthStatus:
    return cast(NodeHealthStatus, data)
