"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AggregateType``."""

from typing import Literal, TypeAlias

AggregateType: TypeAlias = Literal[
    "AVERAGE",
    "COUNT",
    "MAXIMUM",
    "MINIMUM",
    "SUM",
    "STANDARD_DEVIATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregateType) -> str:
    return value
