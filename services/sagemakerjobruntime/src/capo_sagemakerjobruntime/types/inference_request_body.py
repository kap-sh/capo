"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#InferenceRequestBody``."""

import base64
from typing import TypeAlias

"""Sensitive binary payload containing customer inference data."""
InferenceRequestBody: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceRequestBody) -> str:
    return base64.b64encode(value).decode("ascii")
