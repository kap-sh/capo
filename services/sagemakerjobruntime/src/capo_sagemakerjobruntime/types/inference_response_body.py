"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#InferenceResponseBody``."""

import base64
from typing import TypeAlias

"""Sensitive binary payload containing model inference response data."""
InferenceResponseBody: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> InferenceResponseBody:
    return base64.b64decode(data)
