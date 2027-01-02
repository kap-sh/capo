"""Generated from Smithy shape ``com.amazonaws.lambda#FunctionVersion``."""

from typing import Literal, TypeAlias

FunctionVersion: TypeAlias = Literal["ALL",]


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionVersion) -> str:
    return value
