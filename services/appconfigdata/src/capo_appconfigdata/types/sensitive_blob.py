"""Generated from Smithy shape ``com.amazonaws.appconfigdata#SensitiveBlob``."""

import base64
from typing import TypeAlias

SensitiveBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SensitiveBlob:
    return base64.b64decode(data)
