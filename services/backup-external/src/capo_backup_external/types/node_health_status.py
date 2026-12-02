"""Generated from Smithy shape ``com.amazonaws.backupexternal#NodeHealthStatus``."""

from typing import Literal, TypeAlias, cast

NodeHealthStatus: TypeAlias = Literal[
    "UNKNOWN",
    "HEALTHY",
    "WARNING",
    "CRITICAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: NodeHealthStatus) -> str:
    return value


def deserialize_json(data: str) -> NodeHealthStatus:
    return cast(NodeHealthStatus, data)
