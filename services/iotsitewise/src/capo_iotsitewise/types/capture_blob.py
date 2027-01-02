"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CaptureBlob``."""

import base64
from typing import TypeAlias

"""<p>A binary blob containing video data.</p>"""
CaptureBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CaptureBlob:
    return base64.b64decode(data)
