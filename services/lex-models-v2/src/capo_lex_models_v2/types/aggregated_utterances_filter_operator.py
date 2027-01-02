"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesFilterOperator``."""

from typing import Literal, TypeAlias

AggregatedUtterancesFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesFilterOperator) -> str:
    return value
