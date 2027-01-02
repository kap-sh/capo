"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FileBody``."""

import base64
from typing import TypeAlias

FileBody: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FileBody:
    return base64.b64decode(data)
