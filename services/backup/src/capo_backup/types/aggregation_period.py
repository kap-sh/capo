"""Generated from Smithy shape ``com.amazonaws.backup#AggregationPeriod``."""

from typing import Literal, TypeAlias

AggregationPeriod: TypeAlias = Literal[
    "ONE_DAY",
    "SEVEN_DAYS",
    "FOURTEEN_DAYS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregationPeriod) -> str:
    return value
