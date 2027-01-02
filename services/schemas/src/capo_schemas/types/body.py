"""Generated from Smithy shape ``com.amazonaws.schemas#Body``."""

import base64
from typing import TypeAlias

Body: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Body:
    return base64.b64decode(data)
