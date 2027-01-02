"""Generated from Smithy shape ``com.amazonaws.lambda#LogType``."""

from typing import Literal, TypeAlias

LogType: TypeAlias = Literal[
    "None",
    "Tail",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LogType) -> str:
    return value
