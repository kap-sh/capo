"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#BinaryBlob``."""

import base64
from typing import TypeAlias

BinaryBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BinaryBlob:
    return base64.b64decode(data)
