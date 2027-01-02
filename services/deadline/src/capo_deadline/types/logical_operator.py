"""Generated from Smithy shape ``com.amazonaws.deadline#LogicalOperator``."""

from typing import Literal, TypeAlias

LogicalOperator: TypeAlias = Literal[
    "AND",
    "OR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LogicalOperator) -> str:
    return value
