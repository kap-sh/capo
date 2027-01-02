"""Generated from Smithy shape ``com.amazonaws.neptunedata#ReportAsText``."""

import base64
from typing import TypeAlias

ReportAsText: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ReportAsText:
    return base64.b64decode(data)
