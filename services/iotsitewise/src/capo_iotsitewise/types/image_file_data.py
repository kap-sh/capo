"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ImageFileData``."""

import base64
from typing import TypeAlias

ImageFileData: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: ImageFileData) -> str:
    return base64.b64encode(value).decode("ascii")
