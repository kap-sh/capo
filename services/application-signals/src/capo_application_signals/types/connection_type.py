"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ConnectionType``."""

from typing import Literal, TypeAlias, cast

ConnectionType: TypeAlias = Literal[
    "INDIRECT",
    "DIRECT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectionType:
    return cast(ConnectionType, data)
