"""Generated from Smithy shape ``com.amazonaws.polly#AudioChunk``."""

import base64
from typing import TypeAlias

AudioChunk: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AudioChunk:
    return base64.b64decode(data)
