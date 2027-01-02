"""Generated from Smithy shape ``com.amazonaws.apigateway#PutMode``."""

from typing import Literal, TypeAlias

PutMode: TypeAlias = Literal[
    "merge",
    "overwrite",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PutMode) -> str:
    return value
