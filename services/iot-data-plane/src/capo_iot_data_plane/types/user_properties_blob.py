"""Generated from Smithy shape ``com.amazonaws.iotdataplane#UserPropertiesBlob``."""

import base64
from typing import TypeAlias

UserPropertiesBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> UserPropertiesBlob:
    return base64.b64decode(data)
