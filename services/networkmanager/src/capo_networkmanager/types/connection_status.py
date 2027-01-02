"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectionStatus``."""

from typing import Literal, TypeAlias, cast

ConnectionStatus: TypeAlias = Literal[
    "UP",
    "DOWN",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectionStatus:
    return cast(ConnectionStatus, data)
