"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#ComparisonOperator``."""

from typing import Literal, TypeAlias, cast

ComparisonOperator: TypeAlias = Literal[
    "GREATER",
    "GREATER_OR_EQUAL",
    "LESS",
    "LESS_OR_EQUAL",
    "EQUAL",
    "NOT_EQUAL",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ComparisonOperator:
    return cast(ComparisonOperator, data)
