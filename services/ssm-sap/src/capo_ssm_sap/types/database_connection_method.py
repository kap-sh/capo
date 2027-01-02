"""Generated from Smithy shape ``com.amazonaws.ssmsap#DatabaseConnectionMethod``."""

from typing import Literal, TypeAlias, cast

DatabaseConnectionMethod: TypeAlias = Literal[
    "DIRECT",
    "OVERLAY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DatabaseConnectionMethod:
    return cast(DatabaseConnectionMethod, data)
