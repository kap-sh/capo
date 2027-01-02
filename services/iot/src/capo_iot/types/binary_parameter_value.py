"""Generated from Smithy shape ``com.amazonaws.iot#BinaryParameterValue``."""

import base64
from typing import TypeAlias

BinaryParameterValue: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: BinaryParameterValue) -> str:
    return base64.b64encode(value).decode("ascii")


def _deserialize_json(data: str) -> BinaryParameterValue:
    return base64.b64decode(data)
