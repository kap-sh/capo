"""Generated from Smithy shape ``com.amazonaws.signer#Blob``."""

import base64
from typing import TypeAlias

Blob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Blob:
    return base64.b64decode(data)
