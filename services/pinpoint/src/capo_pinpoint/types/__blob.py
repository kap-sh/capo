"""Generated from Smithy shape ``com.amazonaws.pinpoint#__blob``."""

import base64
from typing import TypeAlias

__blob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: __blob) -> str:
    return base64.b64encode(value).decode("ascii")
