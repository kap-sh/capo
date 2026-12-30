"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ConnectionType``."""

from typing import Literal, TypeAlias, cast

ConnectionType: TypeAlias = Literal[
    "BUILD",
    "COMPUTE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ConnectionType:
    return cast(ConnectionType, data)
