"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#PartBody``."""

import base64
from typing import TypeAlias

PartBody: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PartBody:
    return base64.b64decode(data)
