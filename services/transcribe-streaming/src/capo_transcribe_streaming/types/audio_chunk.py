"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#AudioChunk``."""

import base64
from typing import TypeAlias

AudioChunk: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: AudioChunk) -> str:
    return base64.b64encode(value).decode("ascii")
