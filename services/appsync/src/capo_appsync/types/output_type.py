"""Generated from Smithy shape ``com.amazonaws.appsync#OutputType``."""

from typing import Literal, TypeAlias

OutputType: TypeAlias = Literal[
    "SDL",
    "JSON",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputType) -> str:
    return value
