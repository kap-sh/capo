"""Generated from Smithy shape ``com.amazonaws.resiliencehub#FieldAggregationType``."""

from typing import Literal, TypeAlias

FieldAggregationType: TypeAlias = Literal[
    "Min",
    "Max",
    "Sum",
    "Avg",
    "Count",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldAggregationType) -> str:
    return value
