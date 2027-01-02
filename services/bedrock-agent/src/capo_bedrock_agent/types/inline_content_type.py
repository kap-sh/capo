"""Generated from Smithy shape ``com.amazonaws.bedrockagent#InlineContentType``."""

from typing import Literal, TypeAlias

InlineContentType: TypeAlias = Literal[
    "BYTE",
    "TEXT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InlineContentType) -> str:
    return value
