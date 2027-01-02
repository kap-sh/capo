"""Generated from Smithy shape ``com.amazonaws.sagemakerruntime#AsyncBodyBlob``."""

import base64
from typing import TypeAlias

AsyncBodyBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: AsyncBodyBlob) -> str:
    return base64.b64encode(value).decode("ascii")
