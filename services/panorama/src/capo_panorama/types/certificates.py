"""Generated from Smithy shape ``com.amazonaws.panorama#Certificates``."""

import base64
from typing import TypeAlias

Certificates: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Certificates:
    return base64.b64decode(data)
