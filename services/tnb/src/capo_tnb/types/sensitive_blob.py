"""Generated from Smithy shape ``com.amazonaws.tnb#SensitiveBlob``."""

import base64
from typing import TypeAlias

SensitiveBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: SensitiveBlob) -> str:
    return base64.b64encode(value).decode("ascii")
