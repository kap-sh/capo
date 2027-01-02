"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationMode``."""

from typing import Literal, TypeAlias, cast

OperationMode: TypeAlias = Literal[
    "PRIMARY",
    "LOGREPLAY",
    "DELTA_DATASHIPPING",
    "LOGREPLAY_READACCESS",
    "NONE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> OperationMode:
    return cast(OperationMode, data)
