"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostType``."""

from typing import Literal, TypeAlias, cast

"""Specifies which infrastructure cost data a summary reflects."""
CostType: TypeAlias = Literal[
    "ESTIMATE",
    "ACTUAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: CostType) -> str:
    return value


def deserialize_json(data: str) -> CostType:
    return cast(CostType, data)
