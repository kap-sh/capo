"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsFilterOperator``."""

from typing import Literal, TypeAlias

AnalyticsFilterOperator: TypeAlias = Literal[
    "EQ",
    "GT",
    "LT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsFilterOperator) -> str:
    return value
