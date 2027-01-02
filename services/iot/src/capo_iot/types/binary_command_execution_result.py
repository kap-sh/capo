"""Generated from Smithy shape ``com.amazonaws.iot#BinaryCommandExecutionResult``."""

import base64
from typing import TypeAlias

BinaryCommandExecutionResult: TypeAlias = bytes


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BinaryCommandExecutionResult:
    return base64.b64decode(data)
