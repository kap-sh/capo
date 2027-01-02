"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ComparisonOperator``."""

from typing import Literal, TypeAlias

ComparisonOperator: TypeAlias = Literal["BEGINS_WITH",]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparisonOperator) -> str:
    return value
