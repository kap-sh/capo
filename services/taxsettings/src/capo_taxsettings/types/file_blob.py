"""Generated from Smithy shape ``com.amazonaws.taxsettings#FileBlob``."""

import base64
from typing import TypeAlias

FileBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: FileBlob) -> str:
    return base64.b64encode(value).decode("ascii")
