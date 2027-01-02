"""Generated from Smithy shape ``com.amazonaws.connect#FilterV2StringConditionComparisonOperator``."""

from typing import Literal, TypeAlias

FilterV2StringConditionComparisonOperator: TypeAlias = Literal["NOT_EXISTS",]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterV2StringConditionComparisonOperator) -> str:
    return value
