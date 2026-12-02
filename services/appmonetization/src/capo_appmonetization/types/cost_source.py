"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostSource``."""

from typing import Literal, TypeAlias, cast

"""Where the cost figures in the request came from."""
CostSource: TypeAlias = Literal[
    "ACTUALS",
    "LIVE",
    "ESTIMATE",
    "NONE",
]


# --- restJson1 ser/de ---
def serialize_json(value: CostSource) -> str:
    return value


def deserialize_json(data: str) -> CostSource:
    return cast(CostSource, data)
