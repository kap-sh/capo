"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#FilterOperator``."""

from typing import Literal, TypeAlias

FilterOperator: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
    "IN",
    "CONTAINS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperator) -> str:
    return value
