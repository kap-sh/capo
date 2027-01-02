"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#Payload``."""

import base64
from typing import TypeAlias

Payload: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: Payload) -> str:
    return base64.b64encode(value).decode("ascii")
