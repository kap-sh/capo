"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ConditionOperatorType``."""

from typing import Literal, TypeAlias

ConditionOperatorType: TypeAlias = Literal[
    "Equals",
    "NotEquals",
    "GreaterThen",
    "GreaterOrEquals",
    "LessThen",
    "LessOrEquals",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionOperatorType) -> str:
    return value
