"""Generated from Smithy shape ``com.amazonaws.quicksight#GroupFilterOperator``."""

from typing import Literal, TypeAlias

GroupFilterOperator: TypeAlias = Literal["StartsWith",]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupFilterOperator) -> str:
    return value
