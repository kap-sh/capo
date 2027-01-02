"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#AudioChunk``."""

import base64
from typing import TypeAlias

AudioChunk: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: AudioChunk) -> str:
    return base64.b64encode(value).decode("ascii")


def _deserialize_json(data: str) -> AudioChunk:
    return base64.b64decode(data)
