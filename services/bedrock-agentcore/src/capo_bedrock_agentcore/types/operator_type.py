"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#OperatorType``."""

from typing import Literal, TypeAlias

OperatorType: TypeAlias = Literal[
    "EQUALS_TO",
    "EXISTS",
    "NOT_EXISTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OperatorType) -> str:
    return value
