"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#EncodedTextChunkType``."""

from typing import Literal, TypeAlias

EncodedTextChunkType: TypeAlias = Literal["encoded_text",]


# --- restJson1 ser/de ---
def _serialize_json(value: EncodedTextChunkType) -> str:
    return value
