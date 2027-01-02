"""Generated from Smithy shape ``com.amazonaws.sagemakerruntime#PartBlob``."""

import base64
from typing import TypeAlias

PartBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PartBlob:
    return base64.b64decode(data)
