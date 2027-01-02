"""Generated from Smithy shape ``com.amazonaws.lambda#OperationAction``."""

from typing import Literal, TypeAlias

OperationAction: TypeAlias = Literal[
    "START",
    "SUCCEED",
    "FAIL",
    "RETRY",
    "CANCEL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OperationAction) -> str:
    return value
