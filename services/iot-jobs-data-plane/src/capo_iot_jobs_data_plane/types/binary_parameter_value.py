"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#BinaryParameterValue``."""

import base64
from typing import TypeAlias

BinaryParameterValue: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: BinaryParameterValue) -> str:
    return base64.b64encode(value).decode("ascii")
